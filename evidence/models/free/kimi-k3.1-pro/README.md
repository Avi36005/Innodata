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
| Set A (kb1) | [`kb1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb1__nvidia-moonshotai-kimi-k3.1-pro/) | 21 | 17 | 21 | 0 | 15 | 15 | 0.0000 | yes | `ba974cb0bc58ca10` |
| Set B (kb2) | [`kb2__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb2__nvidia-moonshotai-kimi-k3.1-pro/) | 36 | 22 | 60 | 0 | 22 | 22 | 0.0000 | yes | `de45ff1d0f2367fc` |
| Set C (kb3) | [`kb3__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb3__nvidia-moonshotai-kimi-k3.1-pro/) | 18 | 13 | 21 | 0 | 13 | 13 | 0.0000 | yes | `1fa6ff1b038b77f4` |
| Set D (kb4) | [`kb4__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb4__nvidia-moonshotai-kimi-k3.1-pro/) | 18 | 11 | 32 | 0 | 11 | 11 | 0.0000 | yes | `8893a6cf2dad0215` |
| Set E (kb5) | [`kb5__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kb5__nvidia-moonshotai-kimi-k3.1-pro/) | 24 | 15 | 35 | 0 | 14 | 14 | 0.0000 | yes | `a09d6e63f8b07357` |
| Controls A (kc1) | [`kc1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc1__nvidia-moonshotai-kimi-k3.1-pro/) | 6 | 6 | 2 | 0 | 6 | 6 | 0.0000 | yes | `fd6d4d0bd665c46e` |
| Controls B (kc2) | [`kc2__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc2__nvidia-moonshotai-kimi-k3.1-pro/) | 12 | 10 | 13 | 0 | 10 | 10 | 0.0000 | yes | `708f31ce6183dea2` |
| Controls C (kc3) | [`kc3__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kc3__nvidia-moonshotai-kimi-k3.1-pro/) | 6 | 6 | 5 | 0 | 6 | 6 | 0.0000 | yes | `774d2477b0983797` |
| Set X (kx1) | [`kx1__nvidia-moonshotai-kimi-k3.1-pro`](../../../runs/kx1__nvidia-moonshotai-kimi-k3.1-pro/) | 31 | 25 | 85 | 0 | 0 | 0 | 0.0000 | no | `35ed2b1448248cca` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/new_moonshotai-kimi-k3.1-pro.log`](../../../budget_retry/new_moonshotai-kimi-k3.1-pro.log)
