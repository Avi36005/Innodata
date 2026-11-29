# Parser change log

| From → to | Date (UTC) | Change | Audit |
|---|---|---|---|
| 1.0 → 1.1 | 2026-11-28 | Name normalization for level-2 legal names: ignore a trailing "(Jurisdiction)"; accept the name without its legal form ("Kelp Finance") or the base name ("Kelp") only when unique on the chart. | Made before any level-1/2 reply was scored. All existing level-0 replies were re-scored: 0 of 21 grades changed (`kb1__ollama-gemma3n-e4b`; the parser-1.0 scores are preserved alongside). |
| 1.1 → 1.2 | 2026-11-28 | Yes/No answers (threshold screening); no-path items where the only correct evidence is an empty path list; Indian legal forms (Pvt Ltd, Private Limited, Limited) in the declared name normalization. | Re-scored `kb1__ollama-gemma3n-e4b`: 0 of 21 grades changed versus parser 1.0. |
| 1.2 → 1.3 | 2026-11-29 | "Cannot determine" (or "Cannot be determined", case and a trailing full stop ignored) is the correct answer for hidden-stake items, where a stain hides a stake on the asked chain. On every other item an abstention is graded wrong with the detail `abstained_when_answerable` (it was `not_a_percentage` / `unknown_name` before; still wrong). | Made before any hidden-stake reply existed. Re-scored all 21 held-out QA runs and 3 scale runs: 3,918 existing grades compared, **0 changed** (247 further rows were new replies from the scale run still in progress). |
