# tencent/hy4-flash

- **Maker:** Tencent
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `tencent/hy4-flash`
- **Total cost for this model:** US$0.2026

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-tencent-hy4-flash`](../../../runs/kb1__openrouter-tencent-hy4-flash/) | 21 | 21 | 0 | 1 | 18 | 18 | 0.0154 | yes | `999a8a22964b4ae4` |
| Set B (kb2) | [`kb2__openrouter-tencent-hy4-flash`](../../../runs/kb2__openrouter-tencent-hy4-flash/) | 36 | 36 | 0 | 2 | 28 | 28 | 0.0466 | yes | `ec6f97a462eb0f09` |
| Set C (kb3) | [`kb3__openrouter-tencent-hy4-flash`](../../../runs/kb3__openrouter-tencent-hy4-flash/) | 18 | 18 | 0 | 1 | 15 | 15 | 0.0257 | yes | `aa019c5073c94689` |
| Set D (kb4) | [`kb4__openrouter-tencent-hy4-flash`](../../../runs/kb4__openrouter-tencent-hy4-flash/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0128 | yes | `00d6c791c9b7b239` |
| Set E (kb5) | [`kb5__openrouter-tencent-hy4-flash`](../../../runs/kb5__openrouter-tencent-hy4-flash/) | 24 | 24 | 0 | 0 | 17 | 17 | 0.0193 | yes | `c83dfa04b2a820c9` |
| Controls A (kc1) | [`kc1__openrouter-tencent-hy4-flash`](../../../runs/kc1__openrouter-tencent-hy4-flash/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0008 | yes | `0b94bd1de61b8a9f` |
| Controls B (kc2) | [`kc2__openrouter-tencent-hy4-flash`](../../../runs/kc2__openrouter-tencent-hy4-flash/) | 12 | 12 | 0 | 0 | 11 | 11 | 0.0076 | yes | `9586de6e1bc40a47` |
| Controls C (kc3) | [`kc3__openrouter-tencent-hy4-flash`](../../../runs/kc3__openrouter-tencent-hy4-flash/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0055 | yes | `d101a8823953b9af` |
| Set X (kx1) | [`kx1__openrouter-tencent-hy4-flash`](../../../runs/kx1__openrouter-tencent-hy4-flash/) | 48 | 48 | 0 | 4 | 0 | 0 | 0.0689 | yes | `7d234b839a60bfe1` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_extra.log`](../../../paid/openrouter_extra.log)
