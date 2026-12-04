"""Guardrails are enforced, not just documented."""

import json

import pytest

from ownership_factory import guardrails as G
from ownership_factory.factory import build_worked
from ownership_factory.prompt import image_prompt


@pytest.fixture(scope="module")
def item():
    v = build_worked("worked-B").variants["base"]
    return v, image_prompt(v.key.question)


def test_paid_calls_blocked_by_default(monkeypatch):
    monkeypatch.delenv("OFACTORY_ALLOW_PAID", raising=False)
    with pytest.raises(G.GuardrailViolation):
        G.authorize_paid_call(0.01, "test")


def test_spend_cap_enforced(monkeypatch, tmp_path):
    monkeypatch.setenv("OFACTORY_ALLOW_PAID", "1")
    monkeypatch.setattr(G, "SPEND_LEDGER", tmp_path / "spend.jsonl")
    G.authorize_paid_call(G.SPEND_CAP_USD - 0.01, "ok")
    G.record_spend(G.SPEND_CAP_USD - 0.10, "r", "i")
    with pytest.raises(G.GuardrailViolation):
        G.authorize_paid_call(0.20, "would exceed")


def test_clean_request_passes(item):
    v, p = item
    G.check_request(p, v.png, expected_prompt=p, private_strings=G.private_strings_for(v.key.to_dict()))


def test_answer_leak_blocked(item):
    v, p = item
    bad = p + "\nHint: 20.00%"
    with pytest.raises(G.GuardrailViolation):
        G.check_request(bad, v.png, expected_prompt=bad, private_strings=G.private_strings_for(v.key.to_dict()))


def test_variant_word_blocked(item):
    v, p = item
    bad = p.replace("Question:", "Question (rewire):")
    with pytest.raises(G.GuardrailViolation):
        G.check_request(bad, v.png, expected_prompt=bad)


def test_modified_prompt_blocked(item):
    v, p = item
    with pytest.raises(G.GuardrailViolation):
        G.check_request(p + " ", v.png, expected_prompt=p)


def test_png_metadata_blocked(item):
    import struct
    import zlib

    v, p = item
    payload = b"Comment\x00answer 20.00%"
    chunk = struct.pack(">I", len(payload)) + b"tEXt" + payload + struct.pack(">I", zlib.crc32(b"tEXt" + payload))
    with pytest.raises(G.GuardrailViolation):
        G.check_request(p, v.png[:33] + chunk + v.png[33:], expected_prompt=p)


def test_resource_caps():
    with pytest.raises(G.GuardrailViolation):
        G.check_run_settings({"options": {}})
    with pytest.raises(G.GuardrailViolation):
        G.check_run_settings({"options": {"num_predict": 100}}, concurrency=99)
    G.check_run_settings({"options": {"num_predict": 4096}}, concurrency=2)


def test_ledger_seal_detects_edit(tmp_path):
    f = tmp_path / "attempts.jsonl"
    f.write_text(json.dumps({"a": 1}) + "\n")
    G.seal(f)
    with f.open("a") as h:
        h.write(json.dumps({"a": 2}) + "\n")  # appending is fine
    assert G.verify_seals(f) == []
    f.write_text(json.dumps({"a": 9}) + "\n" + json.dumps({"a": 2}) + "\n")  # rewriting history is not
    assert G.verify_seals(f)


def test_web_input_validation():
    assert G.validate_seed("") is None
    assert G.validate_seed(" 42 ") == 42
    for bad in ("-1", "1e9", "abc", "99999999999", "4294967296"):
        with pytest.raises(ValueError):
            G.validate_seed(bad)
    names = ["Nova", "Elm", "Kite", "Target"]
    assert G.validate_attempt("20%", [["Nova", "Elm", "Target"]], names) == ("20%", [["Nova", "Elm", "Target"]])
    with pytest.raises(ValueError):
        G.validate_attempt("20%", [["Nova", "<script>", "Target"]], names)
    with pytest.raises(ValueError):
        G.validate_attempt("x" * 500, [], names)


def test_display_reply_is_plain_and_capped():
    d = G.display_reply("<img src=x onerror=alert(1)>" + "a" * 30000)
    assert d["truncated_for_display"] and len(d["text"]) == G.MAX_REPLY_DISPLAY_CHARS


def test_release_scan_finds_planted_secret(tmp_path):
    (tmp_path / "notes.md").write_text("key: sk-or-v1-" + "a" * 40)
    (tmp_path / "x.py").write_text("p = '/" + "Users/someone/projects/x'")  # split so this file passes its own scan
    probs = G.release_scan(tmp_path)
    assert any("openrouter_key" in p for p in probs) and any("personal absolute path" in p for p in probs)


def test_remote_requires_explicit_consent(monkeypatch):
    from ownership_factory import remote

    monkeypatch.delenv("OFACTORY_ALLOW_REMOTE", raising=False)
    monkeypatch.setattr(remote, "_load_env", lambda: None)
    with pytest.raises(G.GuardrailViolation):
        remote.run("nvidia", "nvidia/any-model", "kb1")


def test_outgoing_image_bytes_must_match_frozen_hash(item):
    from ownership_factory.schema import sha256_bytes

    v, p = item
    G.check_request(p, v.png, expected_prompt=p, expected_image_sha256=sha256_bytes(v.png))
    with pytest.raises(G.GuardrailViolation):
        G.check_request(p, v.png + b"\x00", expected_prompt=p, expected_image_sha256=sha256_bytes(v.png))
