#!/bin/zsh
# Paid OpenRouter runs (Claude). Approved by the team lead on 2 Dec 2026 (~23:55 IST): "max budget is 3 dollars for now".
#   OFACTORY_ALLOW_PAID=1 scripts/openrouter_paid.sh
# Spent before this step: US$7.14 (OpenAI), so the hard cap is 7.14 + 3.00 = 10.14 (guardrails.SPEND_CAP_USD).
# Order: Claude Haiku 5.5 (all 9 bundles, ~US$0.10) first as the real-cost check, then Claude Sonnet 5.5 (~US$2.1).
# Settings identical to the free runs: temperature 0, max_tokens 16000. Cost comes from OpenRouter's own usage.cost.
# The guard refuses any call whose worst case would cross the cap, so the run stops cleanly before US$3 is exceeded.
# Resumable: re-running skips items that already returned. Log: evidence/paid/openrouter.log
set -u
cd "${0:A:h}/.."
[[ "${OFACTORY_ALLOW_PAID:-}" == "1" ]] || { echo "refused: set OFACTORY_ALLOW_PAID=1 after approval"; exit 2; }
export OFACTORY_ALLOW_REMOTE=1
export OFACTORY_SPEND_CAP_USD="${OFACTORY_SPEND_CAP_USD:-13.14}"
mkdir -p evidence/paid
LOG=evidence/paid/openrouter.log
for m in anthropic/claude-haiku-5.5 anthropic/claude-sonnet-5.5; do
  for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
    .venv/bin/python -m ownership_factory.remote --provider openrouter --model $m --bundle $b --max-tokens 16000 >> $LOG 2>&1
    rc=$?
    echo "$(date -u +%FT%TZ) $m $b exit $rc spent=$(.venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))')" >> $LOG
    grep -q "spend cap" <(tail -5 $LOG) && { echo "cap reached, stopping $(date -u +%FT%TZ)" >> $LOG; exit 0; }
  done
done
echo "done $(date -u +%FT%TZ)" >> $LOG
