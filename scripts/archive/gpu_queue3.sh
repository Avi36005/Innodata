#!/bin/zsh
# Sequential GPU queue v3: held-out bundles and their three-version completions first, scale samples last.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
G='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
Q='{"think":true,"options":{"temperature":0,"seed":0,"num_ctx":16384,"num_predict":16000}}'
V='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
while pgrep -f run_heldout_qwen.py > /dev/null; do sleep 60; done
[ -d evidence/bundles/kx1 ] || $PY -m ownership_factory.extraction export --bundle-id kx1
run() { # run_id model bundle settings scorer(s|x)
  echo "== $1 $(date -u)"
  SETTINGS="$4" $PY -c "
import json, os
from ownership_factory.runs import run_ollama, score_run
from ownership_factory.extraction import score_extraction_run
print(run_ollama('$1','$2','$3',json.loads(os.environ['SETTINGS'])))
print(score_extraction_run('$1') if '$5'=='x' else len(score_run('$1')))"
}
for B in kb2 kc1 kc2 kb3 kc3; do run ${B}__ollama-gemma3n-e4b gemma3n:e4b $B "$G" s; done
run kx1__ollama-gemma3n-e4b gemma3n:e4b kx1 "$G" x
for M in qwen3-vl:4b-instruct-q4_K_M qwen3-vl:8b-instruct-q4_K_M; do
  if ollama list | grep -q "${M%%:*}:${${M#*:}%%-*}"; then
    T=$(echo $M | tr ':.' '--')
    for B in kb1 kb2 kb3 kc1 kc2 kc3; do run ${B}__ollama-$T $M $B "$V" s; done
  fi
done
for B in kc1 kb3 kc3 kc2 kb2; do run ${B}__ollama-qwen3.5-9b-think qwen3.5:9b $B "$Q" s; done
for S in scale-v1 scale-v2-L1 scale-v2-L2; do
  echo "== gemma scale $S $(date -u)"
  SETTINGS="$G" $PY -c "
import json, os
from ownership_factory.scale_eval import run, score
print(run('gemma-$S','gemma3n:e4b',json.loads(os.environ['SETTINGS']),'$S',limit=600,concurrency=2)); print(score('gemma-$S'))"
done
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== done $(date -u)"
