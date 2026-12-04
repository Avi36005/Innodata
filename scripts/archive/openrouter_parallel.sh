#!/bin/zsh
# Parallel continuation of openrouter_extra.sh (3 Dec ~01:15 IST; team lead asked for everything faster).
# One model per call:  OFACTORY_ALLOW_PAID=1 scripts/openrouter_parallel.sh <model> [wait_pid]
# Same probe gate, settings (temperature 0, max_tokens 16000), cap (US$13.14) and log as openrouter_extra.sh.
# wait_pid: wait for a still-running bundle of this model to finish first, so no item is ever sent twice.
# Resumable: each bundle skips items that already returned.
set -u
cd "${0:A:h}/.."
[[ "${OFACTORY_ALLOW_PAID:-}" == "1" ]] || { echo "refused: set OFACTORY_ALLOW_PAID=1 after approval"; exit 2; }
export OFACTORY_ALLOW_REMOTE=1
export OFACTORY_SPEND_CAP_USD="${OFACTORY_SPEND_CAP_USD:-13.14}"
m=$1; LOG=evidence/paid/openrouter_extra.log
spent() { .venv/bin/python -c 'from ownership_factory.guardrails import spent_usd; print(round(spent_usd(),4))'; }
if [[ -n "${2:-}" ]]; then while kill -0 $2 2>/dev/null; do sleep 20; done; fi
rid="kb1__openrouter-$(echo $m | tr '/' '-')"
if [[ ! -d evidence/runs/$rid ]]; then
  echo "== $(date -u +%FT%TZ) probe $m (1 item of kb1) spent=$(spent)" >> $LOG
  .venv/bin/python -m ownership_factory.remote --provider openrouter --model $m --bundle kb1 --max-tokens 16000 --daily-cap 1 >> $LOG 2>&1
  ok=$(RID=$rid .venv/bin/python -c '
import os
from ownership_factory.runs import load_attempts
print("yes" if any(x["status"] == "returned" and (x.get("raw_reply") or "").strip() for x in load_attempts(os.environ["RID"])) else "no")' 2>>$LOG)
  if [[ "$ok" != "yes" ]]; then
    echo "!! probe FAILED for $m: skipping this model (spent=$(spent))" >> $LOG
    [[ -d evidence/runs/$rid ]] && mv evidence/runs/$rid evidence/probes_failed/$rid
    exit 0
  fi
  echo "probe ok for $m (spent=$(spent))" >> $LOG
fi
for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
  .venv/bin/python -m ownership_factory.remote --provider openrouter --model $m --bundle $b --max-tokens 16000 >> $LOG 2>&1
  echo "$(date -u +%FT%TZ) $m $b exit $? spent=$(spent)" >> $LOG
  grep -q "spend cap" <(tail -5 $LOG) && { echo "cap reached, stopping $m $(date -u +%FT%TZ)" >> $LOG; exit 0; }
done
echo "done $m $(date -u +%FT%TZ) spent=$(spent)" >> $LOG
