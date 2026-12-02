#!/bin/zsh
# Queue 7 (29 Nov) replaces queue 6 without interrupting the qwen3.5 kb3 run in progress (pid 29117).
# Order: qwen3.5 kb2 (headline) -> fast local models on kb4/kb5/kx1 -> qwen3.5 controls + kb4 + kb5 ->
# gemma level-3 scale -> Qwen3-VL 8B scale. Local only; nothing paid.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
G='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
Q='{"think":true,"options":{"temperature":0,"seed":0,"num_ctx":16384,"num_predict":16000}}'
run() { echo "== $1 $(date -u)"
  SETTINGS="$4" $PY -c "
import json, os
from ownership_factory.runs import run_ollama, score_run
from ownership_factory.extraction import score_extraction_run
print(run_ollama('$1','$2','$3',json.loads(os.environ['SETTINGS'])))
print(score_extraction_run('$1') if '$3'=='kx1' else len(score_run('$1')))"; }
scale() { echo "== scale $1 $3 to $4 items $(date -u)"
  SETTINGS="$G" $PY -c "
import json, os
from ownership_factory.scale_eval import run, score
print(run('$1','$2',json.loads(os.environ['SETTINGS']),'$3',limit=$4,concurrency=2)); print(score('$1'))"; }
report() { $PY -c "from ownership_factory.report import build_report; print(build_report())"; }
while kill -0 29117 2>/dev/null; do sleep 60; done
$PY -c "from ownership_factory.runs import score_run; print(len(score_run('kb3__ollama-qwen3.5-9b-think')))"; report
run kb2__ollama-qwen3.5-9b-think qwen3.5:9b kb2 "$Q"; report
for M in gemma3n:e4b qwen3-vl:4b-instruct-q4_K_M qwen3-vl:8b-instruct-q4_K_M; do
  T=$(echo $M | tr ':.' '--')
  for B in kb4 kb5; do run ${B}__ollama-$T $M $B "$G"; done
  [ "$M" != "gemma3n:e4b" ] && run kx1__ollama-$T $M kx1 "$G"
done
report
for B in kc1 kc3 kc2 kb4 kb5; do run ${B}__ollama-qwen3.5-9b-think qwen3.5:9b $B "$Q"; done
report
scale gemma-scale-v3-L3 gemma3n:e4b scale-v3-L3 600
for S in scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3; do scale qvl8-$S qwen3-vl:8b-instruct-q4_K_M $S 300; done
$PY -m ownership_factory.scale_analysis; report
echo "== done $(date -u)"
