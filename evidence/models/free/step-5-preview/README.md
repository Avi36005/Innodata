# stepfun-ai/step-5-preview

- **Maker:** StepFun
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `stepfun-ai/step-5-preview`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-stepfun-ai-step-5-preview`](../../../runs/kb1__nvidia-stepfun-ai-step-5-preview/) | 21 | 21 | 0 | 2 | 13 | 13 | 0.0000 | yes | `ec6e220204ad2c0e` |
| Set B (kb2) | [`kb2__nvidia-stepfun-ai-step-5-preview`](../../../runs/kb2__nvidia-stepfun-ai-step-5-preview/) | 36 | 36 | 0 | 10 | 10 | 10 | 0.0000 | yes | `36b844bfdfe5a78a` |
| Set C (kb3) | [`kb3__nvidia-stepfun-ai-step-5-preview`](../../../runs/kb3__nvidia-stepfun-ai-step-5-preview/) | 18 | 18 | 0 | 5 | 8 | 8 | 0.0000 | yes | `b073200076b983f4` |
| Set D (kb4) | [`kb4__nvidia-stepfun-ai-step-5-preview`](../../../runs/kb4__nvidia-stepfun-ai-step-5-preview/) | 18 | 18 | 0 | 3 | 10 | 10 | 0.0000 | yes | `bdf552b9f0b86037` |
| Set E (kb5) | [`kb5__nvidia-stepfun-ai-step-5-preview`](../../../runs/kb5__nvidia-stepfun-ai-step-5-preview/) | 24 | 24 | 0 | 2 | 10 | 10 | 0.0000 | yes | `475a336734f7f5be` |
| Controls A (kc1) | [`kc1__nvidia-stepfun-ai-step-5-preview`](../../../runs/kc1__nvidia-stepfun-ai-step-5-preview/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0000 | yes | `e997da5b52be6fbc` |
| Controls B (kc2) | [`kc2__nvidia-stepfun-ai-step-5-preview`](../../../runs/kc2__nvidia-stepfun-ai-step-5-preview/) | 12 | 12 | 0 | 2 | 6 | 6 | 0.0000 | yes | `28524ab9d7e1d921` |
| Controls C (kc3) | [`kc3__nvidia-stepfun-ai-step-5-preview`](../../../runs/kc3__nvidia-stepfun-ai-step-5-preview/) | 6 | 6 | 0 | 1 | 3 | 3 | 0.0000 | yes | `c654f2d8a4479dd1` |
| Set X (kx1) | [`kx1__nvidia-stepfun-ai-step-5-preview`](../../../runs/kx1__nvidia-stepfun-ai-step-5-preview/) | 48 | 48 | 0 | 22 | 0 | 0 | 0.0000 | yes | `8bf8134dc32de7bb` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kb1__nvidia-stepfun-ai-step-5-preview__budget32k/) | 21 | 2 | 0 | 0 | 0 | 0 | 0.0000 | yes | `38491b04572a93db` |
| Set B (kb2) | [`kb2__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kb2__nvidia-stepfun-ai-step-5-preview__budget32k/) | 36 | 10 | 0 | 1 | 2 | 2 | 0.0000 | yes | `c53f27c722b45315` |
| Set C (kb3) | [`kb3__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kb3__nvidia-stepfun-ai-step-5-preview__budget32k/) | 18 | 5 | 0 | 0 | 0 | 0 | 0.0000 | yes | `fabb38cc7a5cb817` |
| Set D (kb4) | [`kb4__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kb4__nvidia-stepfun-ai-step-5-preview__budget32k/) | 18 | 3 | 0 | 0 | 1 | 1 | 0.0000 | yes | `c040d1c36a5c16cd` |
| Set E (kb5) | [`kb5__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kb5__nvidia-stepfun-ai-step-5-preview__budget32k/) | 24 | 2 | 0 | 0 | 0 | 0 | 0.0000 | yes | `4bbad5b1fa091b66` |
| Controls B (kc2) | [`kc2__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kc2__nvidia-stepfun-ai-step-5-preview__budget32k/) | 12 | 2 | 0 | 0 | 0 | 0 | 0.0000 | yes | `a27a86481615ceda` |
| Controls C (kc3) | [`kc3__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kc3__nvidia-stepfun-ai-step-5-preview__budget32k/) | 6 | 1 | 0 | 0 | 0 | 0 | 0.0000 | yes | `e842c01a82a87102` |
| Set X (kx1) | [`kx1__nvidia-stepfun-ai-step-5-preview__budget32k`](../../../runs/kx1__nvidia-stepfun-ai-step-5-preview__budget32k/) | 48 | 22 | 0 | 2 | 0 | 0 | 0.0000 | yes | `655ad27a409e753d` |

## Logs

- [`budget_retry/NVIDIA_API_KEY_2.log`](../../../budget_retry/NVIDIA_API_KEY_2.log)
- [`budget_retry/NVIDIA_API_KEY_2_scale.log`](../../../budget_retry/NVIDIA_API_KEY_2_scale.log)
- [`remote/logs/all_stepfun-ai_step-5-preview.log`](../../../remote/logs/all_stepfun-ai_step-5-preview.log)
- [`remote/logs/extra_stepfun-ai_step-5-preview.log`](../../../remote/logs/extra_stepfun-ai_step-5-preview.log)
- [`remote/logs/stepfun-ai_step-5-preview.log`](../../../remote/logs/stepfun-ai_step-5-preview.log)
