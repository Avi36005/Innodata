# Grader stress test

Parser 1.4. **2,011 generated replies** over **105 task keys** (1,577 faulty, 434 harmless rewrites). **Surprises: 0.**

A *fault* must be graded wrong on the field it damages (or refused by the strict parser). An *equivalence* (fenced JSON, key order, case, trailing zero, path order) must still be graded right.

| Kind | Operator | Passed | Surprises |
|---|---|---|---|
| equivalence | dropped_trailing_zero | 9 | 0 |
| equivalence | exact | 105 | 0 |
| equivalence | fenced_json | 105 | 0 |
| equivalence | lowercase_yes_no | 15 | 0 |
| equivalence | paths_reordered | 5 | 0 |
| equivalence | pretty_printed_reordered | 105 | 0 |
| equivalence | space_before_percent | 9 | 0 |
| equivalence | uppercase_name | 81 | 0 |
| fault | dropped_intermediate | 105 | 0 |
| fault | duplicate_answer_field | 105 | 0 |
| fault | duplicated_path | 105 | 0 |
| fault | empty_reply | 105 | 0 |
| fault | extra_invented_path | 87 | 0 |
| fault | flipped_decision | 15 | 0 |
| fault | fraction_not_percent | 9 | 0 |
| fault | max_instead_of_sum | 5 | 0 |
| fault | missing_paths_field | 105 | 0 |
| fault | missing_second_path | 5 | 0 |
| fault | no_paths | 105 | 0 |
| fault | number_for_name | 81 | 0 |
| fault | only_first_path_value | 5 | 0 |
| fault | percent_for_yes_no | 15 | 0 |
| fault | prose_before_json | 105 | 0 |
| fault | reversed_path | 105 | 0 |
| fault | substituted_intermediate | 101 | 0 |
| fault | truncated_json | 105 | 0 |
| fault | two_json_objects | 105 | 0 |
| fault | unknown_company_in_path | 105 | 0 |
| fault | value_plus_0.01 | 9 | 0 |
| fault | value_times_10 | 9 | 0 |
| fault | wrong_company | 81 | 0 |

Sources: dataset 312, dataset-v2 281, dataset-v3 285, scale/scale-v1 281, scale/scale-v2-L1 285, scale/scale-v2-L2 284, scale/scale-v3-L3 283

Every surprise (if any) is in `surprises.jsonl` with the exact reply.