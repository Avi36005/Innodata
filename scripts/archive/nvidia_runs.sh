#!/bin/zsh
# NVIDIA free-tier runs (29 Nov, approved by the team lead): each model runs every bundle in order, one request at a
# time; each account runs its own models (never one request split across keys). After each bundle the reply ledger
# is sealed and scored by the remote runner. Logs: evidence/remote/logs/<model>.log
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
one() { # key_var model
  local L=evidence/remote/logs/$(echo $2 | tr '/:' '__').log
  for B in kb1 kb2 kb3 kb4 kc1 kc2 kc3; do
    echo "== $B $(date -u)" >> $L
    $PY -m ownership_factory.remote --provider nvidia --model $2 --bundle $B --free --key-env $1 >> $L 2>&1
  done
  echo "== done $(date -u)" >> $L
}
one NVIDIA_API_KEY nvidia/nemotron-3.5-super-vl-120b-a12b &
one NVIDIA_API_KEY mistralai/mistral-large-4-1t-a52b &
one NVIDIA_API_KEY minimaxai/minimax-m3.1-flash &
one NVIDIA_API_KEY_2 nvidia/nemotron-3-nano-omni-30b-a3b-reasoning &
one NVIDIA_API_KEY_2 stepfun-ai/step-5-preview &
one NVIDIA_API_KEY_2 nvidia/nemotron-3.5-bolt-e4b &
wait
$PY -c "from ownership_factory.report import build_report; print(build_report())"
