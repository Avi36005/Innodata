#!/bin/zsh
# Queue 6 (29 Nov 14:20 IST): qwen3.5 thinking approved by the team lead. Headline bundles first, then controls,
# then the hidden-stake probe; then the remaining local work from queue 5. Free local models only; nothing paid.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
G='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
Q='{"think":true,"options":{"temperature":0,"seed":0,"num_ctx":16384,"num_predict":16000}}'
run() { # run_id model bundle settings
  echo "== $1 $(date -u)"
  SETTINGS="$4" $PY -c "
import json, os
from ownership_factory.runs import run_ollama, score_run
print(run_ollama('$1','$2','$3',json.loads(os.environ['SETTINGS'])))
print(len(score_run('$1')))"
}
scale() { # run_id model scale_set limit
  echo "== scale $1 $3 to $4 items $(date -u)"
  SETTINGS="$G" $PY -c "
import json, os
from ownership_factory.scale_eval import run, score
print(run('$1','$2',json.loads(os.environ['SETTINGS']),'$3',limit=$4,concurrency=2)); print(score('$1'))"
}
report() { $PY -c "from ownership_factory.report import build_report; print(build_report())"; }
# 1. qwen3.5 thinking: headline pairs (kb3 compliance, kb2 levels 1-2), then controls, then hidden-stake probe
for B in kb3 kb2; do run ${B}__ollama-qwen3.5-9b-think qwen3.5:9b $B "$Q"; report; done
for B in kc1 kc3 kc2 kb4; do run ${B}__ollama-qwen3.5-9b-think qwen3.5:9b $B "$Q"; done
report
# 2. hidden-stake probe on the fast models
for M in gemma3n:e4b qwen3-vl:4b-instruct-q4_K_M qwen3-vl:8b-instruct-q4_K_M; do
  T=$(echo $M | tr ':.' '--'); run kb4__ollama-$T $M kb4 "$G"; done
report
# 3. level-3 photographed pages (gemma3n), then Qwen3-VL 8B as second scale model (100 whole cases per level)
scale gemma-scale-v3-L3 gemma3n:e4b scale-v3-L3 600
for S in scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3; do scale qvl8-$S qwen3-vl:8b-instruct-q4_K_M $S 300; done
$PY -m ownership_factory.scale_analysis
report
echo "== done $(date -u)"
