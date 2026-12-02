# nvidia/nemotron-3.5-bolt-e4b

- **Maker:** NVIDIA
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `nvidia/nemotron-3.5-bolt-e4b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kb1__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 21 | 21 | 0 | 0 | 0 | 0 | 0.0000 | yes | `829e9003e0627c5f` |
| Set B (kb2) | [`kb2__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kb2__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 36 | 36 | 0 | 0 | 0 | 1 | 0.0000 | yes | `3a8e42941c40232a` |
| Set C (kb3) | [`kb3__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kb3__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 18 | 18 | 0 | 0 | 2 | 3 | 0.0000 | yes | `dea9c16753f5ee77` |
| Set D (kb4) | [`kb4__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kb4__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 18 | 18 | 0 | 0 | 0 | 0 | 0.0000 | yes | `fd25418bbe2a0a56` |
| Set E (kb5) | [`kb5__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kb5__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 24 | 24 | 0 | 0 | 0 | 1 | 0.0000 | yes | `86e204010a9fd5d5` |
| Controls A (kc1) | [`kc1__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kc1__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 6 | 6 | 0 | 0 | 0 | 0 | 0.0000 | yes | `ba03fd7f3ffd1b45` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kc2__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 12 | 12 | 0 | 0 | 0 | 2 | 0.0000 | yes | `477446dff14c09c8` |
| Controls C (kc3) | [`kc3__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kc3__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `bb4a0506201593c4` |
| Set X (kx1) | [`kx1__nvidia-nvidia-nemotron-3.5-bolt-e4b`](../../../runs/kx1__nvidia-nvidia-nemotron-3.5-bolt-e4b/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `bbf023ef13735d26` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`remote/logs/all_nvidia_nemotron-3.5-bolt-e4b.log`](../../../remote/logs/all_nvidia_nemotron-3.5-bolt-e4b.log)
- [`remote/logs/extra_nvidia_nemotron-3.5-bolt-e4b.log`](../../../remote/logs/extra_nvidia_nemotron-3.5-bolt-e4b.log)
- [`remote/logs/nvidia_nemotron-3.5-bolt-e4b.log`](../../../remote/logs/nvidia_nemotron-3.5-bolt-e4b.log)
