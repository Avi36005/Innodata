# Findings (recomputed by `ofactory report`)

Generated 2026-11-29T08:11:55Z · versions {'benchmark': 'ps2-ownership-1.0', 'schema': '1.0', 'generator': '1.0', 'renderer': '1.0', 'prompt': '1.0', 'parser': '1.3'}

Every number below is `correct / scheduled` unless labelled otherwise. Unanswered items count as incorrect end-to-end and are also listed separately. Scorer fixtures and judge attempts are never included.

## Headline: the 24 one-arrow pairs (answer and path right on BOTH images)

| Model | Pairs completed (both images answered) | Pairs fully correct | kb1 (6) | kb2 (12) | kb3 (6) |
|---|---|---|---|---|---|
| ollama/gemma3n:e4b | 24/24 | 0/24 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 24/24 | 0/24 | 0 of 6 completed | 0 of 12 completed | 0 of 6 completed |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 24/24 | 2/24 | 2 of 6 completed | 0 of 12 completed | 0 of 6 completed |
| ollama/qwen3.5:9b | 6/24 | 1/24 | 1 of 6 completed | 0 of 0 completed | 0 of 0 completed |

Recomputed from the raw reply ledgers by `ofactory report`. A pair counts as completed only when both images were answered; an unrun pair is never counted as right or wrong.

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

## Three versions of the same case (same model, fresh sessions)

| Model | Cases with all three | Arrow moved: both charts right | Boxes rearranged: answer kept | Connections in writing: right | Right in writing but missed on the chart pair |
|---|---|---|---|---|---|
| ollama/gemma3n:e4b | 24 | 0/24 | 8/24 | 5/24 | 5/24 |
| ollama/qwen3-vl:4b-instruct-q4_K_M | 24 | 0/24 | 11/24 | 2/24 | 2/24 |
| ollama/qwen3-vl:8b-instruct-q4_K_M | 24 | 2/24 | 7/24 | 5/24 | 5/24 |
| ollama/qwen3.5:9b | 3 | 0/3 | 0/3 | 2/3 | 2/3 |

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

### ollama/gemma3n:e4b · run `gemma-scale-v2-L2` · 847 items scored

- Full image (original + changed): value 0/565 (0.0%), evidence 32/565 (5.7%), joint 0/565 (0.0%).
- Changed pairs both jointly correct: 0/282 (0.0%).
- Redraw: answer stable 71/282 (25.2%), correct and stable 0/282 (0.0%).
- Name the intermediary: joint 0/189 (0.0%), invalid 0.
- One-chain percentage: joint 0/188 (0.0%), invalid 1.
- Two-path total: joint 0/188 (0.0%), invalid 1.

## Limits

Synthetic acyclic graphs with 4–8 fictional companies and two-edge paths; economic interest only (no voting control, legal thresholds or cross-holdings). Held-out results use 6 base groups (12 full images) per model: family differences are descriptive. Local models are 4-bit quantized and not frontier systems.
