# Can AI Follow the Ownership Chain?

**Team Kryptonite · Innodata AI Hackathon 2026 · Problem Statement 2: Visual Task Factory**

A factory of fictional corporate ownership charts with exactly known answers. A model must name the
intermediary, compute an indirect stake, or add the stakes from two paths, *and* return the supporting
path(s). Every chart comes with:
- a **one-arrow rewire**: same words and numbers, a different correct answer;
- a **layout redraw**: new positions, the same correct answer;
- a **text-list control** (and a labels-only control at level 0).

Answers are computed twice by independent methods. Every image is checked from its pixels before
release.

## Run the white web app (one command)

```bash
python3.12 -m venv .venv && .venv/bin/pip install -e .   # once (Pillow, NumPy; fonts are bundled)
.venv/bin/ofactory serve                                  # → http://127.0.0.1:8765/
```

- **Explore:**
  - opens on worked example A; *Generate chart* makes a fresh chart (pick task, difficulty, seed);
  - *Move one arrow* and *Redraw layout* show the controlled twins;
  - *Reveal answer* shows the verified path(s) and arithmetic;
  - *Try an answer* grades your input with the same scorer used for models.
- **Model results:** recorded model runs with the exact image each model received, its verbatim
  reply and the grades.

Everything works offline after installation. No route can call a model or spend money.

## Models tested: who made them, where they ran, what they cost

Every model below received the same frozen charts and prompts, with temperature 0. Every reply is stored
verbatim in a sealed, append-only log under `evidence/runs/` (frozen sets) or `evidence/scale_runs/` (scale sets),
and the log records which provider, interface and key variable (the name only, never the key) were used.
**Total spend so far: US$0.**

| Model (exact ID sent) | Maker | Size | Cost | Source / how we accessed it | Where it ran | Sets |
|---|---|---|---|---|---|---|
| `gemma3n:e4b` | Google | ~8B raw (4B effective) | Free | Open weights, run with Ollama | Our MacBook (local) | frozen + scale |
| `qwen3-vl:4b-instruct-q4_K_M` | Alibaba (Qwen) | 4B, 4-bit | Free | Open weights, run with Ollama | Our MacBook (local) | frozen |
| `qwen3-vl:8b-instruct-q4_K_M` | Alibaba (Qwen) | 8B, 4-bit | Free | Open weights, run with Ollama | Our MacBook (local) | frozen |
| `qwen3.5:9b` (thinking on; thinking off for Set X) | Alibaba (Qwen) | 9B | Free | Open weights, run with Ollama | Our MacBook (local) | frozen |
| `nvidia/nemotron-3.5-bolt-e4b` | NVIDIA | ~4B effective | Free | NVIDIA API Catalog free tier (build.nvidia.com), team account 2 | NVIDIA cloud | frozen |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | NVIDIA | 30B (3B active) | Free | NVIDIA API Catalog free tier, team account 2 | NVIDIA cloud | frozen + scale |
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | NVIDIA | 120B (12B active) | Free | NVIDIA API Catalog free tier, team account 1 | NVIDIA cloud | frozen + scale |
| `minimaxai/minimax-m3.1-flash` | MiniMax | not published | Free | NVIDIA API Catalog free tier, team account 1 | NVIDIA cloud | frozen + scale |
| `mistralai/mistral-large-4-1t-a52b` | Mistral AI | 1T (52B active) | Free | NVIDIA API Catalog free tier, team account 1 | NVIDIA cloud | frozen |
| `stepfun-ai/step-5-preview` | StepFun | not published | Free | NVIDIA API Catalog free tier, team account 2 | NVIDIA cloud | frozen |
| `qwen/qwen3.8-27b` | Alibaba (Qwen) | 27B | Free | Groq free tier (console.groq.com), team accounts 1 and 2 | Groq cloud | frozen |
| GPT-6 Luna, GPT-6.2 Sol (planned); Claude (planned) | OpenAI, Anthropic | not published | Paid, US$9 hard cap for all paid runs | OpenAI API direct; Claude route to be decided | Provider cloud | **not run yet**: waiting for team approval |

- **Frozen sets** are the nine held-out sets, Set A–E, Controls A–C and Set X (on-disk IDs `kb1`–`kb5`, `kc1`–`kc3`,
  `kx1`; 189 items per model; names in `docs/PROJECT_LAYOUT.md`). Every model above answered all 189. qwen3.5 ran
  Set X with thinking off, because thinking took over an hour per chart.
- **Token budget:** remote models had 16,000 output tokens. qwen3.5 (thinking) had a 16,384-token window shared with
  the image and prompt, so its real answer budget was 14.2k–16k. Replies cut at the limit count as wrong; a separate
  budget check re-sends them once with 32,768 tokens (`evidence/runs/*__budget32k`, reported apart, never the headline).
- **Scale sets** use one seeded case order per level (levels 0–3, three versions per case), so the first cases are
  identical for every model: 50 per level for the NVIDIA models, 100 for Qwen3-VL 8B, 200–500 for gemma3n.
- **Team accounts:** each free account belongs to a different team member. A single run never mixes keys.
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
```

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
.venv/bin/ofactory check-bundle --bundle-id kb1           # leakage + integrity audit of a frozen blind bundle
.venv/bin/ofactory run-ollama --bundle kb1 --model gemma3n:e4b --run-id my-run \
    --settings '{"options":{"temperature":0,"seed":0,"num_ctx":8192,"num_predict":4096}}'
.venv/bin/ofactory report                                 # recompute every reported number from raw replies
```

Remote models: one entry point, `ownership_factory.remote`, for OpenRouter, NVIDIA NIM, Groq and Google AI Studio.
- **Keys:** read from a git-ignored `.env` file (template `.env.example`).
- **Consent:** sending charts anywhere needs `OFACTORY_ALLOW_REMOTE=1`.
- **Paid models:** also need `OFACTORY_ALLOW_PAID=1` and stay under the US$9 cap. A reply with no reported cost
  is charged at its worst case, never $0.
- **Integrity:** the exact outgoing image bytes are checked against the frozen hash before every send.

```bash
OFACTORY_ALLOW_REMOTE=1 .venv/bin/python -m ownership_factory.remote --provider google \
    --model gemini-3.8-flash --free --bundle kb1                      # free tier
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
```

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
web/                 local white web app (stdlib server + static HTML/CSS/JS, bundled OFL fonts)
tests/               pytest suite
data/                regenerated datasets and scale sets (frozen manifests are hash-checked)
evidence/            frozen bundles, raw model replies (append-only), scores, report, QA screenshots
docs/                design, visual QA, guardrails, dataset card, findings, demo script
research/            competitor scan (internal; not part of the release)
```

## Limits

- **Synthetic, fictional, stylized** charts. No real company is depicted.
- **Economic interest only:** no voting control, legal thresholds or cross-holdings.
- **Small local models are baselines,** not frontier systems.
- **Small held-out samples** (6 base groups per level): family and level differences are
  descriptive, not proof of a general effect.

## Team

- **Avi** ([@Avi36005](https://github.com/Avi36005)) — project setup, datasets, evaluation harness.
- **Hardik Hinduja** ([@Hardik182005](https://github.com/Hardik182005)) — guardrails, OpenRouter run tooling, paid-run evidence.
- **Sahil Deshmukh** ([@2005sahildeshmukh](https://github.com/2005sahildeshmukh)) — model-run and remote-run evidence, probe records.

## Tool assistance

Built with Claude Code (Anthropic) as the implementation assistant under the team's direction.
Fonts: IBM Plex Sans and Mono, and Instrument Sans (SIL OFL).
