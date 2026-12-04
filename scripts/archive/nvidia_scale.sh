#!/bin/zsh
# Free-tier scale runs for statistical precision (29 Nov, approved by the team lead): 3 models x 4 levels x 50 whole
# cases (original, one-arrow change, redraw). Same seeded case order as the local scale runs. Each model runs its
# levels in order; then a resume pass for anything left without a reply; then scale statistics and the report.
cd "$(dirname "$0")/.."
export OFACTORY_ALLOW_REMOTE=1
PY=.venv/bin/python
SETS=(scale-v1 scale-v2-L1 scale-v2-L2 scale-v3-L3)
one() { # short model key_env
  local L=evidence/remote/logs/scale_$1.log
  for S in $SETS; do echo "== $S $(date -u)" >> $L
    $PY -m ownership_factory.scale_eval --run-id nv-$1-$S --model $2 --scale-run $S --cases 50 --key-env $3 --concurrency 3 >> $L 2>&1
  done; echo "== done $(date -u)" >> $L
}
one superVL nvidia/nemotron-3.5-super-vl-120b-a12b NVIDIA_API_KEY &
one minimax minimaxai/minimax-m3.1-flash NVIDIA_API_KEY &
one nanoOmni nvidia/nemotron-3-nano-omni-30b-a3b-reasoning NVIDIA_API_KEY_2 &
wait
for S in $SETS; do  # resume pass: re-send only items still without a reply
  $PY -m ownership_factory.scale_eval --run-id nv-superVL-$S --model nvidia/nemotron-3.5-super-vl-120b-a12b --scale-run $S --cases 50 --key-env NVIDIA_API_KEY | tail -1
  $PY -m ownership_factory.scale_eval --run-id nv-minimax-$S --model minimaxai/minimax-m3.1-flash --scale-run $S --cases 50 --key-env NVIDIA_API_KEY | tail -1
  $PY -m ownership_factory.scale_eval --run-id nv-nanoOmni-$S --model nvidia/nemotron-3-nano-omni-30b-a3b-reasoning --scale-run $S --cases 50 --key-env NVIDIA_API_KEY_2 | tail -1
done
$PY -m ownership_factory.scale_analysis
$PY -c "from ownership_factory.report import build_report; print(build_report())"
echo "== all done $(date -u)"
