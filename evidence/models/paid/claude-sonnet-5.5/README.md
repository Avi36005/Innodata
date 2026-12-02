# anthropic/claude-sonnet-5.5

- **Maker:** Anthropic
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `anthropic/claude-sonnet-5.5`
- **Total cost for this model:** US$1.5077

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kb1__openrouter-anthropic-claude-sonnet-5.5/) | 21 | 21 | 0 | 0 | 0 | 18 | 0.0960 | yes | `20ec69c0784111da` |
| Set B (kb2) | [`kb2__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kb2__openrouter-anthropic-claude-sonnet-5.5/) | 36 | 36 | 0 | 0 | 0 | 36 | 0.2814 | yes | `421bc5fa56eb6738` |
| Set C (kb3) | [`kb3__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kb3__openrouter-anthropic-claude-sonnet-5.5/) | 18 | 18 | 0 | 0 | 0 | 17 | 0.1696 | yes | `32ec2c8a3404e8c9` |
| Set D (kb4) | [`kb4__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kb4__openrouter-anthropic-claude-sonnet-5.5/) | 18 | 18 | 0 | 0 | 0 | 18 | 0.1518 | yes | `fd64cad519b4d6a1` |
| Set E (kb5) | [`kb5__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kb5__openrouter-anthropic-claude-sonnet-5.5/) | 24 | 24 | 0 | 0 | 0 | 23 | 0.2269 | yes | `374c06d62d169bdf` |
| Controls A (kc1) | [`kc1__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kc1__openrouter-anthropic-claude-sonnet-5.5/) | 6 | 6 | 0 | 0 | 0 | 6 | 0.0214 | yes | `65e9e171017bbbaa` |
| Controls B (kc2) | [`kc2__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kc2__openrouter-anthropic-claude-sonnet-5.5/) | 12 | 12 | 0 | 0 | 0 | 12 | 0.0705 | yes | `bd13debafcdb7b63` |
| Controls C (kc3) | [`kc3__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kc3__openrouter-anthropic-claude-sonnet-5.5/) | 6 | 6 | 0 | 0 | 0 | 6 | 0.0484 | yes | `5c1ffe0dced41b47` |
| Set X (kx1) | [`kx1__openrouter-anthropic-claude-sonnet-5.5`](../../../runs/kx1__openrouter-anthropic-claude-sonnet-5.5/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.4417 | yes | `278f8cc41967d21e` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter.log`](../../../paid/openrouter.log)
