#!/bin/zsh
# 4 Dec 14:55 IST (team lead: "do fast the runs"): restart of nv-mistral-scale-v2-L2 at concurrency 4 (cap) on the SAME key (NVIDIA_API_KEY_3).
# Resume re-sends only items without a reply; one key per whole run, unchanged. Pass 2 = retry of transport errors.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
L=evidence/remote/logs/scale_mistral_acct3.log
for pass in 1 2; do echo "== fast pass $pass scale-v2-L2 conc4 $(date -u)" >> $L
  .venv/bin/python -m ownership_factory.scale_eval --run-id nv-mistral-scale-v2-L2 --model mistralai/mistral-large-4-1t-a52b \
    --scale-run scale-v2-L2 --cases 50 --key-env NVIDIA_API_KEY_3 --concurrency 4 >> $L 2>&1
done; echo "== done (fast) $(date -u)" >> $L
