# qwen3-vl:4b-instruct-q4_K_M

- **Maker:** Alibaba (Qwen)
- **Tier:** free
- **Source (where we got it):** Open weights via Ollama
- **Where it ran:** Our MacBook (local)
- **Exact model ID sent:** `qwen3-vl:4b-instruct-q4_K_M`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kb1__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 21 | 21 | 0 | 0 | 0 | 0 | 0.0000 | yes | `5f4a5c6f38d1b0d7` |
| Set B (kb2) | [`kb2__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kb2__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 36 | 36 | 0 | 1 | 0 | 0 | 0.0000 | yes | `d59ddaae0359136f` |
| Set C (kb3) | [`kb3__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kb3__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 18 | 18 | 0 | 0 | 2 | 2 | 0.0000 | yes | `ea7d2e27da9021f8` |
| Set D (kb4) | [`kb4__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kb4__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 18 | 18 | 0 | 0 | 0 | 0 | 0.0000 | yes | `7e06c0a1142f3775` |
| Set E (kb5) | [`kb5__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kb5__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 24 | 24 | 0 | 0 | 2 | 2 | 0.0000 | yes | `147a049eb7127ef2` |
| Controls A (kc1) | [`kc1__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kc1__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 6 | 6 | 0 | 0 | 0 | 0 | 0.0000 | yes | `1cc86170b8e30c30` |
| Controls B (kc2) | [`kc2__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kc2__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 12 | 12 | 0 | 0 | 0 | 0 | 0.0000 | yes | `a1967d23788af1e2` |
| Controls C (kc3) | [`kc3__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kc3__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `89a987be3b2ec6fe` |
| Set X (kx1) | [`kx1__ollama-qwen3-vl-4b-instruct-q4_K_M`](../../../runs/kx1__ollama-qwen3-vl-4b-instruct-q4_K_M/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `10529de5486af382` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`qvl4-scale-v1`](../../../scale_runs/qvl4-scale-v1/) | 300 | 300 | 0 | 0 | 15 | 0 | 0.0000 | yes | `4412844b6f94f0b1` |
| v2-L1 | [`qvl4-scale-v2-L1`](../../../scale_runs/qvl4-scale-v2-L1/) | 300 | 300 | 0 | 4 | 0 | 0 | 0.0000 | yes | `29e635d049344f42` |
| v2-L2 | [`qvl4-scale-v2-L2`](../../../scale_runs/qvl4-scale-v2-L2/) | 300 | 300 | 0 | 1 | 17 | 0 | 0.0000 | yes | `973a72338e272041` |
| v3-L3 | [`qvl4-scale-v3-L3`](../../../scale_runs/qvl4-scale-v3-L3/) | 300 | 300 | 0 | 0 | 13 | 0 | 0.0000 | yes | `48386f964c4da170` |

## Logs

- [`logs/data_builds/pull_qwen3vl.log`](../../../logs/data_builds/pull_qwen3vl.log)
- [`logs/local_model_queues/gpu_queue.log`](../../../logs/local_model_queues/gpu_queue.log)
- [`logs/local_model_queues/gpu_queue2.log`](../../../logs/local_model_queues/gpu_queue2.log)
- [`logs/local_model_queues/gpu_queue3.log`](../../../logs/local_model_queues/gpu_queue3.log)
- [`logs/local_model_queues/gpu_queue4.log`](../../../logs/local_model_queues/gpu_queue4.log)
- [`logs/local_model_queues/gpu_queue5.log`](../../../logs/local_model_queues/gpu_queue5.log)
- [`logs/local_model_queues/gpu_queue6.log`](../../../logs/local_model_queues/gpu_queue6.log)
- [`logs/local_model_queues/gpu_queue7.log`](../../../logs/local_model_queues/gpu_queue7.log)
- [`logs/local_model_queues/qvl4_scale.log`](../../../logs/local_model_queues/qvl4_scale.log)
