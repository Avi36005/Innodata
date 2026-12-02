"""The remote runner's outgoing request, checked with the network mocked out (no key, no call, no cost)."""
import io
import json
import urllib.error

import pytest

from ownership_factory import remote


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _fake(monkeypatch, tmp_path, sent, fail_with=None):
    monkeypatch.setenv("OFACTORY_ALLOW_REMOTE", "1")
    monkeypatch.setenv("NVIDIA_API_KEY", "nvapi-test")
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test")
    monkeypatch.setenv("GROQ_API_KEY", "gsk-test")
    monkeypatch.setattr(remote, "model_info", lambda p, m, k: {"listed_id": m})
    monkeypatch.setattr(remote, "run_dir", lambda rid: tmp_path / rid)
    monkeypatch.setattr(remote, "init_run", lambda rid, **kw: sent.setdefault("run_json", kw))
    monkeypatch.setattr(remote, "append_attempt", lambda rid, rec: sent.setdefault("attempts", []).append(rec))
    monkeypatch.setattr(remote, "score_run", lambda rid: [])
    monkeypatch.setattr(remote, "seal", lambda p: None)
    monkeypatch.setattr(remote, "load_attempts", lambda rid: [])

    def urlopen(req, timeout=None):
        sent.setdefault("bodies", []).append(json.loads(req.data))
        if fail_with:
            raise urllib.error.HTTPError(req.full_url, 400, "bad", {}, io.BytesIO(fail_with.encode()))
        return _Resp(json.dumps({"model": "m", "usage": {}, "choices": [
            {"message": {"content": "{}"}, "finish_reason": "stop"}]}).encode())

    monkeypatch.setattr(remote.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(remote, "_stream_completion", lambda req, body: (
        sent.setdefault("bodies", []).append(body) or
        {"model": "m", "usage": {}, "choices": [{"message": {"content": "{}"}, "finish_reason": "stop"}]}))


def test_default_request_is_unchanged_for_existing_runs(monkeypatch, tmp_path):
    sent = {}
    _fake(monkeypatch, tmp_path, sent)
    remote.run("nvidia", "x/y", "kc1", free=True)
    assert sent["run_json"]["settings"] == {"temperature": 0, "max_tokens": 16000}  # same as every existing run
    b = sent["bodies"][0]
    assert b["temperature"] == 0 and b["max_tokens"] == 16000
    assert all("detail" not in c.get("image_url", {}) for c in b["messages"][0]["content"])


def test_openai_options_are_sent_and_recorded(monkeypatch, tmp_path):
    sent = {}
    _fake(monkeypatch, tmp_path, sent)
    monkeypatch.setitem(remote.OPENAI_PRICES, "test-model", {"prompt": 1e-9, "completion": 1e-9})
    monkeypatch.setenv("OFACTORY_ALLOW_PAID", "1")
    monkeypatch.setattr(remote, "model_info", lambda p, m, k: {"listed_id": m, **remote.OPENAI_PRICES[m]})
    monkeypatch.setattr(remote, "authorize_paid_call", lambda w, p: None)
    monkeypatch.setattr(remote, "record_spend", lambda *a, **k: None)
    remote.run("openai", "test-model", "kc1", temperature=None, image_detail="high")
    assert sent["run_json"]["settings"] == {"max_tokens": 16000, "image_detail": "high"}
    b = next(x for x in sent["bodies"] if any(c["type"] == "image_url" for c in x["messages"][0]["content"]))
    assert "temperature" not in b and "max_tokens" not in b and b["max_completion_tokens"] == 16000
    assert "image_detail" not in b
    img = next(c for c in b["messages"][0]["content"] if c["type"] == "image_url")
    assert img["image_url"]["detail"] == "high"


def test_http_error_keeps_provider_message_without_the_key(monkeypatch, tmp_path):
    sent = {}
    _fake(monkeypatch, tmp_path, sent, fail_with='{"error": "temperature unsupported for gsk-test"}')
    with pytest.raises(urllib.error.HTTPError):
        remote.run("groq", "x/y", "kc1", free=True)  # non-streamed provider
    err = sent["attempts"][0]["error"]
    assert "temperature unsupported" in err and "gsk-test" not in err
