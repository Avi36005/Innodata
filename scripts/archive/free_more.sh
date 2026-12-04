#!/bin/zsh
# More FREE models (3 Dec 2026, team lead: "any more free models go ahead"). Usage: scripts/free_more.sh <provider> <model> [key_env]
# Probe gate: 1 item of kb1 into the real run; continue only if a non-empty reply came back, else move the folder to
# evidence/probes_failed/. Same settings as every free run: temperature 0, max_tokens 16000. Resumable.
set -u
cd "${0:A:h}/.."
export OFACTORY_ALLOW_REMOTE=1
p=$1; m=$2; kv=(); [[ -n "${3:-}" ]] && kv=(--key-env $3)
LOG=evidence/budget_retry/free_more_$(echo $m | tr '/' '-').log
rid="kb1__$p-$(echo $m | tr '/' '-')"
echo "== $(date -u +%FT%TZ) probe $p $m" >> $LOG
.venv/bin/python -m ownership_factory.remote --provider $p --model $m --bundle kb1 --free --max-tokens 16000 --daily-cap 1 $kv >> $LOG 2>&1
ok=$(RID=$rid .venv/bin/python -c '
import os
from ownership_factory.runs import load_attempts
print("yes" if any(x["status"] == "returned" and (x.get("raw_reply") or "").strip() for x in load_attempts(os.environ["RID"])) else "no")' 2>>$LOG)
if [[ "$ok" != "yes" ]]; then
  echo "!! probe FAILED for $m" >> $LOG; [[ -d evidence/runs/$rid ]] && mv evidence/runs/$rid evidence/probes_failed/${rid}__$(date -u +%Y%m%d)
  exit 0
fi
echo "probe ok for $m" >> $LOG
for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
  .venv/bin/python -m ownership_factory.remote --provider $p --model $m --bundle $b --free --max-tokens 16000 $kv >> $LOG 2>&1
  echo "$(date -u +%FT%TZ) $m $b exit $?" >> $LOG
done
echo "done $(date -u +%FT%TZ)" >> $LOG
