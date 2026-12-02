# google/gemini-4-hydrogen

- **Maker:** Google
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `google/gemini-4-hydrogen`
- **Total cost for this model:** US$2.0429

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-google-gemini-4-hydrogen`](../../../runs/kb1__openrouter-google-gemini-4-hydrogen/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.1092 | yes | `6d5dc1dac09a599b` |
| Set B (kb2) | [`kb2__openrouter-google-gemini-4-hydrogen`](../../../runs/kb2__openrouter-google-gemini-4-hydrogen/) | 36 | 36 | 0 | 0 | 35 | 35 | 0.3643 | yes | `f80b302e8f9eedb4` |
| Set C (kb3) | [`kb3__openrouter-google-gemini-4-hydrogen`](../../../runs/kb3__openrouter-google-gemini-4-hydrogen/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.1932 | yes | `cdbc6cac71c8ac54` |
| Set D (kb4) | [`kb4__openrouter-google-gemini-4-hydrogen`](../../../runs/kb4__openrouter-google-gemini-4-hydrogen/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.1398 | yes | `49308bf467731ced` |
| Set E (kb5) | [`kb5__openrouter-google-gemini-4-hydrogen`](../../../runs/kb5__openrouter-google-gemini-4-hydrogen/) | 24 | 24 | 0 | 1 | 22 | 22 | 0.4842 | yes | `17822dcc8d5ff81f` |
| Controls A (kc1) | [`kc1__openrouter-google-gemini-4-hydrogen`](../../../runs/kc1__openrouter-google-gemini-4-hydrogen/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0379 | yes | `f7f7b5ca35901757` |
| Controls B (kc2) | [`kc2__openrouter-google-gemini-4-hydrogen`](../../../runs/kc2__openrouter-google-gemini-4-hydrogen/) | 12 | 12 | 0 | 0 | 11 | 11 | 0.0728 | yes | `d355d338696af58d` |
| Controls C (kc3) | [`kc3__openrouter-google-gemini-4-hydrogen`](../../../runs/kc3__openrouter-google-gemini-4-hydrogen/) | 6 | 6 | 0 | 0 | 5 | 5 | 0.0476 | yes | `b73df640c2997e19` |
| Set X (kx1) | [`kx1__openrouter-google-gemini-4-hydrogen`](../../../runs/kx1__openrouter-google-gemini-4-hydrogen/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.5939 | yes | `591be35fb4186ae7` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_extra.log`](../../../paid/openrouter_extra.log)
