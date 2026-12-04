#!/bin/zsh
# Repeatability check (team lead approved spending the remaining budget, 2 Dec 2026). GPT models reject temperature 0,
# so their runs use the default temperature; this re-asks the same frozen items in NEW runs (suffix __rep<N>) with
# identical settings: Luna all 189 items x2 more, Sol kb1-kc3 (138) x1 more. Hard stop OFACTORY_SPEND_CAP_USD=7.45.
set -u
cd "${0:A:h}/.."
[[ "${OFACTORY_ALLOW_PAID:-}" == "1" ]] || { echo "refused: set OFACTORY_ALLOW_PAID=1 after approval"; exit 2; }
export OFACTORY_ALLOW_REMOTE=1 OFACTORY_SPEND_CAP_USD="${OFACTORY_SPEND_CAP_USD:-7.45}"
LOG=evidence/paid/openai_repeat.log
one() {  # model bundle rep
  .venv/bin/python -m ownership_factory.remote --provider openai --model "$1" --bundle "$2" --image-detail high \
      --no-temperature --reasoning-effort high --run-id "$2__openai-$1__rep$3" >> $LOG 2>&1; local rc=$?
  echo "[$(date '+%H:%M:%S')] $1 $2 rep$3 exit $rc spent $(.venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))')" | tee -a $LOG
  (( rc == 0 )) || { echo "stopping: $1 $2 rep$3 failed"; exit $rc; }
}
for r in 2 3; do for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do one gpt-6-luna $b $r; done; done
for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3; do one gpt-6.2-sol $b 2; done
echo "done. Total spent: $(.venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))') USD" | tee -a $LOG
