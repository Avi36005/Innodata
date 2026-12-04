# gpt-6.2-sol

- **Maker:** OpenAI
- **Tier:** paid
- **Source (where we got it):** OpenAI API direct, paid
- **Where it ran:** OpenAI cloud
- **Exact model ID sent:** `gpt-6.2-sol`
- **Total cost for this model:** US$4.6386

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openai-gpt-6.2-sol`](../../../runs/kb1__openai-gpt-6.2-sol/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0572 | yes | `9348596ae94fc8b3` |
| Set B (kb2) | [`kb2__openai-gpt-6.2-sol`](../../../runs/kb2__openai-gpt-6.2-sol/) | 36 | 36 | 0 | 0 | 36 | 36 | 0.1758 | yes | `8d29e9b734509d7a` |
| Set C (kb3) | [`kb3__openai-gpt-6.2-sol`](../../../runs/kb3__openai-gpt-6.2-sol/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0942 | yes | `5401c86617b0f3c5` |
| Set D (kb4) | [`kb4__openai-gpt-6.2-sol`](../../../runs/kb4__openai-gpt-6.2-sol/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.1027 | yes | `7acf385a72c46a82` |
| Set E (kb5) | [`kb5__openai-gpt-6.2-sol`](../../../runs/kb5__openai-gpt-6.2-sol/) | 24 | 24 | 0 | 0 | 24 | 24 | 0.1311 | yes | `d5f68c7cb2f8bd94` |
| Controls A (kc1) | [`kc1__openai-gpt-6.2-sol`](../../../runs/kc1__openai-gpt-6.2-sol/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0130 | yes | `f7e6dcc04b667f25` |
| Controls B (kc2) | [`kc2__openai-gpt-6.2-sol`](../../../runs/kc2__openai-gpt-6.2-sol/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0415 | yes | `a80fc01042b4821b` |
| Controls C (kc3) | [`kc3__openai-gpt-6.2-sol`](../../../runs/kc3__openai-gpt-6.2-sol/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0226 | yes | `327e02a2763c123b` |
| Set X (kx1) | [`kx1__openai-gpt-6.2-sol`](../../../runs/kx1__openai-gpt-6.2-sol/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.3067 | yes | `70b6c29f3082dadf` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openai-gpt-6.2-sol__rep2`](../../../runs/kb1__openai-gpt-6.2-sol__rep2/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0575 | yes | `225116a3793e2f03` |
| Set B (kb2) | [`kb2__openai-gpt-6.2-sol__rep2`](../../../runs/kb2__openai-gpt-6.2-sol__rep2/) | 36 | 36 | 0 | 0 | 36 | 36 | 0.1754 | yes | `5cc533fec2e05a9a` |
| Set C (kb3) | [`kb3__openai-gpt-6.2-sol__rep2`](../../../runs/kb3__openai-gpt-6.2-sol__rep2/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0936 | yes | `60b198bb1708b9ea` |
| Set D (kb4) | [`kb4__openai-gpt-6.2-sol__rep2`](../../../runs/kb4__openai-gpt-6.2-sol__rep2/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.1025 | yes | `2bc6c65ed9b0a01b` |
| Set E (kb5) | [`kb5__openai-gpt-6.2-sol__rep2`](../../../runs/kb5__openai-gpt-6.2-sol__rep2/) | 24 | 24 | 0 | 0 | 24 | 24 | 0.1309 | yes | `8aaff5f66c94f3eb` |
| Controls A (kc1) | [`kc1__openai-gpt-6.2-sol__rep2`](../../../runs/kc1__openai-gpt-6.2-sol__rep2/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0123 | yes | `0155f192a7688047` |
| Controls B (kc2) | [`kc2__openai-gpt-6.2-sol__rep2`](../../../runs/kc2__openai-gpt-6.2-sol__rep2/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0411 | yes | `7df661e130fd44fa` |
| Controls C (kc3) | [`kc3__openai-gpt-6.2-sol__rep2`](../../../runs/kc3__openai-gpt-6.2-sol__rep2/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0228 | yes | `78d04e6e52e8928f` |

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`openai-sol-scale-v1`](../../../scale_runs/openai-sol-scale-v1/) | 150 | 150 | 0 | 0 | 150 | 0 | 0.4591 | yes | `e8a5882b43cd460c` |
| v2-L1 | [`openai-sol-scale-v2-L1`](../../../scale_runs/openai-sol-scale-v2-L1/) | 150 | 150 | 0 | 0 | 150 | 0 | 0.7777 | yes | `f9dc6761cdd99507` |
| v2-L2 | [`openai-sol-scale-v2-L2`](../../../scale_runs/openai-sol-scale-v2-L2/) | 150 | 150 | 0 | 0 | 150 | 0 | 0.8852 | yes | `4ea59d1f53dfc824` |
| v3-L3 | [`openai-sol-scale-v3-L3`](../../../scale_runs/openai-sol-scale-v3-L3/) | 135 | 135 | 1 | 0 | 135 | 0 | 0.9359 | yes | `cbd5919e9347846c` |

## Probes and rejected requests (not scored)

- [`paid/rejected_temperature0/kb1__openai-gpt-6.2-sol`](../../../paid/rejected_temperature0/kb1__openai-gpt-6.2-sol/)
- [`paid/smoke_default_effort/kb1__openai-gpt-6.2-sol`](../../../paid/smoke_default_effort/kb1__openai-gpt-6.2-sol/)

## Logs

- [`paid/openai.log`](../../../paid/openai.log)
- [`paid/openai_repeat.log`](../../../paid/openai_repeat.log)
- [`paid/openai_scale.log`](../../../paid/openai_scale.log)
