#!/bin/zsh
# Overnight queue (29→30 Nov): gemma3n everywhere (free, fast), Qwen3-VL 4B/8B, then gemma3n scale cases.
# No qwen3.5 jobs: they start only when the team lead says so.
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
scale() { # level limit(items; multiples of 3 = whole cases)
  echo "== gemma scale $1 to $2 items $(date -u)"
  SETTINGS="$G" $PY -c "
import json, os
from ownership_factory.scale_eval import run, score
print(run('gemma-$1','gemma3n:e4b',json.loads(os.environ['SETTINGS']),'$1',limit=$2,concurrency=2)); print(score('gemma-$1'))"
}
for B in kb2 kc1 kc2 kb3 kc3; do run ${B}__ollama-gemma3n-e4b gemma3n:e4b $B "$G" s; done
run kx1__ollama-gemma3n-e4b gemma3n:e4b kx1 "$G" x
for M in qwen3-vl:4b-instruct-q4_K_M qwen3-vl:8b-instruct-q4_K_M; do
  T=$(echo $M | tr ':.' '--')
  for B in kb1 kb2 kb3 kc1 kc2 kc3; do run ${B}__ollama-$T $M $B "$V" s; done
done
$PY -c "from ownership_factory.report import build_report; print(build_report())"
for S in scale-v1 scale-v2-L1 scale-v2-L2; do scale $S 600; done
# qwen3.5 runs start only when the team lead says so (instruction of 29 Nov), so none are queued here.
for S in scale-v1 scale-v2-L1 scale-v2-L2; do scale $S 1500; done
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== done $(date -u)"
