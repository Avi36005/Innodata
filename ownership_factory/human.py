"""Blind human readback kit (Stage 3): a team member answers sampled charts before seeing any gold.

    python -m ownership_factory.human export     -> evidence/human_readback/kit/  (images + questions + CSV)
    python -m ownership_factory.human grade FILE -> grades the filled CSV with the same scorer as models

Sample (fixed rule): from the frozen level-0 held-out set, the base image of the first held-out
group per family; from the frozen v2 set, the base image of the first held-out group per family at
level 1 and level 2. That is 9 charts: 3 families × 3 levels.
"""

from __future__ import annotations

import csv
import json
import random
import sys
import time
from pathlib import Path

from .paths import DATA, EVIDENCE
from .schema import TaskKey
from .scorer import grade

KIT = EVIDENCE / "human_readback"


def _sample():
    out = []
    for ds in ("dataset", "dataset-v2"):
        mp = DATA / ds / "manifest.json"
        if not mp.exists():
            continue
        m = json.loads(mp.read_text())
        for cid in m["diagnostic_case_ids"]:
            c = next(x for x in m["cases"] if x["case_id"] == cid)
            v = c["variants"]["base"]
            out.append({"dataset": ds, "case_id": cid, "level": c.get("level", 0), "key": v["key"],
                        "names": sorted(v["scene"]["entities"].values())})
    return out


def export_kit():
    kit = KIT / "kit"
    if kit.exists():
        raise FileExistsError(f"{kit} exists; the kit is frozen once exported")
    (kit / "charts").mkdir(parents=True)
    items = _sample()
    random.Random("human-readback-v1").shuffle(items)
    rows, private = [], []
    for n, it in enumerate(items, 1):
        src = DATA / it["dataset"] / "images" / f"{it['key']['item_id']}.png"
        (kit / "charts" / f"chart_{n:02d}.png").write_bytes(src.read_bytes())
        rows.append({"number": n, "chart": f"charts/chart_{n:02d}.png", "question": it["key"]["question"]})
        private.append({"number": n, **{k: it[k] for k in ("dataset", "case_id", "level")},
                        "item_id": it["key"]["item_id"]})
    with open(kit / "questions.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["number", "chart", "question"])
        w.writeheader()
        w.writerows(rows)
    with open(kit / "answers_template.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["number", "answer", "path_1", "path_2", "seconds_spent", "confidence_1to5", "notes"])
        for r in rows:
            w.writerow([r["number"], "", "", "", "", "", ""])
    (kit / "README.md").write_text(
        "# Blind chart readback (about 15 minutes)\n\n"
        "1. Open each chart in `charts/` at normal screen size (no zoom beyond 100%).\n"
        "2. Read its question in `questions.csv`.\n"
        "3. In `answers_template.csv` write your answer (a percentage like 18.00% or a company name) and the\n"
        "   supporting path(s) as names separated by `>` from owner to target, e.g. `Nova > Elm > Target`.\n"
        "4. Do not look up answers, the web app's reveal, or anyone else's sheet until you have finished.\n"
        "5. Save as `answers_<your initials>.csv` and return it. Grading is automatic.\n")
    (KIT / "private_mapping.json").write_text(json.dumps({"exported_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ",
                                                                                          time.gmtime()),
                                                          "items": private}, indent=1))
    return kit


def grade_sheet(path: str):
    priv = {x["number"]: x for x in json.loads((KIT / "private_mapping.json").read_text())["items"]}
    keys = {}
    for ds in ("dataset", "dataset-v2"):
        mp = DATA / ds / "manifest.json"
        if mp.exists():
            for c in json.loads(mp.read_text())["cases"]:
                for v in c["variants"].values():
                    keys[v["key"]["item_id"]] = (TaskKey.from_dict(v["key"]), sorted(v["scene"]["entities"].values()))
    out = []
    with open(path) as f:
        for row in csv.DictReader(f):
            n = int(row["number"])
            if not row.get("answer", "").strip():
                continue
            k, names = keys[priv[n]["item_id"]]
            paths = [[x.strip() for x in row[c].split(">") if x.strip()] for c in ("path_1", "path_2") if row.get(c)]
            g = grade(k, json.dumps({"answer": row["answer"].strip(), "paths": paths}), names)
            out.append({"number": n, "level": priv[n]["level"], "case_id": priv[n]["case_id"],
                        "human_answer": row["answer"], "reference": k.answer_display, "value_ok": g.value_ok,
                        "evidence_ok": g.evidence_ok, "joint_ok": g.joint_ok, "detail": [g.value_detail, g.evidence_detail],
                        "seconds": row.get("seconds_spent"), "confidence": row.get("confidence_1to5"),
                        "notes": row.get("notes")})
    res = {"sheet": Path(path).name, "graded": len(out), "joint_correct": sum(r["joint_ok"] for r in out), "rows": out}
    (KIT / f"graded_{Path(path).stem}.json").write_text(json.dumps(res, indent=1))
    return res


if __name__ == "__main__":
    if sys.argv[1:2] == ["export"]:
        print(export_kit())
    elif sys.argv[1:2] == ["grade"]:
        r = grade_sheet(sys.argv[2])
        print(json.dumps({k: r[k] for k in ("sheet", "graded", "joint_correct")}, indent=1))
