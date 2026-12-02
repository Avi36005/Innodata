# amazon/nova-2-lite-v1

- **Maker:** Amazon
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `amazon/nova-2-lite-v1`
- **Total cost for this model:** US$0.0710

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-amazon-nova-2-lite-v1`](../../../runs/kb1__openrouter-amazon-nova-2-lite-v1/) | 21 | 21 | 0 | 0 | 6 | 6 | 0.0083 | yes | `f46a0de437131a8e` |
| Set B (kb2) | [`kb2__openrouter-amazon-nova-2-lite-v1`](../../../runs/kb2__openrouter-amazon-nova-2-lite-v1/) | 36 | 36 | 0 | 0 | 2 | 2 | 0.0102 | yes | `6fa9adb9ef9da615` |
| Set C (kb3) | [`kb3__openrouter-amazon-nova-2-lite-v1`](../../../runs/kb3__openrouter-amazon-nova-2-lite-v1/) | 18 | 18 | 0 | 0 | 3 | 3 | 0.0057 | yes | `7d7de041273eacd1` |
| Set D (kb4) | [`kb4__openrouter-amazon-nova-2-lite-v1`](../../../runs/kb4__openrouter-amazon-nova-2-lite-v1/) | 18 | 18 | 0 | 0 | 0 | 0 | 0.0056 | yes | `6c80412a8989e2f6` |
| Set E (kb5) | [`kb5__openrouter-amazon-nova-2-lite-v1`](../../../runs/kb5__openrouter-amazon-nova-2-lite-v1/) | 24 | 24 | 0 | 0 | 5 | 5 | 0.0070 | yes | `e8968399f5a78127` |
| Controls A (kc1) | [`kc1__openrouter-amazon-nova-2-lite-v1`](../../../runs/kc1__openrouter-amazon-nova-2-lite-v1/) | 6 | 6 | 0 | 0 | 2 | 3 | 0.0017 | yes | `8b3eb31efae25c06` |
| Controls B (kc2) | [`kc2__openrouter-amazon-nova-2-lite-v1`](../../../runs/kc2__openrouter-amazon-nova-2-lite-v1/) | 12 | 12 | 0 | 0 | 2 | 2 | 0.0032 | yes | `a383bc84aa51df9f` |
| Controls C (kc3) | [`kc3__openrouter-amazon-nova-2-lite-v1`](../../../runs/kc3__openrouter-amazon-nova-2-lite-v1/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0019 | yes | `130bb67c506b7f4a` |
| Set X (kx1) | [`kx1__openrouter-amazon-nova-2-lite-v1`](../../../runs/kx1__openrouter-amazon-nova-2-lite-v1/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0275 | yes | `3e6e5755ab723e39` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_nova.log`](../../../paid/openrouter_nova.log)
