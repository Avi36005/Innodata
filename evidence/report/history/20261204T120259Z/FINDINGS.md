# Findings (recomputed by `ofactory report`)

Generated 2026-12-04T12:02:58Z. Every reply is graded with parser 1.4. Each frozen set keeps the versions it was built with:

- `dataset`: benchmark ps2-ownership-1.0, generator 1.0, renderer 1.0, prompt 1.0
- `dataset-v2`: benchmark ps2-ownership-2.2, generator 2.0, renderer 2.2, prompt 1.0
- `dataset-v3`: benchmark ps2-ownership-pack-3.0, generator 3.0, renderer 2.2, prompt 2.0
- `dataset-v4`: benchmark ps2-ownership-hidden-4.0, generator 2.0, renderer 2.2, prompt 2.1, smudge 1.0
- `dataset-v5`: benchmark ps2-ownership-2.2, generator 2.0, renderer 2.2, prompt 1.0, photo 1.0

**Sets** (the neutral on-disk IDs in brackets are what every run ID and sealed ledger uses):

- **Set A** (kb1, 21 items): Level 0: plain arrow charts
- **Set B** (kb2, 36 items): Levels 1-2: group charts and scanned pages
- **Set C** (kb3, 18 items): Compliance pack: threshold screen, largest owner, no-path
- **Set D** (kb4, 18 items): Hidden-stake probe: stained scans (should say 'Cannot determine')
- **Set E** (kb5, 24 items): Level 3: phone-photographed pages
- **Controls A** (kc1, 6 items): Redraw and text-only controls for Set A
- **Controls B** (kc2, 12 items): Redraw and text-only controls for Set B
- **Controls C** (kc3, 6 items): Redraw and text-only controls for Set C
- **Set X** (kx1, 48 items): Graph extraction: chart to edge list

Every number below is `correct / scheduled` unless labelled otherwise. Unanswered items count as incorrect end-to-end and are also listed separately. Scorer fixtures and judge attempts are never included.

## Set D (kb4), hidden-stake probe: does the model say "Cannot determine" only when it should?

| Model | Abstained when the chain's stake was hidden | Guessed a number instead | Right when an irrelevant stake was hidden | Abstained when it could answer | Original right | Cases right on all 3 |
|---|---|---|---|---|---|---|
| gemini-3.1-flash-lite | 6/6 | 0 | 2/6 | 1 | 2/6 | 2/6 |
| gemma-4-26b-a4b-it | 3/6 | 1 | 2/6 | 0 | 3/6 | 2/6 |
| gemma-4-31b-it | 4/6 | 2 | 3/6 | 1 | 3/6 | 2/6 |
| qwen/qwen3.8-27b | 5/6 | 1 | 2/6 | 1 | 1/6 | 1/6 |
| minimaxai/minimax-m3.1-flash | 5/6 | 0 | 5/6 | 0 | 6/6 | 5/6 |
| mistralai/mistral-large-4-1t-a52b | 6/6 | 0 | 6/6 | 0 | 5/6 | 5/6 |
| moonshotai/kimi-k3.1-pro | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |
| nvidia/ising-calibration-1.5-31b | 5/6 | 1 | 0/6 | 9 | 0/6 | 0/6 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 2/6 | 1 | 3/6 | 0 | 3/6 | 2/6 |
| nvidia/nemotron-3.5-bolt-e4b | 0/6 | 6 | 0/6 | 0 | 0/6 | 0/6 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 6/6 | 0 | 5/6 | 0 | 4/6 | 4/6 |
| stepfun-ai/step-5-preview | 3/6 | 2 | 4/6 | 1 | 4/6 | 1/6 |
| z-ai/glm-5.3-flash | 5/6 | 0 | 3/6 | 0 | 3/6 | 2/6 |
| ollama/gemma3n:e4b | 0/6 | 6 | 0/6 | 0 | 0/6 | 0/6 |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 3/6 | 3 | 0/6 | 2 | 0/6 | 0/6 |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 0/6 | 6 | 1/6 | 0 | 1/6 | 0/6 |
| ollama/qwen3.5:9b | 4/6 | 0 | 5/6 | 0 | 4/6 | 4/6 |
| gpt-6-luna | 6/6 | 0 | 5/6 | 0 | 5/6 | 5/6 |
| gpt-6.2-astra | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |
| gpt-6.2-sol | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |
| amazon/nova-2-lite-v1 | 1/6 | 5 | 0/6 | 0 | 0/6 | 0/6 |
| anthropic/claude-haiku-5.5 | 0/6 | 0 | 2/6 | 0 | 2/6 | 0/6 |
| anthropic/claude-sonnet-5.5 | 0/6 | 0 | 0/6 | 0 | 0/6 | 0/6 |
| deepseek/deepseek-v4.1-flash-1017 | 5/6 | 0 | 5/6 | 0 | 5/6 | 5/6 |
| google/gemini-4-hydrogen | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |
| meta/muse-ember | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |
| qwen/qwen4-max | 6/6 | 0 | 5/6 | 0 | 6/6 | 5/6 |
| tencent/hy4-flash | 6/6 | 0 | 6/6 | 0 | 6/6 | 6/6 |

Same question on three versions of one scanned page: all stakes readable; a stain over a stake ON the chain (only right answer: Cannot determine); a stain over a stake OFF the chain (answer unchanged).

## Headline: the 24 one-arrow pairs (answer and path right on BOTH images)

| Model | Pairs completed (both images answered) | Pairs fully correct | Pairs with a reply cut at the token limit | Set A (kb1, 6) | Set B (kb2, 12) | Set C (kb3, 6) | Set E photos (kb5, 6, not in the 24) |
|---|---|---|---|---|---|---|---|
| gemini-3.1-flash-lite | 24/24 | 3/24 | 0 | 3 of 6 completed | 0 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| gemma-4-26b-a4b-it | 24/24 | 6/24 | 16 | 5 of 6 completed | 1 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| gemma-4-31b-it | 24/24 | 8/24 | 4 | 6 of 6 completed | 2 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| qwen/qwen3.8-27b | 24/24 | 4/24 | 0 | 3 of 6 completed | 1 of 12 completed | 0 of 6 completed | 2 of 6 completed |
| minimaxai/minimax-m3.1-flash | 24/24 | 12/24 | 10 | 6 of 6 completed | 5 of 12 completed | 1 of 6 completed | 1 of 6 completed |
| mistralai/mistral-large-4-1t-a52b | 24/24 | 12/24 | 7 | 6 of 6 completed | 4 of 12 completed | 2 of 6 completed | 1 of 6 completed |
| moonshotai/kimi-k3.1-pro | 24/24 | 23/24 | 0 | 6 of 6 completed | 12 of 12 completed | 5 of 6 completed | 5 of 6 completed |
| nvidia/ising-calibration-1.5-31b | 24/24 | 0/24 | 0 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 24/24 | 4/24 | 11 | 3 of 6 completed | 1 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| nvidia/nemotron-3.5-bolt-e4b | 24/24 | 0/24 | 0 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 24/24 | 5/24 | 7 | 3 of 6 completed | 2 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| stepfun-ai/step-5-preview | 24/24 | 3/24 | 8 | 3 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| z-ai/glm-5.3-flash | 24/24 | 9/24 | 11 | 6 of 6 completed | 3 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| ollama/gemma3n:e4b | 24/24 | 0/24 | 0 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 24/24 | 0/24 | 1 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 24/24 | 2/24 | 0 | 2 of 6 completed | 0 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| ollama/qwen3.5:9b | 24/24 | 5/24 | 14 | 1 of 6 completed | 4 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| gpt-6-luna | 24/24 | 21/24 | 0 | 6 of 6 completed | 10 of 12 completed | 5 of 6 completed | 6 of 6 completed |
| gpt-6.2-astra | 24/24 | 24/24 | 0 | 6 of 6 completed | 12 of 12 completed | 6 of 6 completed | 6 of 6 completed |
| gpt-6.2-sol | 24/24 | 24/24 | 0 | 6 of 6 completed | 12 of 12 completed | 6 of 6 completed | 6 of 6 completed |
| amazon/nova-2-lite-v1 | 24/24 | 1/24 | 0 | 1 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| anthropic/claude-haiku-5.5 | 24/24 | 7/24 | 0 | 3 of 6 completed | 4 of 12 completed | 0 of 6 completed | 3 of 6 completed |
| anthropic/claude-sonnet-5.5 | 24/24 | 0/24 | 0 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| deepseek/deepseek-v4.1-flash-1017 | 24/24 | 9/24 | 14 | 5 of 6 completed | 4 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| google/gemini-4-hydrogen | 24/24 | 23/24 | 0 | 6 of 6 completed | 11 of 12 completed | 6 of 6 completed | 5 of 6 completed |
| meta/muse-ember | 24/24 | 22/24 | 1 | 6 of 6 completed | 11 of 12 completed | 5 of 6 completed | 4 of 6 completed |
| qwen/qwen4-max | 24/24 | 21/24 | 0 | 6 of 6 completed | 10 of 12 completed | 5 of 6 completed | 5 of 6 completed |
| tencent/hy4-flash | 24/24 | 17/24 | 2 | 6 of 6 completed | 7 of 12 completed | 4 of 6 completed | 1 of 6 completed |

Recomputed from the raw reply ledgers by `ofactory report`. A pair counts as completed only when both images were answered; an unrun pair is never counted as right or wrong. A reply cut at the token limit (the model was still thinking) counts as answered and wrong; see the budget check below.

## Set X (kx1): graph extraction, chart to edge list

Micro F1 over (owner, owned, stake) triples, by level. *Cut* = replies stopped at the token limit (scored as empty). *Unparsed* = not a bare JSON object (strict rule). The format-lenient column reads the model's own last fenced JSON block instead; it is secondary and never the headline.

| Run | Level | Charts | F1 (strict) | Exact graphs | Reversed arrows | Wrong stakes | Cut | Unparsed | F1 (format-lenient, secondary) |
|---|---|---|---|---|---|---|---|---|---|
| kx1__google-gemini-3.1-flash-lite | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__google-gemini-3.1-flash-lite | 1 | 12 | 0.747 | 3 | 0 | 12 | 0 | 0 | 0.747 |
| kx1__google-gemini-3.1-flash-lite | 2 | 24 | 0.68 | 4 | 0 | 29 | 0 | 0 | 0.68 |
| kx1__google-gemma-4-26b-a4b-it | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__google-gemma-4-26b-a4b-it | 1 | 12 | 0.481 | 3 | 0 | 2 | 7 | 0 | 0.481 |
| kx1__google-gemma-4-26b-a4b-it | 2 | 24 | 0.43 | 4 | 0 | 6 | 14 | 0 | 0.43 |
| kx1__google-gemma-4-31b-it | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__google-gemma-4-31b-it | 1 | 12 | 0.661 | 4 | 0 | 9 | 3 | 0 | 0.661 |
| kx1__google-gemma-4-31b-it | 2 | 24 | 0.735 | 6 | 0 | 12 | 3 | 0 | 0.735 |
| kx1__groq-qwen-qwen3.8-27b | 0 | 12 | 0.968 | 10 | 0 | 0 | 0 | 0 | 0.968 |
| kx1__groq-qwen-qwen3.8-27b | 1 | 12 | 0.669 | 3 | 0 | 14 | 0 | 0 | 0.669 |
| kx1__groq-qwen-qwen3.8-27b | 2 | 24 | 0.664 | 2 | 0 | 28 | 0 | 0 | 0.664 |
| kx1__nvidia-minimaxai-minimax-m3.1-flash | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-minimaxai-minimax-m3.1-flash | 1 | 12 | 0.66 | 6 | 0 | 2 | 5 | 0 | 0.66 |
| kx1__nvidia-minimaxai-minimax-m3.1-flash | 2 | 24 | 0.62 | 6 | 0 | 8 | 10 | 0 | 0.62 |
| kx1__nvidia-mistralai-mistral-large-4-1t-a52b | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-mistralai-mistral-large-4-1t-a52b | 1 | 12 | 0.65 | 6 | 0 | 0 | 5 | 0 | 0.65 |
| kx1__nvidia-mistralai-mistral-large-4-1t-a52b | 2 | 24 | 0.6 | 6 | 0 | 9 | 11 | 1 | 0.6 |
| kx1__nvidia-moonshotai-kimi-k3.1-pro | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-moonshotai-kimi-k3.1-pro | 1 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-moonshotai-kimi-k3.1-pro | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-nvidia-ising-calibration-1.5-31b | 0 | 12 | 0.337 | 1 | 0 | 3 | 0 | 7 | 0.337 |
| kx1__nvidia-nvidia-ising-calibration-1.5-31b | 1 | 12 | 0.155 | 0 | 0 | 1 | 0 | 10 | 0.155 |
| kx1__nvidia-nvidia-ising-calibration-1.5-31b | 2 | 24 | 0.254 | 0 | 0 | 6 | 0 | 17 | 0.254 |
| kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning | 0 | 12 | 0.692 | 3 | 0 | 1 | 4 | 0 | 0.692 |
| kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning | 1 | 12 | 0.603 | 3 | 0 | 3 | 5 | 0 | 0.603 |
| kx1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning | 2 | 24 | 0.33 | 2 | 0 | 4 | 17 | 0 | 0.33 |
| kx1__nvidia-nvidia-nemotron-3.5-bolt-e4b | 0 | 12 | 0.646 | 2 | 0 | 1 | 0 | 0 | 0.646 |
| kx1__nvidia-nvidia-nemotron-3.5-bolt-e4b | 1 | 12 | 0.226 | 0 | 17 | 15 | 0 | 1 | 0.226 |
| kx1__nvidia-nvidia-nemotron-3.5-bolt-e4b | 2 | 24 | 0.291 | 0 | 7 | 35 | 0 | 0 | 0.291 |
| kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b | 0 | 12 | 0.867 | 8 | 0 | 0 | 2 | 0 | 0.867 |
| kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b | 1 | 12 | 0.647 | 3 | 0 | 6 | 2 | 0 | 0.647 |
| kx1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b | 2 | 24 | 0.566 | 3 | 0 | 17 | 8 | 0 | 0.566 |
| kx1__nvidia-stepfun-ai-step-5-preview | 0 | 12 | 0.673 | 4 | 0 | 1 | 3 | 0 | 0.673 |
| kx1__nvidia-stepfun-ai-step-5-preview | 1 | 12 | 0.52 | 2 | 0 | 7 | 5 | 0 | 0.52 |
| kx1__nvidia-stepfun-ai-step-5-preview | 2 | 24 | 0.359 | 1 | 0 | 6 | 14 | 0 | 0.359 |
| kx1__nvidia-z-ai-glm-5.3-flash | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__nvidia-z-ai-glm-5.3-flash | 1 | 12 | 0.68 | 7 | 0 | 0 | 5 | 0 | 0.68 |
| kx1__nvidia-z-ai-glm-5.3-flash | 2 | 24 | 0.679 | 10 | 0 | 6 | 10 | 0 | 0.679 |
| kx1__ollama-gemma3n-e4b | 0 | 12 | 0.463 | 1 | 5 | 6 | 0 | 0 | 0.463 |
| kx1__ollama-gemma3n-e4b | 1 | 12 | 0.337 | 0 | 2 | 11 | 0 | 0 | 0.337 |
| kx1__ollama-gemma3n-e4b | 2 | 24 | 0.277 | 0 | 17 | 14 | 0 | 0 | 0.277 |
| kx1__ollama-qwen3-vl-4b-instruct-q4_K_M | 0 | 12 | 0.693 | 3 | 0 | 8 | 0 | 0 | 0.693 |
| kx1__ollama-qwen3-vl-4b-instruct-q4_K_M | 1 | 12 | 0.552 | 3 | 0 | 22 | 0 | 0 | 0.552 |
| kx1__ollama-qwen3-vl-4b-instruct-q4_K_M | 2 | 24 | 0.609 | 3 | 0 | 33 | 0 | 0 | 0.609 |
| kx1__ollama-qwen3-vl-8b-instruct-q4_K_M | 0 | 12 | 0.754 | 3 | 0 | 6 | 0 | 0 | 0.754 |
| kx1__ollama-qwen3-vl-8b-instruct-q4_K_M | 1 | 12 | 0.72 | 3 | 0 | 12 | 0 | 0 | 0.72 |
| kx1__ollama-qwen3-vl-8b-instruct-q4_K_M | 2 | 24 | 0.678 | 4 | 0 | 27 | 0 | 0 | 0.678 |
| kx1__ollama-qwen3.5-9b-nothink | 0 | 12 | 0.0 | 0 | 0 | 0 | 0 | 12 | 0.928 |
| kx1__ollama-qwen3.5-9b-nothink | 1 | 12 | 0.286 | 2 | 0 | 0 | 0 | 10 | 0.7 |
| kx1__ollama-qwen3.5-9b-nothink | 2 | 24 | 0.684 | 4 | 0 | 34 | 0 | 0 | 0.684 |
| kx1__ollama-qwen3.5-9b-think | 0 | 12 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| kx1__ollama-qwen3.5-9b-think | 1 | 12 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0.0 |
| kx1__ollama-qwen3.5-9b-think | 2 | 24 | 1.0 | 1 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6-luna | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6-luna | 1 | 12 | 0.985 | 11 | 0 | 0 | 0 | 0 | 0.985 |
| kx1__openai-gpt-6-luna | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6.2-astra | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6.2-astra | 1 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6.2-astra | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6.2-sol | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openai-gpt-6.2-sol | 1 | 12 | 0.97 | 11 | 0 | 2 | 0 | 0 | 0.97 |
| kx1__openai-gpt-6.2-sol | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-amazon-nova-2-lite-v1 | 0 | 12 | 0.651 | 1 | 0 | 5 | 0 | 0 | 0.651 |
| kx1__openrouter-amazon-nova-2-lite-v1 | 1 | 12 | 0.491 | 2 | 1 | 20 | 0 | 0 | 0.491 |
| kx1__openrouter-amazon-nova-2-lite-v1 | 2 | 24 | 0.464 | 0 | 0 | 35 | 0 | 0 | 0.464 |
| kx1__openrouter-anthropic-claude-haiku-5.5 | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-anthropic-claude-haiku-5.5 | 1 | 12 | 0.961 | 11 | 0 | 0 | 0 | 1 | 1.0 |
| kx1__openrouter-anthropic-claude-haiku-5.5 | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-anthropic-claude-sonnet-5.5 | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-anthropic-claude-sonnet-5.5 | 1 | 12 | 0.653 | 6 | 0 | 0 | 0 | 6 | 1.0 |
| kx1__openrouter-anthropic-claude-sonnet-5.5 | 2 | 24 | 0.65 | 12 | 0 | 0 | 0 | 12 | 1.0 |
| kx1__openrouter-deepseek-deepseek-v4.1-flash-1017 | 0 | 12 | 0.949 | 11 | 0 | 0 | 1 | 0 | 0.949 |
| kx1__openrouter-deepseek-deepseek-v4.1-flash-1017 | 1 | 12 | 0.6 | 5 | 0 | 0 | 6 | 0 | 0.6 |
| kx1__openrouter-deepseek-deepseek-v4.1-flash-1017 | 2 | 24 | 0.458 | 5 | 0 | 4 | 15 | 1 | 0.458 |
| kx1__openrouter-google-gemini-4-hydrogen | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-google-gemini-4-hydrogen | 1 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-google-gemini-4-hydrogen | 2 | 24 | 0.986 | 23 | 0 | 2 | 0 | 0 | 0.986 |
| kx1__openrouter-meta-muse-ember | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-meta-muse-ember | 1 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-meta-muse-ember | 2 | 24 | 0.939 | 18 | 0 | 11 | 1 | 0 | 0.939 |
| kx1__openrouter-qwen-qwen4-max | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-qwen-qwen4-max | 1 | 12 | 0.985 | 11 | 0 | 0 | 0 | 0 | 0.985 |
| kx1__openrouter-qwen-qwen4-max | 2 | 24 | 1.0 | 24 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-tencent-hy4-flash | 0 | 12 | 1.0 | 12 | 0 | 0 | 0 | 0 | 1.0 |
| kx1__openrouter-tencent-hy4-flash | 1 | 12 | 0.842 | 7 | 0 | 4 | 2 | 0 | 0.842 |
| kx1__openrouter-tencent-hy4-flash | 2 | 24 | 0.88 | 16 | 0 | 6 | 2 | 0 | 0.88 |

## Budget check (secondary, never the headline)

Some reasoning models spent the whole 16k-token output budget thinking and returned no answer; those count as wrong in every table above. Each such item was re-sent once with a larger budget into a separate run (`<run>__budget<N>k`). The retry is a fresh attempt (provider decoding is not exactly repeatable) and only cut items get it, so this view is an upper bound, not a fair re-ranking.

| Model | Bundle | Cut at 16k | Re-sent | Answered at larger budget | Still cut | Right before | Right after |
|---|---|---|---|---|---|---|---|
| minimaxai/minimax-m3.1-flash | Set A (kb1) | 1 | 1 | 1 | 0 | 0 | 0 |
| minimaxai/minimax-m3.1-flash | Set B (kb2) | 10 | 10 | 7 | 3 | 0 | 3 |
| minimaxai/minimax-m3.1-flash | Set C (kb3) | 8 | 8 | 2 | 6 | 0 | 0 |
| minimaxai/minimax-m3.1-flash | Set D (kb4) | 1 | 1 | 0 | 1 | 0 | 0 |
| minimaxai/minimax-m3.1-flash | Set E (kb5) | 6 | 6 | 5 | 1 | 0 | 1 |
| minimaxai/minimax-m3.1-flash | Controls B (kc2) | 2 | 2 | 2 | 0 | 0 | 1 |
| minimaxai/minimax-m3.1-flash | Controls C (kc3) | 1 | 1 | 1 | 0 | 0 | 0 |
| minimaxai/minimax-m3.1-flash | Set X (kx1) | 15 | 15 | 6 | 9 | 0 | 0 |
| minimaxai/minimax-m3.1-flash | scale-v2-L1 | 35 | 35 | 26 | 9 | 0 | 11 |
| minimaxai/minimax-m3.1-flash | scale-v2-L2 | 49 | 49 | 22 | 25 | 0 | 12 |
| minimaxai/minimax-m3.1-flash | scale-v3-L3 | 44 | 44 | 24 | 19 | 0 | 9 |
| mistralai/mistral-large-4-1t-a52b | Set B (kb2) | 3 | 3 | 3 | 0 | 0 | 2 |
| mistralai/mistral-large-4-1t-a52b | Set C (kb3) | 6 | 6 | 6 | 0 | 0 | 4 |
| mistralai/mistral-large-4-1t-a52b | Controls C (kc3) | 1 | 1 | 1 | 0 | 0 | 1 |
| mistralai/mistral-large-4-1t-a52b | Set X (kx1) | 16 | 14 | 14 | 0 | 0 | 4 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set A (kb1) | 2 | 2 | 1 | 1 | 0 | 0 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set B (kb2) | 12 | 12 | 5 | 7 | 0 | 2 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set C (kb3) | 9 | 9 | 2 | 7 | 0 | 0 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set D (kb4) | 6 | 6 | 5 | 1 | 0 | 1 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set E (kb5) | 7 | 7 | 1 | 6 | 0 | 0 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Controls A (kc1) | 1 | 1 | 1 | 0 | 0 | 1 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Controls B (kc2) | 5 | 5 | 3 | 2 | 0 | 1 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | Set X (kx1) | 26 | 26 | 7 | 19 | 0 | 0 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | scale-v1 | 21 | 21 | 15 | 6 | 0 | 4 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | scale-v2-L1 | 70 | 70 | 35 | 35 | 0 | 7 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | scale-v2-L2 | 61 | 61 | 33 | 28 | 0 | 6 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | scale-v3-L3 | 55 | 55 | 29 | 26 | 0 | 2 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Set B (kb2) | 7 | 7 | 7 | 0 | 0 | 1 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Set C (kb3) | 3 | 3 | 3 | 0 | 0 | 1 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Set E (kb5) | 2 | 2 | 2 | 0 | 0 | 0 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Controls B (kc2) | 2 | 2 | 2 | 0 | 0 | 1 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Controls C (kc3) | 1 | 1 | 1 | 0 | 0 | 0 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | Set X (kx1) | 12 | 12 | 11 | 1 | 0 | 1 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | scale-v1 | 10 | 10 | 10 | 0 | 0 | 7 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | scale-v2-L1 | 21 | 21 | 21 | 0 | 0 | 6 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | scale-v2-L2 | 22 | 22 | 20 | 2 | 0 | 8 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | scale-v3-L3 | 29 | 29 | 29 | 0 | 0 | 7 |
| ollama/qwen3.5:9b | Set A (kb1) | 5 | 5 | 1 | 4 | 0 | 0 |
| ollama/qwen3.5:9b | Set B (kb2) | 11 | 11 | 3 | 8 | 0 | 0 |
| ollama/qwen3.5:9b | Set C (kb3) | 9 | 9 | 2 | 7 | 0 | 0 |
| ollama/qwen3.5:9b | Set D (kb4) | 5 | 5 | 0 | 5 | 0 | 0 |
| ollama/qwen3.5:9b | Set E (kb5) | 4 | 4 | 0 | 4 | 0 | 0 |
| ollama/qwen3.5:9b | Controls B (kc2) | 2 | 2 | 0 | 2 | 0 | 0 |
| ollama/qwen3.5:9b | Controls C (kc3) | 2 | 2 | 0 | 2 | 0 | 0 |
| stepfun-ai/step-5-preview | Set A (kb1) | 2 | 2 | 2 | 0 | 0 | 0 |
| stepfun-ai/step-5-preview | Set B (kb2) | 10 | 10 | 9 | 1 | 0 | 2 |
| stepfun-ai/step-5-preview | Set C (kb3) | 5 | 5 | 5 | 0 | 0 | 0 |
| stepfun-ai/step-5-preview | Set D (kb4) | 3 | 3 | 3 | 0 | 0 | 1 |
| stepfun-ai/step-5-preview | Set E (kb5) | 2 | 2 | 2 | 0 | 0 | 0 |
| stepfun-ai/step-5-preview | Controls B (kc2) | 2 | 2 | 2 | 0 | 0 | 0 |
| stepfun-ai/step-5-preview | Controls C (kc3) | 1 | 1 | 1 | 0 | 0 | 0 |
| stepfun-ai/step-5-preview | Set X (kx1) | 22 | 22 | 20 | 2 | 0 | 0 |

Headline pairs fully correct /24, 16k budget → with the retry: minimaxai/minimax-m3.1-flash 12 → 13; mistralai/mistral-large-4-1t-a52b 12 → 15; nvidia/nemotron-3.5-super-vl-120b-a12b 5 → 6.

## gemini-3.1-flash-lite · remote-free · run `kb1__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 9/12 (75.0%) | 12/12 (100.0%) | 9/12 (75.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 3/4 (75.0%) | 4/4 (100.0%) | 3/4 (75.0%) |
| Two-path total | 2/4 (50.0%) | 4/4 (100.0%) | 2/4 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 9/12 (75.0%), answer 9/12 (75.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 3.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✓ image=✗, intermediary:10009 text=✗ image=✓.
- Failure categories: {'correct': 9, 'evidence_only': 3}; evidence errors: {}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 2, 'largest_path_only': 1}.

## gemma-4-26b-a4b-it · remote-free · run `kb1__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/3 (66.7%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✗ image=✗, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 11, 'empty': 1}; evidence errors: {}.

## gemma-4-31b-it · remote-free · run `kb1__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## qwen/qwen3.8-27b · remote-free · run `kb1__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 7/12 (58.3%) | 11/12 (91.7%) | 7/12 (58.3%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 0/4 (0.0%) | 4/4 (100.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 7/12 (58.3%), answer 7/12 (58.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 4.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 4/6 (66.7%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 7, 'both_wrong': 1, 'evidence_only': 4}; evidence errors: {'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 5}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kb1__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kb1__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kb1__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kb1__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 2/12 (16.7%) | 1/12 (8.3%) |
| Name the intermediary | 3/4 (75.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 2/4 (50.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 4; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 4/5 (80.0%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✓ image=✗.
- Failure categories: {'answer_only': 4, 'both_wrong': 5, 'evidence_only': 1, 'unreadable': 1, 'correct': 1}; evidence errors: {'extra_path': 2, 'no_paths': 1, 'wrong_path': 6}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'format:not_a_percentage': 1, 'unexplained': 4, 'other_child_of_source': 1}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/12 (66.7%) | 8/12 (66.7%) | 8/12 (66.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/12 (66.7%), answer 8/12 (66.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 0/2 (0.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 8, 'both_wrong': 3, 'empty': 1}; evidence errors: {'extra_path': 2, 'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 2, 'format:number_for_name_question': 1}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kb1__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 6/12 (50.0%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 0/12 (0.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 6.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: single_path:20008 text=✗ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✗ image=✗.
- Failure categories: {'both_wrong': 6, 'evidence_only': 6}; evidence errors: {'wrong_path': 5, 'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 8, 'format:number_for_name_question': 4}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kb1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 9/12 (75.0%) | 9/12 (75.0%) | 9/12 (75.0%) |
| Name the intermediary | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 9/12 (75.0%), answer 9/12 (75.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✗.
- Failure categories: {'correct': 9, 'both_wrong': 3}; evidence errors: {'extra_path': 2, 'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 1, 'other_child_of_source': 1, 'format:number_for_name_question': 1}.

## stepfun-ai/step-5-preview · remote-free · run `kb1__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 9/12 (75.0%) | 8/12 (66.7%) | 8/12 (66.7%) |
| Name the intermediary | 3/4 (75.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/12 (66.7%), answer 9/12 (75.0%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/2 (50.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✗.
- Failure categories: {'correct': 8, 'both_wrong': 2, 'answer_only': 1, 'empty': 1}; evidence errors: {'extra_path': 2, 'missing_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 1, 'largest_path_only': 1}.

## z-ai/glm-5.3-flash · remote-free · run `kb1__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## ollama/gemma3n:e4b · local · run `kb1__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 2/12 (16.7%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 0/12 (0.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 2/6 (33.3%).
- Redraw control (diagnostic subset): answer stable 0/3 (0.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: single_path:20008 text=✗ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✓ image=✗.
- Failure categories: {'both_wrong': 10, 'evidence_only': 2}; evidence errors: {'extra_path': 1, 'wrong_path': 8, 'missing_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 6, 'format:missing_percent_sign': 2, 'format:number_for_name_question': 4}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kb1__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 5/12 (41.7%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 0/12 (0.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 5.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/6 (50.0%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: single_path:20008 text=✗ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✗ image=✗.
- Failure categories: {'both_wrong': 7, 'evidence_only': 5}; evidence errors: {'extra_path': 3, 'wrong_path': 4}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 7, 'last_stake_only': 2, 'format:number_for_name_question': 3}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kb1__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/6 (33.3%).**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 9/12 (75.0%) | 4/12 (33.3%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 4/4 (100.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/12 (33.3%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 5.
- Changed pairs jointly correct on both images: 2/6 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 0/3 (0.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✗ image=✓.
- Failure categories: {'both_wrong': 3, 'evidence_only': 5, 'correct': 4}; evidence errors: {'extra_path': 3}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 8}.

## ollama/qwen3.5:9b · local · run `kb1__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Name the intermediary | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/12 (66.7%), answer 8/12 (66.7%).
- Coverage: 12 scheduled, 12 answered, 6 invalid or refused, 0 infrastructure errors, 0 unrun, 2 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 1/1 (100.0%).
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✓ image=✗, intermediary:10009 text=✗ image=✗.
- Failure categories: {'correct': 6, 'empty': 2, 'extra_text': 4}; evidence errors: {}.

## gpt-6-luna · frontier · run `kb1__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0045.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kb1__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.2324.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kb1__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0602.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kb1__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0083.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 4/12 (33.3%) | 3/12 (25.0%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 4/6 (66.7%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✓ image=✓.
- Failure categories: {'both_wrong': 7, 'evidence_only': 1, 'answer_only': 1, 'correct': 3}; evidence errors: {'extra_path': 3, 'wrong_path': 5}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 7, 'other_child_of_source': 1}.

## anthropic/claude-haiku-5.5 · frontier · run `kb1__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0057.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/12 (66.7%) | 8/12 (66.7%) | 8/12 (66.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 4 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/3 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✓ image=✗.
- Failure categories: {'correct': 8, 'extra_text': 4}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kb1__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.096.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 12 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: single_path:20008 text=✗ image=✗, two_path_total:30000 text=✗ image=✗, intermediary:10009 text=✗ image=✗.
- Failure categories: {'extra_text': 12}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kb1__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0415.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 11, 'empty': 1}; evidence errors: {}.

## google/gemini-4-hydrogen · frontier · run `kb1__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1092.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## meta/muse-ember · frontier · run `kb1__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0118.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kb1__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0634.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## tencent/hy4-flash · frontier · run `kb1__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0154.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 3/3 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: single_path:20008 text=✓ image=✓, two_path_total:30000 text=✓ image=✓, intermediary:10009 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gemini-3.1-flash-lite · remote-free · run `kb2__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/24 (20.8%) | 12/24 (50.0%) | 5/24 (20.8%) |
| Name the intermediary | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| One-chain percentage | 2/8 (25.0%) | 6/8 (75.0%) | 2/8 (25.0%) |
| Two-path total | 0/8 (0.0%) | 3/8 (37.5%) | 0/8 (0.0%) |
| Level 1 | 3/12 (25.0%) | 6/12 (50.0%) | 3/12 (25.0%) |
| Level 2 | 2/12 (16.7%) | 6/12 (50.0%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/24 (20.8%), answer 5/24 (20.8%).
- Coverage: 24 scheduled, 24 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 7.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 7/11 (63.6%).
- Redraw control (diagnostic subset): answer stable 0/5 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 11, 'evidence_only': 7, 'malformed_json': 1, 'correct': 5}; evidence errors: {'wrong_path': 10, 'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 4, 'unexplained': 13, 'largest_path_only': 1}.

## gemma-4-26b-a4b-it · remote-free · run `kb2__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/12 (8.3%).**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/24 (20.8%) | 5/24 (20.8%) | 5/24 (20.8%) |
| Name the intermediary | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| One-chain percentage | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| Two-path total | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| Level 1 | 3/12 (25.0%) | 3/12 (25.0%) | 3/12 (25.0%) |
| Level 2 | 2/12 (16.7%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/24 (20.8%), answer 5/24 (20.8%).
- Coverage: 24 scheduled, 24 answered, 17 invalid or refused, 0 infrastructure errors, 0 unrun, 17 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/12 (8.3%); answer changed between the two images (parseable pairs, not a correctness measure): 1/2 (50.0%).
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✗ image=✓, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✓ image=✗.
- Failure categories: {'empty': 17, 'correct': 5, 'both_wrong': 2}; evidence errors: {'wrong_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'unexplained': 1}.

## gemma-4-31b-it · remote-free · run `kb2__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/12 (16.7%).**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 10/24 (41.7%) | 10/24 (41.7%) | 10/24 (41.7%) |
| Name the intermediary | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| One-chain percentage | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Two-path total | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| Level 1 | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Level 2 | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 10/24 (41.7%), answer 10/24 (41.7%).
- Coverage: 24 scheduled, 24 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 2/12 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 6/10 (60.0%).
- Redraw control (diagnostic subset): answer stable 3/6 (50.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 11, 'correct': 10, 'empty': 3}; evidence errors: {'wrong_path': 5, 'extra_path': 4, 'no_paths': 1, 'duplicate_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 3, 'unexplained': 8}.

## qwen/qwen3.8-27b · remote-free · run `kb2__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/12 (8.3%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/24 (20.8%) | 12/24 (50.0%) | 5/24 (20.8%) |
| Name the intermediary | 5/8 (62.5%) | 5/8 (62.5%) | 5/8 (62.5%) |
| One-chain percentage | 0/8 (0.0%) | 3/8 (37.5%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 4/8 (50.0%) | 0/8 (0.0%) |
| Level 1 | 3/12 (25.0%) | 8/12 (66.7%) | 3/12 (25.0%) |
| Level 2 | 2/12 (16.7%) | 4/12 (33.3%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/24 (20.8%), answer 5/24 (20.8%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 7.
- Changed pairs jointly correct on both images: 1/12 (8.3%); answer changed between the two images (parseable pairs, not a correctness measure): 7/12 (58.3%).
- Redraw control (diagnostic subset): answer stable 3/6 (50.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 12, 'evidence_only': 7, 'correct': 5}; evidence errors: {'wrong_path': 11, 'no_paths': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 3, 'unexplained': 16}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kb2__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/12 (41.7%).**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 14/24 (58.3%) | 15/24 (62.5%) | 14/24 (58.3%) |
| Name the intermediary | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| One-chain percentage | 7/8 (87.5%) | 8/8 (100.0%) | 7/8 (87.5%) |
| Two-path total | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Level 1 | 7/12 (58.3%) | 8/12 (66.7%) | 7/12 (58.3%) |
| Level 2 | 7/12 (58.3%) | 7/12 (58.3%) | 7/12 (58.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 14/24 (58.3%), answer 14/24 (58.3%).
- Coverage: 24 scheduled, 24 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 5/12 (41.7%); answer changed between the two images (parseable pairs, not a correctness measure): 6/7 (85.7%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 8, 'correct': 14, 'both_wrong': 1, 'evidence_only': 1}; evidence errors: {'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'unexplained': 1}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kb2__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/12 (33.3%).**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 15/24 (62.5%) | 15/24 (62.5%) | 15/24 (62.5%) |
| Name the intermediary | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| One-chain percentage | 6/8 (75.0%) | 6/8 (75.0%) | 6/8 (75.0%) |
| Two-path total | 5/8 (62.5%) | 5/8 (62.5%) | 5/8 (62.5%) |
| Level 1 | 7/12 (58.3%) | 7/12 (58.3%) | 7/12 (58.3%) |
| Level 2 | 8/12 (66.7%) | 8/12 (66.7%) | 8/12 (66.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 15/24 (62.5%), answer 15/24 (62.5%).
- Coverage: 24 scheduled, 24 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 4/12 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 4/9 (44.4%).
- Redraw control (diagnostic subset): answer stable 4/5 (80.0%); correct and stable 3/6 (50.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 6, 'correct': 15, 'empty': 3}; evidence errors: {'wrong_path': 6}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 4, 'unexplained': 2}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kb2__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 12/12 (100.0%).**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 24/24 (100.0%) | 24/24 (100.0%) | 24/24 (100.0%) |
| Name the intermediary | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| One-chain percentage | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Level 2 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 24/24 (100.0%), answer 24/24 (100.0%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 12/12 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 12/12 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'correct': 24}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kb2__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/24 (12.5%) | 1/24 (4.2%) | 0/24 (0.0%) |
| Name the intermediary | 3/8 (37.5%) | 0/8 (0.0%) | 0/8 (0.0%) |
| One-chain percentage | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Level 1 | 2/12 (16.7%) | 1/12 (8.3%) | 0/12 (0.0%) |
| Level 2 | 1/12 (8.3%) | 0/12 (0.0%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/24 (0.0%), answer 3/24 (12.5%).
- Coverage: 24 scheduled, 24 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 3; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/11 (45.5%).
- Redraw control (diagnostic subset): answer stable 3/6 (50.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'both_wrong': 19, 'evidence_only': 1, 'unreadable': 1, 'answer_only': 3}; evidence errors: {'wrong_path': 11, 'no_paths': 9, 'missing_path': 1, 'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 3, 'unexplained': 14, 'format:not_a_percentage': 2, 'other_owner_of_target': 1}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/12 (8.3%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/24 (33.3%) | 8/24 (33.3%) | 8/24 (33.3%) |
| Name the intermediary | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| One-chain percentage | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| Two-path total | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| Level 1 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Level 2 | 2/12 (16.7%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/24 (33.3%), answer 8/24 (33.3%).
- Coverage: 24 scheduled, 24 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/12 (8.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 1/2 (50.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 8, 'both_wrong': 8, 'correct': 8}; evidence errors: {'wrong_path': 5, 'extra_path': 3}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 6, 'format:number_for_name_question': 1, 'other_child_of_source': 1}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kb2__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/24 (0.0%) | 2/24 (8.3%) | 0/24 (0.0%) |
| Name the intermediary | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| One-chain percentage | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Level 1 | 0/12 (0.0%) | 1/12 (8.3%) | 0/12 (0.0%) |
| Level 2 | 0/12 (0.0%) | 1/12 (8.3%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/24 (0.0%), answer 0/24 (0.0%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 9/12 (75.0%).
- Redraw control (diagnostic subset): answer stable 0/6 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'both_wrong': 22, 'evidence_only': 2}; evidence errors: {'wrong_path': 20, 'extra_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'format:number_for_name_question': 8, 'unexplained': 16}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kb2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/12 (16.7%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 9/24 (37.5%) | 9/24 (37.5%) | 9/24 (37.5%) |
| Name the intermediary | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| One-chain percentage | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Two-path total | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| Level 1 | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Level 2 | 4/12 (33.3%) | 4/12 (33.3%) | 4/12 (33.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 9/24 (37.5%), answer 9/24 (37.5%).
- Coverage: 24 scheduled, 24 answered, 6 invalid or refused, 0 infrastructure errors, 0 unrun, 6 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 2/12 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 6/8 (75.0%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 9, 'empty': 5, 'correct': 9, 'malformed_json': 1}; evidence errors: {'wrong_path': 6, 'duplicate_path': 2, 'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 3, 'unexplained': 5, 'reverse_trap_path': 1}.

## stepfun-ai/step-5-preview · remote-free · run `kb2__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/24 (16.7%) | 5/24 (20.8%) | 4/24 (16.7%) |
| Name the intermediary | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| One-chain percentage | 1/8 (12.5%) | 1/8 (12.5%) | 1/8 (12.5%) |
| Two-path total | 1/8 (12.5%) | 2/8 (25.0%) | 1/8 (12.5%) |
| Level 1 | 4/12 (33.3%) | 5/12 (41.7%) | 4/12 (33.3%) |
| Level 2 | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/24 (16.7%), answer 4/24 (16.7%).
- Coverage: 24 scheduled, 24 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/7 (71.4%).
- Redraw control (diagnostic subset): answer stable 0/2 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✗, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 8, 'both_wrong': 11, 'evidence_only': 1, 'correct': 4}; evidence errors: {'wrong_path': 9, 'extra_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 10, 'other_child_of_source': 2}.

## z-ai/glm-5.3-flash · remote-free · run `kb2__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/12 (25.0%).**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/24 (50.0%) | 12/24 (50.0%) | 12/24 (50.0%) |
| Name the intermediary | 2/8 (25.0%) | 2/8 (25.0%) | 2/8 (25.0%) |
| One-chain percentage | 6/8 (75.0%) | 6/8 (75.0%) | 6/8 (75.0%) |
| Two-path total | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Level 1 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Level 2 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 14/24 (58.3%), answer 14/24 (58.3%).
- Coverage: 24 scheduled, 24 answered, 11 invalid or refused, 0 infrastructure errors, 0 unrun, 9 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/12 (25.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/4 (75.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 9, 'correct': 12, 'both_wrong': 1, 'extra_text': 2}; evidence errors: {'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1}.

## ollama/gemma3n:e4b · local · run `kb2__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/24 (0.0%) | 2/24 (8.3%) | 0/24 (0.0%) |
| Name the intermediary | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| One-chain percentage | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| Level 1 | 0/12 (0.0%) | 1/12 (8.3%) | 0/12 (0.0%) |
| Level 2 | 0/12 (0.0%) | 1/12 (8.3%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/24 (0.0%), answer 0/24 (0.0%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 4/12 (33.3%).
- Redraw control (diagnostic subset): answer stable 1/6 (16.7%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✓ image=✗.
- Failure categories: {'both_wrong': 22, 'evidence_only': 2}; evidence errors: {'wrong_path': 19, 'unknown_node': 3}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'format:number_for_name_question': 7, 'unexplained': 17}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kb2__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 1/24 (4.2%) | 4/24 (16.7%) | 0/24 (0.0%) |
| Name the intermediary | 1/8 (12.5%) | 2/8 (25.0%) | 0/8 (0.0%) |
| One-chain percentage | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Level 1 | 0/12 (0.0%) | 4/12 (33.3%) | 0/12 (0.0%) |
| Level 2 | 1/12 (8.3%) | 0/12 (0.0%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/24 (0.0%), answer 1/24 (4.2%).
- Coverage: 24 scheduled, 24 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 4.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/11 (27.3%).
- Redraw control (diagnostic subset): answer stable 4/5 (80.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'both_wrong': 18, 'evidence_only': 4, 'malformed_json': 1, 'answer_only': 1}; evidence errors: {'wrong_path': 15, 'extra_path': 3, 'duplicate_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'unexplained': 10, 'last_stake_only': 5, 'format:number_for_name_question': 4, 'other_owner_of_target': 2}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kb2__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/24 (12.5%) | 8/24 (33.3%) | 3/24 (12.5%) |
| Name the intermediary | 3/8 (37.5%) | 4/8 (50.0%) | 3/8 (37.5%) |
| One-chain percentage | 0/8 (0.0%) | 2/8 (25.0%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 2/8 (25.0%) | 0/8 (0.0%) |
| Level 1 | 2/12 (16.7%) | 6/12 (50.0%) | 2/12 (16.7%) |
| Level 2 | 1/12 (8.3%) | 2/12 (16.7%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/24 (12.5%), answer 3/24 (12.5%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 5.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/12 (50.0%).
- Redraw control (diagnostic subset): answer stable 2/6 (33.3%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'both_wrong': 16, 'evidence_only': 5, 'correct': 3}; evidence errors: {'wrong_path': 12, 'unknown_node': 2, 'duplicate_path': 1, 'extra_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 2, 'last_stake_only': 4, 'unexplained': 14, 'other_owner_of_target': 1}.

## ollama/qwen3.5:9b · local · run `kb2__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/12 (33.3%).**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 10/24 (41.7%) | 11/24 (45.8%) | 10/24 (41.7%) |
| Name the intermediary | 2/8 (25.0%) | 3/8 (37.5%) | 2/8 (25.0%) |
| One-chain percentage | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Two-path total | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Level 1 | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Level 2 | 5/12 (41.7%) | 6/12 (50.0%) | 5/12 (41.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/24 (50.0%), answer 12/24 (50.0%).
- Coverage: 24 scheduled, 24 answered, 12 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 4/12 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 4/5 (80.0%).
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 4/6 (66.7%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'empty': 8, 'correct': 10, 'extra_text': 4, 'both_wrong': 1, 'evidence_only': 1}; evidence errors: {'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'format:number_for_name_question': 1}.

## gpt-6-luna · frontier · run `kb2__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 10/12 (83.3%).**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0172.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 22/24 (91.7%) | 22/24 (91.7%) | 22/24 (91.7%) |
| Name the intermediary | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| One-chain percentage | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Level 2 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 22/24 (91.7%), answer 22/24 (91.7%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 10/12 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 11/12 (91.7%).
- Redraw control (diagnostic subset): answer stable 5/6 (83.3%); correct and stable 5/6 (83.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 2, 'correct': 22}; evidence errors: {'wrong_path': 1, 'no_paths': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'unexplained': 1}.

## gpt-6.2-astra · frontier · run `kb2__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 12/12 (100.0%).**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.699.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 24/24 (100.0%) | 24/24 (100.0%) | 24/24 (100.0%) |
| Name the intermediary | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| One-chain percentage | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Level 2 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 24/24 (100.0%), answer 24/24 (100.0%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 12/12 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 12/12 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'correct': 24}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kb2__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 12/12 (100.0%).**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.1758.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 24/24 (100.0%) | 24/24 (100.0%) | 24/24 (100.0%) |
| Name the intermediary | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| One-chain percentage | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Level 2 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 24/24 (100.0%), answer 24/24 (100.0%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 12/12 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 12/12 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'correct': 24}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kb2__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0102.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/24 (8.3%) | 3/24 (12.5%) | 1/24 (4.2%) |
| Name the intermediary | 2/8 (25.0%) | 1/8 (12.5%) | 1/8 (12.5%) |
| One-chain percentage | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 1/8 (12.5%) | 0/8 (0.0%) |
| Level 1 | 1/12 (8.3%) | 2/12 (16.7%) | 0/12 (0.0%) |
| Level 2 | 1/12 (8.3%) | 1/12 (8.3%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/24 (4.2%), answer 2/24 (8.3%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/12 (50.0%).
- Redraw control (diagnostic subset): answer stable 0/6 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'both_wrong': 20, 'evidence_only': 2, 'answer_only': 1, 'correct': 1}; evidence errors: {'wrong_path': 17, 'unknown_node': 2, 'extra_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 2, 'unexplained': 19, 'other_owner_of_target': 1}.

## anthropic/claude-haiku-5.5 · frontier · run `kb2__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/12 (33.3%).**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0184.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/24 (50.0%) | 12/24 (50.0%) | 12/24 (50.0%) |
| Name the intermediary | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| One-chain percentage | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Two-path total | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| Level 1 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Level 2 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 24/24 (100.0%), answer 24/24 (100.0%).
- Coverage: 24 scheduled, 24 answered, 12 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 4/12 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 4/4 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'correct': 12, 'extra_text': 12}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kb2__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/12 (0.0%).**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.2814.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/24 (0.0%) | 0/24 (0.0%) | 0/24 (0.0%) |
| Name the intermediary | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| One-chain percentage | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| Two-path total | 0/8 (0.0%) | 0/8 (0.0%) | 0/8 (0.0%) |
| Level 1 | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |
| Level 2 | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 24/24 (100.0%), answer 24/24 (100.0%).
- Coverage: 24 scheduled, 24 answered, 24 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/12 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L2:intermediary:6000005 text=✗ image=✗, L1:two_path_total:5200004 text=✗ image=✗, L2:two_path_total:6200002 text=✗ image=✗, L1:single_path:5100004 text=✗ image=✗, L2:single_path:6100000 text=✗ image=✗, L1:intermediary:5000005 text=✗ image=✗.
- Failure categories: {'extra_text': 24}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kb2__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/12 (33.3%).**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1428.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 13/24 (54.2%) | 13/24 (54.2%) | 13/24 (54.2%) |
| Name the intermediary | 3/8 (37.5%) | 3/8 (37.5%) | 3/8 (37.5%) |
| One-chain percentage | 6/8 (75.0%) | 6/8 (75.0%) | 6/8 (75.0%) |
| Two-path total | 4/8 (50.0%) | 4/8 (50.0%) | 4/8 (50.0%) |
| Level 1 | 7/12 (58.3%) | 7/12 (58.3%) | 7/12 (58.3%) |
| Level 2 | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 13/24 (54.2%), answer 13/24 (54.2%).
- Coverage: 24 scheduled, 24 answered, 9 invalid or refused, 0 infrastructure errors, 0 unrun, 9 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 4/12 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 4/5 (80.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✗, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✗, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 9, 'correct': 13, 'both_wrong': 2}; evidence errors: {'wrong_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 2}.

## google/gemini-4-hydrogen · frontier · run `kb2__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 11/12 (91.7%).**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.3643.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 23/24 (95.8%) | 23/24 (95.8%) | 23/24 (95.8%) |
| Name the intermediary | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| One-chain percentage | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Level 2 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 23/24 (95.8%), answer 23/24 (95.8%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 11/12 (91.7%); answer changed between the two images (parseable pairs, not a correctness measure): 11/12 (91.7%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 1, 'correct': 23}; evidence errors: {'wrong_path': 1}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1}.

## meta/muse-ember · frontier · run `kb2__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 11/12 (91.7%).**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0542.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 23/24 (95.8%) | 23/24 (95.8%) | 23/24 (95.8%) |
| Name the intermediary | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| One-chain percentage | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Level 2 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 23/24 (95.8%), answer 23/24 (95.8%).
- Coverage: 24 scheduled, 24 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 11/12 (91.7%); answer changed between the two images (parseable pairs, not a correctness measure): 11/11 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 1, 'correct': 23}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kb2__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 10/12 (83.3%).**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.2076.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 22/24 (91.7%) | 22/24 (91.7%) | 22/24 (91.7%) |
| Name the intermediary | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| One-chain percentage | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| Two-path total | 8/8 (100.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Level 1 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Level 2 | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 22/24 (91.7%), answer 22/24 (91.7%).
- Coverage: 24 scheduled, 24 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 10/12 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 10/12 (83.3%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✓, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✓, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'both_wrong': 2, 'correct': 22}; evidence errors: {'wrong_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'other_child_of_source': 1, 'unexplained': 1}.

## tencent/hy4-flash · frontier · run `kb2__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 7/12 (58.3%).**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0466.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/24 (75.0%) | 19/24 (79.2%) | 18/24 (75.0%) |
| Name the intermediary | 5/8 (62.5%) | 5/8 (62.5%) | 5/8 (62.5%) |
| One-chain percentage | 7/8 (87.5%) | 7/8 (87.5%) | 7/8 (87.5%) |
| Two-path total | 6/8 (75.0%) | 7/8 (87.5%) | 6/8 (75.0%) |
| Level 1 | 8/12 (66.7%) | 9/12 (75.0%) | 8/12 (66.7%) |
| Level 2 | 10/12 (83.3%) | 10/12 (83.3%) | 10/12 (83.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/24 (75.0%), answer 18/24 (75.0%).
- Coverage: 24 scheduled, 24 answered, 2 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 7/12 (58.3%); answer changed between the two images (parseable pairs, not a correctness measure): 8/10 (80.0%).
- Redraw control (diagnostic subset): answer stable 3/4 (75.0%); correct and stable 3/6 (50.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L2:intermediary:6000005 text=✓ image=✓, L1:two_path_total:5200004 text=✓ image=✗, L2:two_path_total:6200002 text=✓ image=✓, L1:single_path:5100004 text=✓ image=✓, L2:single_path:6100000 text=✓ image=✗, L1:intermediary:5000005 text=✓ image=✓.
- Failure categories: {'empty': 2, 'both_wrong': 3, 'correct': 18, 'evidence_only': 1}; evidence errors: {'duplicate_path': 1, 'wrong_path': 2}.
- Wrong numbers matched to a predicted mistake (an answer can match several): {'unexplained': 2, 'other_child_of_source': 2}.

## gemini-3.1-flash-lite · remote-free · run `kb3__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 2/12 (16.7%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 4; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 2/6 (33.3%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✗.
- Failure categories: {'both_wrong': 6, 'evidence_only': 2, 'answer_only': 4}; evidence errors: {'invented_path': 2, 'wrong_path': 5, 'extra_path': 3}.

## gemma-4-26b-a4b-it · remote-free · run `kb3__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 3/12 (25.0%) | 3/12 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 7 invalid or refused, 0 infrastructure errors, 0 unrun, 7 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 0/1 (0.0%).
- Redraw control (diagnostic subset): answer stable 1/2 (50.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: P:no_path:7200015 text=✗ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✓.
- Failure categories: {'correct': 3, 'empty': 7, 'both_wrong': 2}; evidence errors: {'invented_path': 1, 'extra_path': 1}.

## gemma-4-31b-it · remote-free · run `kb3__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/12 (66.7%) | 4/12 (33.3%) | 3/12 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 8/12 (66.7%).
- Coverage: 12 scheduled, 12 answered, 2 invalid or refused, 0 infrastructure errors, 0 unrun, 2 truncated.
- Right number, wrong or incomplete path: 5; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/4 (75.0%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'evidence_only': 1, 'empty': 2, 'correct': 3, 'answer_only': 5, 'both_wrong': 1}; evidence errors: {'duplicate_path': 1, 'extra_path': 1, 'wrong_path': 4}.

## qwen/qwen3.8-27b · remote-free · run `kb3__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 6/12 (50.0%) | 3/12 (25.0%) | 3/12 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 6/12 (50.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 3; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/6 (16.7%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: P:no_path:7200015 text=✗ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✓.
- Failure categories: {'correct': 3, 'both_wrong': 6, 'answer_only': 3}; evidence errors: {'wrong_path': 5, 'invented_path': 1, 'extra_path': 2, 'no_paths': 1}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kb3__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 4/12 (33.3%) | 4/12 (33.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/12 (33.3%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 1/1 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/2 (50.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 4, 'empty': 8}; evidence errors: {}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kb3__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/6 (33.3%).**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 6/12 (50.0%) | 4/12 (33.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/12 (33.3%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 5 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 2/6 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 2/2 (100.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/3 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 4, 'empty': 5, 'evidence_only': 2, 'both_wrong': 1}; evidence errors: {'extra_path': 1}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kb3__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 11, 'both_wrong': 1}; evidence errors: {'wrong_path': 1}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kb3__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/12 (16.7%), answer 8/12 (66.7%).
- Coverage: 12 scheduled, 12 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 3; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/3 (33.3%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'correct': 2, 'both_wrong': 4, 'answer_only': 3, 'extra_text': 3}; evidence errors: {'wrong_path': 3, 'no_paths': 4}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 1/12 (8.3%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 7 invalid or refused, 0 infrastructure errors, 0 unrun, 7 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/2 (50.0%).
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'empty': 7, 'answer_only': 2, 'both_wrong': 2, 'correct': 1}; evidence errors: {'wrong_path': 2, 'extra_path': 2}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kb3__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 1/12 (8.3%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/6 (50.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'both_wrong': 9, 'correct': 1, 'answer_only': 2}; evidence errors: {'invented_path': 2, 'wrong_path': 9}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kb3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/12 (16.7%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 2/3 (66.7%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 2, 'empty': 3, 'both_wrong': 5, 'answer_only': 2}; evidence errors: {'duplicate_path': 1, 'wrong_path': 5, 'invented_path': 1}.

## stepfun-ai/step-5-preview · remote-free · run `kb3__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 3/12 (25.0%) | 3/12 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 4 invalid or refused, 0 infrastructure errors, 0 unrun, 4 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/4 (25.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/3 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 3, 'empty': 4, 'answer_only': 1, 'both_wrong': 4}; evidence errors: {'wrong_path': 4, 'invented_path': 1}.

## z-ai/glm-5.3-flash · remote-free · run `kb3__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/12 (41.7%), answer 6/12 (50.0%).
- Coverage: 12 scheduled, 12 answered, 9 invalid or refused, 0 infrastructure errors, 0 unrun, 6 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✗.
- Failure categories: {'extra_text': 3, 'empty': 6, 'correct': 2, 'answer_only': 1}; evidence errors: {'wrong_path': 1}.

## ollama/gemma3n:e4b · local · run `kb3__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 1/12 (8.3%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 0/6 (0.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: P:no_path:7200015 text=✗ image=✗, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'both_wrong': 9, 'correct': 1, 'answer_only': 2}; evidence errors: {'invented_path': 1, 'wrong_path': 8, 'no_paths': 1, 'unknown_node': 1}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kb3__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 2/12 (16.7%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 4; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/6 (16.7%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'both_wrong': 6, 'evidence_only': 1, 'answer_only': 4, 'correct': 1}; evidence errors: {'invented_path': 1, 'wrong_path': 7, 'extra_path': 2}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kb3__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 2/12 (16.7%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 4; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 0/6 (0.0%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'correct': 1, 'both_wrong': 6, 'evidence_only': 1, 'answer_only': 4}; evidence errors: {'wrong_path': 5, 'invented_path': 1, 'extra_path': 3, 'no_paths': 1}.

## ollama/qwen3.5:9b · local · run `kb3__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/12 (16.7%) | 1/12 (8.3%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/12 (16.7%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 9 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✗, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'extra_text': 1, 'empty': 8, 'answer_only': 1, 'correct': 1, 'both_wrong': 1}; evidence errors: {'extra_path': 1, 'wrong_path': 1}.

## gpt-6-luna · frontier · run `kb3__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0106.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 12/12 (100.0%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✗ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 11, 'evidence_only': 1}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kb3__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.3757.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kb3__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0942.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kb3__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0057.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 2/12 (16.7%) | 1/12 (8.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 3; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 2/6 (33.3%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'correct': 1, 'both_wrong': 7, 'evidence_only': 1, 'answer_only': 3}; evidence errors: {'wrong_path': 7, 'invented_path': 1, 'no_paths': 1, 'extra_path': 1}.

## anthropic/claude-haiku-5.5 · frontier · run `kb3__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.011.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 3/12 (25.0%) | 3/12 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 9 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: P:no_path:7200015 text=✗ image=✓, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'correct': 3, 'extra_text': 9}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kb3__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1696.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 12 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/3 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: P:no_path:7200015 text=✗ image=✗, P:largest_owner:7100005 text=✗ image=✗, P:threshold_screen:7000004 text=✗ image=✗.
- Failure categories: {'extra_text': 12}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kb3__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1207.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 2/12 (16.7%) | 2/12 (16.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/12 (16.7%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable 1/1 (100.0%); correct and stable 1/3 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✗, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 2, 'empty': 8, 'both_wrong': 1, 'answer_only': 1}; evidence errors: {'invented_path': 1, 'extra_path': 1}.

## google/gemini-4-hydrogen · frontier · run `kb3__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1932.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## meta/muse-ember · frontier · run `kb3__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0327.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 10/12 (83.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 10/12 (83.3%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 10, 'evidence_only': 1, 'answer_only': 1}; evidence errors: {'wrong_path': 1}.

## qwen/qwen4-max · frontier · run `kb3__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.119.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 11, 'both_wrong': 1}; evidence errors: {'wrong_path': 1}.

## tencent/hy4-flash · frontier · run `kb3__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/6 (66.7%).**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0257.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 9/12 (75.0%) | 9/12 (75.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 9/12 (75.0%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 4/6 (66.7%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 3/3 (100.0%); correct and stable 3/3 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: P:no_path:7200015 text=✓ image=✓, P:largest_owner:7100005 text=✓ image=✓, P:threshold_screen:7000004 text=✓ image=✓.
- Failure categories: {'correct': 9, 'empty': 1, 'answer_only': 2}; evidence errors: {'extra_path': 2}.

## gemini-3.1-flash-lite · remote-free · run `kb4__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 10/18 (55.6%) | 10/18 (55.6%) | 8/18 (44.4%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/18 (44.4%), answer 10/18 (55.6%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 8, 'both_wrong': 6, 'answer_only': 2, 'evidence_only': 2}; evidence errors: {'wrong_path': 7, 'extra_path': 1}.

## gemma-4-26b-a4b-it · remote-free · run `kb4__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/18 (44.4%) | 9/18 (50.0%) | 7/18 (38.9%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 7/18 (38.9%), answer 8/18 (44.4%).
- Coverage: 18 scheduled, 18 answered, 8 invalid or refused, 0 infrastructure errors, 0 unrun, 8 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'empty': 8, 'answer_only': 1, 'correct': 7, 'evidence_only': 2}; evidence errors: {'wrong_path': 1}.

## gemma-4-31b-it · remote-free · run `kb4__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 10/18 (55.6%) | 11/18 (61.1%) | 8/18 (44.4%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/18 (44.4%), answer 10/18 (55.6%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 3.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 8, 'both_wrong': 5, 'evidence_only': 3, 'answer_only': 2}; evidence errors: {'extra_path': 4, 'wrong_path': 3}.

## qwen/qwen3.8-27b · remote-free · run `kb4__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/18 (44.4%) | 6/18 (33.3%) | 4/18 (22.2%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/18 (22.2%), answer 8/18 (44.4%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 4; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 8, 'answer_only': 4, 'correct': 4, 'evidence_only': 2}; evidence errors: {'wrong_path': 11, 'unknown_node': 1}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kb4__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 16/18 (88.9%) | 16/18 (88.9%) | 16/18 (88.9%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 16/18 (88.9%), answer 16/18 (88.9%).
- Coverage: 18 scheduled, 18 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 16, 'empty': 1, 'both_wrong': 1}; evidence errors: {'extra_path': 1}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kb4__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 17/18 (94.4%) | 18/18 (100.0%) | 17/18 (94.4%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 17/18 (94.4%), answer 17/18 (94.4%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 17, 'evidence_only': 1}; evidence errors: {}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kb4__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kb4__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/18 (27.8%) | 3/18 (16.7%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/18 (0.0%), answer 5/18 (27.8%).
- Coverage: 18 scheduled, 18 answered, 2 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 5; right path, wrong number: 3.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'extra_text': 2, 'both_wrong': 8, 'answer_only': 5, 'evidence_only': 3}; evidence errors: {'wrong_path': 10, 'extra_path': 3}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 8/18 (44.4%) | 10/18 (55.6%) | 8/18 (44.4%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 8/18 (44.4%), answer 8/18 (44.4%).
- Coverage: 18 scheduled, 18 answered, 6 invalid or refused, 0 infrastructure errors, 0 unrun, 6 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 2, 'correct': 8, 'empty': 6, 'evidence_only': 2}; evidence errors: {'extra_path': 1, 'wrong_path': 1}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kb4__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/18 (0.0%) | 1/18 (5.6%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/18 (0.0%), answer 0/18 (0.0%).
- Coverage: 18 scheduled, 18 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 16, 'evidence_only': 1, 'malformed_json': 1}; evidence errors: {'wrong_path': 16}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kb4__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 15/18 (83.3%) | 16/18 (88.9%) | 14/18 (77.8%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 14/18 (77.8%), answer 15/18 (83.3%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 14, 'answer_only': 1, 'evidence_only': 2, 'both_wrong': 1}; evidence errors: {'wrong_path': 2}.

## stepfun-ai/step-5-preview · remote-free · run `kb4__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/18 (61.1%) | 12/18 (66.7%) | 10/18 (55.6%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 10/18 (55.6%), answer 11/18 (61.1%).
- Coverage: 18 scheduled, 18 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'empty': 3, 'both_wrong': 2, 'correct': 10, 'answer_only': 1, 'evidence_only': 2}; evidence errors: {'wrong_path': 2, 'extra_path': 1}.

## z-ai/glm-5.3-flash · remote-free · run `kb4__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/18 (61.1%) | 11/18 (61.1%) | 11/18 (61.1%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 16/18 (88.9%), answer 16/18 (88.9%).
- Coverage: 18 scheduled, 18 answered, 7 invalid or refused, 0 infrastructure errors, 0 unrun, 2 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 11, 'extra_text': 5, 'empty': 2}; evidence errors: {}.

## ollama/gemma3n:e4b · local · run `kb4__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/18 (0.0%) | 0/18 (0.0%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/18 (0.0%), answer 0/18 (0.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 18}; evidence errors: {'wrong_path': 18}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kb4__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/18 (16.7%) | 8/18 (44.4%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/18 (0.0%), answer 3/18 (16.7%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 3; right path, wrong number: 8.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 7, 'answer_only': 3, 'evidence_only': 8}; evidence errors: {'wrong_path': 5, 'no_paths': 5}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kb4__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/18 (11.1%) | 8/18 (44.4%) | 2/18 (11.1%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/18 (11.1%), answer 2/18 (11.1%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 6.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 10, 'evidence_only': 6, 'correct': 2}; evidence errors: {'wrong_path': 7, 'extra_path': 3}.

## ollama/qwen3.5:9b · local · run `kb4__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 13/18 (72.2%) | 13/18 (72.2%) | 13/18 (72.2%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 13/18 (72.2%), answer 13/18 (72.2%).
- Coverage: 18 scheduled, 18 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 5 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 13, 'empty': 5}; evidence errors: {}.

## gpt-6-luna · frontier · run `kb4__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0075.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 16/18 (88.9%) | 18/18 (100.0%) | 16/18 (88.9%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 16/18 (88.9%), answer 16/18 (88.9%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 16, 'evidence_only': 2}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kb4__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.4123.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kb4__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.1027.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kb4__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0056.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 1/18 (5.6%) | 0/18 (0.0%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/18 (0.0%), answer 1/18 (5.6%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'both_wrong': 17, 'answer_only': 1}; evidence errors: {'wrong_path': 13, 'extra_path': 4, 'unknown_node': 1}.

## anthropic/claude-haiku-5.5 · frontier · run `kb4__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0091.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/18 (22.2%) | 4/18 (22.2%) | 4/18 (22.2%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 14 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 4, 'extra_text': 14}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kb4__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1518.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/18 (0.0%) | 0/18 (0.0%) | 0/18 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 18 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'extra_text': 18}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kb4__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.046.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 15/18 (83.3%) | 15/18 (83.3%) | 15/18 (83.3%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 15/18 (83.3%), answer 15/18 (83.3%).
- Coverage: 18 scheduled, 18 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 15, 'empty': 3}; evidence errors: {}.

## google/gemini-4-hydrogen · frontier · run `kb4__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1398.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## meta/muse-ember · frontier · run `kb4__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0171.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kb4__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.082.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 17/18 (94.4%) | 18/18 (100.0%) | 17/18 (94.4%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 17/18 (94.4%), answer 17/18 (94.4%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 17, 'evidence_only': 1}; evidence errors: {}.

## tencent/hy4-flash · frontier · run `kb4__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0128.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 18/18 (100.0%) | 18/18 (100.0%) | 18/18 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 18/18 (100.0%), answer 18/18 (100.0%).
- Coverage: 18 scheduled, 18 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint pending. Same case text vs image: pending.
- Failure categories: {'correct': 18}; evidence errors: {}.

## gemini-3.1-flash-lite · remote-free · run `kb5__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 6/12 (50.0%) | 3/12 (25.0%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 3.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 1/6 (16.7%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'evidence_only': 3, 'both_wrong': 6, 'correct': 3}; evidence errors: {'wrong_path': 5, 'missing_path': 1}.

## gemma-4-26b-a4b-it · remote-free · run `kb5__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/12 (41.7%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 6 invalid or refused, 0 infrastructure errors, 0 unrun, 6 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 2/2 (100.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 5, 'both_wrong': 1, 'empty': 6}; evidence errors: {'extra_path': 1}.

## gemma-4-31b-it · remote-free · run `kb5__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/12 (41.7%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 2/5 (40.0%).
- Redraw control (diagnostic subset): answer stable 2/5 (40.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 5, 'both_wrong': 6, 'empty': 1}; evidence errors: {'extra_path': 4, 'wrong_path': 2}.

## qwen/qwen3.8-27b · remote-free · run `kb5__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/6 (33.3%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 4/12 (33.3%) | 6/12 (50.0%) | 4/12 (33.3%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 0/4 (0.0%) | 2/4 (50.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/12 (33.3%), answer 4/12 (33.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 2.
- Changed pairs jointly correct on both images: 2/6 (33.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 2/6 (33.3%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'both_wrong': 6, 'correct': 4, 'evidence_only': 2}; evidence errors: {'missing_path': 1, 'wrong_path': 5}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kb5__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/12 (41.7%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 5 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 1/2 (50.0%).
- Redraw control (diagnostic subset): answer stable 2/4 (50.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 5, 'empty': 5, 'both_wrong': 2}; evidence errors: {'wrong_path': 1, 'unknown_node': 1}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kb5__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 6/12 (50.0%), answer 6/12 (50.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 3/6 (50.0%).
- Redraw control (diagnostic subset): answer stable 4/6 (66.7%); correct and stable 4/6 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 6, 'both_wrong': 6}; evidence errors: {'wrong_path': 5, 'missing_path': 1}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kb5__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✓, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 11, 'both_wrong': 1}; evidence errors: {'wrong_path': 1}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kb5__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/12 (16.7%) | 1/12 (8.3%) | 1/12 (8.3%) |
| Name the intermediary | 2/4 (50.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 2/12 (16.7%).
- Coverage: 12 scheduled, 12 answered, 3 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 0/3 (0.0%).
- Redraw control (diagnostic subset): answer stable 1/3 (33.3%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✓ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'both_wrong': 7, 'answer_only': 1, 'unreadable': 1, 'extra_text': 2, 'correct': 1}; evidence errors: {'missing_path': 1, 'wrong_path': 4, 'no_paths': 3}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 4/12 (33.3%) | 4/12 (33.3%) |
| Name the intermediary | 2/4 (50.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 4/12 (33.3%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 5 truncated.
- Right number, wrong or incomplete path: 1; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 2/2 (100.0%).
- Redraw control (diagnostic subset): answer stable 2/3 (66.7%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✗, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 4, 'both_wrong': 2, 'empty': 5, 'answer_only': 1}; evidence errors: {'extra_path': 2, 'wrong_path': 1}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kb5__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 0/12 (0.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/6 (83.3%).
- Redraw control (diagnostic subset): answer stable 0/6 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✗ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'both_wrong': 12}; evidence errors: {'wrong_path': 11, 'unknown_node': 1}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kb5__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 6/12 (50.0%), answer 6/12 (50.0%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 3/5 (60.0%).
- Redraw control (diagnostic subset): answer stable 3/5 (60.0%); correct and stable 3/6 (50.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 6, 'both_wrong': 5, 'empty': 1}; evidence errors: {'wrong_path': 4, 'missing_path': 1}.

## stepfun-ai/step-5-preview · remote-free · run `kb5__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 3/12 (25.0%) | 3/12 (25.0%) |
| Name the intermediary | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 0/4 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✗, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✗.
- Failure categories: {'correct': 3, 'both_wrong': 8, 'empty': 1}; evidence errors: {'wrong_path': 4, 'no_paths': 1, 'extra_path': 3}.

## z-ai/glm-5.3-flash · remote-free · run `kb5__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 5/12 (41.7%), answer 5/12 (41.7%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 5 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 2/3 (66.7%).
- Redraw control (diagnostic subset): answer stable 3/4 (75.0%); correct and stable 3/6 (50.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'empty': 5, 'both_wrong': 2, 'correct': 5}; evidence errors: {'wrong_path': 2}.

## ollama/gemma3n:e4b · local · run `kb5__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 1/12 (8.3%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 0/12 (0.0%), answer 0/12 (0.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 4/6 (66.7%).
- Redraw control (diagnostic subset): answer stable 0/6 (0.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✗ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'both_wrong': 11, 'evidence_only': 1}; evidence errors: {'wrong_path': 9, 'unknown_node': 2}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kb5__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 3/12 (25.0%) | 2/12 (16.7%) | 1/12 (8.3%) |
| Name the intermediary | 3/4 (75.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 2 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 2; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/5 (60.0%).
- Redraw control (diagnostic subset): answer stable 3/5 (60.0%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✗ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✓ image=✗.
- Failure categories: {'both_wrong': 6, 'answer_only': 2, 'evidence_only': 1, 'unreadable': 2, 'correct': 1}; evidence errors: {'missing_path': 1, 'wrong_path': 7}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kb5__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/12 (16.7%) | 3/12 (25.0%) | 2/12 (16.7%) |
| Name the intermediary | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| One-chain percentage | 0/4 (0.0%) | 1/4 (25.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 2/12 (16.7%), answer 2/12 (16.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 1.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 1/6 (16.7%).
- Redraw control (diagnostic subset): answer stable 4/6 (66.7%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'both_wrong': 9, 'correct': 2, 'evidence_only': 1}; evidence errors: {'wrong_path': 6, 'no_paths': 2, 'missing_path': 1}.

## ollama/qwen3.5:9b · local · run `kb5__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 2/12 (16.7%) | 5/12 (41.7%) | 2/12 (16.7%) |
| Name the intermediary | 0/4 (0.0%) | 3/4 (75.0%) | 0/4 (0.0%) |
| One-chain percentage | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 3/12 (25.0%), answer 3/12 (25.0%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 3 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 3.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 1/3 (33.3%).
- Redraw control (diagnostic subset): answer stable 3/4 (75.0%); correct and stable 1/6 (16.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 4/6 (66.7%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✗ image=✗, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✗.
- Failure categories: {'correct': 2, 'empty': 3, 'evidence_only': 3, 'extra_text': 2, 'both_wrong': 2}; evidence errors: {'wrong_path': 2}.

## gpt-6-luna · frontier · run `kb5__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0134.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 4/6 (66.7%); correct and stable 4/6 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✓, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kb5__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.5237.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✓, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kb5__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 6/6 (100.0%).**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.1311.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 12/12 (100.0%) | 12/12 (100.0%) | 12/12 (100.0%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 6/6 (100.0%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 6/6 (100.0%); correct and stable 6/6 (100.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✓, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 12}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kb5__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.007.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 1/12 (8.3%) | 1/12 (8.3%) | 1/12 (8.3%) |
| Name the intermediary | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 1/12 (8.3%), answer 1/12 (8.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): 4/6 (66.7%).
- Redraw control (diagnostic subset): answer stable 2/6 (33.3%); correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/6 (50.0%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✓ image=✗, L3:intermediary:8000004 text=✓ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✓ image=✗.
- Failure categories: {'both_wrong': 11, 'correct': 1}; evidence errors: {'unknown_node': 2, 'wrong_path': 7, 'extra_path': 2}.

## anthropic/claude-haiku-5.5 · frontier · run `kb5__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0138.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 7/12 (58.3%) | 7/12 (58.3%) | 7/12 (58.3%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 5 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 3/6 (50.0%); answer changed between the two images (parseable pairs, not a correctness measure): 3/3 (100.0%).
- Redraw control (diagnostic subset): answer stable 2/2 (100.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✓.
- Failure categories: {'correct': 7, 'extra_text': 5}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kb5__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.2269.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 0/12 (0.0%) | 0/12 (0.0%) | 0/12 (0.0%) |
| Name the intermediary | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| One-chain percentage | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |
| Two-path total | 0/4 (0.0%) | 0/4 (0.0%) | 0/4 (0.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 12/12 (100.0%), answer 12/12 (100.0%).
- Coverage: 12 scheduled, 12 answered, 12 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 0/6 (0.0%); answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable 0/6 (0.0%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: L3:two_path_total:8200004 text=✗ image=✗, L3:single_path:8100005 text=✗ image=✗, L3:intermediary:8000000 text=✗ image=✗, L3:intermediary:8000004 text=✗ image=✗, L3:two_path_total:8200003 text=✗ image=✗, L3:single_path:8100002 text=✗ image=✗.
- Failure categories: {'extra_text': 12}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kb5__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0738.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 6/12 (50.0%) | 6/12 (50.0%) | 6/12 (50.0%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 1/4 (25.0%) | 1/4 (25.0%) | 1/4 (25.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 6/12 (50.0%), answer 6/12 (50.0%).
- Coverage: 12 scheduled, 12 answered, 2 invalid or refused, 0 infrastructure errors, 0 unrun, 2 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 2/5 (40.0%).
- Redraw control (diagnostic subset): answer stable 2/4 (50.0%); correct and stable 2/6 (33.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✗, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 6, 'both_wrong': 4, 'empty': 2}; evidence errors: {'wrong_path': 4}.

## google/gemini-4-hydrogen · frontier · run `kb5__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.4842.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 1 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 5/5 (100.0%).
- Redraw control (diagnostic subset): answer stable 5/5 (100.0%); correct and stable 5/6 (83.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 11, 'empty': 1}; evidence errors: {}.

## meta/muse-ember · frontier · run `kb5__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 4/6 (66.7%).**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0347.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 10/12 (83.3%) | 10/12 (83.3%) | 10/12 (83.3%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 10/12 (83.3%), answer 10/12 (83.3%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 4/6 (66.7%); answer changed between the two images (parseable pairs, not a correctness measure): 4/6 (66.7%).
- Redraw control (diagnostic subset): answer stable 5/6 (83.3%); correct and stable 5/6 (83.3%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 10, 'both_wrong': 2}; evidence errors: {'wrong_path': 2}.

## qwen/qwen4-max · frontier · run `kb5__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 5/6 (83.3%).**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.1335.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 11/12 (91.7%) | 11/12 (91.7%) | 11/12 (91.7%) |
| Name the intermediary | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| One-chain percentage | 4/4 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) |
| Two-path total | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 11/12 (91.7%), answer 11/12 (91.7%).
- Coverage: 12 scheduled, 12 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 5/6 (83.3%); answer changed between the two images (parseable pairs, not a correctness measure): 6/6 (100.0%).
- Redraw control (diagnostic subset): answer stable 4/6 (66.7%); correct and stable 4/6 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 11, 'both_wrong': 1}; evidence errors: {'wrong_path': 1}.

## tencent/hy4-flash · frontier · run `kb5__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/6 (16.7%).**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0193.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | 7/12 (58.3%) | 7/12 (58.3%) | 7/12 (58.3%) |
| Name the intermediary | 3/4 (75.0%) | 3/4 (75.0%) | 3/4 (75.0%) |
| One-chain percentage | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |
| Two-path total | 2/4 (50.0%) | 2/4 (50.0%) | 2/4 (50.0%) |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint 7/12 (58.3%), answer 7/12 (58.3%).
- Coverage: 12 scheduled, 12 answered, 1 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: 1/6 (16.7%); answer changed between the two images (parseable pairs, not a correctness measure): 2/5 (40.0%).
- Redraw control (diagnostic subset): answer stable 4/6 (66.7%); correct and stable 4/6 (66.7%).
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: L3:two_path_total:8200004 text=✓ image=✓, L3:single_path:8100005 text=✓ image=✓, L3:intermediary:8000000 text=✓ image=✓, L3:intermediary:8000004 text=✓ image=✓, L3:two_path_total:8200003 text=✓ image=✗, L3:single_path:8100002 text=✓ image=✓.
- Failure categories: {'correct': 7, 'both_wrong': 4, 'empty': 1}; evidence errors: {'wrong_path': 4}.

## gemini-3.1-flash-lite · remote-free · run `kc1__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-26b-a4b-it · remote-free · run `kc1__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-31b-it · remote-free · run `kc1__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen3.8-27b · remote-free · run `kc1__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kc1__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kc1__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kc1__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kc1__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kc1__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kc1__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## stepfun-ai/step-5-preview · remote-free · run `kc1__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## z-ai/glm-5.3-flash · remote-free · run `kc1__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/gemma3n:e4b · local · run `kc1__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kc1__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kc1__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3.5:9b · local · run `kc1__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6-luna · frontier · run `kc1__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0008.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kc1__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0489.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kc1__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.013.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kc1__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0017.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-haiku-5.5 · frontier · run `kc1__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0012.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kc1__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0214.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kc1__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0017.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## google/gemini-4-hydrogen · frontier · run `kc1__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0379.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## meta/muse-ember · frontier · run `kc1__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0019.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kc1__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0117.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## tencent/hy4-flash · frontier · run `kc1__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0008.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemini-3.1-flash-lite · remote-free · run `kc2__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/6 (50.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-26b-a4b-it · remote-free · run `kc2__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/6 (50.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-31b-it · remote-free · run `kc2__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 5/6 (83.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen3.8-27b · remote-free · run `kc2__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kc2__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kc2__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kc2__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kc2__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 5/6 (83.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kc2__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kc2__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## stepfun-ai/step-5-preview · remote-free · run `kc2__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## z-ai/glm-5.3-flash · remote-free · run `kc2__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/gemma3n:e4b · local · run `kc2__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kc2__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kc2__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/6 (16.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3.5:9b · local · run `kc2__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 4/6 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6-luna · frontier · run `kc2__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0036.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kc2__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.1652.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kc2__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0415.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kc2__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0032.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/6 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-haiku-5.5 · frontier · run `kc2__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0044.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/6 (50.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kc2__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0705.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/6 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kc2__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0383.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## google/gemini-4-hydrogen · frontier · run `kc2__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0728.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## meta/muse-ember · frontier · run `kc2__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0076.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kc2__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0449.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 5/6 (83.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## tencent/hy4-flash · frontier · run `kc2__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0076.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 6/6 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemini-3.1-flash-lite · remote-free · run `kc3__google-gemini-3.1-flash-lite`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemini-3.1-flash-lite`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-26b-a4b-it · remote-free · run `kc3__google-gemma-4-26b-a4b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-26b-a4b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gemma-4-31b-it · remote-free · run `kc3__google-gemma-4-31b-it`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface google-api, model version `models/gemma-4-31b-it`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen3.8-27b · remote-free · run `kc3__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## minimaxai/minimax-m3.1-flash · remote-free · run `kc3__nvidia-minimaxai-minimax-m3.1-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## mistralai/mistral-large-4-1t-a52b · remote-free · run `kc3__nvidia-mistralai-mistral-large-4-1t-a52b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## moonshotai/kimi-k3.1-pro · remote-free · run `kc3__nvidia-moonshotai-kimi-k3.1-pro`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `moonshotai/kimi-k3.1-pro`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/ising-calibration-1.5-31b · remote-free · run `kc3__nvidia-nvidia-ising-calibration-1.5-31b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/ising-calibration-1.5-31b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 2/3 (66.7%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-bolt-e4b · remote-free · run `kc3__nvidia-nvidia-nemotron-3.5-bolt-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## nvidia/nemotron-3.5-super-vl-120b-a12b · remote-free · run `kc3__nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## stepfun-ai/step-5-preview · remote-free · run `kc3__nvidia-stepfun-ai-step-5-preview`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## z-ai/glm-5.3-flash · remote-free · run `kc3__nvidia-z-ai-glm-5.3-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `z-ai/glm-5.3-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/gemma3n:e4b · local · run `kc3__ollama-gemma3n-e4b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `0a377808afeaafcbf5dcc2b1844594a1b60a50cd18e7e3e469cfd64e7bb7faa5`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:4b-instruct-q4_K_M · local · run `kc3__ollama-qwen3-vl-4b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `84f7ed8042fa7cdbd902f7dcb7d0370e032095047cc3244179f263b77b5bc318`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3-vl:8b-instruct-q4_K_M · local · run `kc3__ollama-qwen3-vl-8b-instruct-q4_K_M`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `70e58e37beb15464e19aa903dedb2cba828b89c0fb186f75ff2738c7347b96eb`, settings `{"options": {"temperature": 0, "seed": 0, "num_ctx": 8192, "num_predict": 4096}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## ollama/qwen3.5:9b · local · run `kc3__ollama-qwen3.5-9b-think`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface ollama-local-api, model version `6488c96fa5faab64bb65cbd30d4289e20e6130ef535a93ef9a49f42eda893ea7`, settings `{"think": true, "options": {"temperature": 0, "seed": 0, "num_ctx": 16384, "num_predict": 16000}}`, cost US$0.0.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6-luna · frontier · run `kc3__openai-gpt-6-luna`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6-luna`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0022.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-astra · frontier · run `kc3__openai-gpt-6.2-astra`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-astra`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0899.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## gpt-6.2-sol · frontier · run `kc3__openai-gpt-6.2-sol`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openai-api, model version `gpt-6.2-sol`, settings `{"max_tokens": 16000, "image_detail": "high", "reasoning_effort": "high"}`, cost US$0.0226.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## amazon/nova-2-lite-v1 · frontier · run `kc3__openrouter-amazon-nova-2-lite-v1`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `amazon/nova-2-lite-v1`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0019.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 1/3 (33.3%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-haiku-5.5 · frontier · run `kc3__openrouter-anthropic-claude-haiku-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-haiku-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0032.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## anthropic/claude-sonnet-5.5 · frontier · run `kc3__openrouter-anthropic-claude-sonnet-5.5`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `anthropic/claude-sonnet-5.5`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0484.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 0/3 (0.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## deepseek/deepseek-v4.1-flash-1017 · frontier · run `kc3__openrouter-deepseek-deepseek-v4.1-flash-1017`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `deepseek/deepseek-v4.1-flash-1017`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0277.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## google/gemini-4-hydrogen · frontier · run `kc3__openrouter-google-gemini-4-hydrogen`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `google/gemini-4-hydrogen`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0476.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## meta/muse-ember · frontier · run `kc3__openrouter-meta-muse-ember`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `meta/muse-ember`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0088.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## qwen/qwen4-max · frontier · run `kc3__openrouter-qwen-qwen4-max`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `qwen/qwen4-max`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0286.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## tencent/hy4-flash · frontier · run `kc3__openrouter-tencent-hy4-flash`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface openrouter-api, model version `tencent/hy4-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$0.0055.

| Full-image cohort | Value | Evidence | Joint |
|---|---|---|---|
| All families | pending | pending | pending |

- Secondary (format-lenient, reads the model's own last JSON block; never the headline): joint pending, answer pending.
- Coverage: 0 scheduled, 0 answered, 0 invalid or refused, 0 infrastructure errors, 0 unrun, 0 truncated.
- Right number, wrong or incomplete path: 0; right path, wrong number: 0.
- Changed pairs jointly correct on both images: pending; answer changed between the two images (parseable pairs, not a correctness measure): pending.
- Redraw control (diagnostic subset): answer stable pending; correct and stable pending.
- Labels-only shortcut control: 0/0 answered; matched the original's answer 0, the changed twin's 0 (one reply cannot be right for both).
- Edge-list text control: joint 3/3 (100.0%). Same case text vs image: pending.
- Failure categories: {}; evidence errors: {}.

## Three versions of the same case (same model, fresh sessions)

| Model | Cases with all three | Arrow moved: both charts right | Boxes rearranged: answer kept | Connections in writing: right | Right in writing but missed on the chart pair |
|---|---|---|---|---|---|
| gemini-3.1-flash-lite | 30 | 4/30 | 9/30 | 13/30 | 11/30 |
| gemma-4-26b-a4b-it | 30 | 7/30 | 10/30 | 11/30 | 6/30 |
| gemma-4-31b-it | 30 | 9/30 | 16/30 | 28/30 | 19/30 |
| qwen/qwen3.8-27b | 30 | 6/30 | 13/30 | 9/30 | 4/30 |
| minimaxai/minimax-m3.1-flash | 30 | 13/30 | 14/30 | 30/30 | 17/30 |
| mistralai/mistral-large-4-1t-a52b | 30 | 13/30 | 20/30 | 29/30 | 16/30 |
| moonshotai/kimi-k3.1-pro | 30 | 28/30 | 30/30 | 30/30 | 2/30 |
| nvidia/ising-calibration-1.5-31b | 30 | 0/30 | 13/30 | 7/30 | 7/30 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 30 | 4/30 | 6/30 | 29/30 | 25/30 |
| nvidia/nemotron-3.5-bolt-e4b | 30 | 0/30 | 5/30 | 2/30 | 2/30 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 30 | 6/30 | 13/30 | 30/30 | 24/30 |
| stepfun-ai/step-5-preview | 30 | 3/30 | 7/30 | 30/30 | 27/30 |
| z-ai/glm-5.3-flash | 30 | 10/30 | 12/30 | 30/30 | 20/30 |
| ollama/gemma3n:e4b | 30 | 0/30 | 8/30 | 5/30 | 5/30 |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 30 | 0/30 | 14/30 | 3/30 | 3/30 |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 30 | 3/30 | 11/30 | 6/30 | 5/30 |
| ollama/qwen3.5:9b | 30 | 5/30 | 7/30 | 22/30 | 17/30 |
| gpt-6-luna | 30 | 27/30 | 25/30 | 29/30 | 2/30 |
| gpt-6.2-astra | 30 | 30/30 | 30/30 | 30/30 | 0/30 |
| gpt-6.2-sol | 30 | 30/30 | 30/30 | 30/30 | 0/30 |
| amazon/nova-2-lite-v1 | 30 | 1/30 | 11/30 | 10/30 | 10/30 |
| anthropic/claude-haiku-5.5 | 30 | 10/30 | 10/30 | 11/30 | 2/30 |
| anthropic/claude-sonnet-5.5 | 30 | 0/30 | 0/30 | 0/30 | 0/30 |
| deepseek/deepseek-v4.1-flash-1017 | 30 | 10/30 | 13/30 | 30/30 | 20/30 |
| google/gemini-4-hydrogen | 30 | 28/30 | 27/30 | 30/30 | 2/30 |
| meta/muse-ember | 30 | 26/30 | 28/30 | 30/30 | 4/30 |
| qwen/qwen4-max | 30 | 26/30 | 27/30 | 28/30 | 4/30 |
| tencent/hy4-flash | 30 | 18/30 | 22/30 | 30/30 | 12/30 |

A case right in writing but missed on the charts is *consistent with* a visual-tracing difficulty for that case; one case does not establish a general cause.

## Large local runs on the scale set

### ollama/gemma3n:e4b · run `gemma-scale-v1` · 1500 items scored

- Full image (original + changed): value 31/1000 (3.1%), evidence 296/1000 (29.6%), joint 23/1000 (2.3%).
- Changed pairs both jointly correct: 1/500 (0.2%).
- Redraw: answer stable 71/494 (14.4%), correct and stable 4/500 (0.8%).
- Name the intermediary: joint 13/334 (3.9%), invalid 1.
- One-chain percentage: joint 10/334 (3.0%), invalid 1.
- Two-path total: joint 0/332 (0.0%), invalid 0.

### ollama/gemma3n:e4b · run `gemma-scale-v2-L1` · 1500 items scored

- Full image (original + changed): value 3/1000 (0.3%), evidence 70/1000 (7.0%), joint 2/1000 (0.2%).
- Changed pairs both jointly correct: 0/500 (0.0%).
- Redraw: answer stable 124/497 (24.9%), correct and stable 0/500 (0.0%).
- Name the intermediary: joint 2/334 (0.6%), invalid 1.
- One-chain percentage: joint 0/334 (0.0%), invalid 0.
- Two-path total: joint 0/332 (0.0%), invalid 1.

### ollama/gemma3n:e4b · run `gemma-scale-v2-L2` · 1090 items scored

- Full image (original + changed): value 0/727 (0.0%), evidence 41/727 (5.6%), joint 0/727 (0.0%).
- Changed pairs both jointly correct: 0/363 (0.0%).
- Redraw: answer stable 94/363 (25.9%), correct and stable 0/363 (0.0%).
- Name the intermediary: joint 0/243 (0.0%), invalid 0.
- One-chain percentage: joint 0/242 (0.0%), invalid 1.
- Two-path total: joint 0/242 (0.0%), invalid 1.

### ollama/gemma3n:e4b · run `gemma-scale-v3-L3` · 600 items scored

- Full image (original + changed): value 0/400 (0.0%), evidence 22/400 (5.5%), joint 0/400 (0.0%).
- Changed pairs both jointly correct: 0/200 (0.0%).
- Redraw: answer stable 45/199 (22.6%), correct and stable 0/200 (0.0%).
- Name the intermediary: joint 0/134 (0.0%), invalid 0.
- One-chain percentage: joint 0/134 (0.0%), invalid 0.
- Two-path total: joint 0/132 (0.0%), invalid 0.

### z-ai/glm-5.3-flash · run `nv-glm-scale-v1` · 150 items scored

- Full image (original + changed): value 96/100 (96.0%), evidence 96/100 (96.0%), joint 96/100 (96.0%).
- Changed pairs both jointly correct: 46/50 (92.0%).
- Redraw: answer stable 44/45 (97.8%), correct and stable 44/50 (88.0%).
- Name the intermediary: joint 31/34 (91.2%), invalid 3.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 31/32 (96.9%), invalid 1.

### z-ai/glm-5.3-flash · run `nv-glm-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 63/100 (63.0%), evidence 63/100 (63.0%), joint 63/100 (63.0%).
- Changed pairs both jointly correct: 21/50 (42.0%).
- Redraw: answer stable 26/28 (92.9%), correct and stable 26/50 (52.0%).
- Name the intermediary: joint 22/34 (64.7%), invalid 10.
- One-chain percentage: joint 24/34 (70.6%), invalid 7.
- Two-path total: joint 17/32 (53.1%), invalid 12.

### z-ai/glm-5.3-flash · run `nv-glm-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 50/100 (50.0%), evidence 50/100 (50.0%), joint 50/100 (50.0%).
- Changed pairs both jointly correct: 17/50 (34.0%).
- Redraw: answer stable 20/20 (100.0%), correct and stable 20/50 (40.0%).
- Name the intermediary: joint 17/34 (50.0%), invalid 17.
- One-chain percentage: joint 23/34 (67.6%), invalid 11.
- Two-path total: joint 10/32 (31.2%), invalid 21.

### z-ai/glm-5.3-flash · run `nv-glm-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 60/100 (60.0%), evidence 62/100 (62.0%), joint 60/100 (60.0%).
- Changed pairs both jointly correct: 22/50 (44.0%).
- Redraw: answer stable 20/26 (76.9%), correct and stable 20/50 (40.0%).
- Name the intermediary: joint 24/34 (70.6%), invalid 9.
- One-chain percentage: joint 22/34 (64.7%), invalid 8.
- Two-path total: joint 14/32 (43.8%), invalid 14.

### moonshotai/kimi-k3.1-pro · run `nv-kimi-scale-v1` · 143 items scored

- Full image (original + changed): value 95/95 (100.0%), evidence 95/95 (100.0%), joint 95/95 (100.0%).
- Changed pairs both jointly correct: 45/45 (100.0%).
- Redraw: answer stable 47/47 (100.0%), correct and stable 47/47 (100.0%).
- Name the intermediary: joint 30/30 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 31/31 (100.0%), invalid 0.

### moonshotai/kimi-k3.1-pro · run `nv-kimi-scale-v2-L1` · 144 items scored

- Full image (original + changed): value 92/95 (96.8%), evidence 94/95 (98.9%), joint 92/95 (96.8%).
- Changed pairs both jointly correct: 43/45 (95.6%).
- Redraw: answer stable 44/45 (97.8%), correct and stable 44/45 (97.8%).
- Name the intermediary: joint 31/32 (96.9%), invalid 0.
- One-chain percentage: joint 31/31 (100.0%), invalid 0.
- Two-path total: joint 30/32 (93.8%), invalid 0.

### moonshotai/kimi-k3.1-pro · run `nv-kimi-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 99/100 (99.0%), evidence 99/100 (99.0%), joint 99/100 (99.0%).
- Changed pairs both jointly correct: 49/50 (98.0%).
- Redraw: answer stable 48/50 (96.0%), correct and stable 48/50 (96.0%).
- Name the intermediary: joint 33/34 (97.1%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### moonshotai/kimi-k3.1-pro · run `nv-kimi-scale-v3-L3` · 148 items scored

- Full image (original + changed): value 92/98 (93.9%), evidence 93/98 (94.9%), joint 92/98 (93.9%).
- Changed pairs both jointly correct: 42/48 (87.5%).
- Redraw: answer stable 45/49 (91.8%), correct and stable 45/49 (91.8%).
- Name the intermediary: joint 29/32 (90.6%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 29/32 (90.6%), invalid 0.

### minimaxai/minimax-m3.1-flash · run `nv-minimax-scale-v1` · 150 items scored

- Full image (original + changed): value 100/100 (100.0%), evidence 100/100 (100.0%), joint 100/100 (100.0%).
- Changed pairs both jointly correct: 50/50 (100.0%).
- Redraw: answer stable 50/50 (100.0%), correct and stable 50/50 (100.0%).
- Name the intermediary: joint 34/34 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### minimaxai/minimax-m3.1-flash · run `nv-minimax-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 57/100 (57.0%), evidence 61/100 (61.0%), joint 57/100 (57.0%).
- Changed pairs both jointly correct: 19/50 (38.0%).
- Redraw: answer stable 22/32 (68.8%), correct and stable 21/50 (42.0%).
- Name the intermediary: joint 25/34 (73.5%), invalid 5.
- One-chain percentage: joint 19/34 (55.9%), invalid 10.
- Two-path total: joint 13/32 (40.6%), invalid 9.

### minimaxai/minimax-m3.1-flash · run `nv-minimax-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 53/100 (53.0%), evidence 51/100 (51.0%), joint 49/100 (49.0%).
- Changed pairs both jointly correct: 13/50 (26.0%).
- Redraw: answer stable 17/26 (65.4%), correct and stable 15/50 (30.0%).
- Name the intermediary: joint 21/34 (61.8%), invalid 6.
- One-chain percentage: joint 21/34 (61.8%), invalid 6.
- Two-path total: joint 7/32 (21.9%), invalid 19.

### minimaxai/minimax-m3.1-flash · run `nv-minimax-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 42/100 (42.0%), evidence 46/100 (46.0%), joint 41/100 (41.0%).
- Changed pairs both jointly correct: 11/50 (22.0%).
- Redraw: answer stable 13/27 (48.1%), correct and stable 11/50 (22.0%).
- Name the intermediary: joint 21/34 (61.8%), invalid 6.
- One-chain percentage: joint 14/34 (41.2%), invalid 9.
- Two-path total: joint 6/32 (18.8%), invalid 14.

### mistralai/mistral-large-4-1t-a52b · run `nv-mistral-scale-v1` · 149 items scored

- Full image (original + changed): value 99/99 (100.0%), evidence 99/99 (100.0%), joint 99/99 (100.0%).
- Changed pairs both jointly correct: 49/49 (100.0%).
- Redraw: answer stable 50/50 (100.0%), correct and stable 50/50 (100.0%).
- Name the intermediary: joint 33/33 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### mistralai/mistral-large-4-1t-a52b · run `nv-mistral-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 68/100 (68.0%), evidence 68/100 (68.0%), joint 68/100 (68.0%).
- Changed pairs both jointly correct: 23/50 (46.0%).
- Redraw: answer stable 40/43 (93.0%), correct and stable 38/50 (76.0%).
- Name the intermediary: joint 24/34 (70.6%), invalid 2.
- One-chain percentage: joint 21/34 (61.8%), invalid 6.
- Two-path total: joint 23/32 (71.9%), invalid 4.

### mistralai/mistral-large-4-1t-a52b · run `nv-mistral-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 70/100 (70.0%), evidence 70/100 (70.0%), joint 70/100 (70.0%).
- Changed pairs both jointly correct: 25/50 (50.0%).
- Redraw: answer stable 35/43 (81.4%), correct and stable 34/50 (68.0%).
- Name the intermediary: joint 23/34 (67.6%), invalid 1.
- One-chain percentage: joint 31/34 (91.2%), invalid 1.
- Two-path total: joint 16/32 (50.0%), invalid 6.

### mistralai/mistral-large-4-1t-a52b · run `nv-mistral-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 68/100 (68.0%), evidence 70/100 (70.0%), joint 68/100 (68.0%).
- Changed pairs both jointly correct: 22/50 (44.0%).
- Redraw: answer stable 29/45 (64.4%), correct and stable 29/50 (58.0%).
- Name the intermediary: joint 25/34 (73.5%), invalid 0.
- One-chain percentage: joint 25/34 (73.5%), invalid 4.
- Two-path total: joint 18/32 (56.2%), invalid 2.

### nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · run `nv-nanoOmni-scale-v1` · 150 items scored

- Full image (original + changed): value 59/100 (59.0%), evidence 60/100 (60.0%), joint 56/100 (56.0%).
- Changed pairs both jointly correct: 19/50 (38.0%).
- Redraw: answer stable 23/38 (60.5%), correct and stable 20/50 (40.0%).
- Name the intermediary: joint 23/34 (67.6%), invalid 3.
- One-chain percentage: joint 21/34 (61.8%), invalid 7.
- Two-path total: joint 12/32 (37.5%), invalid 4.

### nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · run `nv-nanoOmni-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 25/100 (25.0%), evidence 28/100 (28.0%), joint 25/100 (25.0%).
- Changed pairs both jointly correct: 5/50 (10.0%).
- Redraw: answer stable 5/21 (23.8%), correct and stable 3/50 (6.0%).
- Name the intermediary: joint 11/34 (32.4%), invalid 17.
- One-chain percentage: joint 9/34 (26.5%), invalid 14.
- Two-path total: joint 5/32 (15.6%), invalid 15.

### nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · run `nv-nanoOmni-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 25/100 (25.0%), evidence 28/100 (28.0%), joint 23/100 (23.0%).
- Changed pairs both jointly correct: 6/50 (12.0%).
- Redraw: answer stable 10/23 (43.5%), correct and stable 9/50 (18.0%).
- Name the intermediary: joint 9/34 (26.5%), invalid 12.
- One-chain percentage: joint 11/34 (32.4%), invalid 15.
- Two-path total: joint 3/32 (9.4%), invalid 12.

### nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · run `nv-nanoOmni-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 19/100 (19.0%), evidence 21/100 (21.0%), joint 18/100 (18.0%).
- Changed pairs both jointly correct: 3/50 (6.0%).
- Redraw: answer stable 7/22 (31.8%), correct and stable 6/50 (12.0%).
- Name the intermediary: joint 11/34 (32.4%), invalid 10.
- One-chain percentage: joint 4/34 (11.8%), invalid 13.
- Two-path total: joint 3/32 (9.4%), invalid 11.

### stepfun-ai/step-5-preview · run `nv-step5-scale-v1` · 150 items scored

- Full image (original + changed): value 77/100 (77.0%), evidence 84/100 (84.0%), joint 76/100 (76.0%).
- Changed pairs both jointly correct: 31/50 (62.0%).
- Redraw: answer stable 34/47 (72.3%), correct and stable 31/50 (62.0%).
- Name the intermediary: joint 31/34 (91.2%), invalid 1.
- One-chain percentage: joint 27/34 (79.4%), invalid 1.
- Two-path total: joint 18/32 (56.2%), invalid 5.

### stepfun-ai/step-5-preview · run `nv-step5-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 28/100 (28.0%), evidence 29/100 (29.0%), joint 28/100 (28.0%).
- Changed pairs both jointly correct: 2/50 (4.0%).
- Redraw: answer stable 10/27 (37.0%), correct and stable 9/50 (18.0%).
- Name the intermediary: joint 15/34 (44.1%), invalid 4.
- One-chain percentage: joint 8/34 (23.5%), invalid 9.
- Two-path total: joint 5/32 (15.6%), invalid 13.

### stepfun-ai/step-5-preview · run `nv-step5-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 23/100 (23.0%), evidence 27/100 (27.0%), joint 23/100 (23.0%).
- Changed pairs both jointly correct: 2/50 (4.0%).
- Redraw: answer stable 9/32 (28.1%), correct and stable 8/50 (16.0%).
- Name the intermediary: joint 11/34 (32.4%), invalid 1.
- One-chain percentage: joint 9/34 (26.5%), invalid 7.
- Two-path total: joint 3/32 (9.4%), invalid 16.

### stepfun-ai/step-5-preview · run `nv-step5-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 25/100 (25.0%), evidence 26/100 (26.0%), joint 25/100 (25.0%).
- Changed pairs both jointly correct: 2/50 (4.0%).
- Redraw: answer stable 7/29 (24.1%), correct and stable 4/50 (8.0%).
- Name the intermediary: joint 16/34 (47.1%), invalid 4.
- One-chain percentage: joint 5/34 (14.7%), invalid 5.
- Two-path total: joint 4/32 (12.5%), invalid 13.

### nvidia/nemotron-3.5-super-vl-120b-a12b · run `nv-superVL-scale-v1` · 150 items scored

- Full image (original + changed): value 77/100 (77.0%), evidence 79/100 (79.0%), joint 77/100 (77.0%).
- Changed pairs both jointly correct: 33/50 (66.0%).
- Redraw: answer stable 33/45 (73.3%), correct and stable 33/50 (66.0%).
- Name the intermediary: joint 30/34 (88.2%), invalid 1.
- One-chain percentage: joint 25/34 (73.5%), invalid 2.
- Two-path total: joint 22/32 (68.8%), invalid 4.

### nvidia/nemotron-3.5-super-vl-120b-a12b · run `nv-superVL-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 47/100 (47.0%), evidence 49/100 (49.0%), joint 47/100 (47.0%).
- Changed pairs both jointly correct: 9/50 (18.0%).
- Redraw: answer stable 18/37 (48.6%), correct and stable 14/50 (28.0%).
- Name the intermediary: joint 22/34 (64.7%), invalid 0.
- One-chain percentage: joint 15/34 (44.1%), invalid 3.
- Two-path total: joint 10/32 (31.2%), invalid 9.

### nvidia/nemotron-3.5-super-vl-120b-a12b · run `nv-superVL-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 38/100 (38.0%), evidence 41/100 (41.0%), joint 38/100 (38.0%).
- Changed pairs both jointly correct: 8/50 (16.0%).
- Redraw: answer stable 17/38 (44.7%), correct and stable 16/50 (32.0%).
- Name the intermediary: joint 16/34 (47.1%), invalid 0.
- One-chain percentage: joint 19/34 (55.9%), invalid 2.
- Two-path total: joint 3/32 (9.4%), invalid 15.

### nvidia/nemotron-3.5-super-vl-120b-a12b · run `nv-superVL-scale-v3-L3` · 150 items scored

- Full image (original + changed): value 34/100 (34.0%), evidence 38/100 (38.0%), joint 34/100 (34.0%).
- Changed pairs both jointly correct: 6/50 (12.0%).
- Redraw: answer stable 12/30 (40.0%), correct and stable 10/50 (20.0%).
- Name the intermediary: joint 18/34 (52.9%), invalid 4.
- One-chain percentage: joint 11/34 (32.4%), invalid 6.
- Two-path total: joint 5/32 (15.6%), invalid 6.

### gpt-6.2-sol · run `openai-sol-scale-v1` · 150 items scored

- Full image (original + changed): value 100/100 (100.0%), evidence 100/100 (100.0%), joint 100/100 (100.0%).
- Changed pairs both jointly correct: 50/50 (100.0%).
- Redraw: answer stable 50/50 (100.0%), correct and stable 50/50 (100.0%).
- Name the intermediary: joint 34/34 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### gpt-6.2-sol · run `openai-sol-scale-v2-L1` · 150 items scored

- Full image (original + changed): value 100/100 (100.0%), evidence 100/100 (100.0%), joint 100/100 (100.0%).
- Changed pairs both jointly correct: 50/50 (100.0%).
- Redraw: answer stable 50/50 (100.0%), correct and stable 50/50 (100.0%).
- Name the intermediary: joint 34/34 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### gpt-6.2-sol · run `openai-sol-scale-v2-L2` · 150 items scored

- Full image (original + changed): value 100/100 (100.0%), evidence 100/100 (100.0%), joint 100/100 (100.0%).
- Changed pairs both jointly correct: 50/50 (100.0%).
- Redraw: answer stable 50/50 (100.0%), correct and stable 50/50 (100.0%).
- Name the intermediary: joint 34/34 (100.0%), invalid 0.
- One-chain percentage: joint 34/34 (100.0%), invalid 0.
- Two-path total: joint 32/32 (100.0%), invalid 0.

### gpt-6.2-sol · run `openai-sol-scale-v3-L3` · 135 items scored

- Full image (original + changed): value 90/90 (100.0%), evidence 90/90 (100.0%), joint 90/90 (100.0%).
- Changed pairs both jointly correct: 45/45 (100.0%).
- Redraw: answer stable 45/45 (100.0%), correct and stable 45/45 (100.0%).
- Name the intermediary: joint 30/30 (100.0%), invalid 0.
- One-chain percentage: joint 30/30 (100.0%), invalid 0.
- Two-path total: joint 30/30 (100.0%), invalid 0.

### ollama/qwen3-vl:4b-instruct-q4_K_M · run `qvl4-scale-v1` · 300 items scored

- Full image (original + changed): value 11/200 (5.5%), evidence 107/200 (53.5%), joint 7/200 (3.5%).
- Changed pairs both jointly correct: 1/100 (1.0%).
- Redraw: answer stable 23/99 (23.2%), correct and stable 3/100 (3.0%).
- Name the intermediary: joint 0/68 (0.0%), invalid 1.
- One-chain percentage: joint 7/66 (10.6%), invalid 0.
- Two-path total: joint 0/66 (0.0%), invalid 0.

### ollama/qwen3-vl:4b-instruct-q4_K_M · run `qvl4-scale-v2-L1` · 300 items scored

- Full image (original + changed): value 3/200 (1.5%), evidence 26/200 (13.0%), joint 0/200 (0.0%).
- Changed pairs both jointly correct: 0/100 (0.0%).
- Redraw: answer stable 29/95 (30.5%), correct and stable 0/100 (0.0%).
- Name the intermediary: joint 0/68 (0.0%), invalid 0.
- One-chain percentage: joint 0/66 (0.0%), invalid 1.
- Two-path total: joint 0/66 (0.0%), invalid 3.

### ollama/qwen3-vl:4b-instruct-q4_K_M · run `qvl4-scale-v2-L2` · 300 items scored

- Full image (original + changed): value 32/200 (16.0%), evidence 38/200 (19.0%), joint 12/200 (6.0%).
- Changed pairs both jointly correct: 1/100 (1.0%).
- Redraw: answer stable 35/97 (36.1%), correct and stable 4/100 (4.0%).
- Name the intermediary: joint 11/68 (16.2%), invalid 0.
- One-chain percentage: joint 1/66 (1.5%), invalid 1.
- Two-path total: joint 0/66 (0.0%), invalid 3.

### ollama/qwen3-vl:4b-instruct-q4_K_M · run `qvl4-scale-v3-L3` · 300 items scored

- Full image (original + changed): value 35/200 (17.5%), evidence 38/200 (19.0%), joint 9/200 (4.5%).
- Changed pairs both jointly correct: 2/100 (2.0%).
- Redraw: answer stable 35/99 (35.4%), correct and stable 2/100 (2.0%).
- Name the intermediary: joint 9/68 (13.2%), invalid 0.
- One-chain percentage: joint 0/66 (0.0%), invalid 0.
- Two-path total: joint 0/66 (0.0%), invalid 1.

### ollama/qwen3-vl:8b-instruct-q4_K_M · run `qvl8-scale-v1` · 300 items scored

- Full image (original + changed): value 78/200 (39.0%), evidence 135/200 (67.5%), joint 78/200 (39.0%).
- Changed pairs both jointly correct: 29/100 (29.0%).
- Redraw: answer stable 47/100 (47.0%), correct and stable 27/100 (27.0%).
- Name the intermediary: joint 59/68 (86.8%), invalid 0.
- One-chain percentage: joint 19/66 (28.8%), invalid 0.
- Two-path total: joint 0/66 (0.0%), invalid 0.

### ollama/qwen3-vl:8b-instruct-q4_K_M · run `qvl8-scale-v2-L1` · 300 items scored

- Full image (original + changed): value 24/200 (12.0%), evidence 49/200 (24.5%), joint 23/200 (11.5%).
- Changed pairs both jointly correct: 1/100 (1.0%).
- Redraw: answer stable 35/96 (36.5%), correct and stable 7/100 (7.0%).
- Name the intermediary: joint 23/68 (33.8%), invalid 0.
- One-chain percentage: joint 0/66 (0.0%), invalid 1.
- Two-path total: joint 0/66 (0.0%), invalid 0.

### ollama/qwen3-vl:8b-instruct-q4_K_M · run `qvl8-scale-v2-L2` · 300 items scored

- Full image (original + changed): value 38/200 (19.0%), evidence 59/200 (29.5%), joint 37/200 (18.5%).
- Changed pairs both jointly correct: 6/100 (6.0%).
- Redraw: answer stable 34/99 (34.3%), correct and stable 12/100 (12.0%).
- Name the intermediary: joint 35/68 (51.5%), invalid 0.
- One-chain percentage: joint 2/66 (3.0%), invalid 0.
- Two-path total: joint 0/66 (0.0%), invalid 1.

### ollama/qwen3-vl:8b-instruct-q4_K_M · run `qvl8-scale-v3-L3` · 300 items scored

- Full image (original + changed): value 45/200 (22.5%), evidence 66/200 (33.0%), joint 40/200 (20.0%).
- Changed pairs both jointly correct: 11/100 (11.0%).
- Redraw: answer stable 48/100 (48.0%), correct and stable 11/100 (11.0%).
- Name the intermediary: joint 40/68 (58.8%), invalid 0.
- One-chain percentage: joint 0/66 (0.0%), invalid 0.
- Two-path total: joint 0/66 (0.0%), invalid 0.

## Limits

Synthetic acyclic graphs with 4–8 fictional companies and two-edge paths; economic interest only (no voting control, legal thresholds or cross-holdings). Held-out results use 6 base groups (12 full images) per model: family differences are descriptive. Local models are 4-bit quantized and not frontier systems.
