#!/bin/zsh
# 1 Dec: team lead said go. Finish qwen3.5 thinking: kb5 (resume), then kx1 (extraction scorer).
cd "$(dirname "$0")/.."
PY=.venv/bin/python
Q='{"think":true,"options":{"temperature":0,"seed":0,"num_ctx":16384,"num_predict":16000}}'
run() {
  echo "== $1 $(date -u)"
  SETTINGS="$4" $PY -c "
import json, os
from ownership_factory.runs import run_ollama, score_run
from ownership_factory.extraction import score_extraction_run
print(run_ollama('$1','$2','$3',json.loads(os.environ['SETTINGS'])))
print(score_extraction_run('$1') if '$5'=='x' else len(score_run('$1')))"
}
run kb5__ollama-qwen3.5-9b-think qwen3.5:9b kb5 "$Q" s
run kx1__ollama-qwen3.5-9b-think qwen3.5:9b kx1 "$Q" x
echo "== done $(date -u)"
