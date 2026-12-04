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
| Set A (kb1) | [`kb1__google-gemma-4-31b-it`](../../../runs/kb1__google-gemma-4-31b-it/) | 21 | 21 | 79 | 0 | 18 | 18 | 0.0000 | yes | `d19f584f857bb0d0` |
| Set B (kb2) | [`kb2__google-gemma-4-31b-it`](../../../runs/kb2__google-gemma-4-31b-it/) | 36 | 36 | 123 | 3 | 19 | 19 | 0.0000 | yes | `a3870835bd484e4d` |
| Set C (kb3) | [`kb3__google-gemma-4-31b-it`](../../../runs/kb3__google-gemma-4-31b-it/) | 18 | 18 | 77 | 2 | 7 | 7 | 0.0000 | yes | `d5b53c0357d79711` |
| Set D (kb4) | [`kb4__google-gemma-4-31b-it`](../../../runs/kb4__google-gemma-4-31b-it/) | 18 | 18 | 51 | 0 | 8 | 8 | 0.0000 | yes | `0aa29a8ec95385f7` |
| Set E (kb5) | [`kb5__google-gemma-4-31b-it`](../../../runs/kb5__google-gemma-4-31b-it/) | 24 | 24 | 69 | 1 | 14 | 14 | 0.0000 | yes | `7dad8d9494e70d54` |
| Controls A (kc1) | [`kc1__google-gemma-4-31b-it`](../../../runs/kc1__google-gemma-4-31b-it/) | 6 | 6 | 18 | 0 | 6 | 6 | 0.0000 | yes | `18ddbed58146b3a8` |
| Controls B (kc2) | [`kc2__google-gemma-4-31b-it`](../../../runs/kc2__google-gemma-4-31b-it/) | 12 | 12 | 19 | 1 | 8 | 8 | 0.0000 | yes | `b4fa3be2b7f58d68` |
| Controls C (kc3) | [`kc3__google-gemma-4-31b-it`](../../../runs/kc3__google-gemma-4-31b-it/) | 6 | 6 | 21 | 0 | 3 | 3 | 0.0000 | yes | `18672286f3419abe` |
| Set X (kx1) | [`kx1__google-gemma-4-31b-it`](../../../runs/kx1__google-gemma-4-31b-it/) | 48 | 48 | 210 | 6 | 0 | 0 | 0.0000 | yes | `599770b589aab869` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/google_gemma-4-31b-it.log`](../../../budget_retry/google_gemma-4-31b-it.log)
