# qwen3-vl:8b-instruct-q4_K_M

- **Maker:** Alibaba (Qwen)
- **Tier:** free
- **Source (where we got it):** Open weights via Ollama
- **Where it ran:** Our MacBook (local)
- **Exact model ID sent:** `qwen3-vl:8b-instruct-q4_K_M`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kb1__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 21 | 21 | 0 | 0 | 5 | 5 | 0.0000 | yes | `908e83128b23c290` |
| Set B (kb2) | [`kb2__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kb2__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 36 | 36 | 0 | 0 | 3 | 3 | 0.0000 | yes | `7bdd3162646e607e` |
| Set C (kb3) | [`kb3__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kb3__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 18 | 18 | 0 | 0 | 3 | 3 | 0.0000 | yes | `43b8e5a0dec49744` |
| Set D (kb4) | [`kb4__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kb4__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 18 | 18 | 0 | 0 | 2 | 2 | 0.0000 | yes | `096cca84ce156b48` |
| Set E (kb5) | [`kb5__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kb5__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 24 | 24 | 0 | 0 | 4 | 4 | 0.0000 | yes | `12cbf990cab407cc` |
| Controls A (kc1) | [`kc1__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kc1__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 6 | 6 | 0 | 0 | 2 | 2 | 0.0000 | yes | `d68e0d9dd9869f8c` |
| Controls B (kc2) | [`kc2__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kc2__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 12 | 12 | 0 | 0 | 1 | 1 | 0.0000 | yes | `54b3b0389ab8a319` |
| Controls C (kc3) | [`kc3__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kc3__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `e6cce4963eaed920` |
| Set X (kx1) | [`kx1__ollama-qwen3-vl-8b-instruct-q4_K_M`](../../../runs/kx1__ollama-qwen3-vl-8b-instruct-q4_K_M/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `26204562af3ac5e5` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`qvl8-scale-v1`](../../../scale_runs/qvl8-scale-v1/) | 300 | 300 | 0 | 0 | 111 | 0 | 0.0000 | yes | `686578569023d688` |
| v2-L1 | [`qvl8-scale-v2-L1`](../../../scale_runs/qvl8-scale-v2-L1/) | 300 | 300 | 0 | 5 | 38 | 0 | 0.0000 | yes | `7b76d20b3bb1785b` |
| v2-L2 | [`qvl8-scale-v2-L2`](../../../scale_runs/qvl8-scale-v2-L2/) | 300 | 300 | 0 | 1 | 54 | 0 | 0.0000 | yes | `ea07dcb2f67c16c8` |
| v3-L3 | [`qvl8-scale-v3-L3`](../../../scale_runs/qvl8-scale-v3-L3/) | 300 | 300 | 0 | 0 | 59 | 0 | 0.0000 | yes | `a98dd80c33e297c6` |

## Logs

- [`logs/data_builds/pull_qwen3vl.log`](../../../logs/data_builds/pull_qwen3vl.log)
- [`logs/local_model_queues/gpu_queue.log`](../../../logs/local_model_queues/gpu_queue.log)
- [`logs/local_model_queues/gpu_queue2.log`](../../../logs/local_model_queues/gpu_queue2.log)
- [`logs/local_model_queues/gpu_queue3.log`](../../../logs/local_model_queues/gpu_queue3.log)
- [`logs/local_model_queues/gpu_queue4.log`](../../../logs/local_model_queues/gpu_queue4.log)
- [`logs/local_model_queues/gpu_queue5.log`](../../../logs/local_model_queues/gpu_queue5.log)
- [`logs/local_model_queues/gpu_queue6.log`](../../../logs/local_model_queues/gpu_queue6.log)
- [`logs/local_model_queues/gpu_queue7.log`](../../../logs/local_model_queues/gpu_queue7.log)
- [`logs/local_model_queues/qvl8_L3_resume.log`](../../../logs/local_model_queues/qvl8_L3_resume.log)
