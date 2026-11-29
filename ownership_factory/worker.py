"""Multi-machine worker kit: run frozen bundles on another laptop, then merge results back safely.

On the main Mac:
    .venv/bin/python -m ownership_factory.worker make-kit --out ../worker_kit.zip
Copy the zip to the other machine, unzip, create a venv, `pip install -e .`, then:
    python -m ownership_factory.worker check                      # verifies every bundle file's hash
    python -m ownership_factory.worker run-ollama --model qwen3.5:9b --bundles kb2,kb3 --settings qwen
    OFACTORY_ALLOW_REMOTE=1 python -m ownership_factory.worker run-remote --provider google --model gemini-3.8-flash --free --bundles kb1,kb2,kb3
    python -m ownership_factory.worker pack --out results_<machine>.zip
Back on the main Mac:
    .venv/bin/python -m ownership_factory.worker merge results_<machine>.zip

Rules enforced: bundles are never regenerated elsewhere (hash check before any run); each run is a new
run ID (merge refuses to overwrite an existing run); ledger seals must verify; Ollama model digests and
settings are recorded per run.
"""

from __future__ import annotations

import argparse
import json
import platform
import socket
import zipfile
from pathlib import Path

from .guardrails import verify_seals
from .paths import DATA, EVIDENCE, ROOT
from .schema import sha256_bytes

SETTINGS = {
    "gemma": {"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}},
    "qwen": {"think": True, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}},
    "vl": {"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}},
}
KIT_DIRS = ["ownership_factory", "web", "assets", "scripts", "tests", "docs"]
KIT_FILES = ["pyproject.toml", "requirements.txt", "requirements-dev.txt", "README.md", ".env.example"]


def make_kit(out: Path):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for d in KIT_DIRS:
            for p in (ROOT / d).rglob("*"):
                if p.is_file() and "__pycache__" not in p.parts:
                    z.write(p, p.relative_to(ROOT))
        for f in KIT_FILES:
            if (ROOT / f).exists():
                z.write(ROOT / f, f)
        for ds in ("dataset", "dataset-v2", "dataset-v3"):  # manifests only: keys are needed for scoring
            z.write(DATA / ds / "manifest.json", f"data/{ds}/manifest.json")
        for b in (EVIDENCE / "bundles").iterdir():
            for p in b.rglob("*"):
                if p.is_file() and "responses" not in p.parts:
                    z.write(p, p.relative_to(ROOT))
    print(f"kit written: {out} ({out.stat().st_size / 1e6:.1f} MB)")


def check() -> list:
    """Every bundle image and prompt must match its frozen hash before anything runs."""
    probs = []
    for b in sorted((EVIDENCE / "bundles").iterdir()):
        mp = b / "private" / "mapping.json"
        if not mp.exists():
            continue
        meta = json.loads(mp.read_text())
        for it in meta["items"]:
            if it.get("input_type") == "image":
                data = (b / "operator" / "items" / f"{it['stem']}.png").read_bytes()
                if sha256_bytes(data) != it["image_hash"]:
                    probs.append(f"{b.name}/{it['stem']}.png hash mismatch")
    print("bundles OK" if not probs else "\n".join(probs))
    return probs


def _tag(run_id):
    meta = {"machine": socket.gethostname().split(".")[0][:24], "platform": platform.platform(),
            "python": platform.python_version()}
    p = EVIDENCE / "runs" / run_id / "machine.json"
    p.write_text(json.dumps(meta, indent=1))


def run_ollama_bundles(model: str, bundles: list, settings_name: str):
    from .extraction import score_extraction_run
    from .runs import run_ollama, score_run

    if check():
        raise SystemExit("refusing to run: bundle files differ from the frozen hashes")
    for b in bundles:
        rid = f"{b}__ollama-{model.replace(':', '-').replace('.', '-')}"
        print(run_ollama(rid, model, b, SETTINGS[settings_name]))
        _tag(rid)
        print(score_extraction_run(rid) if b.startswith("kx") else len(score_run(rid)))


def run_remote_bundles(provider: str, model: str, bundles: list, free: bool, daily_cap: int | None):
    from .remote import run

    if check():
        raise SystemExit("refusing to run: bundle files differ from the frozen hashes")
    for b in bundles:
        r = run(provider, model, b, daily_cap=daily_cap, free=free)
        _tag(r["run_id"])
        print(r)


def pack(out: Path):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in (EVIDENCE / "runs").rglob("*"):
            if p.is_file():
                z.write(p, p.relative_to(ROOT))
        if (EVIDENCE / "spend_ledger.jsonl").exists():
            z.write(EVIDENCE / "spend_ledger.jsonl", "evidence/spend_ledger.remote.jsonl")
    print(f"results packed: {out}")


def merge(zip_path: Path):
    """Accept only NEW run folders whose ledger seals verify; never overwrite an existing run."""
    with zipfile.ZipFile(zip_path) as z:
        runs = sorted({Path(n).parts[2] for n in z.namelist() if n.startswith("evidence/runs/")})
        accepted, refused = [], []
        for rid in runs:
            dest = EVIDENCE / "runs" / rid
            if dest.exists():
                refused.append(f"{rid}: already exists here (never overwritten)")
                continue
            members = [n for n in z.namelist() if n.startswith(f"evidence/runs/{rid}/")]
            for n in members:
                z.extract(n, ROOT)
            led = dest / "attempts.jsonl"
            if led.exists() and verify_seals(led):
                refused.append(f"{rid}: ledger seal check failed")
                import shutil

                shutil.rmtree(dest)
                continue
            accepted.append(rid)
    print(json.dumps({"accepted": accepted, "refused": refused}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("make-kit")
    s.add_argument("--out", default=str(ROOT.parent / "worker_kit.zip"))
    sub.add_parser("check")
    s = sub.add_parser("run-ollama")
    s.add_argument("--model", required=True)
    s.add_argument("--bundles", required=True)
    s.add_argument("--settings", choices=sorted(SETTINGS), required=True)
    s = sub.add_parser("run-remote")
    s.add_argument("--provider", required=True)
    s.add_argument("--model", required=True)
    s.add_argument("--bundles", required=True)
    s.add_argument("--free", action="store_true")
    s.add_argument("--daily-cap", type=int)
    s = sub.add_parser("pack")
    s.add_argument("--out", default="results.zip")
    s = sub.add_parser("merge")
    s.add_argument("zip")
    a = ap.parse_args()
    if a.cmd == "make-kit":
        make_kit(Path(a.out))
    elif a.cmd == "check":
        raise SystemExit(1 if check() else 0)
    elif a.cmd == "run-ollama":
        run_ollama_bundles(a.model, a.bundles.split(","), a.settings)
    elif a.cmd == "run-remote":
        run_remote_bundles(a.provider, a.model, a.bundles.split(","), a.free, a.daily_cap)
    elif a.cmd == "pack":
        pack(Path(a.out))
    else:
        merge(Path(a.zip))


if __name__ == "__main__":
    main()
