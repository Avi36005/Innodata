"""Large-scale local evaluation over the scale set (data/scale/<run>).

The model receives only the PNG bytes and the frozen image prompt via the local API (no filename,
no metadata). Items are visited in a seeded random order. Every attempt is appended to
evidence/scale_runs/<run_id>/attempts.jsonl; reruns resume and never re-ask a returned item.
Requests can be sent concurrently (Ollama serves parallel slots on the GPU).
"""

from __future__ import annotations

import json
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from .paths import DATA, EVIDENCE
from .prompt import image_prompt
from .runs import ollama_chat, ollama_model_info
from .schema import TaskKey, sha256_json
from .scorer import grade, normalized_answer
from .versions import PARSER_VERSION
from .guardrails import check_request, check_run_settings, private_strings_for, MAX_TRANSPORT_RETRIES, REQUEST_TIMEOUT_S

_lock = threading.Lock()


def scale_items(scale_run: str = "scale-v1", variants=("base", "rewire", "redraw")) -> list:
    items = []
    for line in (DATA / "scale" / scale_run / "cases.jsonl").open():
        r = json.loads(line)
        for v in variants:
            if v in r["variants"]:
                k = r["variants"][v]["key"]
                items.append({"item_id": k["item_id"], "case_id": r["case_id"], "family": r["family"], "variant": v,
                              "key": k, "names": sorted(r["variants"][v]["scene"]["entities"].values()),
                              "image_hash": r["variants"][v]["image_hash"]})
    return items


def stratified_order(items: list, seed: str) -> list:
    """Seeded order by WHOLE CASES: a case's original, changed and redrawn images stay together, so any prefix
    contains complete pairs (pair metrics stay valid), and families are interleaved so any prefix is balanced."""
    rng = random.Random(seed)
    cases = {}
    for it in items:
        cases.setdefault((it["family"], it["case_id"]), []).append(it)
    by = {}
    for (fam, cid), its in sorted(cases.items()):
        its.sort(key=lambda x: ("base", "rewire", "redraw").index(x["variant"]))
        by.setdefault(fam, []).append(its)
    for f in by:
        rng.shuffle(by[f])
    out, fams = [], sorted(by)
    i = 0
    while any(by.values()):
        f = fams[i % len(fams)]
        if by[f]:
            out.extend(by[f].pop())
        i += 1
    return out


def run(run_id: str, model: str, settings: dict, scale_run: str = "scale-v1", limit: int | None = None,
        concurrency: int = 1, log=print) -> dict:
    check_run_settings(settings, concurrency)  # G4
    d = EVIDENCE / "scale_runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    info = ollama_model_info(model)
    ident = {"run_id": run_id, "model_label": f"ollama/{model}", "model_version": info.get("digest"),
             "model_details": info, "interface": "ollama-local-api", "kind": "local", "scale_run": scale_run,
             "settings": settings, "concurrency": concurrency, "prompt_template_hash": sha256_json(image_prompt("{Q}")),
             "parser_version": PARSER_VERSION, "cost_usd": 0.0}
    p = d / "run.json"
    if p.exists():
        old = json.loads(p.read_text())
        if old["settings"] != settings or old["model_version"] != ident["model_version"]:
            raise ValueError("existing scale run has different settings or model digest; use a new run_id")
    else:
        ident["created_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        p.write_text(json.dumps(ident, indent=1))
    ledger = d / "attempts.jsonl"
    done = set()
    if ledger.exists():
        for line in ledger.open():
            a = json.loads(line)
            if a["status"] == "returned":
                done.add(a["item_id"])
    order = [it for it in stratified_order(scale_items(scale_run), f"scale-eval|{scale_run}") if it["item_id"] not in done]
    if limit is not None:
        order = order[:max(0, limit - len(done))]
    img_dir = DATA / "scale" / scale_run / "images"
    t_start = time.time()
    counter = {"n": 0}

    def one(it):
        png = (img_dir / f"{it['item_id']}.png").read_bytes()
        prompt = image_prompt(it["key"]["question"])
        check_request(prompt, png, expected_prompt=image_prompt(it["key"]["question"]),
                      private_strings=private_strings_for(it["key"]),
                      expected_image_sha256=it["image_hash"])  # G2: checked before every send
        for attempt in range(1, MAX_TRANSPORT_RETRIES + 2):
            t0 = time.time()
            rec = {"run_id": run_id, "item_id": it["item_id"], "attempt_number": attempt, "source": "live",
                   "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "request_hash": sha256_json([it["image_hash"], sha256_json(prompt), model, info.get("digest"), settings])}
            try:
                r = ollama_chat(model, prompt, png, settings, timeout=REQUEST_TIMEOUT_S)
                m = r.get("message", {})
                rec.update(status="returned", raw_reply=m.get("content", ""), thinking_chars=len(m.get("thinking") or ""),
                           done_reason=r.get("done_reason"), eval_count=r.get("eval_count"),
                           prompt_eval_count=r.get("prompt_eval_count"), seconds=round(time.time() - t0, 2))
                ok = True
            except Exception as e:  # transport only; a returned reply is never retried
                rec.update(status="transport_error", error=str(e)[:300], seconds=round(time.time() - t0, 2))
                ok = False
            with _lock:
                with ledger.open("a") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if ok:
                break
            time.sleep(10 * attempt)
        with _lock:
            counter["n"] += 1
            n = counter["n"]
        if n % 25 == 0:
            el = time.time() - t_start
            log(f"  {run_id}: {n}/{len(order)}  {el / n:.1f}s/item effective  ETA {(len(order) - n) * el / n / 3600:.1f}h")

    with ThreadPoolExecutor(max_workers=concurrency) as ex:
        for f in as_completed([ex.submit(one, it) for it in order]):
            f.result()
    if ledger.exists():
        from .guardrails import seal

        seal(ledger)  # G5: same append-only seal as every other runner (was missing for local scale runs until 1 Dec)
    return {"run_id": run_id, "sent": len(order), "seconds": round(time.time() - t_start, 1)}


def score(run_id: str) -> dict:
    d = EVIDENCE / "scale_runs" / run_id
    ident = json.loads((d / "run.json").read_text())
    items = {it["item_id"]: it for it in scale_items(ident["scale_run"])}
    first = {}
    att = d / "attempts.jsonl"
    if not att.exists():  # e.g. a budget retry whose source run had no token-limit cuts: nothing was sent
        return {"scored": 0}
    for line in att.open():
        a = json.loads(line)
        if a["status"] == "returned" and a["item_id"] not in first:
            first[a["item_id"]] = a
    rows = []
    for iid, a in first.items():
        it = items[iid]
        k = TaskKey.from_dict(it["key"])
        g = grade(k, a["raw_reply"], it["names"])
        rows.append({"item_id": iid, "case_id": it["case_id"], "family": it["family"], "variant": it["variant"],
                     "done_reason": a.get("done_reason"), **g.to_dict(), "normalized_answer": normalized_answer(g, k),
                     "reference_answer": k.answer_display})
    with (d / "scores.jsonl").open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return {"scored": len(rows)}


def run_remote(run_id: str, model: str, scale_run: str, limit: int, key_env: str = "NVIDIA_API_KEY",
               concurrency: int = 3, max_tokens: int = 16000, provider: str = "nvidia", log=print,
               retry_truncated_from: str | None = None, reasoning_effort: str | None = None) -> dict:
    """Scale run on a FREE remote tier (NVIDIA NIM by default) with the same frozen prompt, the same whole-case seeded
    order as the local scale runs (so the first N cases are identical across models), the same pre-send checks
    (prompt, image bytes vs the recorded hash, leakage), streaming transport, an append-only ledger and a seal.
    OpenAI (paid, added 2 Dec 2026 on the team lead's approval) uses the same spend guard as ownership_factory.remote:
    OFACTORY_ALLOW_PAID=1, a worst-case pre-call check against the cap, actual cost recorded from the reported tokens,
    and a worst-case charge for a call that got no response. Default temperature (OpenAI's models reject 0)."""
    import base64
    import os
    import urllib.error
    import urllib.request

    from .guardrails import GuardrailViolation, MAX_CONCURRENCY, seal
    from .remote import PROVIDERS, STREAM_PROVIDERS, _load_env, _stream_completion, model_info

    _load_env()
    if os.environ.get("OFACTORY_ALLOW_REMOTE") != "1":
        raise GuardrailViolation("sending charts to an external service requires OFACTORY_ALLOW_REMOTE=1")
    from .guardrails import authorize_paid_call, record_spend

    paid = provider == "openai"
    if provider not in STREAM_PROVIDERS and not paid:
        raise GuardrailViolation("remote scale runs are for free tiers (nvidia/google) or the capped OpenAI path only")
    if not key_env.startswith(PROVIDERS[provider]["key"]):
        raise GuardrailViolation(f"key variable must be {PROVIDERS[provider]['key']} or {PROVIDERS[provider]['key']}_<n>")
    if concurrency > MAX_CONCURRENCY:
        raise GuardrailViolation(f"concurrency {concurrency} > cap {MAX_CONCURRENCY}")
    key = os.environ.get(key_env)
    if not key:
        raise GuardrailViolation(f"set {key_env}")
    info = model_info(provider, model, key)
    settings = {"temperature": 0, "max_tokens": max_tokens}
    worst = 0.0
    if paid:
        settings = {"max_tokens": max_tokens, "image_detail": "high"}
        if reasoning_effort:
            settings["reasoning_effort"] = reasoning_effort
        worst = info["prompt"] * 4000 + info["completion"] * max_tokens
    d = EVIDENCE / "scale_runs" / run_id
    d.mkdir(parents=True, exist_ok=True)
    ident = {"run_id": run_id, "model_label": model, "model_version": info.get("listed_id", "unexposed"),
             "interface": f"{provider}-api", "kind": "frontier" if paid else "remote-free", "scale_run": scale_run, "settings": settings,
             "concurrency": concurrency, "key_variable": key_env, "transport": "single" if paid else "stream",
             "prompt_template_hash": sha256_json(image_prompt("{Q}")), "parser_version": PARSER_VERSION, "cost_usd": 0.0}
    only = None
    if retry_truncated_from:  # budget sensitivity check: only the source run's replies cut at the token limit
        src_dir = EVIDENCE / "scale_runs" / retry_truncated_from
        src = json.loads((src_dir / "run.json").read_text())
        if src.get("model_label") != model or src.get("scale_run") != scale_run or run_id == retry_truncated_from:
            raise GuardrailViolation("a budget retry needs the same model and scale set and a NEW run id")
        if max_tokens <= int(src["settings"]["max_tokens"]):
            raise GuardrailViolation("a budget retry needs a larger max_tokens than the source run")
        first = {}
        for line in (src_dir / "attempts.jsonl").open():
            a = json.loads(line)
            if a["status"] == "returned" and a["item_id"] not in first:
                first[a["item_id"]] = a
        only = {i for i, a in first.items() if a.get("done_reason") == "length"}
        ident.update(budget_retry_of=retry_truncated_from, retried_item_ids=sorted(only),
                     source_settings=src["settings"])
    p = d / "run.json"
    if p.exists():
        old = json.loads(p.read_text())
        if old["settings"] != settings or old["model_label"] != model:
            raise ValueError("existing scale run has different settings or model; use a new run_id")
    else:
        ident["created_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        p.write_text(json.dumps(ident, indent=1))
    ledger = d / "attempts.jsonl"
    done = set()
    if ledger.exists():
        for line in ledger.open():
            a = json.loads(line)
            if a["status"] == "returned":
                done.add(a["item_id"])
    order = stratified_order(scale_items(scale_run), f"scale-eval|{scale_run}")[:limit]
    todo = [it for it in order if it["item_id"] not in done and (only is None or it["item_id"] in only)]
    img_dir = DATA / "scale" / scale_run / "images"
    url = f"{PROVIDERS[provider]['base']}/chat/completions"
    t_start, counter = time.time(), {"n": 0}

    def one(it):
        png = (img_dir / f"{it['item_id']}.png").read_bytes()
        prompt = image_prompt(it["key"]["question"])
        check_request(prompt, png, expected_prompt=prompt, private_strings=private_strings_for(it["key"]),
                      expected_image_sha256=it["image_hash"])  # G2 before every send
        image_url = {"url": "data:image/png;base64," + base64.b64encode(png).decode()}
        if paid:
            image_url["detail"] = settings["image_detail"]
        body = {"model": model, "messages": [{"role": "user", "content": [
            {"type": "text", "text": prompt}, {"type": "image_url", "image_url": image_url}]}],
            **{k: v for k, v in settings.items() if k != "image_detail"}}
        if paid:  # OpenAI's newer models name the output limit max_completion_tokens
            body["max_completion_tokens"] = body.pop("max_tokens")
        waits, failures = 0, 0
        for attempt in range(1, 20):
            t0 = time.time()
            rec = {"run_id": run_id, "item_id": it["item_id"], "attempt_number": attempt, "source": "live",
                   "timestamp_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   "request_hash": sha256_json([it["image_hash"], sha256_json(prompt), model, settings])}
            ok, retry_after, fatal = False, 10 * attempt, False
            if paid:
                authorize_paid_call(worst, f"{run_id}:{it['item_id']}")  # raises before any send past the cap
            try:
                req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                             headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
                if paid:
                    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as resp:
                        r = json.loads(resp.read())
                else:
                    r = _stream_completion(req, body)
                ch = r["choices"][0]
                rec.update(status="returned", raw_reply=ch["message"].get("content") or "", done_reason=ch.get("finish_reason"),
                           response_model=r.get("model"), usage=r.get("usage"), seconds=round(time.time() - t0, 2))
                if paid:
                    u = r.get("usage") or {}
                    cost = (u["prompt_tokens"] * info["prompt"] + u.get("completion_tokens", 0) * info["completion"]
                            if "prompt_tokens" in u else worst)
                    rec["cost_usd"] = cost
                    record_spend(cost, run_id, it["item_id"], model + ("" if "prompt_tokens" in u else " (worst-case)"))
                ok = True
            except urllib.error.HTTPError as e:
                rec.update(status="transport_error", error=f"HTTP {e.code}", seconds=round(time.time() - t0, 2))
                if e.code == 429:  # rate limited: back off; does not count as a failure
                    waits += 1
                    retry_after = min(600, 30 * 2 ** waits)
                elif e.code in (400, 401, 403, 404):
                    fatal = True
                else:
                    failures += 1
            except GuardrailViolation:
                raise
            except Exception as e:  # transport only (timeouts, dropped connections); a returned reply is never retried
                rec.update(status="transport_error", error=f"{type(e).__name__}: {str(e)[:200]}",
                           seconds=round(time.time() - t0, 2))
                failures += 1
                if paid:  # the provider may have finished (and billed) a request we never heard back from
                    record_spend(worst, run_id, it["item_id"], model + " (no response; worst-case charge assumed)")
            with _lock:
                with ledger.open("a") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            if ok or fatal or failures >= 3 or waits > 6:
                break  # an item left without a reply is re-sent by the next resume, never counted as wrong
            time.sleep(retry_after)
        with _lock:
            counter["n"] += 1
            n = counter["n"]
        if n % 10 == 0:
            el = time.time() - t_start
            log(f"  {run_id}: {n}/{len(todo)}  {el / n:.0f}s/item effective  ETA {(len(todo) - n) * el / n / 3600:.1f}h")

    with ThreadPoolExecutor(max_workers=concurrency) as ex:
        for f in as_completed([ex.submit(one, it) for it in todo]):
            f.result()
    if ledger.exists():
        seal(ledger)
    return {"run_id": run_id, "sent": len(todo), "seconds": round(time.time() - t_start, 1)}


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="free-tier remote scale run")
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--scale-run", required=True)
    ap.add_argument("--cases", type=int, default=50)
    ap.add_argument("--key-env", default="NVIDIA_API_KEY")
    ap.add_argument("--concurrency", type=int, default=3)
    ap.add_argument("--max-tokens", type=int, default=16000)
    ap.add_argument("--provider", default="nvidia", choices=["nvidia", "google", "openai"])
    ap.add_argument("--reasoning-effort", help="OpenAI only; sent and recorded in the settings")
    ap.add_argument("--retry-truncated-from", help="source scale run: re-send only its token-limit-cut replies with a "
                    "larger --max-tokens into the new --run-id")
    a = ap.parse_args()
    print(run_remote(a.run_id, a.model, a.scale_run, a.cases * 3, a.key_env, a.concurrency, a.max_tokens,
                     provider=a.provider, retry_truncated_from=a.retry_truncated_from,
                     reasoning_effort=a.reasoning_effort))
    print(score(a.run_id))
