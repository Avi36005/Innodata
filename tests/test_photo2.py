"""Photo 2.0 (Explore, 2 Dec 2026): realistic simulated phone photo. Frozen sets keep photo 1.0."""

from ownership_factory.factory2 import build_case2
from ownership_factory.render2 import PHOTO2_VERSION, PHOTO_VERSION


def test_photo2_passes_readback_and_is_deterministic():
    a = build_case2("single_path", 44, 3, photo="2.0")
    b = build_case2("single_path", 44, 3, photo="2.0")
    for v in a.variants:
        assert a.variants[v].qa_problems == []
        assert a.variants[v].scan["version"] == PHOTO2_VERSION
        assert a.variants[v].key.image_hash == b.variants[v].key.image_hash


def test_default_is_still_photo1_for_frozen_sets():
    c = build_case2("single_path", 44, 3)
    assert PHOTO_VERSION == "1.0"
    assert all(x.scan["version"] == "1.0" for x in c.variants.values())
