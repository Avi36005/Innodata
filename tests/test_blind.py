"""Stage 3/5 gates: the blind bundle is clean, and planted leaks are caught."""

import json
import struct
import zlib

import pytest

from ownership_factory.blind import check_bundle, export_bundle
from ownership_factory.paths import DATA

pytestmark = pytest.mark.skipif(not (DATA / "dataset" / "manifest.json").exists(),
                                reason="run `ofactory build-dataset` first")


@pytest.fixture()
def bundle(tmp_path):
    return export_bundle("pytest-bundle", out_root=tmp_path)


def _meta(root):
    return json.loads((root / "private" / "mapping.json").read_text())


def test_clean_bundle_passes(bundle):
    assert check_bundle(bundle) == []
    meta = _meta(bundle)
    assert meta["n_items"] == 21
    names = {p.name for p in (bundle / "operator").iterdir()}
    assert names == {"README_OPERATOR.md", "INDEX.csv", "items", "responses"}
    for p in (bundle / "operator" / "items").iterdir():
        assert p.suffix in (".png", ".txt")


def test_leak_answer_in_prompt_caught(bundle):
    meta = _meta(bundle)
    it = next(i for i in meta["items"] if i["condition"] == "full_image")
    manifest = json.loads((DATA / "dataset" / "manifest.json").read_text())
    key = next(v["key"] for c in manifest["cases"] if c["case_id"] == it["case_id"]
               for k, v in c["variants"].items() if k == it["variant"])
    f = bundle / "operator" / "items" / f"{it['stem']}.prompt.txt"
    f.write_text(f.read_text() + f"\n(hint: {key['answer_display']})")
    probs = check_bundle(bundle)
    assert any("forbidden text" in p or "prompt changed" in p for p in probs), probs


def test_leak_png_text_chunk_caught(bundle):
    meta = _meta(bundle)
    it = next(i for i in meta["items"] if i["input_type"] == "image")
    f = bundle / "operator" / "items" / f"{it['stem']}.png"
    data = f.read_bytes()
    payload = b"Comment\x00" + it["item_id"].encode()
    chunk = struct.pack(">I", len(payload)) + b"tEXt" + payload + struct.pack(">I", zlib.crc32(b"tEXt" + payload))
    f.write_bytes(data[:33] + chunk + data[33:])  # after IHDR
    probs = check_bundle(bundle)
    assert any("metadata chunks" in p for p in probs), probs


def test_leak_private_file_in_operator_caught(bundle):
    (bundle / "operator" / "answers.json").write_text("{}")
    assert any("unexpected file" in p for p in check_bundle(bundle))


def test_leak_variant_word_in_filename_caught(bundle):
    meta = _meta(bundle)
    it = meta["items"][0]
    src = bundle / "operator" / "items" / f"{it['stem']}.prompt.txt"
    src.rename(src.with_name(f"{it['stem']}_rewire.prompt.txt"))
    assert any("bad item filename" in p for p in check_bundle(bundle))


def test_pixels_swapped_caught(bundle):
    meta = _meta(bundle)
    imgs = [i for i in meta["items"] if i["condition"] == "full_image"][:2]
    a = bundle / "operator" / "items" / f"{imgs[0]['stem']}.png"
    b = bundle / "operator" / "items" / f"{imgs[1]['stem']}.png"
    da, db = a.read_bytes(), b.read_bytes()
    a.write_bytes(db)
    b.write_bytes(da)
    probs = check_bundle(bundle)
    assert any("pixels differ" in p or "bytes changed" in p for p in probs), probs


def test_bundles_are_immutable(bundle, tmp_path):
    with pytest.raises(FileExistsError):
        export_bundle("pytest-bundle", out_root=tmp_path)
