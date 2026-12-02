"""Resume the frozen kb1 run for qwen3.5:9b (thinking). Settings unchanged; only the transport timeout grew."""
import sys
sys.path.insert(0, ".")
from ownership_factory.runs import run_ollama, score_run

QWEN = {"think": True, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}
print(run_ollama("kb1__ollama-qwen3.5-9b-think", "qwen3.5:9b", "kb1", QWEN), flush=True)
print("scored", len(score_run("kb1__ollama-qwen3.5-9b-think")), flush=True)
