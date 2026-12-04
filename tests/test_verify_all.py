"""The published results re-verify end to end from the raw, sealed reply logs."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.skipif(not (ROOT / "evidence" / "report" / "summary.json").exists(), reason="no report built")
def test_every_published_reply_verifies():
    spec = importlib.util.spec_from_file_location("va", ROOT / "scripts" / "verify_all.py")
    va = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(va)
    assert va.main() == 0


@pytest.mark.skipif(not (ROOT / "evidence" / "bundles" / "kb2").exists(), reason="no bundles")
def test_check_bundle_finds_the_right_dataset():
    import json

    from ownership_factory.blind import _dataset_for

    for b, want in (("kb1", "dataset"), ("kb2", "dataset-v2")):
        meta = json.loads((ROOT / "evidence" / "bundles" / b / "private" / "mapping.json").read_text())
        assert _dataset_for(meta).name == want
