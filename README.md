# Can AI Follow the Ownership Chain?

**Team Kryptonite · Innodata AI Hackathon 2026 · Problem Statement 2: Visual Task Factory**

**Live demo: [ownership-chain-229274183876.asia-south1.run.app](https://ownership-chain-229274183876.asia-south1.run.app)**:
the same web app (Explore and Model results), hosted on Google Cloud Run. It never calls a model. Scanned and photo
charts take up to a minute to draw there; level-0 charts and the worked examples are instant.

A factory of fictional corporate ownership charts with exactly known answers. A model must name the
intermediary, compute an indirect stake, or add the stakes from two paths, *and* return the supporting
path(s). Every chart comes with:
- a **one-arrow rewire**: same words and numbers, a different correct answer;
- a **layout redraw**: new positions, the same correct answer;
- a **text-list control** (and a labels-only control at level 0).

Answers are computed twice by independent methods. Every image is checked from its pixels before
release.

## Results at a glance

28 vision models from 14 makers answered the same 138 graded questions on held-out charts (plus 48 graph-extraction
charts; 3 labels-only diagnostic images per model are reported separately because they have no answer key).
Strict scoring: the answer **and** the supporting path must be right, in the exact JSON format asked for.

**Full table for all 28 models, with exact model IDs, settings, every run and its proofs: [`evidence/models/`](evidence/models/README.md).**

**Sources:** [OpenAI API](https://platform.openai.com) · [OpenRouter](https://openrouter.ai) · [NVIDIA API](https://build.nvidia.com) · [Google AI Studio](https://aistudio.google.com) · [Groq](https://console.groq.com) · Local, [Ollama](https://ollama.com).

| Rank | Model | Maker | Source | Fully correct (strict) |
|---|---|---|---|---|
| 1 | GPT-6.2 Sol | OpenAI | [OpenAI API](https://platform.openai.com) | 138 / 138 |
| 1 | GPT-6.2 Astra | OpenAI | [OpenAI API](https://platform.openai.com) | 138 / 138 |
| 3 | Kimi K3.1 Pro | Moonshot AI | [NVIDIA API](https://build.nvidia.com) | 136 / 138 |
| 4 | Gemini 4 Hydrogen | Google | [OpenRouter](https://openrouter.ai) | 133 / 138 |
| 4 | Muse Ember | Meta | [OpenRouter](https://openrouter.ai) | 133 / 138 |
| 6 | Qwen4 Max | Alibaba | [OpenRouter](https://openrouter.ai) | 130 / 138 |
| 7 | GPT-6 Luna | OpenAI | [OpenAI API](https://platform.openai.com) | 128 / 138 |
| 8 | HY4 Flash | Tencent | [OpenRouter](https://openrouter.ai) | 119 / 138 |

**What we found**
- **Wrong answers can be caught without an answer key.** A redrawn chart must keep its answer and a moved arrow must
  change it; a model that breaks either rule is provably wrong. Pooled over all 28 models this catches **95%** of cases
  with a wrong answer (317 / 334, Wilson 95% CI 92–97%) with **0 false alarms** on 170 fully right cases, so the factory
  can audit models on charts nobody has labelled (`scripts/label_free_check.py` → `evidence/report/label_free.json`).
- **Strict format matters.** Some models reach the right numbers but wrap the JSON in explanation; the strict score
  counts only replies in the exact format asked for, and the lenient number is reported next to it, never mixed.
- **Harder pages separate models.** Pooled over all first runs (item level, strict, 138 questions per model): the 17
  models run locally or through NVIDIA, Google AI Studio and Groq get 62% of plain arrow charts right but only 37–39% of
  dense group charts, scanned pages and phone photos; the 11 models through OpenAI and OpenRouter go from 80% to 70%
  (per-level tables in `evidence/report/`).
- **Same questions, text vs image.** Across 28 models, the same 840 questions were answered correctly 68% of the time
  from a text list of the arrows (572 / 840), but 51% of the time from the original chart image (428 / 840) and 48% from
  a redrawn chart of the same facts (403 / 840). The gap shows the benchmark isolates chart reading from the ownership maths.
- **Humans trace well but slip on arithmetic.** In a blind test (9 charts, about 7 minutes), a person traced 8 / 9
  paths correctly but scored 3 / 9 strict, all misses being rounding or decimal-to-percent slips.
- **Cost does not decide the ranking.** Meta Muse Ember reached 133 / 138 for US$0.24; GPT-6.2 Astra cost US$3.73
  for 138 / 138. Kimi K3.1 Pro reached 136 / 138 through the NVIDIA API at no cost.

## Why Innodata would care

Innodata's own research asks whether a vision model ["can actually see the image, or is it guessing from
context"](https://innodata.com/visual-reasoning-vlm-benchmark/), and tests it with generated visual puzzles and
mirror-twin distractors. We take that question to the documents Innodata's clients actually process: corporate
ownership charts in KYC, AML and due-diligence files. There, one misread arrow is not a wrong puzzle answer; it is the
wrong owner or the wrong stake.

| What Innodata does | The gap we target | What this project gives, with evidence |
|---|---|---|
| Asks whether models see or guess ([visual reasoning study](https://innodata.com/visual-reasoning-vlm-benchmark/)) | Puzzles show *that* a model guesses, not what it costs a reviewer | One-arrow twins with a business consequence: in worked example A, Nova's stake moves 18% → 6% and a 10% screening rule flips Yes → No. Across 28 models, the same questions are answered right 68% of the time from text but 51% from the chart: reading is the gap |
| Model evaluation that diagnoses failures ([benchmarks](https://innodata.com/benchmarks/)) | Scoring needs an answer key, and a final answer hides *where* a model went wrong | The answer and the supporting path are graded separately; a mistake map names the error (reversed arrow, one path only, added instead of multiplied, early rounding); the label-free check catches 95% of wrong cases with **no answer key** and 0 false alarms, so unlabelled client charts can still be audited |
| Turns KYC/AML documents into data ([financial services](https://innodata.com/financial-services/)) | The chart-to-data step is where errors enter the record | Graph extraction scored by precision, recall and exact graph (GPT-6.2 Astra and Kimi K3.1 Pro: 48 / 48 charts), plus an Indian group-structure pack (Pvt Ltd, LLP; Mumbai, Chennai, Mauritius) on scanned and photographed pages |
| Hallucination test datasets ([catalog](https://innodata.com/off-the-shelf-datasets/catalog/hallucinations/)) | Invented links are hard to catch without a known-empty case | No-path probes: both companies are on the chart but nothing connects them, so any chain a model names is invented |
| Training and evaluation data for AI labs ([investor overview](https://investor.innodata.com/overview/default.aspx); [synthetic data](https://innodata.com/multimodal-data-collection/)) | Trusted cases are slow and costly to label by hand | Unlimited seeded cases, each with a two-solver proof and pixel plus OCR verification; export to SFT traces, DPO pairs with named wrong answers and RLVR records (`ownership_factory/training_export.py`), with held-out items never exported |

What we do not claim: no time or money savings (none were measured), and no comparison with the numbers in Innodata's
study, which used different models on a different task.

## For judges: check any claim in a minute

**One command checks everything:** `.venv/bin/python scripts/verify_all.py` re-hashes all 224 reply logs, checks their
seals, re-hashes every image a model was sent and re-grades all 3,948 replies against the published table, offline, in
a few seconds. It ends with `ALL MATCH` or lists every difference.

| Claim | Where to check it |
|---|---|
| Every answer key is correct | two independent solvers + path checker: `ownership_factory/solvers.py`, `tests/` |
| Every image shows what the answer key says | pixel readback + independent OCR (9,119 / 9,127 labels across all 5 frozen datasets): `docs/VISUAL_QA.md`, `evidence/ocr_gate/` |
| Model replies were not edited | SHA-256 seals on every reply log; the web app's **Re-check this score** button re-hashes and re-grades live |
| Label-free check (95% of wrong cases caught, 0 false alarms) | `.venv/bin/python scripts/label_free_check.py` re-derives it from `evidence/report/items.json` |
| Scores come from the raw replies | `ofactory report` re-scores every run from its raw log before writing `evidence/report/` |
| What each model cost | `evidence/spend_ledger.jsonl` (provider-reported cost of every paid call) |
| No answer leaked to models | blind bundles + leakage check: `ofactory check-bundle --bundle-id kb1` |
| Grading rule changes | only one after runs began (parser 1.4, Gemma 4's inline reasoning); audit below in *Scoring* |

## Web app

Hosted: **https://ownership-chain-229274183876.asia-south1.run.app** (Google Cloud Run). Or run it locally:

```bash
python3.12 -m venv .venv && .venv/bin/pip install -e .   # once (Pillow, NumPy; fonts are bundled)
.venv/bin/ofactory serve                                  # → http://127.0.0.1:8765/
```

- **Explore:**
  - opens on worked example A; *Generate chart* makes a fresh chart (pick task, difficulty, seed);
  - *Move one arrow* and *Redraw layout* show the controlled twins;
  - *Reveal answer* shows the verified path(s) and arithmetic;
  - *Try it yourself* grades your answer and path with the same scorer used for models.
- **Model results:**
  - the ranking of all 28 models, each with where it ran and what it cost;
  - the no-answer-key check (95% of wrong cases caught, 0 false alarms) and the harder-pictures table;
  - every recorded reply: the exact image the model received, its reply word for word and its grades, plus
    *Re-check this score now*, which re-hashes the log, checks its seal, re-hashes the image and re-grades live.
- The sidebar collapses to an icon rail (button or the `[` key) to give the chart more room.

Everything works offline after installation. No route can call a model or spend money.

## Models tested: who made them, where they ran, what they cost

**28 models from 14 makers, run through six sources:** [OpenAI API](https://platform.openai.com) · [OpenRouter](https://openrouter.ai) · [NVIDIA API](https://build.nvidia.com) · [Google AI Studio](https://aistudio.google.com) · [Groq](https://console.groq.com) · Local, [Ollama](https://ollama.com).

- Same frozen charts, same prompt, temperature 0 for all (GPT models only accept their default).
- Every reply is kept word-for-word in a sealed log.
- Cost is the provider's own reported charge; "–" means the run cost nothing.

| # | Model | Maker | Source | Cost (US$) |
|---|---|---|---|---|
| 1 | GPT-6 Luna | OpenAI | [OpenAI API](https://platform.openai.com) | 0.26 |
| 2 | GPT-6.2 Sol | OpenAI | [OpenAI API](https://platform.openai.com) | 4.64 |
| 3 | GPT-6.2 Astra | OpenAI | [OpenAI API](https://platform.openai.com) | 3.73 |
| 4 | Claude Haiku 5.5 | Anthropic | [OpenRouter](https://openrouter.ai) | 0.09 |
| 5 | Claude Sonnet 5.5 | Anthropic | [OpenRouter](https://openrouter.ai) | 1.51 |
| 6 | Gemini 4 Hydrogen | Google | [OpenRouter](https://openrouter.ai) | 2.04 |
| 7 | Qwen4 Max | Alibaba | [OpenRouter](https://openrouter.ai) | 0.99 |
| 8 | Muse Ember | Meta | [OpenRouter](https://openrouter.ai) | 0.24 |
| 9 | DeepSeek V4.1 Flash | DeepSeek | [OpenRouter](https://openrouter.ai) | 0.70 |
| 10 | HY4 Flash | Tencent | [OpenRouter](https://openrouter.ai) | 0.20 |
| 11 | Nova 2 Lite | Amazon | [OpenRouter](https://openrouter.ai) | 0.07 |
| 12 | Nemotron 3.5 Bolt E4B | NVIDIA | [NVIDIA API](https://build.nvidia.com) | – |
| 13 | Nemotron 3 Nano Omni 30B | NVIDIA | [NVIDIA API](https://build.nvidia.com) | – |
| 14 | Nemotron 3.5 Super VL 120B | NVIDIA | [NVIDIA API](https://build.nvidia.com) | – |
| 15 | Ising Calibration 1.5 31B | NVIDIA | [NVIDIA API](https://build.nvidia.com) | – |
| 16 | MiniMax M3.1 Flash | MiniMax | [NVIDIA API](https://build.nvidia.com) | – |
| 17 | Mistral Large 4 | Mistral AI | [NVIDIA API](https://build.nvidia.com) | – |
| 18 | Step-5 Preview | StepFun | [NVIDIA API](https://build.nvidia.com) | – |
| 19 | Kimi K3.1 Pro | Moonshot AI | [NVIDIA API](https://build.nvidia.com) | – |
| 20 | GLM-5.3 Flash | Zhipu AI | [NVIDIA API](https://build.nvidia.com) | – |
| 21 | Gemma 4 31B | Google | [Google AI Studio](https://aistudio.google.com) | – |
| 22 | Gemma 4 26B A4B | Google | [Google AI Studio](https://aistudio.google.com) | – |
| 23 | Gemini 3.1 Flash-Lite | Google | [Google AI Studio](https://aistudio.google.com) | – |
| 24 | Qwen3.8 27B | Alibaba | [Groq](https://console.groq.com) | – |
| 25 | Gemma 3n E4B | Google | Local, [Ollama](https://ollama.com) | – |
| 26 | Qwen3-VL 4B | Alibaba | Local, [Ollama](https://ollama.com) | – |
| 27 | Qwen3-VL 8B | Alibaba | Local, [Ollama](https://ollama.com) | – |
| 28 | Qwen3.5 9B | Alibaba | Local, [Ollama](https://ollama.com) | – |
| | **Total** | | | **14.48** (OpenAI 8.63 + OpenRouter 5.85) |

Sol's cost includes its scale-set runs (US$3.06) and one repeat run. Per-model costs are rounded to the cent; the
total is the exact sum from `evidence/spend_ledger.jsonl`.
Exact model IDs, accounts, settings, every run and its proofs: [`evidence/models/`](evidence/models/README.md).

\* Both GPT reasoning models reject temperature 0 (that rejected request was not charged and is kept in
`evidence/paid/rejected_temperature0/`), so they ran at their default; three repeat runs measure how much that matters.
Budget: US$7.50 for OpenAI, US$6 for OpenRouter and US$1.50 more for Sol on the scale sets (3 Dec), approved by the team lead (cap US$14.64); the cap lives in `guardrails.SPEND_CAP_USD`
and every paid call is written to `evidence/spend_ledger.jsonl` with the provider's own reported cost. All paid replies
are stored in `evidence/runs/` like every other reply.

- **Frozen sets** are the nine held-out sets, Set A–E, Controls A–C and Set X (on-disk IDs `kb1`–`kb5`, `kc1`–`kc3`,
  `kx1`; 189 items per model; names in `docs/PROJECT_LAYOUT.md`). Coverage per model (questions returned, failed, cut at the limit) is on each model's page in `evidence/models/`.
  qwen3.5 ran Set X with thinking off, because thinking took over an hour per chart.
- **Token budget:** remote models had 16,000 output tokens. qwen3.5 (thinking) had a 16,384-token window shared with
  the image and prompt, so its real answer budget was 14.2k–16k. Replies cut at the limit count as wrong; a separate
  budget check re-sends them once with 32,768 tokens (`evidence/runs/*__budget32k`, reported apart, never the headline).
- **Scale sets** use one seeded case order per level (levels 0–3, three versions per case), so the first cases are
  identical for every model: 50 per level for the NVIDIA models and GPT-6.2 Sol (Sol's last 5 photo-level cases were stopped by the spend cap), 100 for Qwen3-VL 8B, 200–500 for gemma3n.
- **Team accounts:** each account belongs to a different team member. A single run never mixes keys.
- Results and confidence intervals for every row: `evidence/report/` (rebuilt with `ofactory report`).

## Difficulty ladder

| Level | What changes | Example |
|---|---|---|
| 0 · clean | 4–8 companies, straight arrows, 2-step chains (benchmark v1, frozen) | `ofactory new --family single_path --seed 42` |
| 1 · dense group chart | 9–14 entities, orthogonal routed connectors, 2–4-step chains, traps (reverse-read, upstream owners, decoy branches, co-owners) | web app → Difficulty: Level 1 |
| 2 · scanned document | Level 1 drawn as a "group structure" page with legal names and jurisdictions, then printed-and-scanned (tilt, paper, blur, noise, JPEG) | web app → Difficulty: Level 2 |

## Compliance pack (KYC / beneficial-ownership review tasks)

Indian-style group-structure pages (Pvt Ltd, LLP, Limited; Mumbai, Chennai, Mauritius …) with review
decisions, each paired with a one-arrow move that **flips the decision**:

| Task | Question | Twin |
|---|---|---|
| Threshold screening | "Applying a 10% reporting threshold …, does X reach it? Yes or No" (half the cases sit within 2.5 points of 10%) | Yes ↔ No |
| Largest indirect owner | "Among A, B (and C), which holds the largest total interest in T?" (winner ≥ 1 point ahead) | a different winner |
| No-path probe | "What percentage of T does Q own …? If there is no path, answer 0%" | 0% → a real chain (an invented chain fails) |
| Graph extraction | "List every ownership arrow as [owner, owned, %]": chart → structured data, scored by edge precision, recall and F1 | — |

The threshold is stated in each question; no legal interpretation is implied.

```bash
.venv/bin/python -m ownership_factory.dataset3                         # frozen pack + held-out selection
.venv/bin/python -m ownership_factory.extraction export --bundle-id kx1 # extraction bundle over frozen held-out charts
```

## Independent OCR gate (PaddleOCR)

```bash
python3.12 -m venv .venv-ocr && .venv-ocr/bin/pip install paddlepaddle==3.2.1 paddleocr==3.3.2   # once
.venv/bin/python -m ownership_factory.ocr_gate dataset        # every frozen level-0 image
.venv/bin/python -m ownership_factory.ocr_gate dataset-v2     # every frozen level-1/2 image
for d in dataset-v3 dataset-v4 dataset-v5; do .venv/bin/python -m ownership_factory.ocr_gate $d; done   # compliance, hidden-stake, photo sets
```

Result over all five frozen datasets: 9,119 / 9,127 printed labels read back; every flag is an OCR misreading of a
legible label (reviewed by eye in `evidence/ocr_gate/REVIEW.md`).

## Reproduce everything (commands tested on macOS arm64, Python 3.12)

```bash
.venv/bin/pip install -r requirements-dev.txt         # pytest, playwright (tests and browser QA only)
.venv/bin/python -m pytest -q                         # all tests: solvers, faults, pixel traps, scorer, leakage, guardrails
.venv/bin/ofactory new --family two_path_total --seed 777 --out out/777   # one fresh case + proof
.venv/bin/ofactory grade --case worked-B --reply '{"answer":"20.00%","paths":[["Nova","Elm","Target"]]}'
.venv/bin/ofactory build-dataset --out out/dataset-check  # level-0 frozen dataset (same seeds, same hashes)
.venv/bin/python -m ownership_factory.dataset2            # levels 1-2 frozen dataset (refuses if a bundle uses it)
.venv/bin/ofactory scale --per-family 1000                # 3,000 cases / ~9,000 pixel-verified level-0 images
.venv/bin/python -m ownership_factory.scale 1000 1        # level 1 at scale
.venv/bin/python -m ownership_factory.scale 400 2         # level 2 at scale
.venv/bin/python -m ownership_factory.scale 200 3 scale-v3-L3   # level 3 (phone photo) at scale
.venv/bin/ofactory check-bundle --bundle-id kb1           # leakage + integrity audit (any of kb1-kb5, kc1-kc3, kx1)
.venv/bin/python scripts/verify_all.py                    # re-check all 3,948 recorded replies (hashes, seals, images, grades)
.venv/bin/python scripts/label_free_check.py              # the no-answer-key check (95% caught, 0 false alarms)
.venv/bin/python scripts/browser_qa.py                    # 53 browser checks against a running `ofactory serve`
.venv/bin/ofactory run-ollama --bundle kb1 --model gemma3n:e4b --run-id my-run \
    --settings '{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
.venv/bin/ofactory report                                 # recompute every reported number from raw replies
```

Remote models: one entry point, `ownership_factory.remote`, for OpenRouter, NVIDIA NIM, Groq and Google AI Studio.
- **Keys:** read from a git-ignored `.env` file (template `.env.example`).
- **Consent:** sending charts anywhere needs `OFACTORY_ALLOW_REMOTE=1`.
- **Paid models:** also need `OFACTORY_ALLOW_PAID=1` and stay under the hard cap in `guardrails.SPEND_CAP_USD`. A reply with no reported cost
  is charged at its worst case, never $0.
- **Integrity:** the exact outgoing image bytes are checked against the frozen hash before every send.

```bash
OFACTORY_ALLOW_REMOTE=1 .venv/bin/python -m ownership_factory.remote --provider google \
    --model gemma-4-31b-it --free --bundle kb1                        # no-cost tier
OFACTORY_ALLOW_REMOTE=1 OFACTORY_ALLOW_PAID=1 .venv/bin/python -m ownership_factory.remote \
    --provider openrouter --model anthropic/claude-haiku-5.5 --bundle kb1   # paid, after approval
```

Chat-interface collection by a person (no code): open `evidence/bundles/<id>/operator/README_OPERATOR.md`.

## Docker (CPU, pinned)

```bash
docker build -t ownership-factory .
docker run --rm -p 8765:8765 ownership-factory                       # web app
docker run --rm ownership-factory ofactory new --family single_path --seed 42 --hide-answer
docker run --rm ownership-factory python -m pytest -q
docker run --rm ownership-factory python scripts/verify_all.py      # ALL MATCH
```

Tested 4 Dec on the image built from this repository: tests pass (the 4 PaddleOCR tests skip, as the image leaves the
OCR engine out), `verify_all.py` prints ALL MATCH, all 9 bundles pass `check-bundle`, and the 53 browser checks pass
against the app running in the container. Re-run 5 Dec on the final code: the same 53 checks pass locally, in Docker
and against the hosted Cloud Run demo.

## How truth is established

- **Primary solver:** enumerates directed paths and multiplies exact fractions along each.
- **Independent solver:** propagates interest in topological order, counts paths by dynamic
  programming, and finds intermediaries by set intersection. It never reuses the primary solver's
  paths.
- **Path checker:** verifies that every reference path is made of real forward edges.

Any disagreement rejects the candidate. Rounding happens once, half-up, to two decimals of a
percentage point. See `docs/DESIGN.md`.

## How every image is checked

The geometry checks reject unreadable layouts. A **pixel readback**, which sees only the image, the
visible boxes and the visible tokens, then recovers every (owner, owned, label) triple and must match
the scene. Planted faults (an arrow into the wrong box, a missing or swapped label, a reversed head,
a stray line) are all caught. See `docs/VISUAL_QA.md`.

## Scoring

- **Strict JSON contract:** one outer code fence is allowed; no prose extraction; no AI repair.
- **Reasoning is never graded (parser 1.4):** most providers return a model's reasoning in a separate field.
  Google's endpoint returns Gemma 4's reasoning inline as one leading `<thought>…</thought>` block, so the parser
  removes exactly that one block before the strict parse (anything else outside the JSON still fails). We re-graded
  all 2,947 stored replies with the old and new parser: 173 grades changed, all Gemma 4; no other model's grade changed.
- **Three flags per reply:** answer, path evidence, and joint.
- **Pair metrics:** both images of a rewire pair right; answer stability under redraw.
- **Denominators:** every reported number shows its numerator and denominator.

See `ownership_factory/scorer.py` and `tests/test_scorer.py`.

## Guardrails

Enforced spend cap, pre-send leakage check, untrusted-output handling, resource limits, sealed
append-only ledgers, a strict web security policy, and a release secret scan. See
`docs/GUARDRAILS.md`.

## Layout

```
ownership_factory/   generator, solvers, layouts, renderers, pixel QA, blind export, runners, scorer, report
web/                 local web app (stdlib server + static HTML/CSS/JS, bundled OFL fonts)
tests/               pytest suite
scripts/             active tools: verify_all, label-free check, browser QA, model index, OCR worker, log redaction
scripts/archive/     the one-off job scripts that produced every run (history; do not re-run)
assets/fonts/        bundled fonts, so every image rebuilds byte for byte
data/                frozen datasets (manifests are hash-checked); scale sets regenerate from seeds
evidence/            frozen bundles, raw model replies (sealed, append-only), scores, report, QA, logs
docs/                design, technical explanation, dataset card, guardrails, visual QA, project layout
```

Full folder guide, including what is safe to publish: [`docs/PROJECT_LAYOUT.md`](docs/PROJECT_LAYOUT.md).

## Limits

- **Synthetic, fictional, stylized** charts. No real company is depicted.
- **Economic interest only:** no voting control, legal thresholds or cross-holdings.
- **Small local models are baselines;** frontier models (OpenAI, Anthropic, Google, Meta, Alibaba, DeepSeek, Tencent,
  Amazon) were tested through their APIs.
- **One human baseline** (a team member, 9 charts), not a population study.
- **Small held-out samples** (6 base groups per level): family and level differences are
  descriptive, not proof of a general effect.

## Team

- **Avi** ([@Avi36005](https://github.com/Avi36005)) — project setup, datasets, evaluation harness.
- **Hardik Hinduja** ([@Hardik182005](https://github.com/Hardik182005)) — guardrails, OpenRouter run tooling, paid-run evidence.
- **Sahil Deshmukh** ([@2005sahildeshmukh](https://github.com/2005sahildeshmukh)) — model-run and remote-run evidence, probe records.

## Tool assistance

Built with Claude Code (Anthropic) as the implementation assistant under the team's direction.
Fonts: IBM Plex Sans and Mono, and Instrument Sans (SIL OFL).
