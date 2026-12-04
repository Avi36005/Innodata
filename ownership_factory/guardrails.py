"""Enforced guardrails (docs/GUARDRAILS.md maps each one to OWASP LLM Top 10 2025 / NIST AI 600-1 risks).

G1 spend       : no paid call without OFACTORY_ALLOW_PAID=1; hard US$ cap with a pre-call estimate.
G2 leakage     : every outgoing model request is checked just before sending.
G3 output      : replies are untrusted data: size-capped for display, never executed, never HTML-rendered.
G4 resources   : timeouts, token caps, bounded retries, concurrency cap, memory headroom for local models.
G5 integrity   : append-only ledgers are sealed with a sha256; frozen data cannot be silently rebuilt.
G6 web         : localhost by default, validated inputs, body-size limits, strict CSP, no model calls.
G7 release     : secret scan and personal-path scan before anything is published.
"""

from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path

from .paths import EVIDENCE, ROOT

# ---------------------------------------------------------------------------
# G1 spend
# ---------------------------------------------------------------------------
SPEND_CAP_USD = 14.64  # 3 Dec: +US$1.50 (team lead) for Sol scale extension; team budget: US$9.00 set by the user on 30 Nov 2026; 2 Dec: OpenRouter budget US$6 (3 + 3) on top of US$7.14 spent
SPEND_LEDGER = EVIDENCE / "spend_ledger.jsonl"


class GuardrailViolation(RuntimeError):
    pass


def spent_usd() -> float:
    if not SPEND_LEDGER.exists():
        return 0.0
    return round(sum(json.loads(x).get("cost_usd", 0.0) for x in SPEND_LEDGER.open()), 6)


def authorize_paid_call(estimated_max_usd: float, purpose: str) -> None:
    """Raise unless paid calls are explicitly enabled AND the worst case stays under the cap."""
    if os.environ.get("OFACTORY_ALLOW_PAID") != "1":
        raise GuardrailViolation("paid model calls are disabled (set OFACTORY_ALLOW_PAID=1 only after the team lead "
                                 "approves the spend)")
    cap = min(SPEND_CAP_USD, float(os.environ.get("OFACTORY_SPEND_CAP_USD", SPEND_CAP_USD)))
    if spent_usd() + estimated_max_usd > cap:
        raise GuardrailViolation(f"spend cap: spent {spent_usd():.4f} + worst case {estimated_max_usd:.4f} > cap {cap}")


def record_spend(cost_usd: float, run_id: str, item_id: str, note: str = "") -> None:
    SPEND_LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with SPEND_LEDGER.open("a") as f:
        f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "run_id": run_id,
                            "item_id": item_id, "cost_usd": cost_usd, "note": note}) + "\n")


# ---------------------------------------------------------------------------
# G2 leakage: pre-send request check
# ---------------------------------------------------------------------------
_LEAK_WORDS = re.compile(r"\b(rewire|redraw|labels[-_ ]only|held[-_ ]?out|diagnostic|gold|reference answer|"
                         r"item_id|case_id|group_id|worked example)\b", re.I)
_ALLOWED_PNG_CHUNKS = {"IHDR", "IDAT", "IEND"}


def check_request(prompt: str, png: bytes | None, *, expected_prompt: str, private_strings=(),
                  expected_image_sha256: str | None = None) -> None:
    """Raise if an outgoing request carries anything beyond the frozen prompt and a clean PNG.
    When the frozen image hash is given, the exact outgoing bytes must match it."""
    if png is not None and expected_image_sha256 is not None:
        from .schema import sha256_bytes

        if sha256_bytes(png) != expected_image_sha256:
            raise GuardrailViolation("outgoing PNG bytes differ from the frozen image hash")
    if prompt != expected_prompt:
        raise GuardrailViolation("outgoing prompt differs from the frozen template for this item")
    if _LEAK_WORDS.search(prompt):
        raise GuardrailViolation(f"outgoing prompt contains a private word: {_LEAK_WORDS.search(prompt).group(0)!r}")
    for s in private_strings:
        if s and s in prompt:
            raise GuardrailViolation(f"outgoing prompt contains private string {s!r}")
    if png is not None:
        from .render import png_chunks

        chunks = set(png_chunks(png))
        if not chunks <= _ALLOWED_PNG_CHUNKS:
            raise GuardrailViolation(f"outgoing PNG carries metadata chunks {sorted(chunks - _ALLOWED_PNG_CHUNKS)}")
        for s in private_strings:
            if s and len(s) >= 6 and s.encode() in png:
                raise GuardrailViolation("outgoing PNG bytes contain a private string")
        if len(png) > 8 * 1024 * 1024:
            raise GuardrailViolation("outgoing PNG larger than 8 MB")


def private_strings_for(key: dict) -> list:
    """Strings that must never reach a model for this item (answers, paths, ids)."""
    out = [key.get("item_id", ""), key.get("group_id", "")]
    if key.get("answer_kind") == "percent":
        out.append(key["answer_display"])
        out += [c["display"] for c in key.get("contributions", [])]
    for p in key.get("paths", []):
        out += [" -> ".join(p), " → ".join(p), json.dumps(p)]
    return [s for s in out if s]


# ---------------------------------------------------------------------------
# G3 output handling
# ---------------------------------------------------------------------------
MAX_REPLY_DISPLAY_CHARS = 20_000


def display_reply(raw) -> dict:
    """Reply prepared for display: plain text only, length-capped; the stored raw reply is untouched."""
    s = "" if raw is None else str(raw)
    s = s.replace("\x00", "")
    return {"text": s[:MAX_REPLY_DISPLAY_CHARS], "truncated_for_display": len(s) > MAX_REPLY_DISPLAY_CHARS,
            "chars": len(s)}


# ---------------------------------------------------------------------------
# G4 resources
# ---------------------------------------------------------------------------
MAX_CONCURRENCY = 4
MAX_TRANSPORT_RETRIES = 2
REQUEST_TIMEOUT_S = 3600
MAX_PREDICT_TOKENS = 16_000
MAX_PREDICT_TOKENS_BUDGET_RETRY = 32_768  # only for re-sending replies that were cut at the token limit
PROMPT_HEADROOM_TOKENS = 3_000  # largest chart + prompt is about 2,300 tokens; the window must hold it AND the budget


def check_run_settings(settings: dict, concurrency: int = 1, budget_retry: bool = False) -> None:
    cap = MAX_PREDICT_TOKENS_BUDGET_RETRY if budget_retry else MAX_PREDICT_TOKENS
    n = settings.get("options", {}).get("num_predict")
    if n is None or n > cap:
        raise GuardrailViolation(f"num_predict must be set and <= {cap}")
    ctx = settings.get("options", {}).get("num_ctx")
    if budget_retry and (ctx is None or ctx < n + PROMPT_HEADROOM_TOKENS):
        # 1 Dec bug: num_ctx 16384 with num_predict 16000 cut replies at the WINDOW (14.2k-15.3k answer tokens)
        raise GuardrailViolation(f"num_ctx must be >= num_predict + {PROMPT_HEADROOM_TOKENS} so the stated budget is real")
    if concurrency > MAX_CONCURRENCY:
        raise GuardrailViolation(f"concurrency {concurrency} > cap {MAX_CONCURRENCY}")


def memory_headroom_gb() -> float | None:
    """Free + inactive memory on macOS (GB), or None if unknown."""
    try:
        import subprocess

        out = subprocess.run(["vm_stat"], capture_output=True, text=True, timeout=5).stdout
        page = int(re.search(r"page size of (\d+)", out).group(1))
        free = sum(int(re.search(rf"{k}:\s+(\d+)", out).group(1)) for k in ("Pages free", "Pages inactive"))
        return round(free * page / 1e9, 2)
    except Exception:
        return None


# ---------------------------------------------------------------------------
# G5 integrity: sealing append-only ledgers
# ---------------------------------------------------------------------------

def seal(path: Path) -> dict:
    from .schema import sha256_bytes

    path = Path(path)
    data = path.read_bytes()
    rec = {"file": path.name, "sha256": sha256_bytes(data), "lines": data.count(b"\n"), "bytes": len(data),
           "sealed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    seals = path.with_suffix(path.suffix + ".seals.jsonl")
    with seals.open("a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec


def verify_seals(path: Path) -> list:
    """Each seal must match a prefix of the current file (append-only); returns problems."""
    from .schema import sha256_bytes

    path = Path(path)
    seals = path.with_suffix(path.suffix + ".seals.jsonl")
    if not seals.exists():
        return ["no seal"]
    data = path.read_bytes()
    probs = []
    for line in seals.open():
        s = json.loads(line)
        if sha256_bytes(data[:s["bytes"]]) != s["sha256"]:
            probs.append(f"ledger changed before byte {s['bytes']} (sealed {s['sealed_utc']})")
    return probs


# ---------------------------------------------------------------------------
# G6 web input validation
# ---------------------------------------------------------------------------
MAX_BODY_BYTES = 16 * 1024
SEED_MAX = 2**31 - 1
ANSWER_MAX_CHARS = 64
PATHS_MAX = 6
PATH_MAX_LEN = 8


def validate_seed(s) -> int | None:
    if s is None or str(s).strip() == "":
        return None
    t = str(s).strip()
    if not re.fullmatch(r"\d{1,10}", t) or int(t) > SEED_MAX:
        raise ValueError(f"Seed must be a whole number from 0 to {SEED_MAX}.")
    return int(t)


def validate_attempt(answer, paths, allowed_names) -> tuple:
    if not isinstance(answer, str) or len(answer) > ANSWER_MAX_CHARS:
        raise ValueError(f"Answer must be text of at most {ANSWER_MAX_CHARS} characters.")
    if not isinstance(paths, list) or len(paths) > PATHS_MAX:
        raise ValueError(f"Give at most {PATHS_MAX} paths.")
    allowed = {n.casefold() for n in allowed_names}
    clean = []
    for p in paths:
        if not isinstance(p, list) or not (1 <= len(p) <= PATH_MAX_LEN) or not all(isinstance(n, str) for n in p):
            raise ValueError("Each path is a list of company names.")
        for n in p:
            if n.strip().casefold() not in allowed and n.strip():
                raise ValueError(f"“{n.strip()[:30]}” is not a company on this chart.")
        clean.append([n.strip() for n in p if n.strip()])
    return answer.strip(), [p for p in clean if p]


SECURITY_HEADERS = {
    "Content-Security-Policy": "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
                               "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; "
                               "frame-ancestors 'none'; form-action 'self'",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "no-referrer",
    "X-Frame-Options": "DENY",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Cross-Origin-Resource-Policy": "same-origin",
    "Permissions-Policy": "camera=(), microphone=(), geolocation=(), payment=()",
    "Cache-Control": "no-store",
}

# ---------------------------------------------------------------------------
# G7 release scan
# ---------------------------------------------------------------------------
SECRET_PATTERNS = {
    "openrouter_key": re.compile(r"sk-or-(?:v1-)?[A-Za-z0-9]{20,}"),
    "anthropic_key": re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"),
    "openai_key": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}"),
    "github_token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "aws_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private_key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "key_assignment": re.compile(r"(?i)\b[A-Z0-9_]*(?:API_KEY|SECRET|TOKEN)\s*[=:]\s*['\"]?[A-Za-z0-9_\-]{24,}"),
}
PERSONAL_PATH = re.compile(r"/Users/[A-Za-z0-9_.-]+/|C:\\\\Users\\\\", re.I)
SKIP_DIRS = {".git", ".venv", ".venv-ocr", ".ruff_cache", "node_modules", "__pycache__", ".pytest_cache", "data", "research"}
TEXT_EXT = {".py", ".md", ".txt", ".json", ".jsonl", ".csv", ".toml", ".yml", ".yaml", ".html", ".css", ".js",
            ".sh", ".cfg", ".ini", ""}


def release_scan(root: Path | None = None) -> list:
    root = Path(root or ROOT)
    problems = []
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.relative_to(root).parts) or not p.is_file():
            continue
        if p.name in (".env", ".env.local", "credentials.json", ".netrc"):
            problems.append(f"secret-bearing file present: {p.relative_to(root)}")
            continue
        if p.suffix.lower() not in TEXT_EXT or p.stat().st_size > 5_000_000:
            continue
        txt = p.read_text(errors="ignore")
        if p.name == "guardrails.py":
            continue  # holds the patterns themselves
        for name, rx in SECRET_PATTERNS.items():
            if rx.search(txt):
                problems.append(f"{name} pattern in {p.relative_to(root)}")
        if PERSONAL_PATH.search(txt):
            problems.append(f"personal absolute path in {p.relative_to(root)}")
    return sorted(set(problems))
