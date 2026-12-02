# meta/muse-ember

- **Maker:** Meta
- **Tier:** paid
- **Source (where we got it):** OpenRouter (openrouter.ai), paid
- **Where it ran:** via OpenRouter
- **Exact model ID sent:** `meta/muse-ember`
- **Total cost for this model:** US$0.2425

Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), `attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` (SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with `.venv/bin/python -c "from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))"`.

## Headline runs (frozen sets)

| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |
|---|---|---|---|---|---|---|---|---|---|---|
| Set A (kb1) | [`kb1__openrouter-meta-muse-ember`](../../../runs/kb1__openrouter-meta-muse-ember/) | 21 | 21 | 0 | 0 | 18 | 18 | 0.0118 | yes | `49b083eda92dc837` |
| Set B (kb2) | [`kb2__openrouter-meta-muse-ember`](../../../runs/kb2__openrouter-meta-muse-ember/) | 36 | 36 | 0 | 1 | 35 | 35 | 0.0542 | yes | `40eea9700ad611d1` |
| Set C (kb3) | [`kb3__openrouter-meta-muse-ember`](../../../runs/kb3__openrouter-meta-muse-ember/) | 18 | 18 | 0 | 0 | 16 | 16 | 0.0327 | yes | `bbc4c2fa5638e8ae` |
| Set D (kb4) | [`kb4__openrouter-meta-muse-ember`](../../../runs/kb4__openrouter-meta-muse-ember/) | 18 | 18 | 0 | 0 | 18 | 18 | 0.0171 | yes | `68c78bff4bf1b462` |
| Set E (kb5) | [`kb5__openrouter-meta-muse-ember`](../../../runs/kb5__openrouter-meta-muse-ember/) | 24 | 24 | 0 | 0 | 22 | 22 | 0.0347 | yes | `8dfd9919f31fbda8` |
| Controls A (kc1) | [`kc1__openrouter-meta-muse-ember`](../../../runs/kc1__openrouter-meta-muse-ember/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0019 | yes | `d688339657bc6a87` |
| Controls B (kc2) | [`kc2__openrouter-meta-muse-ember`](../../../runs/kc2__openrouter-meta-muse-ember/) | 12 | 12 | 0 | 0 | 12 | 12 | 0.0076 | yes | `ac236c7983d2f84c` |
| Controls C (kc3) | [`kc3__openrouter-meta-muse-ember`](../../../runs/kc3__openrouter-meta-muse-ember/) | 6 | 6 | 0 | 0 | 6 | 6 | 0.0088 | yes | `1170981959bb467a` |
| Set X (kx1) | [`kx1__openrouter-meta-muse-ember`](../../../runs/kx1__openrouter-meta-muse-ember/) | 48 | 48 | 0 | 1 | 0 | 0 | 0.0737 | yes | `bdb345ded1a12f51` |

Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report).

## Logs

- [`paid/openrouter_extra.log`](../../../paid/openrouter_extra.log)
