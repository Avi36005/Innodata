#!/bin/bash
# 3 Dec 2026: team lead approved +US$1.50. Extend GPT-6.2 Sol on the scale sets from 25 to 50 cases (resumes the same
# run IDs; the 75 items per set already returned are never re-sent). Same settings as 2 Dec. Hard cap US$14.64.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_PAID=1 OFACTORY_ALLOW_REMOTE=1 OFACTORY_SPEND_CAP_USD=14.64
for s in scale-v1:openai-sol-scale-v1 scale-v2-L1:openai-sol-scale-v2-L1 scale-v2-L2:openai-sol-scale-v2-L2 scale-v3-L3:openai-sol-scale-v3-L3; do
  sr=${s%%:*}; rid=${s##*:}
  echo "$(date -u +%FT%TZ) start $rid"
  .venv/bin/python -m ownership_factory.scale_eval --run-id "$rid" --model gpt-6.2-sol --scale-run "$sr" --cases 50 \
    --key-env OPENAI_API_KEY --concurrency 2 --max-tokens 16000 --provider openai --reasoning-effort high
  echo "$(date -u +%FT%TZ) $rid exit $?"
done
echo "done $(date -u +%FT%TZ)"
