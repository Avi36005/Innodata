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
    return {"run_id": run_id, "sent": len(order), "seconds": round(time.time() - t_start, 1)}


def score(run_id: str) -> dict:
    d = EVIDENCE / "scale_runs" / run_id
    ident = json.loads((d / "run.json").read_text())
    items = {it["item_id"]: it for it in scale_items(ident["scale_run"])}
    first = {}
    for line in (d / "attempts.jsonl").open():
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
