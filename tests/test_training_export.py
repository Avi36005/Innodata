"""Training export never contains held-out evaluation items, and its references verify."""

import json

import pytest

from ownership_factory.paths import DATA
from ownership_factory.scorer import grade
from ownership_factory.schema import TaskKey
from ownership_factory.training_export import export

pytestmark = pytest.mark.skipif(not (DATA / "dataset" / "manifest.json").exists(), reason="dataset not built")


def test_no_heldout_and_references_verify(tmp_path):
    card = export("dataset", tmp_path)
    m = json.loads((DATA / "dataset" / "manifest.json").read_text())
    held = {v["key"]["item_id"] for c in m["cases"] if c["partition"] == "heldout" for v in c["variants"].values()}
    keys = {v["key"]["item_id"]: (v["key"], sorted(v["scene"]["entities"].values()))
            for c in m["cases"] for v in c["variants"].values()}
    for f in ("sft.jsonl", "dpo.jsonl", "rlvr.jsonl"):
        ids = {json.loads(line)["item_id"] for line in (tmp_path / f).open()}
        assert ids and not (ids & held), f
    for line in (tmp_path / "sft.jsonl").open():  # every SFT target is graded correct by our own scorer
        r = json.loads(line)
        k, names = keys[r["item_id"]]
        assert grade(TaskKey.from_dict(k), r["response"], names).joint_ok
    for line in (tmp_path / "dpo.jsonl").open():  # every DPO negative is graded wrong
        r = json.loads(line)
        k, names = keys[r["item_id"]]
        assert not grade(TaskKey.from_dict(k), r["rejected"], names).value_ok
    assert card["heldout_excluded"]
