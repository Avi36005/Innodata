# z-ai/glm-5.3-flash

- **Maker:** Zhipu AI (Z.ai)
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 2
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `z-ai/glm-5.3-flash`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-z-ai-glm-5.3-flash`](../../../runs/kb1__nvidia-z-ai-glm-5.3-flash/) | 21 | 21 | 7 | 3 | 18 | 18 | 0.0000 | yes | `c219320ff3f74c2d` |
| Set B (kb2) | [`kb2__nvidia-z-ai-glm-5.3-flash`](../../../runs/kb2__nvidia-z-ai-glm-5.3-flash/) | 36 | 36 | 5 | 13 | 20 | 22 | 0.0000 | yes | `b24a46404e632892` |
| Set C (kb3) | [`kb3__nvidia-z-ai-glm-5.3-flash`](../../../runs/kb3__nvidia-z-ai-glm-5.3-flash/) | 18 | 18 | 1 | 7 | 7 | 10 | 0.0000 | yes | `c9fac364a155ac1c` |
| Set D (kb4) | [`kb4__nvidia-z-ai-glm-5.3-flash`](../../../runs/kb4__nvidia-z-ai-glm-5.3-flash/) | 18 | 18 | 0 | 2 | 11 | 16 | 0.0000 | yes | `76000dc6683f166e` |
| Set E (kb5) | [`kb5__nvidia-z-ai-glm-5.3-flash`](../../../runs/kb5__nvidia-z-ai-glm-5.3-flash/) | 24 | 24 | 2 | 7 | 14 | 14 | 0.0000 | yes | `aaed5a25bdb850ff` |
| Controls A (kc1) | [`kc1__nvidia-z-ai-glm-5.3-flash`](../../../runs/kc1__nvidia-z-ai-glm-5.3-flash/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0000 | yes | `3808b1cd51890ef9` |
| Controls B (kc2) | [`kc2__nvidia-z-ai-glm-5.3-flash`](../../../runs/kc2__nvidia-z-ai-glm-5.3-flash/) | 12 | 12 | 0 | 1 | 9 | 10 | 0.0000 | yes | `bdc2633d8f2713d0` |
| Controls C (kc3) | [`kc3__nvidia-z-ai-glm-5.3-flash`](../../../runs/kc3__nvidia-z-ai-glm-5.3-flash/) | 6 | 6 | 0 | 1 | 5 | 5 | 0.0000 | yes | `89c806068fab985b` |
| Set X (kx1) | [`kx1__nvidia-z-ai-glm-5.3-flash`](../../../runs/kx1__nvidia-z-ai-glm-5.3-flash/) | 48 | 48 | 0 | 15 | 0 | 0 | 0.0000 | yes | `0ffce34faeb3503a` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`budget_retry/new_z-ai-glm-5.3-flash.log`](../../../budget_retry/new_z-ai-glm-5.3-flash.log)
