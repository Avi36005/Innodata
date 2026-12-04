# qwen3.5:9b (thinking; Set X with thinking off)

- **Maker:** Alibaba (Qwen)
- **Tier:** free
- **Source (where we got it):** Open weights via Ollama
- **Where it ran:** Our MacBook (local)
- **Exact model ID sent:** `qwen3.5:9b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__ollama-qwen3.5-9b-think`](../../../runs/kb1__ollama-qwen3.5-9b-think/) | 21 | 21 | 2 | 5 | 9 | 11 | 0.0000 | yes | `c3c016779e50d8ca` |
| Set B (kb2) | [`kb2__ollama-qwen3.5-9b-think`](../../../runs/kb2__ollama-qwen3.5-9b-think/) | 36 | 36 | 0 | 11 | 15 | 17 | 0.0000 | yes | `d9be23dfdb705222` |
| Set C (kb3) | [`kb3__ollama-qwen3.5-9b-think`](../../../runs/kb3__ollama-qwen3.5-9b-think/) | 18 | 18 | 0 | 9 | 5 | 7 | 0.0000 | yes | `8ac77aa733ef5539` |
| Set D (kb4) | [`kb4__ollama-qwen3.5-9b-think`](../../../runs/kb4__ollama-qwen3.5-9b-think/) | 18 | 18 | 0 | 5 | 13 | 13 | 0.0000 | yes | `1b58586e3e76642e` |
| Set E (kb5) | [`kb5__ollama-qwen3.5-9b-think`](../../../runs/kb5__ollama-qwen3.5-9b-think/) | 24 | 24 | 0 | 4 | 8 | 9 | 0.0000 | yes | `b9b9bd50dd4b523e` |
| Controls A (kc1) | [`kc1__ollama-qwen3.5-9b-think`](../../../runs/kc1__ollama-qwen3.5-9b-think/) | 6 | 6 | 0 | 0 | 4 | 4 | 0.0000 | yes | `6bcf11026d91c322` |
| Controls B (kc2) | [`kc2__ollama-qwen3.5-9b-think`](../../../runs/kc2__ollama-qwen3.5-9b-think/) | 12 | 12 | 0 | 2 | 7 | 7 | 0.0000 | yes | `da821909f49e0a36` |
| Controls C (kc3) | [`kc3__ollama-qwen3.5-9b-think`](../../../runs/kc3__ollama-qwen3.5-9b-think/) | 6 | 6 | 0 | 2 | 3 | 4 | 0.0000 | yes | `8f900b2a59d3f5e4` |
| Set X (kx1) | [`kx1__ollama-qwen3.5-9b-nothink`](../../../runs/kx1__ollama-qwen3.5-9b-nothink/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `5838e6d74fe0a0b5` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kb1__ollama-qwen3.5-9b-think__budget32k/) | 21 | 5 | 0 | 4 | 0 | 0 | 0.0000 | yes | `703374fea9c83a13` |
| Set B (kb2) | [`kb2__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kb2__ollama-qwen3.5-9b-think__budget32k/) | 36 | 11 | 0 | 8 | 0 | 0 | 0.0000 | yes | `729f9ef7867182cb` |
| Set C (kb3) | [`kb3__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kb3__ollama-qwen3.5-9b-think__budget32k/) | 18 | 9 | 0 | 7 | 0 | 0 | 0.0000 | yes | `d74b86f2f2a3d97d` |
| Set D (kb4) | [`kb4__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kb4__ollama-qwen3.5-9b-think__budget32k/) | 18 | 5 | 0 | 5 | 0 | 0 | 0.0000 | yes | `6bdc4f30545d11b9` |
| Set E (kb5) | [`kb5__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kb5__ollama-qwen3.5-9b-think__budget32k/) | 24 | 4 | 0 | 4 | 0 | 0 | 0.0000 | yes | `3952f30833a899de` |
| Controls B (kc2) | [`kc2__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kc2__ollama-qwen3.5-9b-think__budget32k/) | 12 | 2 | 0 | 2 | 0 | 0 | 0.0000 | yes | `11f043f83647181b` |
| Controls C (kc3) | [`kc3__ollama-qwen3.5-9b-think__budget32k`](../../../runs/kc3__ollama-qwen3.5-9b-think__budget32k/) | 6 | 2 | 0 | 2 | 0 | 0 | 0.0000 | yes | `453828601efbe918` |
| Set X (kx1) | [`kx1__ollama-qwen3.5-9b-think`](../../../runs/kx1__ollama-qwen3.5-9b-think/) | 48 | 1 | 1 | 0 | 0 | 0 | 0.0000 | yes | `d051e9d8335dbcc0` |

## Logs

- [`budget_retry/local_qwen3.5.log`](../../../budget_retry/local_qwen3.5.log)
- [`logs/local_model_queues/kb1_qwen_run.log`](../../../logs/local_model_queues/kb1_qwen_run.log)
- [`logs/local_model_queues/qwen_final.log`](../../../logs/local_model_queues/qwen_final.log)
- [`logs/local_model_queues/qwen_kx1_nothink.log`](../../../logs/local_model_queues/qwen_kx1_nothink.log)
