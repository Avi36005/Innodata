# Models: runs, logs and proofs

One page per model. Run folders stay at `evidence/runs/` and `evidence/scale_runs/` (the report, the seal check and the web app look them up there); these pages only point to them. Rebuild with `.venv/bin/python scripts/build_model_index.py`.

## Free models (18)

| Model | Maker | Source | Correct (strict) | Correct (lenient) | Cost US$ |
|---|---|---|---|---|---|
| [gemma3n:e4b](free/gemma3n/README.md) | Google | Open weights via Ollama | 6/141 | 6/141 | 0.00 |
| [qwen3-vl:4b-instruct-q4_K_M](free/qwen3-vl-4b/README.md) | Alibaba (Qwen) | Open weights via Ollama | 5/141 | 5/141 | 0.00 |
| [qwen3-vl:8b-instruct-q4_K_M](free/qwen3-vl-8b/README.md) | Alibaba (Qwen) | Open weights via Ollama | 21/141 | 21/141 | 0.00 |
| [qwen3.5:9b](free/qwen3.5-9b/README.md) | Alibaba (Qwen) | Open weights via Ollama | 64/141 | 72/141 | 0.00 |
| [nvidia/nemotron-3.5-bolt-e4b](free/nemotron-3.5-bolt-e4b/README.md) | NVIDIA | NVIDIA API Catalog free tier | 3/141 | 8/141 | 0.00 |
| [nvidia/nemotron-3-nano-omni-30b-a3b-reasoning](free/nemotron-3-nano-omni/README.md) | NVIDIA | NVIDIA API Catalog free tier | 63/141 | 63/141 | 0.00 |
| [nvidia/nemotron-3.5-super-vl-120b-a12b](free/nemotron-3.5-super-vl/README.md) | NVIDIA | NVIDIA API Catalog free tier | 80/141 | 80/141 | 0.00 |
| [nvidia/ising-calibration-1.5-31b](free/ising-calibration-1.5/README.md) | NVIDIA | NVIDIA API Catalog free tier | 16/141 | 16/141 | 0.00 |
| [minimaxai/minimax-m3.1-flash](free/minimax-m3.1-flash/README.md) | MiniMax | NVIDIA API Catalog free tier | 99/141 | 99/141 | 0.00 |
| [mistralai/mistral-large-4-1t-a52b](free/mistral-large-4/README.md) | Mistral AI | NVIDIA API Catalog free tier | 107/141 | 107/141 | 0.00 |
| [stepfun-ai/step-5-preview](free/step-5-preview/README.md) | StepFun | NVIDIA API Catalog free tier | 66/141 | 66/141 | 0.00 |
| [moonshotai/kimi-k3.1-pro](free/kimi-k3.1-pro/README.md) | Moonshot AI | NVIDIA API Catalog free tier | 97/141 | 97/141 | 0.00 |
| [z-ai/glm-5.3-flash](free/glm-5.3-flash/README.md) | Zhipu AI (Z.ai) | NVIDIA API Catalog free tier | 90/141 | 101/141 | 0.00 |
| [qwen/qwen3.8-27b](free/qwen3.8-27b/README.md) | Alibaba (Qwen) | Groq free tier | 38/141 | 50/141 | 0.00 |
| [gemma-4-31b-it](free/gemma-4-31b/README.md) | Google | Google AI Studio free tier | 70/141 | 70/141 | 0.00 |
| [gemma-4-26b-a4b-it](free/gemma-4-26b-a4b/README.md) | Google | Google AI Studio free tier | 56/141 | 56/141 | 0.00 |
| [gemini-3.1-flash-lite](free/gemini-3.1-flash-lite/README.md) | Google | Google AI Studio free tier | 45/141 | 45/141 | 0.00 |
| [gemini-3.5-flash](free/gemini-3.5-flash/README.md) | Google | Google AI Studio free tier | 1/21 | 1/21 | 0.00 |

## Paid models (11)

| Model | Maker | Source | Correct (strict) | Correct (lenient) | Cost US$ |
|---|---|---|---|---|---|
| [gpt-6-luna](paid/gpt-6-luna/README.md) | OpenAI | OpenAI API direct | 128/141 | 128/141 | 0.26 |
| [gpt-6.2-sol](paid/gpt-6.2-sol/README.md) | OpenAI | OpenAI API direct | 138/141 | 138/141 | 3.16 |
| [gpt-6.2-astra](paid/gpt-6.2-astra/README.md) | OpenAI | OpenAI API direct | 138/141 | 138/141 | 3.73 |
| [anthropic/claude-haiku-5.5](paid/claude-haiku-5.5/README.md) | Anthropic | OpenRouter | 58/141 | 135/141 | 0.09 |
| [anthropic/claude-sonnet-5.5](paid/claude-sonnet-5.5/README.md) | Anthropic | OpenRouter | 0/141 | 136/141 | 1.51 |
| [google/gemini-4-hydrogen](paid/gemini-4-hydrogen/README.md) | Google | OpenRouter | 133/141 | 133/141 | 2.04 |
| [qwen/qwen4-max](paid/qwen4-max/README.md) | Alibaba (Qwen) | OpenRouter | 130/141 | 132/141 | 0.99 |
| [meta/muse-ember](paid/muse-ember/README.md) | Meta | OpenRouter | 133/141 | 133/141 | 0.24 |
| [deepseek/deepseek-v4.1-flash-1017](paid/deepseek-v4.1-flash/README.md) | DeepSeek | OpenRouter | 90/141 | 90/141 | 0.70 |
| [tencent/hy4-flash](paid/hy4-flash/README.md) | Tencent | OpenRouter | 119/141 | 119/141 | 0.20 |
| [amazon/nova-2-lite-v1](paid/nova-2-lite/README.md) | Amazon | OpenRouter | 21/141 | 22/141 | 0.07 |

Strict = the headline rule (one JSON object, nothing else). Lenient = the model's own last JSON block, a labelled secondary view. Counts exclude Set X (graph extraction, scored as edge F1 in `evidence/report/`).

Spend ledger (every paid call, with the provider's reported cost): [`evidence/spend_ledger.jsonl`](../spend_ledger.jsonl). Probes that failed (model not enabled, text-only, no reply): [`evidence/probes_failed/`](../probes_failed/).
