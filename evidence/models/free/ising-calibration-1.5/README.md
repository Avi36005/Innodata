# nvidia/ising-calibration-1.5-31b

- **Maker:** NVIDIA
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `nvidia/ising-calibration-1.5-31b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kb1__nvidia-nvidia-ising-calibration-1.5-31b/) | 21 | 21 | 0 | 0 | 4 | 4 | 0.0000 | yes | `435609d094848e7e` |
| Set B (kb2) | [`kb2__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kb2__nvidia-nvidia-ising-calibration-1.5-31b/) | 36 | 36 | 0 | 0 | 0 | 0 | 0.0000 | yes | `b6079864b379fd5d` |
| Set C (kb3) | [`kb3__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kb3__nvidia-nvidia-ising-calibration-1.5-31b/) | 18 | 18 | 0 | 0 | 4 | 4 | 0.0000 | yes | `115b7983cd6363fb` |
| Set D (kb4) | [`kb4__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kb4__nvidia-nvidia-ising-calibration-1.5-31b/) | 18 | 18 | 0 | 0 | 0 | 0 | 0.0000 | yes | `e520153afb434c0f` |
| Set E (kb5) | [`kb5__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kb5__nvidia-nvidia-ising-calibration-1.5-31b/) | 24 | 24 | 0 | 1 | 3 | 3 | 0.0000 | yes | `49196d4d0fe09212` |
| Controls A (kc1) | [`kc1__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kc1__nvidia-nvidia-ising-calibration-1.5-31b/) | 6 | 6 | 0 | 0 | 1 | 1 | 0.0000 | yes | `41f976d2ef3becd1` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kc2__nvidia-nvidia-ising-calibration-1.5-31b/) | 12 | 12 | 0 | 0 | 1 | 1 | 0.0000 | yes | `d655690ba82f138c` |
| Controls C (kc3) | [`kc3__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kc3__nvidia-nvidia-ising-calibration-1.5-31b/) | 6 | 6 | 0 | 0 | 3 | 3 | 0.0000 | yes | `089a2f00a86d0e8c` |
| Set X (kx1) | [`kx1__nvidia-nvidia-ising-calibration-1.5-31b`](../../../runs/kx1__nvidia-nvidia-ising-calibration-1.5-31b/) | 48 | 48 | 0 | 0 | 0 | 0 | 0.0000 | yes | `9213e8f7c6af169e` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/new_nvidia-ising-calibration-1.5-31b.log`](../../../budget_retry/new_nvidia-ising-calibration-1.5-31b.log)
