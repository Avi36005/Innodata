#!/bin/zsh
# Budget sensitivity check (1 Dec 2026, team lead: "if any issues rerun"). About 250 replies across 6 reasoning
# models stopped at the 16k-token limit with an EMPTY answer (all budget spent thinking). Re-send ONLY those items
# with max_tokens 32768 into NEW runs named <source>__budget32k. Source runs are never modified. Free NVIDIA tier.
# Same account per model as scripts/nvidia_all.sh (one account runs whole models; never split a model across keys).
# Usage: scripts/budget_retry.sh NVIDIA_API_KEY   (account 1)   |   scripts/budget_retry.sh NVIDIA_API_KEY_2
cd "$(dirname "$0")/.."
PY=.venv/bin/python
KEYVAR=$1
if [[ $KEYVAR == NVIDIA_API_KEY ]]; then
  MODELS=(nvidia/nemotron-3.5-super-vl-120b-a12b mistralai/mistral-large-4-1t-a52b minimaxai/minimax-m3.1-flash)
else
  MODELS=(nvidia/nemotron-3-nano-omni-30b-a3b-reasoning stepfun-ai/step-5-preview nvidia/nemotron-3.5-bolt-e4b)
fi
L=evidence/budget_retry/${KEYVAR}.log
mkdir -p evidence/budget_retry
for M in $MODELS; do
  for B in kb1 kb2 kb3 kc1 kc2 kc3 kb4 kb5 kx1; do
    SRC=${B}__nvidia-$(echo $M | tr '/:' '--')
    [[ -f evidence/runs/$SRC/run.json ]] || continue
    N=$($PY -c "from ownership_factory.remote import truncated_blind_ids as t; print(len(t('$SRC')))")
    [[ $N -gt 0 ]] || continue
    echo "== $(date -u +%FT%TZ) $SRC: $N cut items -> ${SRC}__budget32k" >> $L
    OFACTORY_ALLOW_REMOTE=1 $PY -m ownership_factory.remote --provider nvidia --model $M --bundle $B --free \
      --key-env $KEYVAR --max-tokens 32768 --retry-truncated-from $SRC >> $L 2>&1
  done
done
echo "== done $(date -u +%FT%TZ)" >> $L
