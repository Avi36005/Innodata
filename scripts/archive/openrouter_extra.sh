#!/bin/zsh
# Five more paid OpenRouter models. Approved by the team lead on 3 Dec 2026 (~00:05 IST): OpenRouter budget US$6 total
# ("test these 5 models properly, no errors, no money wastage, save all outputs, runs, proofs, logs").
#   OFACTORY_ALLOW_PAID=1 scripts/openrouter_extra.sh
# Hard cap: US$7.14 spent before OpenRouter + US$6 = US$13.14 (guardrails.SPEND_CAP_USD), shared with openrouter_paid.sh.
# Settings identical to every other remote run: temperature 0, max_tokens 16000, same blind bundles and prompt.
# PROBE GATE (no wasted spend): each model first sends ONE item of kb1 into its REAL run (--daily-cap 1). The model
# continues only if that item returned a non-empty reply; otherwise the model is skipped and its run folder is moved
# to evidence/probes_failed/. The probe reply is kept and counted (the resumed run skips items that already returned).
# Order: cheapest first, so if anything goes wrong the expensive models have not been touched.
# Resumable. Log: evidence/paid/openrouter_extra.log
set -u
cd "${0:A:h}/.."
[[ "${OFACTORY_ALLOW_PAID:-}" == "1" ]] || { echo "refused: set OFACTORY_ALLOW_PAID=1 after approval"; exit 2; }
export OFACTORY_ALLOW_REMOTE=1
export OFACTORY_SPEND_CAP_USD="${OFACTORY_SPEND_CAP_USD:-13.14}"
mkdir -p evidence/paid evidence/probes_failed
LOG=evidence/paid/openrouter_extra.log
spent() { .venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))'; }
for m in meta/muse-ember deepseek/deepseek-v4.1-flash-1017 tencent/hy4-flash google/gemini-4-hydrogen qwen/qwen4-max; do
  rid="kb1__openrouter-$(echo $m | tr '/' '-')"
  echo "== $(date -u +%FT%TZ) probe $m (1 item of kb1) spent=$(spent)" >> $LOG
  .venv/bin/python -m ownership_factory.remote --provider openrouter --model $m --bundle kb1 --max-tokens 16000 --daily-cap 1 >> $LOG 2>&1
  ok=$(RID=$rid .venv/bin/python -c '
import json, os
from ownership_factory.runs import load_attempts
a = [x for x in load_attempts(os.environ["RID"]) if x["status"] == "returned" and (x.get("raw_reply") or "").strip()]
print("yes" if a else "no")' 2>>$LOG)
  if [[ "$ok" != "yes" ]]; then
    echo "!! probe FAILED for $m: skipping this model (spent=$(spent))" >> $LOG
    [[ -d evidence/runs/$rid ]] && mv evidence/runs/$rid evidence/probes_failed/$rid
    continue
  fi
  echo "probe ok for $m (spent=$(spent))" >> $LOG
  for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
    .venv/bin/python -m ownership_factory.remote --provider openrouter --model $m --bundle $b --max-tokens 16000 >> $LOG 2>&1
    echo "$(date -u +%FT%TZ) $m $b exit $? spent=$(spent)" >> $LOG
    grep -q "spend cap" <(tail -5 $LOG) && { echo "cap reached, stopping $(date -u +%FT%TZ)" >> $LOG; exit 0; }
  done
done
echo "done $(date -u +%FT%TZ) spent=$(spent)" >> $LOG
