# Demo walkthrough (about 3 minutes, 1280×720)

**Launch:** `.venv/bin/ofactory serve` → http://127.0.0.1:8765/ (offline; nothing needs a key).

**Status labels:**
- **LIVE**: computed in front of the audience by the local generator, solvers and scorer.
- **RECORDED**: replayed from frozen raw replies in `evidence/runs/`, with the run ID shown on screen.

| Time | On screen | Say (plain English) | Kind |
|---|---|---|---|
| 0:00–0:20 | Worked example A: click **Move one arrow**, then toggle **Original ↔ Changed** (answers hidden) | **"Both charts contain exactly the same names and numbers. One arrow moved. Would you still trust the AI's answer about who owns the company?"** Then: an arrow points from the owner to what it owns; each label is a direct stake. | LIVE |
| 0:20–0:40 | Click **Reveal answer** | "Nova owns 60% of Elm, and Elm owns 30% of Target: 60% times 30% is 18%. The path Nova → Elm → Target is drawn on the chart." | LIVE |
| 0:40–1:05 | Click **Move one arrow**, then **Reveal answer** (optionally switch to *A · at a 10% example rule*) | "We moved one arrow: the 30% now starts at Kite instead of Elm. Every name and number is the same, but the answer drops to 6%, via Kite. That's the test: does a model's answer move when the ownership moves?" | LIVE |
| 1:05–1:25 | Choose Difficulty **Level 2**, Task **Two-path total**, seed **1**, **Generate chart** | "The factory makes new charts on demand. This is a scanned group-structure page with 12 entities, crossing routes, decoy branches and co-owners. Every arrow was checked from the pixels before release." | LIVE |
| 1:25–1:45 | **Reveal answer** → two paths and the sum; **Redraw layout** → reveal | "Two three-step paths: 10% × 35% × 22.5% is 0.7875%, and 60% × 75% × 17.5% is 7.875%. Exactly, that totals 8.66%; rounding each path first would give 8.67%, so we round once, at the end. Redraw the layout and the answer must not change." | LIVE |
| 1:45–2:05 | **Try an answer**: type 8.66% and only one path → **Check answer** | "This is our scorer: the right number with an incomplete path gets answer credit but fails the evidence check. Right for the wrong reason is caught." | LIVE (scorer demonstration) |
| 2:05–2:40 | **Model results** → headline card → **Inspect** a row | "The number that matters: how many one-arrow pairs each model got right on *both* charts, with the right path. Here is the exact image a model received, its reply word for word, and why it lost credit. The same model also saw the boxes rearranged and the connections in writing." Read one fraction with its denominator and model label. | RECORDED (run ID visible) |
| 2:40–3:00 | Footer versions; README | "Everything is fictional and synthetic: economic interest only. Seeds, raw replies and the one-command rebuild are in the repository." | — |

**Fallback if the browser fails:**

```bash
.venv/bin/ofactory new --case worked-A
.venv/bin/ofactory new --family two_path_total --seed 8 --out out/demo   # level 0; level 2 demo case = web app, Level 2, seed 1
.venv/bin/ofactory grade --case worked-B --reply '{"answer":"20.00%","paths":[["Nova","Elm","Target"]]}'
.venv/bin/ofactory report && open evidence/report/FINDINGS.md
```

**Before recording:**
1. Run `scripts/browser_qa.py` (53 checks).
2. Use a 1280×720 window at 100% zoom.
3. Turn off notifications.
4. Use the real Model results rows. If a frontier run is still pending, say so on screen, and show
   the local-model rows labelled "local".

_Numbers above verified against the running app (renderer 2.2) on 28 Nov 2026: level 2, two-path total, seed 1 → 8.66% (exact 693/80 %); the changed twin is 11.42%._
