"""Build evidence/models/: one page per model (free / paid) that points to every run, log and proof of that model.

Read-only over the evidence: run folders stay where they are (evidence/runs/<run_id>, evidence/scale_runs/<run_id>),
because the report, the seal checks and the web app's "Re-check this score" look them up there. This script only
writes evidence/models/**. Safe to re-run at any time:
    .venv/bin/python scripts/build_model_index.py
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ownership_factory.guardrails import verify_seals  # noqa: E402
from ownership_factory.sets import SETS  # noqa: E402

EV = ROOT / "evidence"
OUT = EV / "models"
BUNDLES = list(SETS)

# run-id suffix -> (slug, display name, maker, tier, source, where it ran, scale prefix, log name tokens, extra logs)
NV = "NVIDIA API Catalog free tier (build.nvidia.com)"
OR = "OpenRouter (openrouter.ai), paid"
OA = "OpenAI API direct, paid"
MODELS = [
    ("ollama-gemma3n-e4b", "gemma3n", "gemma3n:e4b", "Google", "free", "Open weights via Ollama", "Our MacBook (local)", "gemma", ["gemma3n", "gpu_queue"], []),
    ("ollama-qwen3-vl-4b-instruct-q4_K_M", "qwen3-vl-4b", "qwen3-vl:4b-instruct-q4_K_M", "Alibaba (Qwen)", "free", "Open weights via Ollama", "Our MacBook (local)", None, ["qwen3vl", "qvl4", "gpu_queue"], []),
    ("ollama-qwen3-vl-8b-instruct-q4_K_M", "qwen3-vl-8b", "qwen3-vl:8b-instruct-q4_K_M", "Alibaba (Qwen)", "free", "Open weights via Ollama", "Our MacBook (local)", "qvl8", ["qwen3vl", "qvl8", "gpu_queue"], []),
    ("ollama-qwen3.5-9b-think", "qwen3.5-9b", "qwen3.5:9b (thinking; Set X with thinking off)", "Alibaba (Qwen)", "free", "Open weights via Ollama", "Our MacBook (local)", None, ["qwen_", "qwen3.5", "kb1_qwen"], []),
    ("nvidia-nvidia-nemotron-3.5-bolt-e4b", "nemotron-3.5-bolt-e4b", "nvidia/nemotron-3.5-bolt-e4b", "NVIDIA", "free", NV + ", team account 2", "NVIDIA cloud", None, ["nemotron-3.5-bolt"], []),
    ("nvidia-nvidia-nemotron-3-nano-omni-30b-a3b-reasoning", "nemotron-3-nano-omni", "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning", "NVIDIA", "free", NV + ", team account 2", "NVIDIA cloud", "nv-nanoOmni", ["nemotron-3-nano-omni", "nanoOmni", "NVIDIA_API_KEY_2"], []),
    ("nvidia-nvidia-nemotron-3.5-super-vl-120b-a12b", "nemotron-3.5-super-vl", "nvidia/nemotron-3.5-super-vl-120b-a12b", "NVIDIA", "free", NV + ", team account 1", "NVIDIA cloud", "nv-superVL", ["nemotron-3.5-super-vl", "superVL", "NVIDIA_API_KEY.log"], []),
    ("nvidia-nvidia-ising-calibration-1.5-31b", "ising-calibration-1.5", "nvidia/ising-calibration-1.5-31b", "NVIDIA", "free", NV + ", team account 2", "NVIDIA cloud", None, ["ising"], []),
    ("nvidia-minimaxai-minimax-m3.1-flash", "minimax-m3.1-flash", "minimaxai/minimax-m3.1-flash", "MiniMax", "free", NV + ", team account 1", "NVIDIA cloud", "nv-minimax", ["minimax", "NVIDIA_API_KEY.log"], []),
    ("nvidia-mistralai-mistral-large-4-1t-a52b", "mistral-large-4", "mistralai/mistral-large-4-1t-a52b", "Mistral AI", "free", NV + ", team account 1", "NVIDIA cloud", None, ["mistral", "NVIDIA_API_KEY.log"], []),
    ("nvidia-stepfun-ai-step-5-preview", "step-5-preview", "stepfun-ai/step-5-preview", "StepFun", "free", NV + ", team account 2", "NVIDIA cloud", None, ["step-5", "NVIDIA_API_KEY_2"], []),
    ("nvidia-moonshotai-kimi-k3.1-pro", "kimi-k3.1-pro", "moonshotai/kimi-k3.1-pro", "Moonshot AI", "free", NV + ", team account 2", "NVIDIA cloud", None, ["kimi"], []),
    ("nvidia-z-ai-glm-5.3-flash", "glm-5.3-flash", "z-ai/glm-5.3-flash", "Zhipu AI (Z.ai)", "free", NV + ", team account 2", "NVIDIA cloud", None, ["glm-5.3"], []),
    ("groq-qwen-qwen3.8-27b", "qwen3.8-27b", "qwen/qwen3.8-27b", "Alibaba (Qwen)", "free", "Groq free tier (console.groq.com), team accounts 1 and 2", "Groq cloud", None, ["groq"], []),
    ("google-gemma-4-31b-it", "gemma-4-31b", "gemma-4-31b-it", "Google", "free", "Google AI Studio free tier", "Google cloud", None, ["gemma-4-31b"], []),
    ("google-gemma-4-26b-a4b-it", "gemma-4-26b-a4b", "gemma-4-26b-a4b-it", "Google", "free", "Google AI Studio free tier", "Google cloud", None, ["gemma-4-26b"], []),
    ("google-gemini-3.1-flash-lite", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite", "Google", "free", "Google AI Studio free tier", "Google cloud", None, ["gemini-3.1-flash-lite"], []),
    ("google-gemini-3.8-flash", "gemini-3.8-flash", "gemini-3.8-flash", "Google", "free", "Google AI Studio free tier", "Google cloud", None, ["gemini-3.8-flash"], []),
    ("google-gemini-3.5-flash", "gemini-3.5-flash", "gemini-3.5-flash", "Google", "free", "Google AI Studio free tier", "Google cloud", None, ["gemini-3.5-flash"], []),
    ("openai-gpt-6-luna", "gpt-6-luna", "gpt-6-luna", "OpenAI", "paid", OA, "OpenAI cloud", None, [], ["paid/openai.log", "paid/openai_repeat.log"]),
    ("openai-gpt-6.2-sol", "gpt-6.2-sol", "gpt-6.2-sol", "OpenAI", "paid", OA, "OpenAI cloud", "openai-sol", [], ["paid/openai.log", "paid/openai_repeat.log", "paid/openai_scale.log"]),
    ("openai-gpt-6.2-astra", "gpt-6.2-astra", "gpt-6.2-astra", "OpenAI", "paid", OA, "OpenAI cloud", None, [], ["paid/openai.log"]),
    ("openrouter-anthropic-claude-haiku-5.5", "claude-haiku-5.5", "anthropic/claude-haiku-5.5", "Anthropic", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter.log"]),
    ("openrouter-anthropic-claude-sonnet-5.5", "claude-sonnet-5.5", "anthropic/claude-sonnet-5.5", "Anthropic", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter.log"]),
    ("openrouter-google-gemini-4-hydrogen", "gemini-4-hydrogen", "google/gemini-4-hydrogen", "Google", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_extra.log"]),
    ("openrouter-qwen-qwen4-max", "qwen4-max", "qwen/qwen4-max", "Alibaba (Qwen)", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_extra.log"]),
    ("openrouter-meta-muse-ember", "muse-ember", "meta/muse-ember", "Meta", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_extra.log"]),
    ("openrouter-deepseek-deepseek-v4.1-flash-1017", "deepseek-v4.1-flash", "deepseek/deepseek-v4.1-flash-1017", "DeepSeek", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_extra.log"]),
    ("openrouter-tencent-hy4-flash", "hy4-flash", "tencent/hy4-flash", "Tencent", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_extra.log"]),
    ("openrouter-amazon-nova-2-lite-v1", "nova-2-lite", "amazon/nova-2-lite-v1", "Amazon", "paid", OR, "via OpenRouter", None, [], ["paid/openrouter_nova.log"]),
]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""


def jl(p: Path) -> list:
    return [json.loads(l) for l in p.open()] if p.exists() else []


def run_row(rdir: Path, link_prefix: str) -> dict:
    att = jl(rdir / "attempts.jsonl")
    sc = jl(rdir / "scores.jsonl")
    returned = {a.get("blind_id") or a.get("item_id") for a in att if a.get("status") == "returned"}
    graded = [s for s in sc if s.get("coverage", "answered") == "answered"]
    seal = verify_seals(rdir / "attempts.jsonl") if (rdir / "attempts.jsonl").exists() else ["no ledger"]
    return {
        "run": rdir.name, "link": f"{link_prefix}/{rdir.name}/",
        "items": len(sc) or len({a.get("blind_id") or a.get("item_id") for a in att}), "returned": len(returned),
        "failed_attempts": sum(a.get("status") != "returned" for a in att),
        "cut": sum(a.get("done_reason") == "length" for a in att if a.get("status") == "returned"),
        "strict": sum(bool(s.get("joint_ok")) for s in graded),
        "lenient": sum(bool((s.get("lenient") or {}).get("joint_ok")) for s in graded),
        "cost": sum(float(a.get("cost_usd") or 0) for a in att),
        "sealed": "yes" if not seal else ("no" if seal == ["no seal"] else "PROBLEM"),
        "sha": sha256(rdir / "attempts.jsonl")[:16],
    }


def table(rows: list, label_of) -> list:
    out = ["| Set | Run folder | Items | Returned | Failed attempts | Cut at limit | Strict correct | Lenient correct | Cost US$ | Sealed | Ledger SHA-256 (first 16) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {label_of(r['run'])} | [`{r['run']}`]({r['link']}) | {r['items']} | {r['returned']} | {r['failed_attempts']} | "
                   f"{r['cut']} | {r['strict']} | {r['lenient']} | {r['cost']:.4f} | {r['sealed']} | `{r['sha']}` |")
    return out


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    all_logs = sorted(p for p in EV.rglob("*.log") if OUT not in p.parents)
    summary = []
    for suffix, slug, shown, maker, tier, source, where, scale, tokens, extra_logs in MODELS:
        if not any((EV / "runs").glob(f"*__{suffix}")):
            continue
        page = OUT / tier / slug
        page.mkdir(parents=True)
        up = "../../.."  # evidence/models/<tier>/<slug>/ -> evidence/
        main_runs = [EV / "runs" / f"{b}__{suffix}" for b in BUNDLES]
        if suffix == "ollama-qwen3.5-9b-think":
            main_runs[-1] = EV / "runs" / "kx1__ollama-qwen3.5-9b-nothink"
        main_runs = [r for r in main_runs if r.exists()]
        variants = sorted(p for p in (EV / "runs").glob(f"*__{suffix}__*") if p.is_dir())
        if suffix == "ollama-qwen3.5-9b-think":
            variants += [EV / "runs" / "kx1__ollama-qwen3.5-9b-think"] if (EV / "runs" / "kx1__ollama-qwen3.5-9b-think").exists() else []
        scale_runs = sorted(p for p in (EV / "scale_runs").glob(f"{scale}-scale-*")) if scale else []
        probes = sorted(p for p in (EV / "probes_failed").glob(f"*__{suffix}*")) + \
            sorted(p for p in (EV / "paid").glob(f"*/*__{suffix}"))
        logs = [EV / x for x in extra_logs if (EV / x).exists()] + \
            [p for p in all_logs if any(t.lower() in p.name.lower() for t in tokens)]
        logs = sorted(set(logs))

        M = [run_row(r, f"{up}/runs") for r in main_runs]
        V = [run_row(r, f"{up}/runs") for r in variants]
        S = [run_row(r, f"{up}/scale_runs") for r in scale_runs]
        graded = [r for r in M if not r["run"].startswith("kx1")]
        tot = {k: sum(r[k] for r in M) for k in ("items", "returned", "failed_attempts", "cut", "strict", "lenient", "cost")}
        cost_all = tot["cost"] + sum(r["cost"] for r in V + S)
        summary.append((tier, slug, shown, maker, source, where, len(M), sum(r["items"] for r in graded),
                        sum(r["strict"] for r in graded), sum(r["lenient"] for r in graded), tot["cut"], cost_all))

        def setname(run):
            b = run.split("__")[0]
            return f"{SETS[b]['name']} ({b})" if b in SETS else run.split("-scale-")[-1] if "-scale-" in run else b

        L = [f"# {shown}", "",
             f"- **Maker:** {maker}", f"- **Tier:** {tier}", f"- **Source (where we got it):** {source}",
             f"- **Where it ran:** {where}", f"- **Exact model ID sent:** `{shown.split(' (')[0]}`",
             f"- **Total cost for this model:** US${cost_all:.4f}", "",
             "Every run folder holds `run.json` (model, interface, settings, key variable name: never the key), "
             "`attempts.jsonl` (every request and the verbatim reply, append-only), `attempts.jsonl.seals.jsonl` "
             "(SHA-256 seals; any edit breaks them) and `scores.jsonl` (grade of every item). Check a seal with "
             "`.venv/bin/python -c \"from ownership_factory.guardrails import verify_seals; print(verify_seals('evidence/runs/<run>/attempts.jsonl'))\"`.",
             "", "## Headline runs (frozen sets)", ""]
        L += table(M, setname) if M else ["_No frozen-set runs._"]
        L += ["", "Strict and lenient counts cover graded items (Set X extraction is scored separately as edge F1 in the report)."]
        if V:
            L += ["", "## Extra runs (never the headline)", "",
                  "`__budget32k` = only the replies cut at the token limit, re-sent once with 32,768 tokens; "
                  "`__rep2` / `__rep3` = repeat runs (same items, same settings) to measure run-to-run variation.", ""]
            L += table(V, setname)
        if S:
            L += ["", "## Scale runs (development evidence)", ""] + table(S, setname)
        if probes:
            L += ["", "## Probes and rejected requests (not scored)", ""]
            L += [f"- [`{p.relative_to(EV)}`]({up}/{p.relative_to(EV)}/)" for p in probes]
        if logs:
            L += ["", "## Logs", ""] + [f"- [`{p.relative_to(EV)}`]({up}/{p.relative_to(EV)})" for p in logs]
        (page / "README.md").write_text("\n".join(L) + "\n")

    idx = ["# Models: runs, logs and proofs", "",
           "One page per model. Run folders stay at `evidence/runs/` and `evidence/scale_runs/` (the report, the seal check "
           "and the web app look them up there); these pages only point to them. Rebuild with "
           "`.venv/bin/python scripts/build_model_index.py`.", ""]
    for tier, title in (("free", "Free models"), ("paid", "Paid models")):
        rows = [s for s in summary if s[0] == tier]
        idx += [f"## {title} ({len(rows)})", "",
                "| Model | Maker | Source | Correct (strict) | Correct (lenient) | Cost US$ |",
                "|---|---|---|---|---|---|"]
        for _, slug, shown, maker, source, where, n, items, st, le, cut, cost in rows:
            src = source.split(" (")[0].split(",")[0]
            idx.append(f"| [{shown.split(' (')[0]}]({tier}/{slug}/README.md) | {maker} | {src} | {st}/{items} | {le}/{items} | {cost:.2f} |")
        idx.append("")
    idx += ["Strict = the headline rule (one JSON object, nothing else). Lenient = the model's own last JSON block, a "
            "labelled secondary view. Counts exclude Set X (graph extraction, scored as edge F1 in `evidence/report/`).",
            "", "Spend ledger (every paid call, with the provider's reported cost): [`evidence/spend_ledger.jsonl`](../spend_ledger.jsonl). "
            "Probes that failed (model not enabled, text-only, no reply): [`evidence/probes_failed/`](../probes_failed/)."]
    (OUT / "README.md").write_text("\n".join(idx) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(summary)} model pages")


if __name__ == "__main__":
    main()
