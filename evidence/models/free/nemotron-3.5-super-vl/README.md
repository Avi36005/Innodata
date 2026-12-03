# nvidia/nemotron-3.5-super-vl-120b-a12b

- **Maker:** NVIDIA
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 1
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `nvidia/nemotron-3.5-super-vl-120b-a12b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kb1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 21 | 21 | 0 | 0 | 13 | 13 | 0.0000 | yes | `684703bf97165268` |
| Set B (kb2) | [`kb2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kb2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 36 | 36 | 0 | 7 | 16 | 16 | 0.0000 | yes | `b37272fb57ae15d3` |
| Set C (kb3) | [`kb3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kb3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 18 | 18 | 0 | 3 | 6 | 6 | 0.0000 | yes | `ea21df5fd22376a1` |
| Set D (kb4) | [`kb4__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kb4__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 18 | 18 | 0 | 0 | 14 | 14 | 0.0000 | yes | `18bb1a5fc3cb6368` |
| Set E (kb5) | [`kb5__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kb5__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 24 | 24 | 0 | 2 | 15 | 15 | 0.0000 | yes | `eba509db83d9d4b1` |
| Controls A (kc1) | [`kc1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kc1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0000 | yes | `cc3935c4e776fad2` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kc2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 12 | 12 | 0 | 2 | 7 | 7 | 0.0000 | yes | `3da6087a135c9940` |
| Controls C (kc3) | [`kc3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kc3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 6 | 6 | 0 | 1 | 3 | 3 | 0.0000 | yes | `1163130abd32396c` |
| Set X (kx1) | [`kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`](../../../runs/kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b/) | 48 | 48 | 0 | 12 | 0 | 0 | 0.0000 | yes | `38ae79aade36e6c5` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set B (kb2) | [`kb2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kb2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 36 | 7 | 0 | 0 | 1 | 1 | 0.0000 | yes | `dcfb1fbc85ef5522` |
| Set C (kb3) | [`kb3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kb3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 18 | 3 | 0 | 0 | 1 | 1 | 0.0000 | yes | `8a94ed4d9982e89d` |
| Set E (kb5) | [`kb5__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kb5__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 24 | 2 | 0 | 0 | 0 | 0 | 0.0000 | yes | `a1969d6dccb63d5d` |
| Controls B (kc2) | [`kc2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kc2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 12 | 2 | 0 | 0 | 1 | 1 | 0.0000 | yes | `1add9489418bb5b0` |
| Controls C (kc3) | [`kc3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kc3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 6 | 1 | 0 | 0 | 0 | 0 | 0.0000 | yes | `487d15d4945a21a5` |
| Set X (kx1) | [`kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k`](../../../runs/kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b__budget32k/) | 48 | 12 | 0 | 1 | 0 | 0 | 0.0000 | yes | `5f3bc1c3ac3bc28f` |

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`nv-superVL-scale-v1`](../../../scale_runs/nv-superVL-scale-v1/) | 150 | 150 | 1 | 10 | 117 | 0 | 0.0000 | yes | `29c5be9ea26c7178` |
| v1__budget32k | [`nv-superVL-scale-v1__budget32k`](../../../scale_runs/nv-superVL-scale-v1__budget32k/) | 10 | 10 | 0 | 0 | 7 | 0 | 0.0000 | yes | `a144a75cb28c90b4` |
| v2-L1 | [`nv-superVL-scale-v2-L1`](../../../scale_runs/nv-superVL-scale-v2-L1/) | 150 | 150 | 0 | 21 | 66 | 0 | 0.0000 | yes | `3e5986e8964b8f7a` |
| v2-L1__budget32k | [`nv-superVL-scale-v2-L1__budget32k`](../../../scale_runs/nv-superVL-scale-v2-L1__budget32k/) | 21 | 21 | 0 | 0 | 6 | 0 | 0.0000 | yes | `840db725b7f7375e` |
| v2-L2 | [`nv-superVL-scale-v2-L2`](../../../scale_runs/nv-superVL-scale-v2-L2/) | 150 | 150 | 0 | 22 | 62 | 0 | 0.0000 | yes | `76151dedc15ef21f` |
| v2-L2__budget32k | [`nv-superVL-scale-v2-L2__budget32k`](../../../scale_runs/nv-superVL-scale-v2-L2__budget32k/) | 22 | 22 | 0 | 2 | 8 | 0 | 0.0000 | yes | `9064065935da06be` |
| v3-L3 | [`nv-superVL-scale-v3-L3`](../../../scale_runs/nv-superVL-scale-v3-L3/) | 150 | 150 | 0 | 29 | 52 | 0 | 0.0000 | yes | `d6389ffb4b3e66d0` |
| v3-L3__budget32k | [`nv-superVL-scale-v3-L3__budget32k`](../../../scale_runs/nv-superVL-scale-v3-L3__budget32k/) | 29 | 29 | 0 | 0 | 7 | 0 | 0.0000 | yes | `0e9c743f885c47bd` |

## Logs

- [`budget_retry/NVIDIA_API_KEY.log`](../../../budget_retry/NVIDIA_API_KEY.log)
- [`remote/logs/all_nvidia_nemotron-3.5-super-vl-120b-a12b.log`](../../../remote/logs/all_nvidia_nemotron-3.5-super-vl-120b-a12b.log)
- [`remote/logs/extra_nvidia_nemotron-3.5-super-vl-120b-a12b.log`](../../../remote/logs/extra_nvidia_nemotron-3.5-super-vl-120b-a12b.log)
- [`remote/logs/nvidia_nemotron-3.5-super-vl-120b-a12b.log`](../../../remote/logs/nvidia_nemotron-3.5-super-vl-120b-a12b.log)
- [`remote/logs/scale_superVL.log`](../../../remote/logs/scale_superVL.log)
