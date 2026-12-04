#!/bin/zsh
# More models on the scale sets (3 Dec 2026, team lead: "held-out set is small ... increase it then").
# Same design as nvidia_scale.sh: 4 levels x 50 whole cases (original, one-arrow change, redraw) = 600 items per model,
# same seeded case order as every earlier scale run. Free NVIDIA tier; each model on the account it used for the frozen sets.
# Resumable; a resume pass re-sends only items still without a reply. Logs: evidence/remote/logs/scale_<short>.log
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
SETS=(scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3)
one() { # short model key_env
  local L=evidence/remote/logs/scale_$1.log
  for pass in 1 2; do
    for S in $SETS; do echo "== pass $pass $S $(date -u)" >> $L
      $PY -m ownership_factory.scale_eval --run-id nv-$1-$S --model $2 --scale-run $S --cases 50 --key-env $3 --concurrency 2 >> $L 2>&1
    done
  done; echo "== done $(date -u)" >> $L
}
one mistral mistralai/mistral-large-4-1t-a52b NVIDIA_API_KEY &
one kimi moonshotai/kimi-k3.1-pro NVIDIA_API_KEY_2 &
one glm z-ai/glm-5.3-flash NVIDIA_API_KEY_2 &
one step5 stepfun-ai/step-5-preview NVIDIA_API_KEY_2 &
wait
echo "== all done $(date -u)"
