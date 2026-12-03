# gemma-4-26b-a4b-it

- **Maker:** Google
- **Tier:** free
- **Source (where we got it):** Google AI Studio free tier
- **Where it ran:** Google cloud
- **Exact model ID sent:** `gemma-4-26b-a4b-it`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__google-gemma-4-26b-a4b-it`](../../../runs/kb1__google-gemma-4-26b-a4b-it/) | 21 | 21 | 23 | 3 | 15 | 15 | 0.0000 | yes | `0ecee0fd4e1f08ea` |
| Set B (kb2) | [`kb2__google-gemma-4-26b-a4b-it`](../../../runs/kb2__google-gemma-4-26b-a4b-it/) | 36 | 36 | 74 | 23 | 9 | 9 | 0.0000 | yes | `fb02366560303a83` |
| Set C (kb3) | [`kb3__google-gemma-4-26b-a4b-it`](../../../runs/kb3__google-gemma-4-26b-a4b-it/) | 18 | 18 | 21 | 11 | 4 | 4 | 0.0000 | yes | `1e46d1d602f52cbb` |
| Set D (kb4) | [`kb4__google-gemma-4-26b-a4b-it`](../../../runs/kb4__google-gemma-4-26b-a4b-it/) | 18 | 18 | 27 | 8 | 7 | 7 | 0.0000 | yes | `ce18f2ca81023951` |
| Set E (kb5) | [`kb5__google-gemma-4-26b-a4b-it`](../../../runs/kb5__google-gemma-4-26b-a4b-it/) | 24 | 24 | 39 | 13 | 10 | 10 | 0.0000 | yes | `d8508422522d35ab` |
| Controls A (kc1) | [`kc1__google-gemma-4-26b-a4b-it`](../../../runs/kc1__google-gemma-4-26b-a4b-it/) | 6 | 6 | 11 | 1 | 5 | 5 | 0.0000 | yes | `f3fbccba66c71080` |
| Controls B (kc2) | [`kc2__google-gemma-4-26b-a4b-it`](../../../runs/kc2__google-gemma-4-26b-a4b-it/) | 12 | 12 | 37 | 5 | 4 | 4 | 0.0000 | yes | `6b7e0eb9fc8f60e7` |
| Controls C (kc3) | [`kc3__google-gemma-4-26b-a4b-it`](../../../runs/kc3__google-gemma-4-26b-a4b-it/) | 6 | 6 | 12 | 4 | 2 | 2 | 0.0000 | yes | `f6e5a127e7c30c09` |
| Set X (kx1) | [`kx1__google-gemma-4-26b-a4b-it`](../../../runs/kx1__google-gemma-4-26b-a4b-it/) | 48 | 48 | 87 | 21 | 0 | 0 | 0.0000 | yes | `c19658a572c684e2` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/google_gemma-4-26b-a4b-it.log`](../../../budget_retry/google_gemma-4-26b-a4b-it.log)
