#!/bin/zsh
# Budget retry for the LOCAL qwen3.5:9b thinking runs (1 Dec 2026, team lead: rerun issues).
# The source runs used num_ctx 16384 with num_predict 16000, so cut replies stopped at the context WINDOW after
# 14.2k-15.3k answer tokens. Re-send only those cut items with num_ctx 36864 / num_predict 32768 (a real 32k budget)
# into NEW runs <source>__budget32k. Sources are never modified. Headline sets first. Keeps the Mac awake.
cd "$(dirname "$0")/.."
L=evidence/budget_retry/local_qwen3.5.log
mkdir -p evidence/budget_retry
SETTINGS='{"think":true,"options":{"temperature":0,"seed":0,"num_ctx":36864,"num_predict":32768}}'
for B in kb1 kb2 kb3 kb5 kb4 kc2 kc3; do
  SRC=${B}__ollama-qwen3.5-9b-think
  [[ -f evidence/runs/$SRC/run.json ]] || continue
  echo "== $(date -u +%FT%TZ) $SRC -> ${SRC}__budget32k" >> $L
  SRC=$SRC SETTINGS=$SETTINGS caffeinate -i .venv/bin/python -c "
import json, os
from ownership_factory.runs import run_ollama, score_run
src = os.environ['SRC']
print(run_ollama(src + '__budget32k', 'qwen3.5:9b', src.split('__')[0], json.loads(os.environ['SETTINGS']),
                 retry_truncated_from=src))
print({'scored': len(score_run(src + '__budget32k'))})" >> $L 2>&1
done
echo "== done $(date -u +%FT%TZ)" >> $L
