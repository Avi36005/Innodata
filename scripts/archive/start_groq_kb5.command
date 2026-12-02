#!/bin/bash
cd "$(dirname "$0")/.." || exit 1
nohup ./scripts/groq_frozen.sh GROQ_API_KEY_2 kb5 >> evidence/groq_acct2.log 2>&1 </dev/null &
echo "Launched account 2 for kb5. PID $!"
