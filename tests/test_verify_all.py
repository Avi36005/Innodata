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
