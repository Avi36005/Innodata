#!/bin/zsh
# Follow-on local queue (29 Nov): starts when gpu_queue4 has finished and the level-3 photo set exists.
# Free local models only. No qwen3.5 (team lead's instruction), no API, nothing paid.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
G='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
while pgrep -f "scripts/gpu_queue4.sh" > /dev/null; do sleep 60; done
while [ ! -f data/scale/scale-v3-L3/summary.json ]; do sleep 60; done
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
# 1. hidden-stake abstention probe (18 images per model)
run kb4__ollama-gemma3n-e4b gemma3n:e4b kb4 "$G"
run kb4__ollama-qwen3-vl-4b-instruct-q4_K_M qwen3-vl:4b-instruct-q4_K_M kb4 "$G"
run kb4__ollama-qwen3-vl-8b-instruct-q4_K_M qwen3-vl:8b-instruct-q4_K_M kb4 "$G"
$PY -c "from ownership_factory.report import build_report; print(build_report())"
# 2. level-3 photographed pages, gemma3n (200 whole cases)
scale gemma-scale-v3-L3 gemma3n:e4b scale-v3-L3 600
$PY -m ownership_factory.scale_analysis
# 3. second scale model: Qwen3-VL 8B, 100 whole cases per level (L0, L1, L2, L3)
for S in scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3; do scale qvl8-$S qwen3-vl:8b-instruct-q4_K_M $S 300; done
$PY -m ownership_factory.scale_analysis
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== done $(date -u)"
