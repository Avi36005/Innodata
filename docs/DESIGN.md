# Design · Can AI Follow the Ownership Chain?

Team Kryptonite · Innodata PS2 (Visual Task Factory) · India / hack2skill edition · 28 November 2026.

## 1. The use case in two sentences

A document reviewer reading a group-structure chart must know who owns whom and how much one company
indirectly holds in another. We test whether a vision model traces the arrows between the right
companies and combines the printed percentages correctly, and we grade the path it used separately
from the number.

**Effective stake (our definition).** In a directed acyclic chart of fictional companies, an arrow
X → Y labelled p% means X directly owns p% of Y. The interest of S in T along one path is the product
of the stakes on that path. The total is the sum over every distinct directed path from S to T shown
on the chart. We use exact fractions and round once, half-up, to two decimals of a percentage point.

**Limits (stated everywhere).**
- Economic interest only: no voting control, beneficial-owner thresholds, legal tests or cross-holdings.
- No cycles. Only drawn arrows count, and spatial closeness never creates ownership.
- A path is a sequence of real edges; outside owners can hold the unassigned remainder of a company.

**Worked example (sketchable by hand).** Nova → Elm 60%, Elm → Target 30%: Nova's interest in Target
is 60% × 30% = **18.00%**. Move the 30% arrow so it starts at Kite (Nova → Kite 20%): the same words
and numbers now give 20% × 30% = **6.00%**, via Nova → Kite → Target.

**30-second explanation for the lead.** "We draw fictional ownership charts and ask a model how much
of one company another owns. We know the answer exactly because we compute it twice, by two
different methods. Then we move a single arrow, keeping every word and number, and check whether the
model's answer moves with it. We also redraw the same chart in a new layout and check that the answer
stays put. We grade the number and the path separately, so 'right number, wrong reasoning' is visible."

## 2. Rubric → evidence

| Weight | Artifact | Who reproduces it | Pass check |
|---|---|---|---|
| Working implementation 25% | `ofactory serve`, `ofactory new --seed N`, Docker image | any judge, offline | a new seed yields a valid chart + proof; same seed → same image hash |
| Accuracy & validation 25% | two solvers, pixel readback, scorer tests, mutation table, blind human readback | `pytest`; `ofactory new`; `docs/VISUAL_QA.md` | tests green; planted faults caught; readback = scene for every image |
| Meaningful variation 20% | One image family (corporate ownership charts) with six question types × three difficulty levels; rewire pairs; redraws; text and labels-only controls | `ofactory scale`, `data/scale/*/summary.json` | counts by family/level; every rewire changes the answer; every redraw keeps it |
| Originality & engineering 15% | this document, `research/COMPETITOR_SCAN.md`, `docs/GUARDRAILS.md` | reader | rejected alternatives and limits are explicit |
| Impact & clarity 15% | web app Explore + Model results, findings report | judge in browser | one arrow → stake change shown with proof; measured rows trace to raw replies |

- **Organizer requirements (observed):** synthetic images and questions; answers established
  independently of the evaluated model; evaluation of frontier multimodal models. Portal fields:
  brief and tech stack (≤1,024 characters each), public GitHub URL, video link, and a PDF deck
  (≤5 MB).
- **Team choices:** the ownership domain, the white web app, the difficulty ladder, and the targets
  in §6.
- **Unresolved dashboard details:** named target models (if any), exact evidence format, and
  finale format. These are AMA questions (2 Dec).

## 3. Designs compared

| Design | Where it fails as a measurement | Verdict |
|---|---|---|
| Single percentage extraction ("what stake does X hold in Y?" for a direct edge) | Solvable by reading one label; no tracing, no arithmetic | Rejected: tests OCR, not ownership |
| Path-based indirect ownership without pairs | A model can guess from label co-occurrence and still look right; calculation errors and tracing errors are confounded | Necessary but insufficient |
| **Controlled pairs with path evidence (chosen)** | — | One-arrow rewire (answer must change), layout redraw (answer must stay), text list (removes perception), labels-only (removes relations); the path is graded separately |

MVP families:
1. Unique-intermediary identification.
2. Single-path indirect percentage.
3. Total over exactly two contributing paths.

The layout-only twin is the negative control.

## 4. Data flow and the model boundary

```
seed ─▶ graph + question ─▶ truth ×2 (paths; propagation) ─▶ layout ─▶ render ─▶ geometry + pixel readback
                                                                                │ pass
                                                  ┌─────────────────────────────┘
                     MODEL SEES ONLY ▶  [ clean PNG bytes + frozen prompt ]  ◀ blind exporter + leakage check
                                                  │
                                         raw reply (append-only ledger, sealed)
                                                  │
                         deterministic parser + grader (value / evidence / joint) ─▶ report ─▶ web app
```

- **Diagram validation fails:** the candidate is rejected and logged with its reason. No hand
  repair; the generator is fixed instead.
- **The two truth checks disagree:** the candidate is rejected (`solver_mismatch_*`). None has
  occurred.
- **Provider unavailable:** an attempt with no output is retried within a bound and logged. An item
  left unanswered is reported as `infrastructure_error` or `unrun`, never as wrong.

## 5. Modules and versions

| Concern | Module |
|---|---|
| graph/question schema, exact arithmetic, hashing | `schema.py`, `tasks.py` |
| primary + independent solvers | `solvers.py` |
| generators (v1 clean; v2 dense with traps) | `generator.py`, `generator2.py` |
| layout + render (straight; orthogonal + scan) | `layout.py`/`render.py`, `layout_ortho.py`/`render2.py` |
| pixel readback | `visual_qa.py`, `visual_qa2.py` |
| case assembly | `factory.py`, `factory2.py`; datasets `dataset.py`, `dataset2.py`; scale `scale.py` |
| blind export and leakage audit | `blind.py` |
| runners, ledger, import, scoring | `runs.py`, `scale_eval.py`, `scorer.py` |
| guardrails | `guardrails.py` |
| report and replay | `report.py`, `web/` |

- Stakes are integer basis points, and all arithmetic is exact (`Fraction`).
- Serialization is canonical JSON with sorted keys; semantic hashes ignore seeds and layout.
- Seeds are deterministic, and versions live in `versions.py`.
- A change to graph semantics, question text, pixels or parser policy bumps the corresponding
  version. Frozen evidence keeps the versions it was produced with.

## 6. Targets (team choices, not official minima)

- **Development cases:** 3 dev pairs plus the worked examples A–C.
- **Level 0 (frozen v1):**
  - 30 validated base groups, 10 per family;
  - held-out: 6 base/rewire pairs (2 per family), 12 full images per model, plus controls on 3
    groups.
- **Levels 1–2 (frozen v2):**
  - 6 pool groups per level and family;
  - held-out: 2 per level and family, so 24 full images per model, plus redraw and text controls.
- **Scale evidence:** about 9,000 level-0 images, 9,000 level-1 images and 3,600 level-2 images,
  every one pixel-verified.

## 7. Questions for the team lead (with our recommendation)

1. *Can a new viewer follow the arrow convention?* Recommended: yes. Every image carries a legend,
   and the blind human readback measures it.
2. *Could the same names and numbers justify a different answer?* By design, yes: that is the
   rewire. The labels-only control shows that the numbers alone cannot decide it.
3. *Which real review decision could a wrong path mislead?* Reporting an investor's indirect stake
   in a group entity (e.g. 18% vs 6%). We describe this as motivation only, with no legal
   threshold claims.

## 8. App sketch

- **Explore:**
  - question on top, chart in the largest region, Reveal and Try an answer on the right;
  - Move one arrow and Redraw layout under the chart;
  - case key = (family, seed, level, generator version);
  - any new case clears the proof and the attempt.
- **Model results:**
  - cohort cards and an item table;
  - each row opens the exact PNG the model received, the verbatim reply and the grades;
  - empty state "No runs yet"; a fresh chart shows "No recorded model response for this chart".
- **Offline:** generation, checking and saved runs all work offline.
- **Legibility:** charts are 1200×800 (level 0) or 1600×1100/1280 (levels 1–2) with an
  Enlarge view; phone layouts stack the chart above the answer panel.
