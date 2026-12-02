# qwen/qwen4-max

- **Maker:** Alibaba (Qwen)
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `qwen/qwen4-max`
- **Total cost for this model:** US$0.9892

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-qwen-qwen4-max`](../../../runs/kb1__openrouter-qwen-qwen4-max/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0634 | yes | `4f9e68061da97e92` |
| Set B (kb2) | [`kb2__openrouter-qwen-qwen4-max`](../../../runs/kb2__openrouter-qwen-qwen4-max/) | 36 | 36 | 0 | 0 | 34 | 34 | 0.2076 | yes | `9ba875f4d192f78b` |
| Set C (kb3) | [`kb3__openrouter-qwen-qwen4-max`](../../../runs/kb3__openrouter-qwen-qwen4-max/) | 18 | 18 | 0 | 0 | 17 | 17 | 0.1190 | yes | `178afd8d493b3d25` |
| Set D (kb4) | [`kb4__openrouter-qwen-qwen4-max`](../../../runs/kb4__openrouter-qwen-qwen4-max/) | 18 | 18 | 0 | 0 | 17 | 17 | 0.0820 | yes | `0ef650db90031023` |
| Set E (kb5) | [`kb5__openrouter-qwen-qwen4-max`](../../../runs/kb5__openrouter-qwen-qwen4-max/) | 24 | 24 | 0 | 0 | 22 | 22 | 0.1335 | yes | `bcc51ed10cc60b98` |
| Controls A (kc1) | [`kc1__openrouter-qwen-qwen4-max`](../../../runs/kc1__openrouter-qwen-qwen4-max/) | 6 | 6 | 0 | 0 | 5 | 6 | 0.0117 | yes | `b01f75b6c6661012` |
| Controls B (kc2) | [`kc2__openrouter-qwen-qwen4-max`](../../../runs/kc2__openrouter-qwen-qwen4-max/) | 12 | 12 | 0 | 0 | 11 | 12 | 0.0449 | yes | `96fd62e129e0a0a6` |
| Controls C (kc3) | [`kc3__openrouter-qwen-qwen4-max`](../../../runs/kc3__openrouter-qwen-qwen4-max/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0286 | yes | `9ffd9682c0c0502b` |
| Set X (kx1) | [`kx1__openrouter-qwen-qwen4-max`](../../../runs/kx1__openrouter-qwen-qwen4-max/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.2985 | yes | `e1eea0a24cea7ae1` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_extra.log`](../../../paid/openrouter_extra.log)
