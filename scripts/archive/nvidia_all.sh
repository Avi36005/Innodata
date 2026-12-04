#!/bin/zsh
# NVIDIA free tier, unified job (29 Nov, streaming transport). Each model runs every bundle in order; runs resume, so a
# returned reply is never re-asked. Each account runs its own models. Then up to 3 completion passes, a coverage
# record (evidence/remote/coverage.json) and a report rebuild. Logs: evidence/remote/logs/all_<model>.log
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
BUNDLES=(kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1)
typeset -A ACCT
ACCT=(nvidia/nemotron-3.5-super-vl-120b-a12b NVIDIA_API_KEY mistralai/mistral-large-4-1t-a52b NVIDIA_API_KEY
      minimaxai/minimax-m3.1-flash NVIDIA_API_KEY nvidia/nemotron-3-nano-omni-30b-a3b-reasoning NVIDIA_API_KEY_2
      stepfun-ai/step-5-preview NVIDIA_API_KEY_2 nvidia/nemotron-3.5-bolt-e4b NVIDIA_API_KEY_2)
one() {
  local L=evidence/remote/logs/all_$(echo $1 | tr '/:' '__').log
  for B in $BUNDLES; do echo "== $B $(date -u)" >> $L
    $PY -m ownership_factory.remote --provider nvidia --model $1 --bundle $B --free --key-env ${ACCT[$1]} >> $L 2>&1; done
  echo "== model done $(date -u)" >> $L
}
for M in ${(k)ACCT}; do one $M & done
wait
for PASS in 1 2 3; do
  echo "== completion pass $PASS $(date -u)"
  for M in ${(k)ACCT}; do for B in $BUNDLES; do
    RID=${B}__nvidia-$(echo $M | tr '/:' '--')
    if $PY scripts/coverage.py | grep -q "^$RID .*MISSING"; then
      echo "   resume $RID"; $PY -m ownership_factory.remote --provider nvidia --model $M --bundle $B --free --key-env ${ACCT[$M]} 2>&1 | tail -1
    fi; done; done
done
$PY scripts/coverage.py
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== all done $(date -u)"
