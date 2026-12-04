#!/bin/bash
# Qwen3.8 27B (vision) on Groq's free tier, all frozen bundles, settings identical to every other remote run
# (temperature 0, max_tokens 16000). Account 1: core sets; account 2: controls + extras. One account per bundle.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
acct=$1; shift
for b in "$@"; do
  echo "== $(date '+%F %T') $b ($acct)"
  .venv/bin/python -m ownership_factory.remote --provider groq --model qwen/qwen3.8-27b --bundle "$b" --free --key-env "$acct"
done
echo "== $(date '+%F %T') done"
