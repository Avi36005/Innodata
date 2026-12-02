#!/bin/zsh
cd "${0:A:h}/.." || exit 1
if pgrep -f '[g]pu_queue7\.sh' >/dev/null; then
  echo 'Local queue already running.'
  exit 0
fi
if ! curl -fsS --max-time 5 http://127.0.0.1:11434/api/version >/dev/null; then
  echo 'Open Ollama, then run this command again.'
  exit 1
fi
nohup ./scripts/gpu_queue7.sh >> evidence/gpu_queue7.log 2>&1 </dev/null &!
echo "Local queue launched with PID $!"
