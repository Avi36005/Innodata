# Guardrails · enforced in code (`ownership_factory/guardrails.py`) and tested (`tests/test_guardrails.py`)

These map our controls to two current public frameworks:
- **OWASP Top 10 for LLM Applications (2025)**: LLM01 prompt injection, LLM02 sensitive information
  disclosure, LLM05 improper output handling, LLM07 system-prompt leakage, LLM09 misinformation,
  LLM10 unbounded consumption.
- **NIST AI 600-1** (Generative AI Profile of the AI RMF, July 2024): information integrity,
  confabulation, information security, value chain.

We apply them to an *evaluation* system. The threats are different from a chatbot's: leaking the
answer to the model, mis-scoring a reply, overspending, and presenting unverifiable results.

| ID | Guardrail | What is enforced | Risk addressed | Test |
|---|---|---|---|---|
| G1 | Spend | Paid calls raise an error unless `OFACTORY_ALLOW_PAID=1`; a worst-case estimate must fit under the US$5 cap (and any lower `OFACTORY_SPEND_CAP_USD`); every charge goes to `evidence/spend_ledger.jsonl` | LLM10 unbounded consumption | `test_paid_calls_blocked_by_default`, `test_spend_cap_enforced` |
| G2 | Leakage | Immediately before every send: prompt == frozen template; no private words (rewire/redraw/held-out/gold/ids); no answer, contribution, path string or id in prompt or PNG bytes; PNG has only IHDR/IDAT/IEND; ≤8 MB. Bundle export runs a second, file-level audit | LLM02 / LLM07 / evaluation integrity | `test_answer_leak_blocked`, `test_png_metadata_blocked`, `tests/test_blind.py` |
| G3 | Output handling | Replies are untrusted data: never executed or rendered as HTML (inserted with `textContent`); display copies capped at 20,000 characters while the stored reply stays verbatim; instructions inside replies are ignored by the deterministic parser; no AI repairs a reply | LLM05 improper output handling, LLM01 indirect injection | `test_display_reply_is_plain_and_capped`, `tests/test_scorer.py` |
| G4 | Resources | `num_predict` must be set and ≤16,000; concurrency ≤4; per-request timeout; at most 2 retries, and only for transport failures without output; never re-ask a wrong answer | LLM10 | `test_resource_caps` |
| G5 | Integrity | Append-only attempt ledgers are sealed (sha256 of each prefix; any rewrite of history is detected); frozen datasets refuse to rebuild once a bundle references them; versions bump on semantic, pixel, prompt or parser changes | NIST information integrity, LLM09 | `test_ledger_seal_detects_edit` |
| G6 | Web app | Binds to 127.0.0.1 by default; JSON body ≤16 KB; validated seed, answer and path inputs (names must be on the chart); strict CSP (`default-src 'self'`, no eval, no external hosts), `nosniff`, `DENY` framing, no-referrer; **no route imports or calls a model runner** | information security | `test_web_input_validation`; browser QA (CSP blocked an injected eval) |
| G7 | Release | Secret-pattern scan (OpenRouter, Anthropic, OpenAI, GitHub, AWS keys, private keys, key assignments) and personal-absolute-path scan before publishing | LLM02, value chain | `test_release_scan_finds_planted_secret` |
| G8 | Content | Fictional company names from a fixed pool; every chart says "All entities are fictional"; economic interest only, with no legal or financial advice | NIST confabulation / misinformation | dataset card |

Honest scope:
- These guardrails protect the benchmark's integrity and the team's budget. They are not a
  safety evaluation of the models themselves.
- Chat-interface runs operated by a person (if any) rely on the operator following
  `README_OPERATOR.md`. The import step records the interface and keeps the reply verbatim.
