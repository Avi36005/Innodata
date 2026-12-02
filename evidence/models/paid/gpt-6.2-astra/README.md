# gpt-6.2-astra

- **Maker:** OpenAI
- **Tier:** paid
- **Source (where we got it):** OpenAI API direct, paid
- **Where it ran:** OpenAI cloud
- **Exact model ID sent:** `gpt-6.2-astra`
- **Total cost for this model:** US$3.7251

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openai-gpt-6.2-astra`](../../../runs/kb1__openai-gpt-6.2-astra/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.2324 | yes | `6e0eed8dc9427805` |
| Set B (kb2) | [`kb2__openai-gpt-6.2-astra`](../../../runs/kb2__openai-gpt-6.2-astra/) | 36 | 36 | 0 | 0 | 36 | 36 | 0.6990 | yes | `f1643300552caad6` |
| Set C (kb3) | [`kb3__openai-gpt-6.2-astra`](../../../runs/kb3__openai-gpt-6.2-astra/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.3757 | yes | `9d18235813bff717` |
| Set D (kb4) | [`kb4__openai-gpt-6.2-astra`](../../../runs/kb4__openai-gpt-6.2-astra/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.4123 | yes | `218a47f7438b9b7c` |
| Set E (kb5) | [`kb5__openai-gpt-6.2-astra`](../../../runs/kb5__openai-gpt-6.2-astra/) | 24 | 24 | 0 | 0 | 24 | 24 | 0.5237 | yes | `b57dcdc34060be60` |
| Controls A (kc1) | [`kc1__openai-gpt-6.2-astra`](../../../runs/kc1__openai-gpt-6.2-astra/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0489 | yes | `80908d75fd3ef54b` |
| Controls B (kc2) | [`kc2__openai-gpt-6.2-astra`](../../../runs/kc2__openai-gpt-6.2-astra/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.1652 | yes | `79c870597b60d934` |
| Controls C (kc3) | [`kc3__openai-gpt-6.2-astra`](../../../runs/kc3__openai-gpt-6.2-astra/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0899 | yes | `4d67cd9d88a5f199` |
| Set X (kx1) | [`kx1__openai-gpt-6.2-astra`](../../../runs/kx1__openai-gpt-6.2-astra/) | 48 | 48 | 0 | 0 | 0 | 0 | 1.1779 | yes | `93f5a9fd0f0fcd69` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openai.log`](../../../paid/openai.log)
