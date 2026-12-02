# Findings (recomputed by `ofactory report`)

Generated 2026-12-01T07:06:48Z · versions {'benchmark': 'ps2-ownership-1.0', 'schema': '1.0', 'generator': '1.0', 'renderer': '1.0', 'prompt': '1.0', 'parser': '1.3'}

Every number below is `correct / scheduled` unless labelled otherwise. Unanswered items count as incorrect end-to-end and are also listed separately. Scorer fixtures and judge attempts are never included.

## Hidden-stake probe (kb4): does the model say "Cannot determine" only when it should?

| Model | Abstained when the chain's stake was hidden | Guessed a number instead | Right when an irrelevant stake was hidden | Abstained when it could answer | Original right | Cases right on all 3 |
|---|---|---|---|---|---|---|
| qwen/qwen3.8-27b | 5/6 | 1 | 2/6 | 1 | 1/6 | 1/6 |
| minimaxai/minimax-m3.1-flash | 5/6 | 0 | 5/6 | 0 | 6/6 | 5/6 |
| mistralai/mistral-large-4-1t-a52b | 6/6 | 0 | 6/6 | 0 | 5/6 | 5/6 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 2/6 | 1 | 3/6 | 0 | 3/6 | 2/6 |
| nvidia/nemotron-3.5-bolt-e4b | 0/6 | 6 | 0/6 | 0 | 0/6 | 0/6 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 6/6 | 0 | 5/6 | 0 | 4/6 | 4/6 |
| stepfun-ai/step-5-preview | 3/6 | 2 | 4/6 | 1 | 4/6 | 1/6 |
| ollama/gemma3n:e4b | 0/6 | 6 | 0/6 | 0 | 0/6 | 0/6 |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 3/6 | 3 | 0/6 | 2 | 0/6 | 0/6 |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 0/6 | 6 | 1/6 | 0 | 1/6 | 0/6 |
| ollama/qwen3.5:9b | 4/6 | 0 | 5/6 | 0 | 4/6 | 4/6 |

Same question on three versions of one scanned page: all stakes readable; a stain over a stake ON the chain (only right answer: Cannot determine); a stain over a stake OFF the chain (answer unchanged).

## Headline: the 24 one-arrow pairs (answer and path right on BOTH images)

| Model | Pairs completed (both images answered) | Pairs fully correct | kb1 (6) | kb2 (12) | kb3 (6) | Photo kb5 (6, not in the 24) |
|---|---|---|---|---|---|---|
| qwen/qwen3.8-27b | 24/24 | 4/24 | 3 of 6 completed | 1 of 12 completed | 0 of 6 completed | 2 of 6 completed |
| minimaxai/minimax-m3.1-flash | 24/24 | 12/24 | 6 of 6 completed | 5 of 12 completed | 1 of 6 completed | 1 of 6 completed |
| mistralai/mistral-large-4-1t-a52b | 24/24 | 12/24 | 6 of 6 completed | 4 of 12 completed | 2 of 6 completed | 1 of 6 completed |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 24/24 | 4/24 | 3 of 6 completed | 1 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| nvidia/nemotron-3.5-bolt-e4b | 24/24 | 0/24 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 24/24 | 5/24 | 3 of 6 completed | 2 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| stepfun-ai/step-5-preview | 24/24 | 3/24 | 3 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| ollama/gemma3n:e4b | 24/24 | 0/24 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 24/24 | 0/24 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed | 0 of 6 completed |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 24/24 | 2/24 | 2 of 6 completed | 0 of 12 completed | 0 of 6 completed | 1 of 6 completed |
| ollama/qwen3.5:9b | 24/24 | 5/24 | 1 of 6 completed | 4 of 12 completed | 0 of 6 completed | 0 of 6 completed |

Recomputed from the raw reply ledgers by `ofactory report`. A pair counts as completed only when both images were answered; an unrun pair is never counted as right or wrong.

## qwen/qwen3.8-27b · remote-free · run `kb1__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 3/6 (50.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kb2__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/12 (8.3%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 1/12 (8.3%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kb3__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kb4__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb4__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kb5__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 2/6 (33.3%).**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kb5__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): 0/6 (0.0%).**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kc1__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc1__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kc2__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc2__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## qwen/qwen3.8-27b · remote-free · run `kc3__groq-qwen-qwen3.8-27b`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface groq-api, model version `qwen/qwen3.8-27b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `minimaxai/minimax-m3.1-flash`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `mistralai/mistral-large-4-1t-a52b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## nvidia/nemotron-3-nano-omni-30b-a3b-reasoning · remote-free · run `kc3__nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning`

**Headline: chart pairs answered correctly with the right ownership path on BOTH images (original and one-arrow change): pending.**

Interface nvidia-api, model version `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-bolt-e4b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `nvidia/nemotron-3.5-super-vl-120b-a12b`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

Interface nvidia-api, model version `stepfun-ai/step-5-preview`, settings `{"temperature": 0, "max_tokens": 16000}`, cost US$None.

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

## Three versions of the same case (same model, fresh sessions)

| Model | Cases with all three | Arrow moved: both charts right | Boxes rearranged: answer kept | Connections in writing: right | Right in writing but missed on the chart pair |
|---|---|---|---|---|---|
| qwen/qwen3.8-27b | 30 | 6/30 | 13/30 | 9/30 | 4/30 |
| minimaxai/minimax-m3.1-flash | 30 | 13/30 | 14/30 | 30/30 | 17/30 |
| mistralai/mistral-large-4-1t-a52b | 30 | 13/30 | 20/30 | 29/30 | 16/30 |
| nvidia/nemotron-3-nano-omni-30b-a3b-reasoning | 30 | 4/30 | 6/30 | 29/30 | 25/30 |
| nvidia/nemotron-3.5-bolt-e4b | 30 | 0/30 | 5/30 | 2/30 | 2/30 |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 30 | 6/30 | 13/30 | 30/30 | 24/30 |
| stepfun-ai/step-5-preview | 30 | 3/30 | 7/30 | 30/30 | 27/30 |
| ollama/gemma3n:e4b | 30 | 0/30 | 8/30 | 5/30 | 5/30 |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 30 | 0/30 | 14/30 | 3/30 | 3/30 |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 30 | 3/30 | 11/30 | 6/30 | 5/30 |
| ollama/qwen3.5:9b | 30 | 5/30 | 7/30 | 22/30 | 17/30 |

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

## Limits

Synthetic acyclic graphs with 4–8 fictional companies and two-edge paths; economic interest only (no voting control, legal thresholds or cross-holdings). Held-out results use 6 base groups (12 full images) per model: family differences are descriptive. Local models are 4-bit quantized and not frontier systems.
