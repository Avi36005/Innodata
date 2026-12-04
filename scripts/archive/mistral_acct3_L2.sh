#!/bin/zsh
# 3 Dec 21:30 IST (team lead added NVIDIA_API_KEY_3, "start l2"). Mistral Large 4 scale-v2-L2 as a WHOLE run on NVIDIA key 3.
# Same settings as every scale run (50 cases, temperature 0, max_tokens 16000, concurrency 2); pass 2 = resume.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
L=evidence/remote/logs/scale_mistral_acct3.log
for pass in 1 2; do echo "== pass $pass scale-v2-L2 $(date -u)" >> $L
  .venv/bin/python -m ownership_factory.scale_eval --run-id nv-mistral-scale-v2-L2 --model mistralai/mistral-large-4-1t-a52b \
    --scale-run scale-v2-L2 --cases 50 --key-env NVIDIA_API_KEY_3 --concurrency 2 >> $L 2>&1
done; echo "== done $(date -u)" >> $L
