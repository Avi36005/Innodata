#!/bin/zsh
# Budget retry for the free NVIDIA SCALE runs (1 Dec 2026). Up to 47% of scale replies stopped at the 16k-token limit
# with no answer. Re-send only those at 32,768 tokens into NEW runs nv-<model>-<set>__budget32k (sources untouched).
# Starts after this account's frozen-set retry (scripts/budget_retry.sh) has finished. Same model-to-account mapping.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
KEYVAR=$1
L=evidence/budget_retry/${KEYVAR}_scale.log
while pgrep -f "budget_retry.sh ${KEYVAR}\$" > /dev/null; do sleep 120; done
if [[ $KEYVAR == NVIDIA_API_KEY ]]; then
  PAIRS=(superVL nvidia/nemotron-3.5-super-vl-120b-a12b minimax minimaxai/minimax-m3.1-flash)
else
  PAIRS=(nanoOmni nvidia/nemotron-3-nano-omni-30b-a3b-reasoning)
fi
for SHORT M in $PAIRS; do
  for S in scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3; do
    SRC=nv-$SHORT-$S
    [[ -f evidence/scale_runs/$SRC/run.json ]] || continue
    echo "== $(date -u +%FT%TZ) $SRC -> ${SRC}__budget32k" >> $L
    $PY -m ownership_factory.scale_eval --run-id ${SRC}__budget32k --model $M --scale-run $S --cases 50 \
      --key-env $KEYVAR --concurrency 2 --max-tokens 32768 --retry-truncated-from $SRC >> $L 2>&1
  done
done
echo "== done $(date -u +%FT%TZ)" >> $L
