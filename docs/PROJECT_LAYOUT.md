# Project layout

Where everything lives, and what is safe to publish.

## Folders

| Folder | What it holds | Public release |
|---|---|---|
| `ownership_factory/` | All code: generators, renderers, solvers, scorer, runners, report | yes |
| `web/` | The local web app (`ofactory serve`) | yes |
| `tests/` | Test suite (`pytest`) | yes |
| `scripts/` | Active tools: browser QA, model index builder, OCR worker, log redaction, job checks, coverage | yes |
| `scripts/archive/` | Every one-off job script that produced a run: local GPU queues, NVIDIA/Groq/Google/OpenAI/OpenRouter runners, budget retries, rebuilds (history only, do not run) | yes |
| `docs/` | Design, dataset card, guardrails, technical explanation, this file | yes |
| `assets/fonts/` | Bundled fonts so images rebuild byte-identically | yes |
| `data/dataset*/` | The five frozen datasets: images plus `manifest.json` (**contains the answer keys**) | team decision |
| `data/scale/` | Large regenerable scale sets (rebuild from seeds) | no (git-ignored) |
| `data/training/` | A small sample of the training-data export | yes |
| `evidence/bundles/<id>/operator/` | Exactly what each model was sent: images and prompts, no answers | yes |
| `evidence/bundles/<id>/private/` | Blind-ID-to-item mapping (**answer keys**) and the leakage check | team decision |
| `evidence/runs/<run id>/` | Raw replies (sealed ledger), run settings, scores | yes |
| `evidence/runs/<run id>__budget32k/` | Larger-budget retries of replies cut at the token limit (secondary) | yes |
| `evidence/scale_runs/` | Scale-set runs | yes |
| `evidence/report/` | `FINDINGS.md`, `summary.json`, history snapshots with log fingerprints | yes |
| `evidence/remote/` | Remote model lists, vision probe, per-model NVIDIA logs | yes (after `scripts/redact_logs.py`) |
| `evidence/logs/` | Local queue, Groq, OCR, data-build and report-rebuild logs (`rebuilds/`) | yes (after `scripts/redact_logs.py`) |
| `evidence/budget_retry/` | Logs of the budget retry jobs | yes (after redaction) |
| `evidence/models/` | One page per model: maker, source, cost, every run folder and log (built by `scripts/build_model_index.py`) | yes |
| `evidence/paid/` | Paid-run logs and the spend ledger's supporting records | yes |
| `evidence/ocr_gate/`, `qa/`, `grader_sweep/`, `scale_analysis/`, `parser_changes/`, `rebuilds/`, `smoke/` | Validation evidence | yes |
| `evidence/human_readback/` | Blind human readback kit; `private_mapping.json` holds its answers | kit yes; answers team decision |
| `submission/` | Deck (organiser template in `submission/template/`), video script, dashboard text | teammates' commit |
| `research/`, `STATUS.md` | Internal notes and competitor research | **never** (git-ignored) |
| `.env` | API keys | **never** (git-ignored) |

## The evaluation sets

The on-disk IDs stay neutral on purpose: a bundle name that describes its content can leak the item type to whoever
runs it, and every run ID and sealed ledger already uses these IDs. People read the display names
(`ownership_factory/sets.py`), which the report, README and deck use.

| ID | Name | Contents | Items per model |
|---|---|---|---|
| kb1 | Set A | Level 0: plain arrow charts | 21 |
| kb2 | Set B | Levels 1-2: group charts and scanned pages | 36 |
| kb3 | Set C | Compliance pack: threshold screen, largest owner, no-path | 18 |
| kb4 | Set D | Hidden-stake probe: stained scans | 18 |
| kb5 | Set E | Level 3: phone-photographed pages | 24 |
| kc1 | Controls A | Redraw and text-only controls for Set A | 6 |
| kc2 | Controls B | Redraw and text-only controls for Set B | 12 |
| kc3 | Controls C | Redraw and text-only controls for Set C | 6 |
| kx1 | Set X | Graph extraction: chart to edge list | 48 |

## Before any push

1. `.venv/bin/python scripts/redact_logs.py` (home paths in logs become `~`).
2. Grep staged files for key patterns (`nvapi-`, `sk-or-`, `sk-`, `AIza`, `gsk_`), home paths and e-mail addresses.
3. Release scan: `.venv/bin/python -c "from ownership_factory.guardrails import release_scan; print(release_scan())"` must print `[]` (on a working machine it also lists the git-ignored `.env`, which is expected).
