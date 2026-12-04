#!/bin/zsh
# Build the frozen compliance pack (dataset-v3) and export its blind bundle kb3.
cd "$(dirname "$0")/.."
PY=.venv/bin/python
echo "== dataset-v3 $(date -u)"; $PY -m ownership_factory.dataset3
echo "== kb3 $(date -u)"
$PY -c "
from ownership_factory.blind import export_bundle
from ownership_factory.paths import DATA
import json
from collections import Counter
r=export_bundle('kb3', slots=('MODEL_A','MODEL_B'), dataset_dir=DATA/'dataset-v3')
m=json.load(open(r/'private/mapping.json'))
print(m['n_items'], Counter(i['condition'] for i in m['items']), m['manifest_hash'][:16], json.load(open(r/'private/leakage_check.json'))['problems'])"
echo "== done $(date -u)"
