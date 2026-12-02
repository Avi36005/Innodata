#!/bin/zsh
# Sequential GPU queue (one model in memory at a time). Settings frozen; see STATUS.md.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
while pgrep -f run_heldout_qwen.py > /dev/null; do sleep 60; done
echo "== gemma kb2 $(date -u)"
$PY -c "
from ownership_factory.runs import run_ollama, score_run
G={'options':{'temperature':0,'seed':0,'num_ctx':8192,'num_predict':4096}}
print(run_ollama('kb2__ollama-gemma3n-e4b','gemma3n:e4b','kb2',G)); print(len(score_run('kb2__ollama-gemma3n-e4b')))"
echo "== qwen kb2 $(date -u)"
$PY -c "
from ownership_factory.runs import run_ollama, score_run
Q={'think':True,'options':{'temperature':0,'seed':0,'num_ctx':16384,'num_predict':16000}}
print(run_ollama('kb2__ollama-qwen3.5-9b-think','qwen3.5:9b','kb2',Q)); print(len(score_run('kb2__ollama-qwen3.5-9b-think')))"
echo "== gemma scale $(date -u)"
for S in scale-v1 scale-v2-L1 scale-v2-L2; do
  $PY -c "
from ownership_factory.scale_eval import run, score
G={'options':{'temperature':0,'seed':0,'num_ctx':8192,'num_predict':4096}}
print(run('gemma-$S','gemma3n:e4b',G,'$S',limit=600,concurrency=2)); print(score('gemma-$S'))"
done
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== done $(date -u)"
