# gemma3n:e4b

- **Maker:** Google
- **Tier:** free
- **Source (where we got it):** Open weights via Ollama
- **Where it ran:** Our MacBook (local)
- **Exact model ID sent:** `gemma3n:e4b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__ollama-gemma3n-e4b`](../../../runs/kb1__ollama-gemma3n-e4b/) | 21 | 21 | 0 | 0 | 1 | 1 | 0.0000 | yes | `30584019a6d11fac` |
| Set B (kb2) | [`kb2__ollama-gemma3n-e4b`](../../../runs/kb2__ollama-gemma3n-e4b/) | 36 | 36 | 0 | 0 | 1 | 1 | 0.0000 | yes | `9521dc1c156283ed` |
| Set C (kb3) | [`kb3__ollama-gemma3n-e4b`](../../../runs/kb3__ollama-gemma3n-e4b/) | 18 | 18 | 0 | 0 | 1 | 1 | 0.0000 | yes | `0b1b5a175d520111` |
| Set D (kb4) | [`kb4__ollama-gemma3n-e4b`](../../../runs/kb4__ollama-gemma3n-e4b/) | 18 | 18 | 0 | 0 | 0 | 0 | 0.0000 | yes | `74d636ecc4ecaa4f` |
| Set E (kb5) | [`kb5__ollama-gemma3n-e4b`](../../../runs/kb5__ollama-gemma3n-e4b/) | 24 | 24 | 0 | 0 | 0 | 0 | 0.0000 | yes | `2dc54fa5388134aa` |
| Controls A (kc1) | [`kc1__ollama-gemma3n-e4b`](../../../runs/kc1__ollama-gemma3n-e4b/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `bb4e8f89b2380d0b` |
| Controls B (kc2) | [`kc2__ollama-gemma3n-e4b`](../../../runs/kc2__ollama-gemma3n-e4b/) | 12 | 12 | 0 | 0 | 1 | 1 | 0.0000 | yes | `555e699540a6db91` |
| Controls C (kc3) | [`kc3__ollama-gemma3n-e4b`](../../../runs/kc3__ollama-gemma3n-e4b/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `3a75b6d8306126fd` |
| Set X (kx1) | [`kx1__ollama-gemma3n-e4b`](../../../runs/kx1__ollama-gemma3n-e4b/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `51f6b64f6e90f97b` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`gemma-scale-v1`](../../../scale_runs/gemma-scale-v1/) | 1500 | 1500 | 0 | 1 | 38 | 0 | 0.0000 | yes | `6a1704ab0544e03a` |
| v2-L1 | [`gemma-scale-v2-L1`](../../../scale_runs/gemma-scale-v2-L1/) | 1500 | 1500 | 0 | 2 | 2 | 0 | 0.0000 | yes | `2534f6d9e35fdd54` |
| v2-L2 | [`gemma-scale-v2-L2`](../../../scale_runs/gemma-scale-v2-L2/) | 1090 | 1090 | 0 | 2 | 0 | 0 | 0.0000 | yes | `fdeec064b4a301e3` |
| v3-L3 | [`gemma-scale-v3-L3`](../../../scale_runs/gemma-scale-v3-L3/) | 600 | 600 | 0 | 0 | 0 | 0 | 0.0000 | yes | `adec6f5d9d370763` |

## Logs

- [`logs/local_model_queues/gpu_queue.log`](../../../logs/local_model_queues/gpu_queue.log)
- [`logs/local_model_queues/gpu_queue2.log`](../../../logs/local_model_queues/gpu_queue2.log)
- [`logs/local_model_queues/gpu_queue3.log`](../../../logs/local_model_queues/gpu_queue3.log)
- [`logs/local_model_queues/gpu_queue4.log`](../../../logs/local_model_queues/gpu_queue4.log)
- [`logs/local_model_queues/gpu_queue5.log`](../../../logs/local_model_queues/gpu_queue5.log)
- [`logs/local_model_queues/gpu_queue6.log`](../../../logs/local_model_queues/gpu_queue6.log)
- [`logs/local_model_queues/gpu_queue7.log`](../../../logs/local_model_queues/gpu_queue7.log)
