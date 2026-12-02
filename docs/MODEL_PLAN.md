# Model plan (main comparison: 7 models on identical frozen items)

Model IDs were checked against provider listings on 29 Nov 2026. The runner re-checks each ID live
and refuses to substitute.

**Bundles (frozen, blind, one image per request):**

| Bundle | Contents | Pairs |
|---|---|---|
| kb1 · level 0 | 12 full charts + 9 controls | 6 |
| kb2 · levels 1–2 | 24 full + 12 controls | 12 |
| kb3 · compliance pack | 12 full + 6 controls | 6 |
| kx1 · graph extraction | every held-out chart | — |

**Headline for every model:** of the 24 one-arrow pairs, how many were answered correctly with the right
ownership path on *both* charts. Shown beside it: answer stability on the layout-only redraws.

| # | Model (exact ID) | Where | Cost | Command |
|---|---|---|---|---|
| 1 | `qwen3.5:9b` (Q4_K_M, thinking) | Mac M4 · Ollama | US$0 | queued in `scripts/archive/gpu_queue2.sh` |
| 2 | `gemma3n:e4b` | Mac M4 · Ollama | US$0 | queued |
| 3 | `gemini-3.8-flash` | Google AI Studio (free tier) | US$0 within quota | `OFACTORY_ALLOW_REMOTE=1 .venv/bin/python -m ownership_factory.remote --provider google --model gemini-3.8-flash --free --bundle kb2` |
| 4 | `nvidia/nemotron-3.5-super-vl-120b-a12b` | NVIDIA NIM (free prototype endpoint, rate-limited) | US$0 | `… --provider nvidia --model nvidia/nemotron-3.5-super-vl-120b-a12b --free --bundle kb2` |
| 5 | `google/gemma-4-31b-it:free` | OpenRouter free (about 50 requests/day) | US$0 | `… --provider openrouter --model google/gemma-4-31b-it:free --bundle kb2 --daily-cap 45` |
| 6 | `openai/gpt-6-luna` | OpenRouter, $0.10 / $0.50 per M tokens | paid | needs `OFACTORY_ALLOW_PAID=1` (cap US$5) |
| 7 | `anthropic/claude-haiku-5.5` | OpenRouter, $0.10 / $0.50 per M tokens | paid | same |

Optional extras:
- **`qwen3-vl:4b-instruct-q4_K_M` vs `qwen3-vl:8b-instruct-q4_K_M`** (local): same charts, prompt and
  quantization, to answer "does doubling size help it follow the moved arrow?"
- **`anthropic/claude-opus-5.5`** ($4 / $20 per M): only on a small subset of hard pairs chosen *before*
  any reply is seen, reported separately.
- **`nvidia/nemotron-3.5-super-vl:free`** also exists on OpenRouter, as a fallback if the NIM key is
  unavailable.

**Paid cost estimate (Luna + Haiku, all four bundles):** worst case about US$1.50 (every reply at its
full 16k output tokens). Practice on two charts first and check the metered cost
(`evidence/spend_ledger.jsonl`).

**Nemotron note:** Innodata's own visual-reasoning study used Nemotron-Nano-VL-8B. This plan uses Nemotron 3.5
Super VL on ownership charts: a different model on a different task. Results are reported as a fresh
evaluation, not compared with theirs.

**Three versions of each case for every model** (fresh session each): the one-arrow change (kb*), the layout
redraw and the written connections (diagnostic items in kb*, plus the completion bundles kc1–kc3). The report
joins them per case (`three_versions` in `evidence/report/summary.json`).

**Keys:** create them on each provider's site and put them in a git-ignored `.env` (template:
`.env.example`). Keys are never committed, logged or published.

**Disclosure (data use):** free tiers may use submitted content to improve their products. Our charts
are fictional and contain no personal data, but frozen held-out charts sent there could enter future
training data. We record which bundles went to which free tier, and can freeze fresh held-out sets
for later evaluations.

**Execution order:**
1. Mac: qwen3.5 and gemma3n.
2. Gemini and Nemotron, in parallel (free, remote).
3. Gemma 4 31B (free OpenRouter, one bundle per day).
4. Luna and Haiku (paid, after approval and a 2-chart cost check).
