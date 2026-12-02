# nvidia/nemotron-3-nano-omni-30b-a3b-reasoning

- **Maker:** NVIDIA
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 21 | 21 | 0 | 2 | 11 | 11 | 0.0000 | yes | `0bfb85a5985bd4f5` |
| Set B (kb2) | [`kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 36 | 36 | 0 | 12 | 15 | 15 | 0.0000 | yes | `4fcda5f8ed9d6529` |
| Set C (kb3) | [`kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 18 | 18 | 0 | 9 | 4 | 4 | 0.0000 | yes | `cb536705ba29168f` |
| Set D (kb4) | [`kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 18 | 18 | 0 | 6 | 8 | 8 | 0.0000 | yes | `9b6ace0b8476e6e4` |
| Set E (kb5) | [`kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 24 | 24 | 0 | 7 | 12 | 12 | 0.0000 | yes | `fa6d78b5fd52258c` |
| Controls A (kc1) | [`kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 6 | 6 | 0 | 1 | 5 | 5 | 0.0000 | yes | `0dc5ea6b6c255038` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 12 | 12 | 0 | 5 | 5 | 5 | 0.0000 | yes | `43f8d14f607c357a` |
| Controls C (kc3) | [`kc3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kc3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 6 | 6 | 0 | 0 | 3 | 3 | 0.0000 | yes | `f3b711d79e1b7117` |
| Set X (kx1) | [`kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`](../../../runs/kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/) | 48 | 48 | 0 | 26 | 0 | 0 | 0.0000 | yes | `ddb2ddbd8eaf5193` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 21 | 2 | 0 | 1 | 0 | 0 | 0.0000 | yes | `ab9e1f7927f864e4` |
| Set B (kb2) | [`kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 36 | 12 | 0 | 7 | 2 | 2 | 0.0000 | yes | `517086cab288426e` |
| Set C (kb3) | [`kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 18 | 9 | 0 | 7 | 0 | 0 | 0.0000 | yes | `61a418a98d037a25` |
| Set D (kb4) | [`kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 18 | 6 | 0 | 1 | 1 | 1 | 0.0000 | yes | `2f6af0aa63061c7f` |
| Set E (kb5) | [`kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 24 | 7 | 0 | 6 | 0 | 0 | 0.0000 | yes | `11a19ffa6b2fc70d` |
| Controls A (kc1) | [`kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 6 | 1 | 0 | 0 | 1 | 1 | 0.0000 | yes | `4bb421a83c20ce5b` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 12 | 5 | 0 | 2 | 1 | 1 | 0.0000 | yes | `cc4151d4ea2f7254` |
| Set X (kx1) | [`kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k`](../../../runs/kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning__budget32k/) | 48 | 26 | 1 | 19 | 0 | 0 | 0.0000 | yes | `125a813614530ea5` |

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`nv-nanoOmni-scale-v1`](../../../scale_runs/nv-nanoOmni-scale-v1/) | 150 | 150 | 0 | 21 | 84 | 0 | 0.0000 | yes | `1e212bf735857c51` |
| v1__budget32k | [`nv-nanoOmni-scale-v1__budget32k`](../../../scale_runs/nv-nanoOmni-scale-v1__budget32k/) | 21 | 21 | 0 | 6 | 4 | 0 | 0.0000 | yes | `91dece18699b2a99` |
| v2-L1 | [`nv-nanoOmni-scale-v2-L1`](../../../scale_runs/nv-nanoOmni-scale-v2-L1/) | 150 | 150 | 0 | 70 | 36 | 0 | 0.0000 | yes | `930309e507de0dd6` |
| v2-L1__budget32k | [`nv-nanoOmni-scale-v2-L1__budget32k`](../../../scale_runs/nv-nanoOmni-scale-v2-L1__budget32k/) | 70 | 70 | 1 | 35 | 7 | 0 | 0.0000 | yes | `bf376b19994db08a` |
| v2-L2 | [`nv-nanoOmni-scale-v2-L2`](../../../scale_runs/nv-nanoOmni-scale-v2-L2/) | 150 | 150 | 0 | 61 | 37 | 0 | 0.0000 | yes | `36bbcdd4babf609f` |
| v2-L2__budget32k | [`nv-nanoOmni-scale-v2-L2__budget32k`](../../../scale_runs/nv-nanoOmni-scale-v2-L2__budget32k/) | 61 | 61 | 1 | 28 | 6 | 0 | 0.0000 | yes | `19b75c875ed87e1d` |
| v3-L3 | [`nv-nanoOmni-scale-v3-L3`](../../../scale_runs/nv-nanoOmni-scale-v3-L3/) | 150 | 150 | 3 | 55 | 30 | 0 | 0.0000 | yes | `4f1bde0a94c888b0` |
| v3-L3__budget32k | [`nv-nanoOmni-scale-v3-L3__budget32k`](../../../scale_runs/nv-nanoOmni-scale-v3-L3__budget32k/) | 55 | 55 | 0 | 26 | 2 | 0 | 0.0000 | yes | `51752522b2b5cac3` |

## Logs

- [`budget_retry/NVIDIA_API_KEY_2.log`](../../../budget_retry/NVIDIA_API_KEY_2.log)
- [`budget_retry/NVIDIA_API_KEY_2_scale.log`](../../../budget_retry/NVIDIA_API_KEY_2_scale.log)
- [`remote/logs/all_nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log`](../../../remote/logs/all_nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log)
- [`remote/logs/extra_nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log`](../../../remote/logs/extra_nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log)
- [`remote/logs/nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log`](../../../remote/logs/nvidia_nemotron-3-nano-omni-30b-a3b-reasoning.log)
- [`remote/logs/scale_nanoOmni.log`](../../../remote/logs/scale_nanoOmni.log)
