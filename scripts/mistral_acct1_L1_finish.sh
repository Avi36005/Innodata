#!/bin/zsh
# 3 Dec 23:45 IST audit fix. Replaces the Mistral branch of nvidia_scale2.sh, which after L1 would have moved on to L2/L3:
# L2 is already running on NVIDIA_API_KEY_3 and L3 on NVIDIA_API_KEY_2 (two writers on one ledger, two accounts in one run).
# This waits for the running L1 process (pid given as $1) to exit, then does ONLY L1's resume pass on account 1.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
L=evidence/remote/logs/scale_mistral.log
while kill -0 $1 2>/dev/null; do sleep 60; done
echo "== pass 2 scale-v2-L1 (acct1 finish script) $(date -u)" >> $L
.venv/bin/python -m ownership_factory.scale_eval --run-id nv-mistral-scale-v2-L1 --model mistralai/mistral-large-4-1t-a52b \
  --scale-run scale-v2-L1 --cases 50 --key-env NVIDIA_API_KEY --concurrency 2 >> $L 2>&1
echo "== done L1 (acct1 finish script) $(date -u)" >> $L
