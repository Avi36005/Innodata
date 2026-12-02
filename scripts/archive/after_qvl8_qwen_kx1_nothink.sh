#!/bin/zsh
# 1 Dec: kx1 with thinking ON timed out (~1 h/item). Team lead chose rerun with thinking OFF, labelled separately.
cd "$(dirname "$0")/.."
while pgrep -f after_qwen_qvl8_L3.sh > /dev/null; do sleep 60; done
ollama stop qwen3-vl:8b-instruct-q4_K_M > /dev/null 2>&1
echo "== kx1 qwen3.5 nothink $(date -u)"
SETTINGS='{"think":false,"options":{"temperature":0,"seed":0,"num_ctx":16384,"num_predict":4096}}' .venv/bin/python -c "
import json, os
from ownership_factory.runs import run_ollama
from ownership_factory.extraction import score_extraction_run
print(run_ollama('kx1__ollama-qwen3.5-9b-nothink','qwen3.5:9b','kx1',json.loads(os.environ['SETTINGS'])))
print(score_extraction_run('kx1__ollama-qwen3.5-9b-nothink'))"
echo "== done $(date -u)"
