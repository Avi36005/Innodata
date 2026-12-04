#!/bin/zsh
# 3 Dec 20:50 IST (team lead: "use acct 2 also in parallel, divide what's left"). Mistral Large 4 scale-v3-L3 as a WHOLE run on
# NVIDIA account 2 (one account per run; key recorded in run.json). Account 1 keeps L1, then L2 (nvidia_scale2.sh).
# Same settings as every scale run: 50 cases, temperature 0, max_tokens 16000, concurrency 2. Two passes (pass 2 = resume).
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
L=evidence/remote/logs/scale_mistral_acct2.log
for pass in 1 2; do echo "== pass $pass scale-v3-L3 $(date -u)" >> $L
  .venv/bin/python -m ownership_factory.scale_eval --run-id nv-mistral-scale-v3-L3 --model mistralai/mistral-large-4-1t-a52b \
    --scale-run scale-v3-L3 --cases 50 --key-env NVIDIA_API_KEY_2 --concurrency 2 >> $L 2>&1
done; echo "== done $(date -u)" >> $L
