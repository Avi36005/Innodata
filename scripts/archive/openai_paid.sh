#!/bin/zsh
# Paid OpenAI runs. Start ONLY after the team lead's explicit "yes":
#   OFACTORY_ALLOW_PAID=1 scripts/openai_paid.sh
# Approved by the team lead on 2 Dec 2026 with a US$7.50 total budget.
# Plan: GPT-6 Luna, GPT-6.2 Sol and GPT-6.2 Astra, each on all 9 bundles (189 items). Expected about US$5.5
# (measured on 1-item smoke tests). Settings: reasoning_effort high, image detail high, default temperature
# (both models reject temperature 0; that rejected request was free). Astra runs last, so the cap stops it first.
# Hard stop: OFACTORY_SPEND_CAP_USD (default 7.50, never above guardrails.SPEND_CAP_USD = 9.00).
# Resumable: re-running skips items that already returned. Log: evidence/paid/openai.log
set -u
cd "${0:A:h}/.."
[[ "${OFACTORY_ALLOW_PAID:-}" == "1" ]] || { echo "refused: set OFACTORY_ALLOW_PAID=1 after approval"; exit 2; }
export OFACTORY_ALLOW_REMOTE=1
export OFACTORY_SPEND_CAP_USD="${OFACTORY_SPEND_CAP_USD:-7.50}"
mkdir -p evidence/paid
LOG=evidence/paid/openai.log

one() {  # model bundle
  local out
  out=$(.venv/bin/python -m ownership_factory.remote --provider openai --model "$1" --bundle "$2" \
        --image-detail high --no-temperature --reasoning-effort high 2>&1); local rc=$?
  echo "$out" >> $LOG
  if (( rc != 0 )) && echo "$out" | grep -qi "temperature"; then
    # model accepts only its default temperature (a rejected request is not billed): rerun without it, own run id
    echo "[$1 $2] temperature rejected, retrying without it" | tee -a $LOG
    .venv/bin/python -m ownership_factory.remote --provider openai --model "$1" --bundle "$2" \
        --image-detail high --no-temperature --run-id "$2__openai-$1__default-temp" >> $LOG 2>&1; rc=$?
  fi
  echo "[$(date '+%H:%M:%S')] $1 $2 exit $rc  spent so far: $(.venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))')" | tee -a $LOG
  (( rc == 0 )) || { echo "stopping: $1 on $2 failed, see $LOG"; exit $rc; }
}

for m in gpt-6-luna gpt-6.2-sol gpt-6.2-astra; do
  for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do one $m $b; done
done
echo "done. Total spent: $(.venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))') USD" | tee -a $LOG
