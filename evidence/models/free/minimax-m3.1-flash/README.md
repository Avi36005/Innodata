# minimaxai/minimax-m3.1-flash

- **Maker:** MiniMax
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 1
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `minimaxai/minimax-m3.1-flash`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kb1__nvidia-minimaxai-minimax-m3.1-flash/) | 21 | 21 | 2 | 1 | 18 | 18 | 0.0000 | yes | `582c0b8dc6b15462` |
| Set B (kb2) | [`kb2__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kb2__nvidia-minimaxai-minimax-m3.1-flash/) | 36 | 36 | 6 | 10 | 22 | 22 | 0.0000 | yes | `63abc25d7155dc3a` |
| Set C (kb3) | [`kb3__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kb3__nvidia-minimaxai-minimax-m3.1-flash/) | 18 | 18 | 1 | 8 | 9 | 9 | 0.0000 | yes | `c50ada8935eb162b` |
| Set D (kb4) | [`kb4__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kb4__nvidia-minimaxai-minimax-m3.1-flash/) | 18 | 18 | 0 | 1 | 16 | 16 | 0.0000 | yes | `9523a08c2e49bf4a` |
| Set E (kb5) | [`kb5__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kb5__nvidia-minimaxai-minimax-m3.1-flash/) | 24 | 24 | 2 | 6 | 14 | 14 | 0.0000 | yes | `da7b0735cb2b70de` |
| Controls A (kc1) | [`kc1__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kc1__nvidia-minimaxai-minimax-m3.1-flash/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0000 | yes | `b7bdab2f0e0c2529` |
| Controls B (kc2) | [`kc2__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kc2__nvidia-minimaxai-minimax-m3.1-flash/) | 12 | 12 | 10 | 2 | 10 | 10 | 0.0000 | yes | `1bc1faf1a4118c69` |
| Controls C (kc3) | [`kc3__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kc3__nvidia-minimaxai-minimax-m3.1-flash/) | 6 | 6 | 2 | 1 | 4 | 4 | 0.0000 | yes | `891ace921b75c5c8` |
| Set X (kx1) | [`kx1__nvidia-minimaxai-minimax-m3.1-flash`](../../../runs/kx1__nvidia-minimaxai-minimax-m3.1-flash/) | 48 | 48 | 4 | 15 | 0 | 0 | 0.0000 | yes | `3dd62eba980a76a9` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kb1__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 21 | 1 | 0 | 0 | 0 | 0 | 0.0000 | yes | `24409647c5a8beb0` |
| Set B (kb2) | [`kb2__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kb2__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 36 | 10 | 0 | 3 | 3 | 3 | 0.0000 | yes | `468dc1be6f2f84be` |
| Set C (kb3) | [`kb3__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kb3__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 18 | 8 | 0 | 6 | 0 | 0 | 0.0000 | yes | `3c65b218b8bf344b` |
| Set D (kb4) | [`kb4__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kb4__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 18 | 1 | 0 | 1 | 0 | 0 | 0.0000 | yes | `584b586b385d70d2` |
| Set E (kb5) | [`kb5__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kb5__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 24 | 6 | 0 | 1 | 1 | 1 | 0.0000 | yes | `5374be65fda4b863` |
| Controls B (kc2) | [`kc2__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kc2__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 12 | 2 | 0 | 0 | 1 | 1 | 0.0000 | yes | `6586ed269d652acc` |
| Controls C (kc3) | [`kc3__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kc3__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 6 | 1 | 0 | 0 | 0 | 0 | 0.0000 | yes | `13059265773d5b44` |
| Set X (kx1) | [`kx1__nvidia-minimaxai-minimax-m3.1-flash__budget32k`](../../../runs/kx1__nvidia-minimaxai-minimax-m3.1-flash__budget32k/) | 48 | 15 | 0 | 9 | 0 | 0 | 0.0000 | yes | `7586f0dadd680aa2` |

## Scale runs (development evidence)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | [`nv-minimax-scale-v1`](../../../scale_runs/nv-minimax-scale-v1/) | 150 | 150 | 74 | 0 | 150 | 0 | 0.0000 | yes | `aec23a31b7e04e2c` |
| v1__budget32k | [`nv-minimax-scale-v1__budget32k`](../../../scale_runs/nv-minimax-scale-v1__budget32k/) | 0 | 0 | 0 | 0 | 0 | 0 | 0.0000 | PROBLEM | `` |
| v2-L1 | [`nv-minimax-scale-v2-L1`](../../../scale_runs/nv-minimax-scale-v2-L1/) | 150 | 150 | 23 | 35 | 90 | 0 | 0.0000 | yes | `968f04a80b924e70` |
| v2-L1__budget32k | [`nv-minimax-scale-v2-L1__budget32k`](../../../scale_runs/nv-minimax-scale-v2-L1__budget32k/) | 35 | 35 | 0 | 9 | 11 | 0 | 0.0000 | yes | `3baed054caaf6c34` |
| v2-L2 | [`nv-minimax-scale-v2-L2`](../../../scale_runs/nv-minimax-scale-v2-L2/) | 150 | 150 | 16 | 49 | 72 | 0 | 0.0000 | yes | `c8bba6829d23ac8f` |
| v2-L2__budget32k | [`nv-minimax-scale-v2-L2__budget32k`](../../../scale_runs/nv-minimax-scale-v2-L2__budget32k/) | 49 | 49 | 1 | 25 | 12 | 0 | 0.0000 | yes | `89ca3238d385668f` |
| v3-L3 | [`nv-minimax-scale-v3-L3`](../../../scale_runs/nv-minimax-scale-v3-L3/) | 150 | 150 | 21 | 44 | 66 | 0 | 0.0000 | yes | `b334d1d497dbd492` |
| v3-L3__budget32k | [`nv-minimax-scale-v3-L3__budget32k`](../../../scale_runs/nv-minimax-scale-v3-L3__budget32k/) | 44 | 44 | 2 | 19 | 9 | 0 | 0.0000 | yes | `7543b4f0b52ebd4d` |

## Logs

- [`budget_retry/NVIDIA_API_KEY.log`](../../../budget_retry/NVIDIA_API_KEY.log)
- [`budget_retry/smoke_kb1_minimax.log`](../../../budget_retry/smoke_kb1_minimax.log)
- [`remote/logs/all_minimaxai_minimax-m3.1-flash.log`](../../../remote/logs/all_minimaxai_minimax-m3.1-flash.log)
- [`remote/logs/extra_minimaxai_minimax-m3.1-flash.log`](../../../remote/logs/extra_minimaxai_minimax-m3.1-flash.log)
- [`remote/logs/minimaxai_minimax-m3.1-flash.log`](../../../remote/logs/minimaxai_minimax-m3.1-flash.log)
- [`remote/logs/scale_minimax.log`](../../../remote/logs/scale_minimax.log)
