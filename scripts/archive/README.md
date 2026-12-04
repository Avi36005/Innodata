# Archived one-off scripts (historical record, do not run)

Every script here already ran once and produced runs that are recorded in `evidence/runs/<run id>/` or
`evidence/scale_runs/<run id>/`, each with a sealed reply ledger. They are kept so the run history can be audited.
They were written to run from `scripts/` (`cd "$(dirname "$0")/.."`), so paths inside them are relative to that folder.

| Scripts | What they ran (28 Nov – 4 Dec 2026) |
|---|---|
| `gpu_queue*.sh`, `after_*.sh`, `run_heldout_*.py`, `resume_local.command`, `local_scale_qvl4.sh` | Local Ollama models on the Mac (gemma3n, Qwen3-VL 4B/8B, qwen3.5) |
| `nvidia_*.sh`, `mistral_acct1_L1_finish.sh` | NVIDIA API Catalog free tier (one team account per whole run) |
| `groq_frozen.sh`, `start_groq_kb5.command` | Groq free tier (Qwen3.8 27B) |
| `google_free.sh`, `free_more.sh` | Google AI Studio free tier (Gemma 4, Gemini Flash-Lite) |
| `openai_paid.sh`, `openai_repeat.sh`, `openai_scale_ext.sh` | Paid OpenAI runs, repeats and the Sol scale extension (spend cap enforced) |
| `openrouter_*.sh` | Paid OpenRouter runs (Claude, Gemini 4, Meta, Qwen, DeepSeek, Tencent, Amazon Nova) |
| `budget_retry*.sh` | Re-sends of replies cut at the 16k-token limit, at 32k (`__budget32k` runs, secondary only) |
| `build_pack.sh`, `rebuild_v2.sh` | Frozen dataset and bundle builds |
| `final_rebuild*.sh` | Report and deck rebuild jobs (3 Dec; the last one was cancelled before it ran) |
| `mistral_*.sh` | Mistral Large 4 scale runs L2/L3 (3–4 Dec); `*_fast.sh` resumed them at concurrency 4 on the same keys; all 150/150 |

Logs: `evidence/logs/`, `evidence/remote/logs/`, `evidence/budget_retry/`, `evidence/paid/`.
