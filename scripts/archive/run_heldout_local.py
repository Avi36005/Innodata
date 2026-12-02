"""Frozen held-out runs (bundle kb1) on the two local vision models.

Settings frozen 28 Nov 2026 before any held-out query. Bundle kb1 = 6 held-out groups x (base, rewire)
plus diagnostic controls (redraw, labels-only, edge-list text) on one group per family.
"""
import sys
sys.path.insert(0, ".")
from ownership_factory.runs import run_ollama, score_run

GEMMA = {"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}
QWEN = {"think": True, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}

for run_id, model, s in [("kb1__ollama-gemma3n-e4b", "gemma3n:e4b", GEMMA),
                         ("kb1__ollama-qwen3.5-9b-think", "qwen3.5:9b", QWEN)]:
    print(run_ollama(run_id, model, "kb1", s), flush=True)
    rows = score_run(run_id)
    print(run_id, "scored", len(rows), flush=True)
