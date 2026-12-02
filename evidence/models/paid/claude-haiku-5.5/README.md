# anthropic/claude-haiku-5.5

- **Maker:** Anthropic
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `anthropic/claude-haiku-5.5`
- **Total cost for this model:** US$0.0925

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kb1__openrouter-anthropic-claude-haiku-5.5/) | 21 | 21 | 0 | 0 | 11 | 17 | 0.0057 | yes | `ac76906714fed6df` |
| Set B (kb2) | [`kb2__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kb2__openrouter-anthropic-claude-haiku-5.5/) | 36 | 36 | 0 | 0 | 16 | 35 | 0.0184 | yes | `99e50ca7b74766ac` |
| Set C (kb3) | [`kb3__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kb3__openrouter-anthropic-claude-haiku-5.5/) | 18 | 18 | 0 | 0 | 4 | 17 | 0.0110 | yes | `522a41639413a1ac` |
| Set D (kb4) | [`kb4__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kb4__openrouter-anthropic-claude-haiku-5.5/) | 18 | 18 | 0 | 0 | 4 | 18 | 0.0091 | yes | `b12bc42ca9ff88f5` |
| Set E (kb5) | [`kb5__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kb5__openrouter-anthropic-claude-haiku-5.5/) | 24 | 24 | 0 | 0 | 12 | 24 | 0.0138 | yes | `7b8f75f5cb72b899` |
| Controls A (kc1) | [`kc1__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kc1__openrouter-anthropic-claude-haiku-5.5/) | 6 | 6 | 0 | 0 | 3 | 6 | 0.0012 | yes | `932a048c81c8f530` |
| Controls B (kc2) | [`kc2__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kc2__openrouter-anthropic-claude-haiku-5.5/) | 12 | 12 | 0 | 0 | 7 | 12 | 0.0044 | yes | `1625f79bdd41b5c3` |
| Controls C (kc3) | [`kc3__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kc3__openrouter-anthropic-claude-haiku-5.5/) | 6 | 6 | 0 | 0 | 1 | 6 | 0.0032 | yes | `c0c0c92b95c4375a` |
| Set X (kx1) | [`kx1__openrouter-anthropic-claude-haiku-5.5`](../../../runs/kx1__openrouter-anthropic-claude-haiku-5.5/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0258 | yes | `1bce085a12e4873c` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter.log`](../../../paid/openrouter.log)
