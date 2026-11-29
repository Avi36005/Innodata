# Findings (recomputed by `ofactory report`)

Generated 2026-11-28T20:20:28Z · versions {'benchmark': 'ps2-ownership-1.0', 'schema': '1.0', 'generator': '1.0', 'renderer': '1.0', 'prompt': '1.0', 'parser': '1.2'}

Every number below is `correct / scheduled` unless labelled otherwise. Unanswered items count as incorrect end-to-end and are also listed separately. Scorer fixtures and judge attempts are never included.

## Headline: the 24 one-arrow pairs (answer and path right on BOTH images)

| Model | Pairs completed (both images answered) | Pairs fully correct | kb1 (6) | kb2 (12) | kb3 (6) |
|---|---|---|---|---|---|
| ollama/gemma3n:e4b | 6/24 | 0/24 | 0 of 6 completed | 0 of 0 completed | 0 of 0 completed |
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

## Three versions of the same case (same model, fresh sessions)

| Model | Cases with all three | Arrow moved: both charts right | Boxes rearranged: answer kept | Connections in writing: right | Right in writing but missed on the chart pair |
|---|---|---|---|---|---|
| ollama/gemma3n:e4b | 3 | 0/3 | 0/3 | 1/3 | 1/3 |
| ollama/qwen3.5:9b | 3 | 0/3 | 0/3 | 2/3 | 2/3 |

A case right in writing but missed on the charts is *consistent with* a visual-tracing difficulty for that case; one case does not establish a general cause.

## Limits

Synthetic acyclic graphs with 4–8 fictional companies and two-edge paths; economic interest only (no voting control, legal thresholds or cross-holdings). Held-out results use 6 base groups (12 full images) per model: family differences are descriptive. Local models are 4-bit quantized and not frontier systems.
