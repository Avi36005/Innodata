# gemma-4-31b-it

- **Maker:** Google
- **Tier:** free
- **Source (where we got it):** Google AI Studio free tier
- **Where it ran:** Google cloud
- **Exact model ID sent:** `gemma-4-31b-it`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__google-gemma-4-31b-it`](../../../runs/kb1__google-gemma-4-31b-it/) | 21 | 15 | 68 | 0 | 12 | 12 | 0.0000 | yes | `5443822d8006cf57` |
| Set B (kb2) | [`kb2__google-gemma-4-31b-it`](../../../runs/kb2__google-gemma-4-31b-it/) | 36 | 32 | 110 | 3 | 17 | 17 | 0.0000 | yes | `d6a0880a643758d7` |
| Set C (kb3) | [`kb3__google-gemma-4-31b-it`](../../../runs/kb3__google-gemma-4-31b-it/) | 18 | 13 | 67 | 2 | 6 | 6 | 0.0000 | yes | `8f54dcf5f943ac13` |
| Set D (kb4) | [`kb4__google-gemma-4-31b-it`](../../../runs/kb4__google-gemma-4-31b-it/) | 18 | 18 | 51 | 0 | 8 | 8 | 0.0000 | yes | `0aa29a8ec95385f7` |
| Set E (kb5) | [`kb5__google-gemma-4-31b-it`](../../../runs/kb5__google-gemma-4-31b-it/) | 24 | 21 | 64 | 1 | 12 | 12 | 0.0000 | yes | `ae54541cdb0092f7` |
| Controls A (kc1) | [`kc1__google-gemma-4-31b-it`](../../../runs/kc1__google-gemma-4-31b-it/) | 6 | 5 | 18 | 0 | 5 | 5 | 0.0000 | yes | `1f122171279ef00d` |
| Controls B (kc2) | [`kc2__google-gemma-4-31b-it`](../../../runs/kc2__google-gemma-4-31b-it/) | 12 | 12 | 19 | 1 | 8 | 8 | 0.0000 | yes | `b4fa3be2b7f58d68` |
| Controls C (kc3) | [`kc3__google-gemma-4-31b-it`](../../../runs/kc3__google-gemma-4-31b-it/) | 6 | 4 | 15 | 0 | 0 | 1 | 0.0000 | yes | `3f4d159ca11ed1b2` |
| Set X (kx1) | [`kx1__google-gemma-4-31b-it`](../../../runs/kx1__google-gemma-4-31b-it/) | 48 | 17 | 105 | 1 | 0 | 0 | 0.0000 | yes | `35eee948cbc2dd53` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/google_gemma-4-31b-it.log`](../../../budget_retry/google_gemma-4-31b-it.log)
