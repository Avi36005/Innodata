# gpt-6-luna

- **Maker:** OpenAI
- **Tier:** paid
- **Source (where we got it):** OpenAI API direct, paid
- **Where it ran:** OpenAI cloud
- **Exact model ID sent:** `gpt-6-luna`
- **Total cost for this model:** US$0.2594

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openai-gpt-6-luna`](../../../runs/kb1__openai-gpt-6-luna/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0043 | yes | `b7451c4c1f9b77ca` |
| Set B (kb2) | [`kb2__openai-gpt-6-luna`](../../../runs/kb2__openai-gpt-6-luna/) | 36 | 36 | 0 | 0 | 33 | 33 | 0.0172 | yes | `9205ea3be1ac9459` |
| Set C (kb3) | [`kb3__openai-gpt-6-luna`](../../../runs/kb3__openai-gpt-6-luna/) | 18 | 18 | 0 | 0 | 16 | 16 | 0.0106 | yes | `d66ba4bc850c5b8c` |
| Set D (kb4) | [`kb4__openai-gpt-6-luna`](../../../runs/kb4__openai-gpt-6-luna/) | 18 | 18 | 0 | 0 | 16 | 16 | 0.0075 | yes | `529161f161c51ee9` |
| Set E (kb5) | [`kb5__openai-gpt-6-luna`](../../../runs/kb5__openai-gpt-6-luna/) | 24 | 24 | 0 | 0 | 22 | 22 | 0.0134 | yes | `47e2d41d9601a511` |
| Controls A (kc1) | [`kc1__openai-gpt-6-luna`](../../../runs/kc1__openai-gpt-6-luna/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0008 | yes | `2c03a7033d9101cf` |
| Controls B (kc2) | [`kc2__openai-gpt-6-luna`](../../../runs/kc2__openai-gpt-6-luna/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0036 | yes | `d66dbc9405d3d951` |
| Controls C (kc3) | [`kc3__openai-gpt-6-luna`](../../../runs/kc3__openai-gpt-6-luna/) | 6 | 6 | 0 | 0 | 5 | 5 | 0.0022 | yes | `307164d3038208e1` |
| Set X (kx1) | [`kx1__openai-gpt-6-luna`](../../../runs/kx1__openai-gpt-6-luna/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0276 | yes | `637696b1a6334978` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openai-gpt-6-luna__rep2`](../../../runs/kb1__openai-gpt-6-luna__rep2/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0040 | yes | `8f588d55dd4a8114` |
| Set A (kb1) | [`kb1__openai-gpt-6-luna__rep3`](../../../runs/kb1__openai-gpt-6-luna__rep3/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0041 | yes | `ece2c72b3b00ab16` |
| Set B (kb2) | [`kb2__openai-gpt-6-luna__rep2`](../../../runs/kb2__openai-gpt-6-luna__rep2/) | 36 | 36 | 0 | 0 | 35 | 35 | 0.0167 | yes | `6300ab4234dca760` |
| Set B (kb2) | [`kb2__openai-gpt-6-luna__rep3`](../../../runs/kb2__openai-gpt-6-luna__rep3/) | 36 | 36 | 0 | 0 | 35 | 35 | 0.0186 | yes | `79a9fcfa29c6c81a` |
| Set C (kb3) | [`kb3__openai-gpt-6-luna__rep2`](../../../runs/kb3__openai-gpt-6-luna__rep2/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0092 | yes | `74690ca268f89814` |
| Set C (kb3) | [`kb3__openai-gpt-6-luna__rep3`](../../../runs/kb3__openai-gpt-6-luna__rep3/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0096 | yes | `33a66e50298f5063` |
| Set D (kb4) | [`kb4__openai-gpt-6-luna__rep2`](../../../runs/kb4__openai-gpt-6-luna__rep2/) | 18 | 18 | 0 | 0 | 17 | 17 | 0.0079 | yes | `b35b1fb249694854` |
| Set D (kb4) | [`kb4__openai-gpt-6-luna__rep3`](../../../runs/kb4__openai-gpt-6-luna__rep3/) | 18 | 18 | 0 | 0 | 16 | 16 | 0.0073 | yes | `8cd704fe0e7f47a4` |
| Set E (kb5) | [`kb5__openai-gpt-6-luna__rep2`](../../../runs/kb5__openai-gpt-6-luna__rep2/) | 24 | 24 | 0 | 0 | 23 | 23 | 0.0145 | yes | `387e7becf51ddc14` |
| Set E (kb5) | [`kb5__openai-gpt-6-luna__rep3`](../../../runs/kb5__openai-gpt-6-luna__rep3/) | 24 | 24 | 0 | 0 | 23 | 23 | 0.0130 | yes | `550ca36766f26331` |
| Controls A (kc1) | [`kc1__openai-gpt-6-luna__rep2`](../../../runs/kc1__openai-gpt-6-luna__rep2/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0008 | yes | `4de8cf322943300d` |
| Controls A (kc1) | [`kc1__openai-gpt-6-luna__rep3`](../../../runs/kc1__openai-gpt-6-luna__rep3/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0008 | yes | `9e6ca6cb5ecacdcb` |
| Controls B (kc2) | [`kc2__openai-gpt-6-luna__rep2`](../../../runs/kc2__openai-gpt-6-luna__rep2/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0036 | yes | `fff922207e528d86` |
| Controls B (kc2) | [`kc2__openai-gpt-6-luna__rep3`](../../../runs/kc2__openai-gpt-6-luna__rep3/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0035 | yes | `4f2af83fdbb6fd3a` |
| Controls C (kc3) | [`kc3__openai-gpt-6-luna__rep2`](../../../runs/kc3__openai-gpt-6-luna__rep2/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0023 | yes | `bafcd3af0c5ea989` |
| Controls C (kc3) | [`kc3__openai-gpt-6-luna__rep3`](../../../runs/kc3__openai-gpt-6-luna__rep3/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0022 | yes | `a2c423818d9b0bb1` |
| Set X (kx1) | [`kx1__openai-gpt-6-luna__rep2`](../../../runs/kx1__openai-gpt-6-luna__rep2/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0272 | yes | `6141be10ae1651db` |
| Set X (kx1) | [`kx1__openai-gpt-6-luna__rep3`](../../../runs/kx1__openai-gpt-6-luna__rep3/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0270 | yes | `7868481bd6333d80` |

## Probes and rejected requests (not scored)

- [`paid/rejected_temperature0/kb1__openai-gpt-6-luna`](../../../paid/rejected_temperature0/kb1__openai-gpt-6-luna/)
- [`paid/smoke_default_effort/kb1__openai-gpt-6-luna`](../../../paid/smoke_default_effort/kb1__openai-gpt-6-luna/)

## Logs

- [`paid/openai.log`](../../../paid/openai.log)
- [`paid/openai_repeat.log`](../../../paid/openai_repeat.log)
