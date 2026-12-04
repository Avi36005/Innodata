# moonshotai/kimi-k3.1-pro

- **Maker:** Moonshot AI
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `moonshotai/kimi-k3.1-pro`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb1__nvidia-moonshotai-kimi-k3.1-pro/) | 21 | 21 | 30 | 0 | 18 | 18 | 0.0000 | yes | `6a48e4fb8b8465d8` |
| Set B (kb2) | [`kb2__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb2__nvidia-moonshotai-kimi-k3.1-pro/) | 36 | 36 | 94 | 0 | 36 | 36 | 0.0000 | yes | `7025a68afa3b8373` |
| Set C (kb3) | [`kb3__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb3__nvidia-moonshotai-kimi-k3.1-pro/) | 18 | 18 | 27 | 0 | 17 | 17 | 0.0000 | yes | `a9622d202a78bc97` |
| Set D (kb4) | [`kb4__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb4__nvidia-moonshotai-kimi-k3.1-pro/) | 18 | 18 | 32 | 0 | 18 | 18 | 0.0000 | yes | `05b6ee8a3fcf2390` |
| Set E (kb5) | [`kb5__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb5__nvidia-moonshotai-kimi-k3.1-pro/) | 24 | 24 | 47 | 0 | 23 | 23 | 0.0000 | yes | `58c6b4a0e4746dd9` |
| Controls A (kc1) | [`kc1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc1__nvidia-moonshotai-kimi-k3.1-pro/) | 6 | 6 | 2 | 0 | 6 | 6 | 0.0000 | yes | `fd6d4d0bd665c46e` |
| Controls B (kc2) | [`kc2__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc2__nvidia-moonshotai-kimi-k3.1-pro/) | 12 | 12 | 14 | 0 | 12 | 12 | 0.0000 | yes | `271891ce8a75409e` |
| Controls C (kc3) | [`kc3__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc3__nvidia-moonshotai-kimi-k3.1-pro/) | 6 | 6 | 5 | 0 | 6 | 6 | 0.0000 | yes | `774d2477b0983797` |
| Set X (kx1) | [`kx1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kx1__nvidia-moonshotai-kimi-k3.1-pro/) | 48 | 48 | 139 | 0 | 0 | 0 | 0.0000 | yes | `64fb4253e37252a5` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/new_moonshotai-kimi-k3.1-pro.log`](../../../budget_retry/new_moonshotai-kimi-k3.1-pro.log)
- [`remote/logs/scale_kimi.log`](../../../remote/logs/scale_kimi.log)
