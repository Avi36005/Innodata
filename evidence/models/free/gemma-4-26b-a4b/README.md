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
| Set E (kb5) | [`kb5__google-gemma-4-26b-a4b-it`](../../../runs/kb5__google-gemma-4-26b-a4b-it/) | 24 | 22 | 35 | 11 | 0 | 8 | 0.0000 | yes | `89946b682a7c1064` |
| Controls A (kc1) | [`kc1__google-gemma-4-26b-a4b-it`](../../../runs/kc1__google-gemma-4-26b-a4b-it/) | 6 | 4 | 10 | 0 | 0 | 4 | 0.0000 | yes | `44d8e7f3e5bbb0ae` |
| Controls B (kc2) | [`kc2__google-gemma-4-26b-a4b-it`](../../../runs/kc2__google-gemma-4-26b-a4b-it/) | 12 | 4 | 27 | 3 | 0 | 0 | 0.0000 | yes | `fad47bfd0004ffde` |
| Controls C (kc3) | [`kc3__google-gemma-4-26b-a4b-it`](../../../runs/kc3__google-gemma-4-26b-a4b-it/) | 6 | 2 | 12 | 2 | 0 | 0 | 0.0000 | yes | `1cd0627c509de762` |
| Set X (kx1) | [`kx1__google-gemma-4-26b-a4b-it`](../../../runs/kx1__google-gemma-4-26b-a4b-it/) | 48 | 31 | 77 | 13 | 0 | 0 | 0.0000 | yes | `a72987d6c17b01b1` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/google_gemma-4-26b-a4b-it.log`](../../../budget_retry/google_gemma-4-26b-a4b-it.log)
