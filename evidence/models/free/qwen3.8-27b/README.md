# qwen/qwen3.8-27b

- **Maker:** Alibaba (Qwen)
- **Tier:** free
- **Source (where we got it):** Groq free tier (console.groq.com), team accounts 1 and 2
- **Where it ran:** Groq cloud
- **Exact model ID sent:** `qwen/qwen3.8-27b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__groq-qwen-qwen3.8-27b`](../../../runs/kb1__groq-qwen-qwen3.8-27b/) | 21 | 21 | 38 | 0 | 10 | 10 | 0.0000 | yes | `6cb3f643f497c07a` |
| Set B (kb2) | [`kb2__groq-qwen-qwen3.8-27b`](../../../runs/kb2__groq-qwen-qwen3.8-27b/) | 36 | 36 | 56 | 0 | 8 | 11 | 0.0000 | yes | `300e5790d00e00c8` |
| Set C (kb3) | [`kb3__groq-qwen-qwen3.8-27b`](../../../runs/kb3__groq-qwen-qwen3.8-27b/) | 18 | 18 | 43 | 0 | 3 | 6 | 0.0000 | yes | `bf67d8c14e1632ae` |
| Set D (kb4) | [`kb4__groq-qwen-qwen3.8-27b`](../../../runs/kb4__groq-qwen-qwen3.8-27b/) | 18 | 18 | 48 | 0 | 4 | 4 | 0.0000 | yes | `56253c167e9cd318` |
| Set E (kb5) | [`kb5__groq-qwen-qwen3.8-27b`](../../../runs/kb5__groq-qwen-qwen3.8-27b/) | 24 | 24 | 23 | 0 | 8 | 10 | 0.0000 | yes | `2fd550399aec25c5` |
| Controls A (kc1) | [`kc1__groq-qwen-qwen3.8-27b`](../../../runs/kc1__groq-qwen-qwen3.8-27b/) | 6 | 6 | 2 | 0 | 3 | 3 | 0.0000 | yes | `de1d2bd142beab27` |
| Controls B (kc2) | [`kc2__groq-qwen-qwen3.8-27b`](../../../runs/kc2__groq-qwen-qwen3.8-27b/) | 12 | 12 | 14 | 0 | 2 | 4 | 0.0000 | yes | `23818f286f713ab8` |
| Controls C (kc3) | [`kc3__groq-qwen-qwen3.8-27b`](../../../runs/kc3__groq-qwen-qwen3.8-27b/) | 6 | 6 | 6 | 0 | 0 | 2 | 0.0000 | yes | `fae5f648cff5e5a7` |
| Set X (kx1) | [`kx1__groq-qwen-qwen3.8-27b`](../../../runs/kx1__groq-qwen-qwen3.8-27b/) | 48 | 48 | 57 | 0 | 0 | 0 | 0.0000 | yes | `4b68cb03a732b793` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`logs/groq/groq_acct1.log`](../../../logs/groq/groq_acct1.log)
- [`logs/groq/groq_acct2.log`](../../../logs/groq/groq_acct2.log)
