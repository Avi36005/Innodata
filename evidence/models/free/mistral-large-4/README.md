# mistralai/mistral-large-4-1t-a52b

- **Maker:** Mistral AI
- **Tier:** free
- **Source (where we got it):** NVIDIA API Catalog free tier (build.nvidia.com), team account 1
- **Where it ran:** NVIDIA cloud
- **Exact model ID sent:** `mistralai/mistral-large-4-1t-a52b`
- **Total cost for this model:** US$0.0000

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kb1__nvidia-mistralai-mistral-large-4-1t-a52b/) | 21 | 21 | 3 | 0 | 18 | 18 | 0.0000 | yes | `a03f0f340624cc76` |
| Set B (kb2) | [`kb2__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kb2__nvidia-mistralai-mistral-large-4-1t-a52b/) | 36 | 36 | 0 | 3 | 25 | 25 | 0.0000 | yes | `4583d432b6d8b28a` |
| Set C (kb3) | [`kb3__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kb3__nvidia-mistralai-mistral-large-4-1t-a52b/) | 18 | 18 | 0 | 6 | 9 | 9 | 0.0000 | yes | `ac562e7742f4ed7e` |
| Set D (kb4) | [`kb4__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kb4__nvidia-mistralai-mistral-large-4-1t-a52b/) | 18 | 18 | 2 | 0 | 17 | 17 | 0.0000 | yes | `17b35d74c3dcbb11` |
| Set E (kb5) | [`kb5__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kb5__nvidia-mistralai-mistral-large-4-1t-a52b/) | 24 | 24 | 1 | 0 | 16 | 16 | 0.0000 | yes | `1830978c87e69f72` |
| Controls A (kc1) | [`kc1__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kc1__nvidia-mistralai-mistral-large-4-1t-a52b/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0000 | yes | `07ddb17d863d5e45` |
| Controls B (kc2) | [`kc2__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kc2__nvidia-mistralai-mistral-large-4-1t-a52b/) | 12 | 12 | 0 | 0 | 11 | 11 | 0.0000 | yes | `64e59953c9b1ab34` |
| Controls C (kc3) | [`kc3__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kc3__nvidia-mistralai-mistral-large-4-1t-a52b/) | 6 | 6 | 0 | 1 | 5 | 5 | 0.0000 | yes | `cb1d31fb2403f479` |
| Set X (kx1) | [`kx1__nvidia-mistralai-mistral-large-4-1t-a52b`](../../../runs/kx1__nvidia-mistralai-mistral-large-4-1t-a52b/) | 48 | 48 | 0 | 16 | 0 | 0 | 0.0000 | yes | `c0bce592ba405428` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Extra runs (never the headline)

`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; `__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set B (kb2) | [`kb2__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k`](../../../runs/kb2__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k/) | 36 | 3 | 2 | 0 | 2 | 2 | 0.0000 | yes | `07535a7874a2440b` |
| Set C (kb3) | [`kb3__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k`](../../../runs/kb3__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k/) | 18 | 6 | 3 | 0 | 4 | 4 | 0.0000 | yes | `9c7e01d835aec80b` |
| Controls C (kc3) | [`kc3__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k`](../../../runs/kc3__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k/) | 6 | 1 | 0 | 0 | 1 | 1 | 0.0000 | yes | `1f444d280864181a` |
| Set X (kx1) | [`kx1__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k`](../../../runs/kx1__nvidia-mistralai-mistral-large-4-1t-a52b__budget32k/) | 48 | 14 | 10 | 0 | 0 | 0 | 0.0000 | yes | `bb18f23aea39c169` |

## Logs

- [`budget_retry/NVIDIA_API_KEY.log`](../../../budget_retry/NVIDIA_API_KEY.log)
- [`remote/logs/all_mistral_stream2.log`](../../../remote/logs/all_mistral_stream2.log)
- [`remote/logs/all_mistralai_mistral-large-4-1t-a52b.log`](../../../remote/logs/all_mistralai_mistral-large-4-1t-a52b.log)
- [`remote/logs/extra_mistralai_mistral-large-4-1t-a52b.log`](../../../remote/logs/extra_mistralai_mistral-large-4-1t-a52b.log)
- [`remote/logs/mistral_catchup.log`](../../../remote/logs/mistral_catchup.log)
- [`remote/logs/mistralai_mistral-large-4-1t-a52b.log`](../../../remote/logs/mistralai_mistral-large-4-1t-a52b.log)
- [`remote/logs/scale_mistral.log`](../../../remote/logs/scale_mistral.log)
- [`remote/logs/scale_mistral_acct2.log`](../../../remote/logs/scale_mistral_acct2.log)
- [`remote/logs/scale_mistral_acct3.log`](../../../remote/logs/scale_mistral_acct3.log)
