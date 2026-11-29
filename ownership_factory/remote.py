"""Remote model runner for OpenAI-compatible endpoints: NVIDIA NIM, Google AI Studio, OpenRouter.

Guardrails (see docs/GUARDRAILS.md):
  * sending charts to any external service requires OFACTORY_ALLOW_REMOTE=1 (team-lead consent);
  * a paid model additionally requires OFACTORY_ALLOW_PAID=1 and must fit under the spend cap (G1);
  * the model ID must exist on the provider (checked live; never silently substituted);
  * the same pre-send leakage check as every runner (G2); bounded retries for transport errors and
    rate limits only (a wrong but well-formed answer is never retried);
  * keys are read from the environment or a git-ignored `.env` file and never written anywhere.

    OFACTORY_ALLOW_REMOTE=1 .venv/bin/python -m ownership_factory.remote --provider nvidia \
        --model nvidia/nemotron-3.5-super-vl-120b-a12b --bundle kb1
"""

from __future__ import annotations

import argparse
import base64
import http.client
import json
import os
import time
import urllib.error
import urllib.request

from .guardrails import (REQUEST_TIMEOUT_S, GuardrailViolation, authorize_paid_call, check_request,
                         private_strings_for, record_spend, seal)
from .paths import ROOT
from .runs import _keys_and_names, append_attempt, bundle_items, init_run, load_attempts, run_dir, score_run
from .schema import sha256_json

PROVIDERS = {
    "openrouter": {"base": "https://openrouter.ai/api/v1", "key": "OPENROUTER_API_KEY"},
    "nvidia": {"base": "https://integrate.api.nvidia.com/v1", "key": "NVIDIA_API_KEY"},
    "google": {"base": "https://generativelanguage.googleapis.com/v1beta/openai", "key": "GEMINI_API_KEY"},
}
MAX_RATE_LIMIT_WAITS = 6


def _load_env():
    p = ROOT / ".env"
    if p.exists():
        for line in p.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def _get(url, key):
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def model_info(provider: str, model: str, key: str) -> dict:
    """Verify the model exists; return pricing (USD per token) where the provider publishes it."""
    base = PROVIDERS[provider]["base"]
    data = _get(f"{base}/models", key)
    items = data.get("data", data.get("models", []))
    m = next((x for x in items if x.get("id") in (model, f"models/{model}")), None)
    if m is None:
        raise GuardrailViolation(f"{model!r} is not listed by {provider} (never substituted silently)")
    info = {"listed_id": m.get("id")}
    if provider == "openrouter":
        p = m.get("pricing", {})
        info.update(prompt=float(p.get("prompt", 0)), completion=float(p.get("completion", 0)),
                    images="image" in (m.get("architecture", {}).get("input_modalities") or []))
        if not info["images"]:
            raise GuardrailViolation(f"{model} does not accept images on OpenRouter")
    return info


STREAM_PROVIDERS = ("nvidia", "google")  # free tiers: stream so a long reply is not cut by a ~5-minute gateway limit
STREAM_IDLE_TIMEOUT_S = 300  # no byte for this long = a stalled stream (transport error, retried)


def _stream_completion(req: urllib.request.Request, body: dict) -> dict:
    """Send the same request with stream=true and rebuild a normal (non-streamed) response from the SSE chunks.
    Only the transport changes: model, messages, temperature and max_tokens are identical."""
    sbody = dict(body, stream=True, stream_options={"include_usage": True})
    sreq = urllib.request.Request(req.full_url, data=json.dumps(sbody).encode(), headers=dict(req.header_items()))
    content, reasoning, finish, model_seen, usage = [], [], None, None, {}
    with urllib.request.urlopen(sreq, timeout=STREAM_IDLE_TIMEOUT_S) as r:
        for raw in r:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            model_seen = chunk.get("model") or model_seen
            if chunk.get("usage"):
                usage = chunk["usage"]
            for c in chunk.get("choices") or []:
                d = c.get("delta") or {}
                if d.get("content"):
                    content.append(d["content"])
                if d.get("reasoning_content") or d.get("reasoning"):
                    reasoning.append(d.get("reasoning_content") or d.get("reasoning"))
                if c.get("finish_reason"):
                    finish = c["finish_reason"]
    if finish is None:
        raise http.client.HTTPException("stream ended without a finish_reason")
    usage = dict(usage, transport="stream", reasoning_chars=sum(map(len, reasoning)))
    return {"model": model_seen, "usage": usage,
            "choices": [{"message": {"content": "".join(content)}, "finish_reason": finish}]}


def run(provider: str, model: str, bundle_id: str, max_tokens: int = 16000, run_id: str | None = None,
        daily_cap: int | None = None, free: bool | None = None, key_env: str | None = None) -> dict:
    """key_env picks which key variable to use (e.g. NVIDIA_API_KEY_2 for a second team member's account).
    Only the variable NAME is recorded in run.json, never the key."""
    _load_env()
    if os.environ.get("OFACTORY_ALLOW_REMOTE") != "1":
        raise GuardrailViolation("sending charts to an external service requires OFACTORY_ALLOW_REMOTE=1")
    key_var = key_env or PROVIDERS[provider]["key"]
    if not key_var.startswith(PROVIDERS[provider]["key"]):
        raise GuardrailViolation(f"--key-env must be {PROVIDERS[provider]['key']} or {PROVIDERS[provider]['key']}_<n>")
    key = os.environ.get(key_var)
    if not key:
        raise GuardrailViolation(f"set {key_var} (environment or .env)")
    info = model_info(provider, model, key)
    paid = (info.get("prompt", 0) + info.get("completion", 0)) > 0 if provider == "openrouter" else not free
    worst = (info.get("prompt", 0) * 4000 + info.get("completion", 0) * max_tokens) if paid else 0.0
    if paid and worst <= 0:
        raise GuardrailViolation(f"{provider}/{model}: paid use with no published price cannot be capped; "
                                 "declare a free tier with --free or use a provider that publishes prices")
    settings = {"temperature": 0, "max_tokens": max_tokens}
    run_id = run_id or f"{bundle_id}__{provider}-{model.replace('/', '-').replace(':', '-')}"
    root, meta = bundle_items(bundle_id)
    keys, _ = _keys_and_names()
    init_run(run_id, model_label=model, model_version=info.get("listed_id", "unexposed"), interface=f"{provider}-api",
             kind="frontier" if paid else "remote-free", bundle_id=bundle_id, settings=settings,
             operator="automated (Claude Code session)", paid=paid, key_variable=key_var,
             pricing_usd_per_token={k: info[k] for k in ("prompt", "completion") if k in info})
    done = {a["blind_id"] for a in load_attempts(run_id) if a["status"] == "returned"}
    sent = 0
    for it in meta["items"]:
        if it["blind_id"] in done:
            continue
        if daily_cap is not None and sent >= daily_cap:
            break
        prompt = (root / "operator" / "items" / f"{it['stem']}.prompt.txt").read_text()
        png = (root / "operator" / "items" / f"{it['stem']}.png").read_bytes() if it["input_type"] == "image" else None
        if sha256_json(prompt) != it["prompt_hash"]:
            raise GuardrailViolation("prompt file differs from frozen export")
        priv = [it["item_id"], it["case_id"]] + [s for k in it["keys"] if k in keys
                                                  for s in private_strings_for(keys[k].to_dict())]
        check_request(prompt, png, expected_prompt=prompt, private_strings=priv,
                      expected_image_sha256=it.get("image_hash"))
        content = [{"type": "text", "text": prompt}]
        if png is not None:
            content.append({"type": "image_url",
                            "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}})
        body = {"model": model, "messages": [{"role": "user", "content": content}], **settings}
        if provider == "openrouter":
            body["usage"] = {"include": True}
        waits, attempt = 0, 0
        while True:
            attempt += 1
            if paid:
                authorize_paid_call(worst, f"{run_id}:{it['blind_id']}")
            t0 = time.time()
            rec = {"run_id": run_id, "blind_id": it["blind_id"], "item_id": it["item_id"], "model_label": model,
                   "interface": f"{provider}-api", "attempt_number": attempt, "source": "live",
                   "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "request_hash": sha256_json([it["image_hash"], it["prompt_hash"], model, settings])}
            try:
                req = urllib.request.Request(f"{PROVIDERS[provider]['base']}/chat/completions",
                                             data=json.dumps(body).encode(),
                                             headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
                if provider in STREAM_PROVIDERS:
                    resp = _stream_completion(req, body)
                else:
                    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as r:
                        resp = json.loads(r.read())
                ch = resp["choices"][0]
                usage = resp.get("usage", {})
                cost_estimated = False
                if paid:
                    if usage.get("cost") is not None:
                        cost = float(usage["cost"])
                    else:  # provider did not report a cost: charge the conservative worst case, never zero
                        cost, cost_estimated = worst, True
                    record_spend(cost, run_id, it["item_id"], model + (" (worst-case estimate)" if cost_estimated else ""))
                else:
                    cost = 0.0
                rec.update(status="returned", raw_reply=ch["message"].get("content") or "",
                           done_reason=ch.get("finish_reason"), response_model=resp.get("model"), usage=usage,
                           cost_usd=cost, cost_estimated=cost_estimated, seconds=round(time.time() - t0, 2))
                append_attempt(run_id, rec)
                break
            except urllib.error.HTTPError as e:
                rec.update(status="transport_error", error=f"HTTP {e.code}", raw_reply=None,
                           seconds=round(time.time() - t0, 2))
                append_attempt(run_id, rec)
                if e.code == 429 and waits < MAX_RATE_LIMIT_WAITS:  # rate limited: wait politely, then retry
                    waits += 1
                    time.sleep(min(600, 30 * 2 ** waits))
                    continue
                if e.code in (400, 401, 402, 403, 404):
                    raise
                if attempt >= 3:
                    break
                time.sleep(10 * attempt)
            except (urllib.error.URLError, TimeoutError, http.client.HTTPException, ConnectionError) as e:
                # includes a server closing the connection without a response (http.client.RemoteDisconnected)
                rec.update(status="transport_error", error=str(e)[:200], raw_reply=None,
                           seconds=round(time.time() - t0, 2))
                append_attempt(run_id, rec)
                if attempt >= 3:
                    break
                time.sleep(10 * attempt)
        sent += 1
    if (run_dir(run_id) / "attempts.jsonl").exists():
        seal(run_dir(run_id) / "attempts.jsonl")
    if meta.get("kind") == "graph_extraction":
        from .extraction import score_extraction_run

        return {"run_id": run_id, "sent": sent, "summary": score_extraction_run(run_id)}
    return {"run_id": run_id, "sent": sent, "scored": len(score_run(run_id))}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", required=True, choices=sorted(PROVIDERS))
    ap.add_argument("--model", required=True)
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--max-tokens", type=int, default=16000)
    ap.add_argument("--daily-cap", type=int)
    ap.add_argument("--free", action="store_true", help="declare a free tier (NVIDIA / Google) so no spend is assumed")
    ap.add_argument("--run-id")
    ap.add_argument("--key-env", help="key variable to use, e.g. NVIDIA_API_KEY_2 (a second team member's account)")
    a = ap.parse_args()
    print(run(a.provider, a.model, a.bundle, a.max_tokens, a.run_id, a.daily_cap, a.free, a.key_env))
