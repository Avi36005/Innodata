"""Coverage check for every recorded run: items returned vs scheduled, transport errors, seal status.
Writes evidence/remote/coverage.json and prints a table. Read-only."""
import json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
E = ROOT / "evidence"
rows = []
for d in sorted((E / "runs").iterdir()):
    if not (d / "run.json").exists():
        continue
    rj = json.loads((d / "run.json").read_text())
    mp = json.loads((E / "bundles" / rj["bundle_id"] / "private" / "mapping.json").read_text())
    sched = len(mp["items"])
    led = d / "attempts.jsonl"
    att = [json.loads(l) for l in led.open()] if led.exists() else []
    ret = {a["blind_id"] for a in att if a["status"] == "returned"}
    rows.append({"run_id": d.name, "model": rj["model_label"], "bundle": rj["bundle_id"], "scheduled": sched,
                 "returned": len(ret), "missing": sched - len(ret),
                 "transport_errors": sum(1 for a in att if a["status"] != "returned"),
                 "sealed": (d / "attempts.jsonl.seals.jsonl").exists(),
                 "key_variable": rj.get("key_variable")})
out = {"checked_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "runs": rows,
       "incomplete": [r["run_id"] for r in rows if r["missing"]]}
(E / "remote").mkdir(exist_ok=True)
(E / "remote" / "coverage.json").write_text(json.dumps(out, indent=1))
for r in rows:
    flag = "" if not r["missing"] else "  <-- MISSING"
    print(f"{r['run_id'][:70]:70s} {r['returned']:3d}/{r['scheduled']:<3d} err={r['transport_errors']:<3d} sealed={r['sealed']}{flag}")
print("incomplete runs:", len(out["incomplete"]))
