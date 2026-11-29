"""Deprecated entry point, kept so old commands still work: delegates to the single remote runner.

All remote runs (OpenRouter, NVIDIA NIM, Google AI Studio) go through `ownership_factory.remote`, which enforces
remote consent (OFACTORY_ALLOW_REMOTE=1), the paid-call switch and spend cap (OFACTORY_ALLOW_PAID=1), the live
model-ID check, the pre-send prompt and image-byte checks, and conservative cost accounting.

    OFACTORY_ALLOW_REMOTE=1 OFACTORY_ALLOW_PAID=1 python -m ownership_factory.remote --provider openrouter \
        --model anthropic/claude-haiku-5.5 --bundle kb1
"""

from __future__ import annotations

import argparse

from .remote import run as remote_run


def run(bundle_id: str, model: str, max_tokens: int, run_id: str | None = None, extra_body: dict | None = None) -> dict:
    if extra_body:
        raise ValueError("extra_body is no longer supported; use ownership_factory.remote")
    return remote_run("openrouter", model, bundle_id, max_tokens=max_tokens, run_id=run_id)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--bundle", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--max-tokens", type=int, default=16000)
    ap.add_argument("--run-id")
    a = ap.parse_args()
    print(run(a.bundle, a.model, a.max_tokens, a.run_id))
