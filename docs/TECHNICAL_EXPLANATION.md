# Technical explanation · Can AI Follow the Ownership Chain?

## 1. The concrete problem

- Ownership structures are drawn as box-and-arrow charts in filings, due-diligence packs and KYC files.
- A reviewer reads how much one entity indirectly holds in another and through which intermediaries.
- A model that misreads one arrow reports the wrong stake: in our worked example, 18.00% instead of
  6.00%, with every printed name and number unchanged.

We built a factory that measures whether vision models trace the right arrows and combine the stakes
correctly, and grades the evidence path separately from the number.

## 2. The simplified ownership model (disclosed)

- **Graph:** a directed acyclic graph of fictional entities. An arrow X → Y labelled p% means X owns
  p% of Y. Only drawn arrows count, and incoming stakes total at most 100%.
- **Arithmetic:** interest along a path is the product of its stakes; the total is the sum over all
  distinct directed paths.
- **Rounding:** exact rational arithmetic, rounded once, half-up, to 0.01 percentage points.
- **Out of scope:** voting control, legal thresholds, cross-holdings and real companies.

## 3. Architecture

See `docs/DESIGN.md §4–5`. In short:

```
seed → graph and question → truth ×2 → layout → render → geometry checks → pixel readback → frozen dataset
                                 → blind bundle (PNG + frozen prompt only) → model → append-only ledger → strict grader → report → web app
```

## 4. Two ways of establishing truth

| | Primary | Independent |
|---|---|---|
| Value | enumerate directed paths; multiply exact fractions; sum at the end | propagate interest in Kahn topological order from the source (initialized to 1) |
| Paths | keep every ordered path and its contribution | count paths by dynamic programming; verify each reference path edge by edge |
| Intermediary | interior node of the two-edge path | successors(source) ∩ predecessors(target), plus a uniqueness check |

Any disagreement rejects the candidate (`solver_mismatch_*`; none occurred). Faults planted in a solver
are caught: a reversed direction, a missing second path, double counting, and early rounding
(`tests/test_solvers.py`).

## 5. Pixel-level failure risks and how we test them

A correct graph can still be drawn wrong, so every image passes geometry checks and a **pixel
readback** that recovers each (owner, owned, label) triple from the pixels alone
(`docs/VISUAL_QA.md`).

Defects we found while building, and kept on record (`evidence/rebuilds/`):
- **Label collision:** worked examples B and C collided on item IDs.
- **Slanted rewire:** a rewired route in level 1/2 could be drawn as a 1–2 px slanted line, once
  through another box. It was caught by inspecting the gallery. The checks were strengthened (exact
  segment/box test, non-orthogonal rejection, the tracer's `route_through_box`) and all v2
  artifacts were rebuilt before any model saw them.
- **Readback catches:** during generation the readback rejected renders it could not reproduce
  (counts in `evidence/DATA_QUALITY.md`).

## 6. Variation

One image family, corporate ownership charts, with six question types (intermediary, one-chain stake, two-path total, 10% threshold screening, largest indirect owner, no-path probe) plus chart-to-data extraction, at three difficulty levels:
- **Level 0:** clean, 4–8 entities.
- **Level 1:** a dense routed group chart, 9–14 entities, 2–4-step chains, traps.
- **Level 2:** a scanned group-structure page with legal names and jurisdictions.

Every case has an **ownership rewire** (the answer must change), a **layout redraw** (the answer
must not change) and controls (an edge-list **text** prompt; a **labels-only** image at level 0).
Coverage numbers come from `evidence/DATA_QUALITY.md`, recomputed by `python -m ownership_factory.quality`.

## 7. Controlled evaluation

- **Blind bundles:**
  - each item is a freshly encoded PNG with no metadata plus the frozen prompt, under an opaque ID,
    in random order;
  - leakage is audited at export and checked again just before every send;
  - private keys never leave `private/`.
- **Settings:**
  - local models (Ollama) run at temperature 0 and seed 0 with bounded output and transport-only
    retries;
  - frontier models go through OpenRouter only if the team lead enables the capped spend
    (guardrail G1).
- **Grader:**
  - strict JSON contract;
  - answer, path-evidence and joint flags, with denominators;
  - pair metrics (both images of a rewire pair right; redraw stability);
  - a mistake map naming the error behind a wrong number;
  - a secondary, clearly labelled format-lenient view.

## 8. Findings

Measured numbers are reported only from `evidence/report/summary.json` and `FINDINGS.md`, both
recomputed by `ofactory report`. See those files for the current cohorts, denominators, run IDs and
example rows. If a cohort has not run, it shows "pending", never 0%.

## 9. Reused components, assistance and manual steps

- **Libraries:** Pillow, NumPy, pytest and Playwright; Ollama for local models.
- **Fonts:** IBM Plex and Instrument Sans (OFL).
- **Assistance:** code written with Claude Code under the team's direction.
- **Manual steps:**
  - the team lead's approvals (spend, release);
  - the blind human readback (pending; kit in `evidence/human_readback/kit/`);
  - any chat-interface collection by a person (`README_OPERATOR.md`).

## 10. Limitations

- **Stylized synthetic charts.** Real filings use notations we do not model.
- **Small held-out sets** (6 base groups per level).
- **Local models are 4-bit quantized baselines.** Thinking models can exhaust their token budget;
  those replies are reported as truncated.
- **Level-0 structural diversity is low** (template-based). Levels 1–2 address it.
- **Scan simulation is mild by design:** every page must pass the pixel re-check.

## 11. Reproduce

See `README.md`: `pip install -e .`, `ofactory serve`, `ofactory new --seed N`, `pytest`,
`ofactory report`.
