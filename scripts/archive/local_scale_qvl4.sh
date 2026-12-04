#!/bin/zsh
# 3 Dec 2026 (team lead: "start local models also"): Qwen3-VL 4B on all 4 scale levels, 300 items per level (100 cases),
# the same size, settings and seeded order as the Qwen3-VL 8B scale runs. Waits for the local qwen3.5 budget retry to
# finish first (16 GB Mac: two models at once would swap). Resumable. Log: evidence/logs/local_model_queues/qvl4_scale.log
cd "$(dirname "$0")/.."
L=evidence/logs/local_model_queues/qvl4_scale.log
while pgrep -f budget_retry_local.sh > /dev/null; do sleep 60; done
ollama stop qwen3.5:9b > /dev/null 2>&1
for S in scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3; do
  echo "== qvl4-$S $(date -u)" >> $L
  S=$S SETTINGS='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}' caffeinate -i .venv/bin/python -c "
import json, os
from ownership_factory.scale_eval import run, score
s = os.environ['S']
print(run('qvl4-' + s, 'qwen3-vl:4b-instruct-q4_K_M', json.loads(os.environ['SETTINGS']), s, limit=300, concurrency=2)); print(score('qvl4-' + s))" >> $L 2>&1
done
echo "== done $(date -u)" >> $L
