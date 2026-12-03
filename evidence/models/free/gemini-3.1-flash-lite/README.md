# gemini-3.1-flash-lite

- **Maker:** Google
- **Tier:** free
- **Source (where we got it):** Google AI Studio free tier
- **Where it ran:** Google cloud
- **Exact model ID sent:** `gemini-3.1-flash-lite`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__google-gemini-3.1-flash-lite`](../../../runs/kb1__google-gemini-3.1-flash-lite/) | 21 | 21 | 0 | 0 | 13 | 13 | 0.0000 | yes | `98048ac3234ec591` |
| Set B (kb2) | [`kb2__google-gemini-3.1-flash-lite`](../../../runs/kb2__google-gemini-3.1-flash-lite/) | 36 | 36 | 1 | 0 | 6 | 6 | 0.0000 | yes | `0f005ad4e3f76572` |
| Set C (kb3) | [`kb3__google-gemini-3.1-flash-lite`](../../../runs/kb3__google-gemini-3.1-flash-lite/) | 18 | 18 | 1 | 0 | 4 | 4 | 0.0000 | yes | `d1f710192632fad6` |
| Set D (kb4) | [`kb4__google-gemini-3.1-flash-lite`](../../../runs/kb4__google-gemini-3.1-flash-lite/) | 18 | 18 | 0 | 0 | 8 | 8 | 0.0000 | yes | `9dee59943ac92488` |
| Set E (kb5) | [`kb5__google-gemini-3.1-flash-lite`](../../../runs/kb5__google-gemini-3.1-flash-lite/) | 24 | 24 | 0 | 0 | 6 | 6 | 0.0000 | yes | `06ac95c376d1eaa5` |
| Controls A (kc1) | [`kc1__google-gemini-3.1-flash-lite`](../../../runs/kc1__google-gemini-3.1-flash-lite/) | 6 | 6 | 0 | 0 | 4 | 4 | 0.0000 | yes | `9999354d2eff11c1` |
| Controls B (kc2) | [`kc2__google-gemini-3.1-flash-lite`](../../../runs/kc2__google-gemini-3.1-flash-lite/) | 12 | 12 | 0 | 0 | 3 | 3 | 0.0000 | yes | `a83b7a402d818d98` |
| Controls C (kc3) | [`kc3__google-gemini-3.1-flash-lite`](../../../runs/kc3__google-gemini-3.1-flash-lite/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `00d3e7e39b01916e` |
| Set X (kx1) | [`kx1__google-gemini-3.1-flash-lite`](../../../runs/kx1__google-gemini-3.1-flash-lite/) | 48 | 48 | 1 | 0 | 0 | 0 | 0.0000 | yes | `398d26f2bd111450` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/free_more_gemini-3.1-flash-lite.log`](../../../budget_retry/free_more_gemini-3.1-flash-lite.log)
