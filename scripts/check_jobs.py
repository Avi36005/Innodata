"""Health check for the 1 Dec budget-retry jobs (read-only; safe to run any time).

Prints: which job processes are alive, progress per retry run, any new non-rate-limit errors or Python tracebacks in
the job logs, memory pressure, and seal status of finished retry ledgers. Exit code 1 if something needs attention.
    .venv/bin/python scripts/check_jobs.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ownership_factory.guardrails import verify_seals  # noqa: E402

JOBS = {
    "nvidia acct1 frozen": "budget_retry.sh NVIDIA_API_KEY$",
    "nvidia acct2 frozen": "budget_retry.sh NVIDIA_API_KEY_2$",
    "nvidia acct1 scale": "budget_retry_scale.sh NVIDIA_API_KEY$",
    "nvidia acct2 scale": "budget_retry_scale.sh NVIDIA_API_KEY_2$",
    "local qwen3.5": "budget_retry_local.sh",
}
LOG_DIR = ROOT / "evidence" / "budget_retry"
problems = []


def alive(pattern):
    return subprocess.run(["pgrep", "-f", pattern], capture_output=True).returncode == 0


print("== processes")
for name, pat in JOBS.items():
    print(f"  {name:22s} {'running' if alive(pat) else 'stopped'}")

print("== logs")
for log in sorted(LOG_DIR.glob("*.log")):
    text = log.read_text(errors="replace")
    done = "== done" in text or not text.startswith("==")  # one-off logs (smoke test) have no job header
    tb = text.count("Traceback")
    bad = [ln for ln in text.splitlines() if re.search(r"Error|HTTP [0-9]{3}", ln) and "HTTP 429" not in ln]
    last = [ln for ln in text.splitlines() if ln.startswith("== ")][-1:] or ["(empty)"]
    print(f"  {log.name:28s} {'DONE' if done else 'active':6s} tracebacks={tb} last: {last[0][:90]}")
    if tb or bad:
        problems.append(f"{log.name}: {tb} traceback(s); {bad[-1][:200] if bad else ''}")

print("== retry runs (returned / to send, cut again, transport errors, sealed)")
for base, idk in (("runs", "blind_id"), ("scale_runs", "item_id")):
    for d in sorted((ROOT / "evidence" / base).glob("*__budget32k")):
        meta = json.loads((d / "run.json").read_text())
        want = len(meta.get("retried_blind_ids") or meta.get("retried_item_ids") or [])
        att = [json.loads(x) for x in (d / "attempts.jsonl").open()] if (d / "attempts.jsonl").exists() else []
        first = {}
        for a in att:
            if a["status"] == "returned" and a[idk] not in first:
                first[a[idk]] = a
        errs = [a.get("error", "") for a in att if a["status"] != "returned"]
        hard = [e for e in errs if not e.startswith("HTTP 429")]
        cut = sum(1 for a in first.values() if a.get("done_reason") == "length")
        seal = (d / "attempts.jsonl.seals.jsonl").exists()
        seal_ok = (not seal) or verify_seals(d / "attempts.jsonl") == []
        print(f"  {d.name[:70]:70s} {len(first)}/{want} cut={cut} err={len(errs)}(hard {len(hard)}) "
              f"sealed={'yes' if seal else 'no'}")
        if not seal_ok:
            problems.append(f"{d.name}: SEAL MISMATCH")
        if len(hard) >= 3:
            problems.append(f"{d.name}: {len(hard)} non-rate-limit errors, last: {hard[-1][:150]}")

print("== machine")
mp = subprocess.run(["memory_pressure"], capture_output=True, text=True).stdout.strip().splitlines()[-1:]
sw = subprocess.run(["sysctl", "-n", "vm.swapusage"], capture_output=True, text=True).stdout.strip()
print(f"  {mp[0] if mp else '?'} | swap {sw}")
m = re.search(r"(\d+)%", mp[0] if mp else "")
if m and int(m.group(1)) < 5:
    problems.append(f"low free memory: {m.group(1)}%")

print("== verdict:", "OK" if not problems else "ATTENTION")
for p in problems:
    print("  !", p)
sys.exit(1 if problems else 0)
