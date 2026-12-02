#!/bin/zsh
# 1 Dec: wait for qwen3.5 kx1 queue to finish, then resume qvl8-scale-v3-L3 (247/300 done; same settings).
cd "$(dirname "$0")/.."
while pgrep -f gpu_queue_qwen_final.sh > /dev/null; do sleep 60; done
ollama stop qwen3.5:9b > /dev/null 2>&1
echo "== qvl8-scale-v3-L3 resume $(date -u)"
SETTINGS='{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}' .venv/bin/python -c "
import json, os
from ownership_factory.scale_eval import run, score
print(run('qvl8-scale-v3-L3','qwen3-vl:8b-instruct-q4_K_M',json.loads(os.environ['SETTINGS']),'scale-v3-L3',limit=300,concurrency=2)); print(score('qvl8-scale-v3-L3'))"
echo "== done $(date -u)"
