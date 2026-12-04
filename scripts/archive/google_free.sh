#!/bin/zsh
# Free Google AI Studio runs (no billing on the project; team lead confirmed 2 Dec 2026). Usage: scripts/google_free.sh <model>
# Resumable; same settings as every other free remote run (temperature 0, max_tokens 16000).
set -u
cd "${0:A:h}/.."
export OFACTORY_ALLOW_REMOTE=1
LOG=evidence/budget_retry/google_$1.log
for b in kb1 kb2 kb3 kb4 kb5 kc1 kc2 kc3 kx1; do
  .venv/bin/python -m ownership_factory.remote --provider google --model "$1" --bundle $b --free --max-tokens 16000 >> $LOG 2>&1
  echo "$(date -u +%FT%TZ) $1 $b exit $?" >> $LOG
done
echo "done $(date -u +%FT%TZ)" >> $LOG
