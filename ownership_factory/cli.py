"""`ofactory` command line. Every stage of the pipeline is reachable from here."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .versions import VERSIONS


def _case(args):
    from .factory import WORKED_CASES, build_case, build_worked

    if args.case in WORKED_CASES:
        return build_worked(args.case)
    if args.seed is None:
        import secrets

        args.seed = secrets.randbelow(2**31)
    return build_case(args.family, args.seed)


def cmd_new(args):
    """Generate one case (base, rewire, redraw), write PNGs and print the question and proof."""
    c = _case(args)
    out = Path(args.out or f"out/{c.case_id.replace(':', '-')}")
    out.mkdir(parents=True, exist_ok=True)
    print(f"case {c.case_id}  family={c.family}  seed={c.seed}  template={c.template}  "
          f"attempts={c.attempts_used}  versions={VERSIONS}")
    for v, var in c.variants.items():
        (out / f"{v}.png").write_bytes(var.png)
        k = var.key
        print(f"\n[{v}] {out / (v + '.png')}  sha256={var.image_hash[:16]}  transform={var.transform}")
        print(f"  Q: {k.question}")
        if not args.hide_answer:
            print(f"  A: {k.answer_display}")
            for cc in k.contributions:
                print(f"     path {' -> '.join(cc['path'])}: {cc['display']}")
    if c.moved_edge and not args.hide_answer:
        m = c.moved_edge
        print(f"\nrewire: the {m['label']} arrow into {m['owned_name']} now starts at {m['to_owner_name']} "
              f"instead of {m['from_owner_name']}")
    if c.labels_only_png:
        (out / "labels_only.png").write_bytes(c.labels_only_png)
    (out / "case.json").write_text(json.dumps({"case_id": c.case_id, "variants": {v: x.key.to_dict() for v, x in
                                                                                c.variants.items()}}, indent=1))


def cmd_grade(args):
    """Grade a reply offline against a case's private key (no provider account needed)."""
    c = _case(args)
    var = c.variants[args.variant]
    raw = Path(args.reply_file).read_text() if args.reply_file else args.reply
    from .scorer import grade

    g = grade(var.key, raw, sorted(var.scene.entities.values()))
    print(json.dumps({"case": c.case_id, "variant": args.variant, "question": var.key.question,
                      "reference": var.key.answer_display, "reference_paths": var.key.paths, **g.to_dict()}, indent=1))


def cmd_build_dataset(args):
    from .dataset import build_dataset

    m = build_dataset(Path(args.out) if args.out else None)
    print(json.dumps({k: m[k] for k in ("counts", "rejections_by_reason", "heldout_case_ids", "manifest_hash")},
                     indent=1))


def cmd_export_bundle(args):
    from .blind import export_bundle

    print(export_bundle(args.bundle_id, slots=tuple(args.slots.split(","))))


def cmd_check_bundle(args):
    from .blind import check_bundle
    from .paths import EVIDENCE

    root = EVIDENCE / "bundles" / args.bundle_id
    if json.loads((root / "private" / "mapping.json").read_text()).get("kind") == "graph_extraction":
        from .extraction import audit  # extraction bundles (kx*) have their own leakage audit
        p = audit(root)
    else:
        p = check_bundle(root)
    print(json.dumps({"problems": p}, indent=1))
    sys.exit(1 if p else 0)


def cmd_run_ollama(args):
    from .runs import run_ollama, score_run

    s = json.loads(args.settings)
    print(run_ollama(args.run_id, args.model, args.bundle, s, limit=args.limit))
    print(f"scored {len(score_run(args.run_id))} rows")


def cmd_import(args):
    from .runs import import_replies, score_run

    run_id = args.run_id or f"{args.bundle}__{args.slot.lower()}"
    print(import_replies(args.bundle, args.slot, run_id, args.model_label, args.interface))
    print(f"scored {len(score_run(run_id))} rows")


def cmd_score(args):
    from .runs import score_run

    print(f"scored {len(score_run(args.run_id))} rows")


def cmd_scale(args):
    from .scale import run_scale

    print(json.dumps(run_scale(args.per_family, args.name, args.workers), indent=1))


def cmd_scale_eval(args):
    from .scale_eval import run, score

    print(run(args.run_id, args.model, json.loads(args.settings), args.scale_run, args.limit, args.concurrency))
    print(score(args.run_id))


def cmd_report(args):
    from .report import build_report

    print(build_report())


def cmd_serve(args):
    from web.server import serve

    serve(args.host, args.port)


def main(argv=None):
    p = argparse.ArgumentParser(prog="ofactory", description="Can AI Follow the Ownership Chain? (Innodata PS2)")
    sub = p.add_subparsers(dest="cmd", required=True)

    def case_args(sp):
        sp.add_argument("--family", default="single_path", choices=["intermediary", "single_path", "two_path_total"])
        sp.add_argument("--seed", type=int)
        sp.add_argument("--case", help="worked-A | worked-A-name | worked-B | worked-C")

    sp = sub.add_parser("new", help="generate one case and print its proof")
    case_args(sp)
    sp.add_argument("--out")
    sp.add_argument("--hide-answer", action="store_true")
    sp.set_defaults(fn=cmd_new)

    sp = sub.add_parser("grade", help="grade a reply against a case offline")
    case_args(sp)
    sp.add_argument("--variant", default="base", choices=["base", "rewire", "redraw"])
    sp.add_argument("--reply")
    sp.add_argument("--reply-file")
    sp.set_defaults(fn=cmd_grade)

    sp = sub.add_parser("build-dataset")
    sp.add_argument("--out")
    sp.set_defaults(fn=cmd_build_dataset)

    sp = sub.add_parser("export-bundle")
    sp.add_argument("--bundle-id", required=True)
    sp.add_argument("--slots", default="MODEL_A,MODEL_B")
    sp.set_defaults(fn=cmd_export_bundle)

    sp = sub.add_parser("check-bundle")
    sp.add_argument("--bundle-id", required=True)
    sp.set_defaults(fn=cmd_check_bundle)

    sp = sub.add_parser("run-ollama")
    sp.add_argument("--bundle", required=True)
    sp.add_argument("--model", required=True)
    sp.add_argument("--run-id", required=True)
    sp.add_argument("--settings", default='{"options":{"temperature":0,"seed":0}}')
    sp.add_argument("--limit", type=int)
    sp.set_defaults(fn=cmd_run_ollama)

    sp = sub.add_parser("import-replies")
    sp.add_argument("--bundle", required=True)
    sp.add_argument("--slot", required=True)
    sp.add_argument("--model-label", required=True)
    sp.add_argument("--interface", required=True)
    sp.add_argument("--run-id")
    sp.set_defaults(fn=cmd_import)

    sp = sub.add_parser("score")
    sp.add_argument("--run-id", required=True)
    sp.set_defaults(fn=cmd_score)

    sp = sub.add_parser("scale")
    sp.add_argument("--per-family", type=int, default=1000)
    sp.add_argument("--name", default="scale-v1")
    sp.add_argument("--workers", type=int)
    sp.set_defaults(fn=cmd_scale)

    sp = sub.add_parser("scale-eval")
    sp.add_argument("--run-id", required=True)
    sp.add_argument("--model", required=True)
    sp.add_argument("--settings", default='{"options":{"temperature":0,"seed":0}}')
    sp.add_argument("--scale-run", default="scale-v1")
    sp.add_argument("--limit", type=int)
    sp.add_argument("--concurrency", type=int, default=1)
    sp.set_defaults(fn=cmd_scale_eval)

    sp = sub.add_parser("report")
    sp.set_defaults(fn=cmd_report)

    sp = sub.add_parser("serve", help="start the white web app")
    sp.add_argument("--host", default="127.0.0.1")
    sp.add_argument("--port", type=int, default=8765)
    sp.set_defaults(fn=cmd_serve)

    args = p.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
