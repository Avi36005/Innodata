# deepseek/deepseek-v4.1-flash-1017

- **Maker:** DeepSeek
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `deepseek/deepseek-v4.1-flash-1017`
- **Total cost for this model:** US$0.7048

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kb1__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 21 | 21 | 0 | 3 | 17 | 17 | 0.0415 | yes | `ae21e0a53b8e26ad` |
| Set B (kb2) | [`kb2__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kb2__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 36 | 36 | 0 | 12 | 21 | 21 | 0.1428 | yes | `657ef269f7af12a2` |
| Set C (kb3) | [`kb3__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kb3__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 18 | 18 | 0 | 10 | 6 | 6 | 0.1207 | yes | `d6fca4476d1e4c71` |
| Set D (kb4) | [`kb4__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kb4__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 18 | 18 | 0 | 3 | 15 | 15 | 0.0460 | yes | `7ca562f960f23d62` |
| Set E (kb5) | [`kb5__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kb5__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 24 | 24 | 0 | 4 | 14 | 14 | 0.0738 | yes | `8a0d94ec6821f157` |
| Controls A (kc1) | [`kc1__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kc1__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0017 | yes | `5338ae928ae56903` |
| Controls B (kc2) | [`kc2__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kc2__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 12 | 12 | 0 | 2 | 8 | 8 | 0.0383 | yes | `8ae31c061133372b` |
| Controls C (kc3) | [`kc3__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kc3__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 6 | 6 | 0 | 3 | 3 | 3 | 0.0277 | yes | `5016362a0396e2bb` |
| Set X (kx1) | [`kx1__openrouter-deepseek-deepseek-v4.1-flash-1017`](../../../runs/kx1__openrouter-deepseek-deepseek-v4.1-flash-1017/) | 48 | 48 | 0 | 22 | 0 | 0 | 0.2123 | yes | `dc07ae842fdfbbff` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_extra.log`](../../../paid/openrouter_extra.log)
