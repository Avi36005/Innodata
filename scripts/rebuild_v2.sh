#!/bin/zsh
# Rebuild all benchmark-v2 artifacts under renderer 2.2 (see evidence/rebuilds/README.md).
cd "$(dirname "$0")/.."
PY=.venv/bin/python
echo "== dataset-v2 $(date -u)"; $PY -m ownership_factory.dataset2 | tail -5
echo "== kb2 $(date -u)"
$PY -c "
from ownership_factory.blind import export_bundle
from ownership_factory.paths import DATA
import json
r=export_bundle('kb2', slots=('MODEL_A','MODEL_B'), dataset_dir=DATA/'dataset-v2')
m=json.load(open(r/'private/mapping.json')); print(m['n_items'], m['manifest_hash'][:16], json.load(open(r/'private/leakage_check.json'))['problems'])"
echo "== human kit $(date -u)"; $PY -m ownership_factory.human export
echo "== audit $(date -u)"
$PY -c "
import json
from ownership_factory.layout_ortho import ortho_problems
m=json.load(open('data/dataset-v2/manifest.json')); bad=0
for c in m['cases']:
  for v,x in c['variants'].items():
    pr=json.load(open(f\"data/dataset-v2/prims/{x['key']['item_id']}.json\")); p=ortho_problems(pr)
    if p: bad+=1; print(c['case_id'],v,p[:2])
print('frozen v2 images with geometry problems:', bad)"
echo "== scale L1 $(date -u)"; $PY -m ownership_factory.scale 1000 1 | tail -3
echo "== scale L2 $(date -u)"; $PY -m ownership_factory.scale 400 2 | tail -3
echo "== quality $(date -u)"; $PY -m ownership_factory.quality | tail -20
echo "== done $(date -u)"
