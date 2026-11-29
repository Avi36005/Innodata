# Visual QA · how we know each image shows what its answer claims

Two solvers agreeing proves the hidden graph is right, but it does not prove the *picture* is right.
Every model-facing image therefore passes checks that work from the drawn geometry and from the
final pixels.

## Layer 1 · geometry checks on the drawn primitives (before rendering)

| Level | Rejects |
|---|---|
| 0 (straight arrows) | box overlap or crowding; a connector crossing another box; arrowheads closer than 26 px on a box; nearly parallel connectors (<14°); shallow crossings (<25°); crossings within 45 px of an arrowhead or under a label; labels touching other connectors (<16 px), boxes or other labels; anything outside the canvas |
| 1–2 (orthogonal routes) | a route through another box; two parallel segments closer than 12 px (or 10 px for horizontals); corners within 9 px of another route; **routes from the same owner (or into the same entity) crossing each other**; jogs under 24 px (invisible kinks); a label with no free slot; a page that is too tall or too wide |

## Layer 2 · pixel readback of the final image

The readback receives only what a viewer can see: the PNG, the box rectangles and the visible
vocabulary (names and percentage tokens). **It never reads the edge list.**

- **Level 0 (`visual_qa.py`):**
  1. For every pair of boxes, sample the straight centre-to-centre corridor for continuous ink.
  2. Decide the direction from the arrowhead's off-axis ink profile (box pixels are excluded).
  3. Read the label by template matching along the connector.
  4. Verify every box's printed name.
  5. Flag unexplained ink.
- **Levels 1–2 (`visual_qa2.py`):**
  1. Find downward arrowheads on each box's top border.
  2. Trace each line upward from pixels: straight through right-angle crossings, turning where
     vertical ink ends and a horizontal line begins, and skipping a label gap only when the line
     resumes as a clean isolated 3-px stroke (so digit strokes are not mistaken for the line).
  3. Stop at the bottom border of the owner box.
  4. Read the label inside the plate gap on the final drop.
- **Level 2 (scanned page):** the readback runs twice: on the clean render, and on the scanned page
  after undoing only its known rotation, with a looser template tolerance (0.10). A scan that blurs
  a label beyond that is rejected.

A case is released only when the recovered (owner, owned, label) triples equal the scene's edges for
every variant (original, changed, redrawn).

## Layer 3 · independent OCR gate (PaddleOCR)

The pixel readback matches label templates drawn with our own fonts, so it is not fully independent of
the renderer. We therefore add **PaddleOCR**: PP-OCRv5 mobile detection and English recognition,
PaddleOCR 3.3.2 on PaddlePaddle 3.2.1. It is an engine that is never one of the evaluated models, and it
runs in its own environment (`.venv-ocr`, worker `scripts/ocr_worker.py`).

For every image (`ownership_factory/ocr_gate.py`):
- **Company names:** an OCR line inside each entity box must match the printed name (similarity
  ≥ 0.80 after case and space normalisation). Level-2 jurisdiction lines are checked the same way.
- **Stake labels:** an OCR word inside each label plate must equal the printed percentage exactly. When
  OCR merges neighbouring labels into one line ("50% 11%"), the line is split into words, each with its
  proportional share of the box, and each word must still sit inside its own plate.
- **Unexpected text:** any other OCR text (outside the header and legend bands) is reported. Drawing noise
  is ignored, and the rule is stated exactly:
  - symbol-only reads;
  - single characters without a % sign, such as "X" at a line crossing or "Y"/"V" at an arrowhead;
  - leading or trailing dashes and bars on a label where a connector touches it ("-20%" counts as 20%).

  The first full run (before this rule) matched 3,058 of 3,060 printed tokens on the level 1/2 charts. Its
  only flags were such crossing letters and one dash-touched label. Raw OCR output is cached in
  `evidence/ocr_gate/*_raw_ocr.jsonl`.
- **Scanned pages:** positions get a 12-px allowance for the scan rotation.

Planted faults caught by OCR (`tests/test_ocr_gate.py`): a missing label, a wrong company name and
swapped labels. Results for all frozen images: `evidence/ocr_gate/*.json`.

## Faults we planted to prove the checks work (`tests/test_render_qa.py`, `tests/test_v2.py`)

| Fault (scene left correct, picture broken) | Level 0 | Levels 1–2 |
|---|---|---|
| arrow drawn into the wrong box | caught (`missing_or_wrong`) | caught |
| label removed | caught | caught |
| two labels swapped | caught | caught |
| arrowhead reversed / removed | caught (`reversed_arrow`) | caught |
| stray extra line | caught (`unexplained_ink`) | caught |

## Level 3 (phone photo) and the hidden-stake probe

- **Photo capture** (`render2.photo_effect`, photo 1.0) is deterministic from the seed: keystone and rotation of the page
  on a desk, an uneven light field, an optional soft shadow, a colour cast, defocus, sensor noise and JPEG. The check
  (`render2.unphoto`) undoes only the known geometry, light and colour cast, then runs the full pixel readback with a
  0.12 label tolerance. On the 600-case level-3 scale build, 4 candidates failed this readback and were rejected.
- **Hidden stake** (`factory4.py`): an opaque stain (luminance about 0.73, lighter than ink so it can neither create nor
  break a line) covers one label plate. Each stained page is accepted only if the readback recovers every other
  edge exactly and reports the stained label as unreadable. In the web app the text alternative also says
  "a hidden percentage", so the stake cannot leak through accessibility text (browser QA check).

## Grader stress test (`python -m ownership_factory.grader_sweep`)

449,602 generated replies over 21,419 task keys: 351,909 faults (wrong company, value off by 0.01, fraction without
%, early rounding, reversed / dropped / substituted / invented / duplicated / missing paths, contract violations) and
97,693 harmless rewrites (fenced JSON, key order, case, trailing zero, path order). Surprises: 0. Five deliberately
broken graders were planted and each was flagged. Results: `evidence/grader_sweep/`.

## What these checks cannot catch

- A human misreading a glyph that is technically legible, or following a crossing the wrong way.
  This is why there is a **blind human readback** (`python -m ownership_factory.human export`).
  Status is in `STATUS.md`.
- Damage introduced by a provider after upload (server-side resizing or recompression).
- Semantic plausibility (the companies are fictional and the structures stylized).
- The readback shares the renderer's fonts for its templates. A font that renders differently on
  another machine is caught by the pinned Docker environment and the image-hash check, not by the
  readback.
