#!/bin/zsh
# Free NVIDIA runs of models that passed a 1-item probe on 2 Dec 2026 (Kimi K3.1 Pro, GLM-5.3 Flash).
# Usage: scripts/nvidia_new_models.sh <model> ; resumable. Same settings as the other NVIDIA runs.
# Probes that failed (kept in evidence/probes_failed/): gemma-3-12b-it and cosmos-reason2-8b (404, not enabled
# for this account), nemotron-3-ultra (stream ended with no reply three times; text-only model).
set -u
cd "${0:A:h}/.."
export OFACTORY_ALLOW_REMOTE=1
LOG=evidence/budget_retry/new_$(echo $1 | tr '/' '-').log
for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
  .venv/bin/python -m ownership_factory.remote --provider nvidia --model "$1" --bundle $b --free \
      --key-env NVIDIA_API_KEY_2 --max-tokens 16000 >> $LOG 2>&1
  echo "$(date -u +%FT%TZ) $1 $b exit $?" >> $LOG
done
echo "done $(date -u +%FT%TZ)" >> $LOG
