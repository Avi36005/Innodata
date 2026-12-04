#!/bin/zsh
# Completion pass: after scripts/nvidia_runs.sh ends, re-run (resume) every NVIDIA model x bundle until every item has
# a reply, up to 3 passes. Only missing items are sent; returned replies are never re-asked.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
while pgrep -f "scripts/nvidia_runs.sh" > /dev/null; do sleep 60; done
typeset -A ACCT
ACCT=(nvidia/nemotron-3.5-super-vl-120b-a12b NVIDIA_API_KEY mistralai/mistral-large-4-1t-a52b NVIDIA_API_KEY
      minimaxai/minimax-m3.1-flash NVIDIA_API_KEY nvidia/nemotron-3-nano-omni-30b-a3b-reasoning NVIDIA_API_KEY_2
      stepfun-ai/step-5-preview NVIDIA_API_KEY_2 nvidia/nemotron-3.5-bolt-e4b NVIDIA_API_KEY_2)
for PASS in 1 2 3; do
  echo "== pass $PASS $(date -u)"
  $PY scripts/coverage.py | tail -1
  for M in ${(k)ACCT}; do
    for B in kb1 kb2 kb3 kb4 kc1 kc2 kc3; do
      RID=${B}__nvidia-$(echo $M | tr '/:' '--')
      if $PY scripts/coverage.py | grep -q "^$RID .*MISSING"; then
        echo "   resume $RID"
        $PY -m ownership_factory.remote --provider nvidia --model $M --bundle $B --free --key-env ${ACCT[$M]} 2>&1 | tail -1
      fi
    done
  done
done
$PY scripts/coverage.py
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== complete $(date -u)"
