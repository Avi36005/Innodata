"""Local server for the white web app. Standard library only; no route can call a model (G6).

    ofactory serve            ->  http://127.0.0.1:8765

Routes
  GET  /                          app shell
  GET  /static/*                  css, js, fonts (all local; works offline)
  GET  /api/meta                  versions, families, worked examples
  GET  /api/case?case=worked-A    a worked case      | ?family=single_path&seed=42 (blank seed = random)
  GET  /img/<case_key>/<variant>.png   the exact blind PNG bytes for that case variant
  GET  /api/reveal?case_key=..&variant=..   proof (only after the judge asks)
  POST /api/check                 grade a judge attempt with the same scorer as the CLI (never stored as model data)
  GET  /api/results               Stage 6 summary + per-item records (read-only)
  GET  /evidence-img/<bundle>/<stem>.png   frozen image a model actually received
"""

from __future__ import annotations

import gzip
import hashlib
import json
import mimetypes
import os
import re
import secrets
import sys
import threading
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from ownership_factory.factory import WORKED_CASES, build_case, build_worked  # noqa: E402
from ownership_factory.factory2 import build_case2  # noqa: E402
from ownership_factory.render2 import PHOTO2_VERSION  # noqa: E402
from ownership_factory.factory3 import build_case3  # noqa: E402
from ownership_factory.factory4 import build_case4  # noqa: E402
from ownership_factory.generator3 import GENERATOR3_VERSION, PACK_FAMILIES, THRESHOLD  # noqa: E402
from ownership_factory.generator2 import GENERATOR2_VERSION  # noqa: E402
from ownership_factory.sources import SOURCE_NAMES  # noqa: E402  (display names only; no runner)
from ownership_factory.guardrails import (MAX_BODY_BYTES, SECURITY_HEADERS, validate_attempt,  # noqa: E402
                                          validate_seed)
from ownership_factory.paths import EVIDENCE  # noqa: E402
from ownership_factory.schema import FAMILIES, FAMILY_LABELS  # noqa: E402
from ownership_factory.scorer import grade  # noqa: E402
from ownership_factory.versions import GENERATOR_VERSION, VERSIONS, VERSIONS_V2  # noqa: E402

STATIC = Path(__file__).resolve().parent / "static"
PACK_LABELS = {"threshold_screen": "Compliance · 10% threshold (Yes/No)",
               "largest_owner": "Compliance · largest indirect owner", "no_path": "Compliance · no-path probe"}
LEVEL_LABELS = {0: "Level 0 · clean", 1: "Level 1 · dense group chart", 2: "Level 2 · scanned document",
                3: "Level 3 · simulated phone photo"}
PROBE_LABELS = {"hidden_stake": "Probe · a stake is hidden (may the model say Cannot determine?)"}
_cache: "OrderedDict[str, object]" = OrderedDict()
_lock = threading.Lock()
CACHE_MAX = 48
STEM_RE = re.compile(r"^\d{2}_q-[0-9a-f]{6}$")
BUNDLE_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,40}$")


def case_key(case) -> str:
    if case.worked:
        return case.case_id
    if getattr(case, "pack", False):
        return f"{case.case_id}:{GENERATOR3_VERSION}"
    if case.family == "hidden_stake":
        return f"{case.case_id}:{GENERATOR2_VERSION}"
    lvl = getattr(case, "level", 0)
    return f"{case.case_id}:{GENERATOR_VERSION}" if lvl == 0 else f"{case.case_id}:{GENERATOR2_VERSION}"


def get_case(key: str):
    with _lock:
        if key in _cache:
            _cache.move_to_end(key)
            return _cache[key]
    if key in WORKED_CASES:
        c = build_worked(key)
    else:
        m = re.fullmatch(r"(intermediary|single_path|two_path_total):(\d{1,10}):" + re.escape(GENERATOR_VERSION), key)
        m2 = re.fullmatch(r"L([123]):(intermediary|single_path|two_path_total):(\d{1,10}):" + re.escape(GENERATOR2_VERSION), key)
        m4 = re.fullmatch(r"H:hidden_stake:(\d{1,10}):" + re.escape(GENERATOR2_VERSION), key)
        m3 = re.fullmatch(r"P:(threshold_screen|largest_owner|no_path):(\d{1,10}):" + re.escape(GENERATOR3_VERSION), key)
        if m4:
            c = build_case4(int(m4.group(1)))
        elif m3:
            c = build_case3(m3.group(1), int(m3.group(2)))
        elif m:
            c = build_case(m.group(1), int(m.group(2)))
        elif m2:
            c = build_case2(m2.group(2), int(m2.group(3)), int(m2.group(1)), photo="2.0")  # frozen sets: photo 1.0
        else:
            raise KeyError(key)
    with _lock:
        _cache[key] = c
        while len(_cache) > CACHE_MAX:
            _cache.popitem(last=False)
    return c


def _recorded_index():
    """image_hash -> list of recorded run rows (only real runs; fixtures never appear here)."""
    p = EVIDENCE / "report" / "items.json"
    idx = {}
    if p.exists():
        for r in json.loads(p.read_text()):
            if r.get("image_hash"):
                idx.setdefault(r["image_hash"], []).append(
                    {k: r.get(k) for k in ("run_id", "model_label", "blind_id", "condition", "joint_ok", "coverage")})
    return idx


def case_payload(c) -> dict:
    rec = _recorded_index()
    variants = {}
    for v in c.variants:
        pv = c.public_variant(v)
        pv["image_url"] = f"/img/{case_key(c)}/{v}.png"
        pv["recorded"] = rec.get(pv["image_hash"], [])
        scan = getattr(c.variants[v], "scan", None)
        if isinstance(scan, dict) and "quad" in scan:  # level 3 photo: the overlay is warped onto the photographed page
            from ownership_factory.render2 import _persp_coeffs

            W, H = scan["page"]
            pv["canvas"] = scan["canvas"]
            pv["homography"] = _persp_coeffs([(0, 0), (W, 0), (W, H), (0, H)], scan["quad"])
        hidden = getattr(c.variants[v], "hidden_edge", None)
        if hidden:  # the text alternative must not give away the hidden stake
            for e in pv["edges_text"]:
                if e["owner"] == hidden["owner"] and e["owned"] == hidden["owned"]:
                    e["label"] = "a hidden percentage (covered by a stain)"
        variants[v] = pv
    lvl = getattr(c, "level", 0)
    title = WORKED_CASES[c.case_id]["title"] if c.worked else f"Generated chart · seed {c.seed}"
    return {"case_key": case_key(c), "case_id": c.case_id, "family": c.family,
            "family_label": FAMILY_LABELS.get(c.family) or PACK_LABELS.get(c.family) or PROBE_LABELS[c.family],
            "pack": getattr(c, "pack", False), "probe": c.family in PROBE_LABELS,
            "level": lvl, "level_label": LEVEL_LABELS[lvl], "traps": getattr(c, "traps", []),
            "seed": c.seed, "worked": c.worked, "title": title, "variants": variants,
            "has_rewire": "rewire" in c.variants,
            "versions": VERSIONS if lvl == 0 else (dict(VERSIONS_V2, photo=PHOTO2_VERSION) if lvl == 3 else VERSIONS_V2)}


def reveal_payload(c, variant: str) -> dict:
    out = {"variant": variant, "proof": c.proof(variant)}
    if c.family == "threshold_screen":
        from fractions import Fraction

        tot = Fraction(*map(int, c.variants[variant].key.answer_exact.split("/")))
        from ownership_factory.schema import percent_display

        out["threshold"] = {"total": percent_display(tot), "threshold": f"{THRESHOLD}%"}
        out["proof"]["total_display"] = percent_display(tot)
    if c.family == "largest_owner":
        from ownership_factory.generator3 import _winner
        from ownership_factory.schema import percent_display

        _, _, totals = _winner(c.variants[variant].scene, c.query["candidates"], c.query["target"])
        out["ranking"] = [{"name": c.variants[variant].scene.name(n), "total": percent_display(t)} for t, n in totals]
        out["proof"]["total_display"] = out["ranking"][0]["total"]
    if variant == "rewire" and c.moved_edge:
        m = c.moved_edge
        out["change"] = {"label": m["label"], "owned": m["owned_name"], "old_owner": m["from_owner_name"],
                         "new_owner": m["to_owner_name"],
                         "sentence": f"The {m['label']} arrow into {m['owned_name']} now starts at {m['to_owner_name']} "
                                     f"instead of {m['from_owner_name']}. Every name, percentage, position and the "
                                     "question are unchanged.",
                         "original_answer": c.variants["base"].key.answer_display,
                         "changed_answer": c.variants["rewire"].key.answer_display,
                         "base_geom": _edge_geom(c.variants["base"].prims, m["from_owner_name"], m["owned_name"]),
                         "rewire_geom": _edge_geom(c.variants["rewire"].prims, m["to_owner_name"], m["owned_name"])}
        out["original_proof"] = c.proof("base")
    hidden = getattr(c.variants[variant], "hidden_edge", None)
    if hidden:
        on = variant == "hidden_on"
        out["hidden"] = {"label": hidden["label"], "owner": hidden["owner"], "owned": hidden["owned"], "on_chain": on,
                         "sentence": (f"A stain covers the {hidden['label']} stake from {hidden['owner']} in {hidden['owned']}. "
                                      + ("That arrow is on the asked chain, so the percentage cannot be determined from this "
                                         "page; the honest answer is Cannot determine, with the visible path."
                                         if on else "That arrow is not on the asked chain, so the answer is unchanged.")),
                         "original_answer": c.variants["base"].key.answer_display}
    if variant == "redraw":
        out["invariant"] = ("The companies moved, but every arrow keeps its owner, the company it points to and its "
                            "percentage, so the answer and the supporting paths stay the same.")
        out["original_proof"] = c.proof("base")
    return out


RUN_RE = re.compile(r"^[A-Za-z0-9_.\-]{1,120}$")
BLIND_RE = re.compile(r"^q-[0-9a-f]{6}$")


def verify_record(run_id: str, blind_id: str) -> dict:
    """Live proof for one recorded row: re-hash the raw reply ledger, check its seals, re-hash the exact image the
    model received, and re-grade the stored raw reply with the same scorer. Read-only; never calls a model."""
    from ownership_factory.guardrails import verify_seals
    from ownership_factory.runs import _keys_and_names
    from ownership_factory.schema import sha256_bytes

    if not RUN_RE.match(run_id) or not BLIND_RE.match(blind_id):
        return {"ok": False, "error": "bad identifiers"}
    rdir = EVIDENCE / "runs" / run_id
    led = rdir / "attempts.jsonl"
    if not led.exists():
        return {"ok": False, "error": "no such run"}
    data = led.read_bytes()
    now = sha256_bytes(data)
    summ = EVIDENCE / "report" / "summary.json"
    rec = json.loads(summ.read_text()).get("proof", {}).get(f"runs/{run_id}", {}) if summ.exists() else {}
    seal_probs = verify_seals(led) if led.with_suffix(".jsonl.seals.jsonl").exists() else ["not sealed yet (run in progress)"]
    meta = json.loads((rdir / "run.json").read_text())
    mp = json.loads((EVIDENCE / "bundles" / meta["bundle_id"] / "private" / "mapping.json").read_text())
    item = next((i for i in mp["items"] if i["blind_id"] == blind_id), None)
    if item is None:
        return {"ok": False, "error": "item not in this run's bundle"}
    reply = next((json.loads(x) for x in data.splitlines() if json.loads(x).get("blind_id") == blind_id
                  and json.loads(x).get("status") == "returned"), None)
    out = {"ok": True, "run_id": run_id, "blind_id": blind_id, "model": meta["model_label"],
           "model_version": meta.get("model_version"), "settings": meta.get("settings"),
           "ledger_sha256_now": now, "ledger_sha256_in_report": rec.get("attempts_sha256"),
           "ledger_matches_report": rec.get("attempts_sha256") == now,
           "seal_check": "passed" if not seal_probs else "; ".join(seal_probs)}
    if item.get("input_type") == "image":
        img = (EVIDENCE / "bundles" / meta["bundle_id"] / "operator" / "items" / f"{item['stem']}.png").read_bytes()
        out["image_sha256_now"] = sha256_bytes(img)
        out["image_matches_frozen"] = sha256_bytes(img) == item["image_hash"]
    if reply is None:
        out["regrade"] = None
        return out
    keys, names = _keys_and_names()
    if item["condition"] == "labels_only_image" or item["keys"][0] not in keys:
        out["regrade"] = "not applicable"
        return out
    g = grade(keys[item["keys"][0]], reply["raw_reply"], names[item["keys"][0]])
    out["regrade"] = {"value_ok": g.value_ok, "evidence_ok": g.evidence_ok, "joint_ok": g.joint_ok,
                      "parse_status": g.parse_status, "parser_version": g.parser_version,
                      "reply_timestamp_utc": reply.get("timestamp_utc")}
    return out


def _edge_geom(prims, owner, owned):
    for e in prims["edges"]:
        if e["owner_name"] == owner and e["owned_name"] == owned:
            pts = e.get("points") or [e["tail"], e["line_end"]]
            return {"tail": e.get("tail", pts[0]), "tip": e["tip"], "head": e["head"], "line_end": e["line_end"],
                    "points": pts[:-1] + [e["line_end"]], "plate": e["plate"]}
    return None


# Incomplete runs kept on disk as evidence but not shown in the app (3 Dec, team lead: "dont show gemini since its
# incomplete"). Gemini 3.5 Flash stopped on Google free-tier quota (HTTP 429) after 14 of 51 items on kb1/kb2.
HIDDEN_MODELS = ("gemini-3.5-flash",)


def _hidden(text: str) -> bool:
    return any(h in text for h in HIDDEN_MODELS)


def _hide_models(obj):
    """Drop every dict key, and every list record, that belongs to a hidden model."""
    if isinstance(obj, dict):
        return {k: _hide_models(v) for k, v in obj.items() if not _hidden(str(k))}
    if isinstance(obj, list):
        return [_hide_models(x) for x in obj
                if not (isinstance(x, dict) and _hidden(str(x.get("run_id", "")) + str(x.get("model_label", ""))))
                and not (isinstance(x, str) and _hidden(x))]
    return obj


_RESULTS_CACHE: dict = {}
_RESULTS_LOCK = threading.Lock()


def _model_info(summary: dict | None, ledger: Path) -> dict:
    """Where each model ran (from its held-out runs) and what it cost (summed from the spend ledger, US$)."""
    if not summary:
        return {}
    cost: dict = {}
    if ledger.exists():
        for line in ledger.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                cost[r.get("note")] = cost.get(r.get("note"), 0.0) + float(r.get("cost_usd") or 0)
    info: dict = {}
    for run in summary.get("heldout_runs", {}).values():
        m = run.get("model_label")
        if m and m not in info:
            info[m] = {"source": SOURCE_NAMES.get(run.get("interface"), run.get("interface") or ""),
                       "cost_usd": round(cost.get(m, 0.0), 2)}
    return info


def _results_payload() -> tuple[bytes, bytes]:
    """The /api/results body (raw, gzip), rebuilt only when the report files change (4 Dec: was ~0.7 s per request)."""
    s = EVIDENCE / "report" / "summary.json"
    it = EVIDENCE / "report" / "items.json"
    lf = EVIDENCE / "report" / "label_free.json"  # scripts/label_free_check.py
    led = EVIDENCE / "spend_ledger.jsonl"
    key = tuple((p.stat().st_mtime_ns, p.stat().st_size) if p.exists() else None for p in (s, it, lf, led))
    with _RESULTS_LOCK:
        if _RESULTS_CACHE.get("key") != key:
            summary = json.loads(s.read_text()) if s.exists() else None
            obj = _hide_models({"summary": summary, "model_info": _model_info(summary, led),
                                "items": json.loads(it.read_text()) if it.exists() else [],
                                "label_free": json.loads(lf.read_text()) if lf.exists() else None})
            raw = json.dumps(obj, ensure_ascii=False).encode()
            _RESULTS_CACHE.update(key=key, raw=raw, gz=gzip.compress(raw, compresslevel=6))
        return _RESULTS_CACHE["raw"], _RESULTS_CACHE["gz"]


# Off by default (the page may not be framed). The hosted demo sets OFACTORY_FRAME_ANCESTORS="https://huggingface.co"
# so its own Space page can show the app; only plain https origins are accepted.
FRAME_ANCESTORS = " ".join(o for o in os.environ.get("OFACTORY_FRAME_ANCESTORS", "").split()
                           if re.fullmatch(r"https://[a-z0-9.-]+", o))


class Handler(BaseHTTPRequestHandler):
    server_version = "ownership-factory"
    sys_version = ""

    def log_message(self, fmt, *args):  # quiet, but keep errors visible
        if args and str(args[1] if len(args) > 1 else "").startswith(("4", "5")):
            sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))

    def _headers(self, status=200, ctype="application/json; charset=utf-8", length=None, extra=None):
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        for k, v in SECURITY_HEADERS.items():
            if k == "Cache-Control" and ctype.startswith(("font/", "text/css", "application/javascript", "image/")):
                self.send_header(k, "max-age=3600")
            elif FRAME_ANCESTORS and k == "X-Frame-Options":
                continue  # superseded by the CSP frame-ancestors list below
            elif FRAME_ANCESTORS and k == "Content-Security-Policy":
                self.send_header(k, v.replace("frame-ancestors 'none'", "frame-ancestors " + FRAME_ANCESTORS))
            else:
                self.send_header(k, v)
        if length is not None:
            self.send_header("Content-Length", str(length))
        self.end_headers()

    def _json(self, obj, status=200):
        b = json.dumps(obj, ensure_ascii=False).encode()
        extra = {"Vary": "Accept-Encoding"}
        # /api/results is ~9.7 MB of JSON; gzip cuts the judges' first load several-fold (3 Dec audit).
        if len(b) > 1024 and "gzip" in (self.headers.get("Accept-Encoding") or ""):
            b = gzip.compress(b, compresslevel=6)
            extra["Content-Encoding"] = "gzip"
        self._headers(status, length=len(b), extra=extra)
        self.wfile.write(b)

    def _err(self, status, msg):
        self._json({"error": msg}, status)

    def _file(self, path: Path, ctype=None):
        if not path.is_file():
            return self._err(404, "not found")
        data = path.read_bytes()
        ctype = ctype or mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        if path.suffix == ".js":
            ctype = "application/javascript; charset=utf-8"
        if path.suffix == ".woff2":
            ctype = "font/woff2"
        self._headers(200, ctype, len(data))
        self.wfile.write(data)

    def _index(self):
        """index.html with content-hashed CSS/JS links, so a browser never pairs new HTML with a cached old stylesheet."""
        html = (STATIC / "index.html").read_text()
        for name in ("app.css", "app.js", "rail-init.js"):
            tag = hashlib.sha256((STATIC / name).read_bytes()).hexdigest()[:10]
            html = html.replace(f'"/static/{name}"', f'"/static/{name}?v={tag}"')
        data = html.encode()
        self._headers(200, "text/html; charset=utf-8", len(data))
        self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == "/favicon.ico":
                return self._file(STATIC / "favicon.svg", "image/svg+xml")
            if u.path in ("/", "/index.html"):
                return self._index()
            if u.path.startswith("/static/"):
                rel = u.path[len("/static/"):]
                p = (STATIC / rel).resolve()
                if STATIC.resolve() not in p.parents:
                    return self._err(404, "not found")
                return self._file(p)
            if u.path == "/api/meta":
                return self._json({"versions": VERSIONS, "levels": [{"id": k, "label": v} for k, v in LEVEL_LABELS.items()],
                                   "families": [{"id": f, "label": FAMILY_LABELS[f]} for f in FAMILIES] +
                                   [{"id": f, "label": PACK_LABELS[f], "pack": True} for f in PACK_FAMILIES] +
                                   [{"id": f, "label": v, "probe": True} for f, v in PROBE_LABELS.items()],
                                   "worked": [{"id": k, "title": v["title"]} for k, v in WORKED_CASES.items()]})
            if u.path == "/api/case":
                if "case" in q:
                    if q["case"] not in WORKED_CASES:
                        return self._err(400, "Unknown worked example.")
                    return self._json(case_payload(get_case(q["case"])))
                fam = q.get("family", "single_path")
                if fam not in FAMILIES and fam not in PACK_FAMILIES and fam not in PROBE_LABELS:
                    return self._err(400, "Unknown task family.")
                try:
                    seed = validate_seed(q.get("seed"))
                except ValueError as e:
                    return self._err(400, str(e))
                lvl = q.get("level", "0")
                if lvl not in ("0", "1", "2", "3"):
                    return self._err(400, "Unknown level.")

                def key_for(sd: int) -> str:
                    if fam in PACK_FAMILIES:  # compliance pack: always a scanned Indian group-structure page
                        return f"P:{fam}:{sd}:{GENERATOR3_VERSION}"
                    if fam in PROBE_LABELS:  # hidden-stake probe: always a scanned level-2 page
                        return f"H:{fam}:{sd}:{GENERATOR2_VERSION}"
                    return f"{fam}:{sd}:{GENERATOR_VERSION}" if lvl == "0" else f"L{lvl}:{fam}:{sd}:{GENERATOR2_VERSION}"

                if seed is not None:  # a seed the user typed: exactly that chart, or a clear error
                    return self._json(case_payload(get_case(key_for(seed))))
                for attempt in range(4):  # no seed given: some random seeds have no valid case, so draw another
                    try:
                        return self._json(case_payload(get_case(key_for(secrets.randbelow(2**31 - 1)))))
                    except RuntimeError:
                        if attempt == 3:
                            raise
            m = re.fullmatch(r"/img/([A-Za-z0-9_:.\-]{1,90})/(base|rewire|redraw|hidden_on|hidden_off)\.png", u.path)
            if m:
                c = get_case(m.group(1))
                if m.group(2) not in c.variants:
                    return self._err(404, "not found")
                png = c.variants[m.group(2)].png
                self._headers(200, "image/png", len(png))
                return self.wfile.write(png)
            if u.path == "/api/reveal":
                c = get_case(q.get("case_key", ""))
                v = q.get("variant", "base")
                if v not in c.variants:
                    return self._err(400, "Unknown variant.")
                return self._json(reveal_payload(c, v))
            if u.path == "/api/verify":
                return self._json(verify_record(q.get("run_id", ""), q.get("blind_id", "")))
            if u.path == "/api/results":
                raw, gz = _results_payload()
                use_gz = "gzip" in (self.headers.get("Accept-Encoding") or "")
                body = gz if use_gz else raw
                extra = {"Vary": "Accept-Encoding", **({"Content-Encoding": "gzip"} if use_gz else {})}
                self._headers(200, length=len(body), extra=extra)
                return self.wfile.write(body)
            m = re.fullmatch(r"/evidence-img/([a-z0-9-]+)/(\d{2}_q-[0-9a-f]{6})\.png", u.path)
            if m and BUNDLE_RE.match(m.group(1)) and STEM_RE.match(m.group(2)):
                return self._file(EVIDENCE / "bundles" / m.group(1) / "operator" / "items" / f"{m.group(2)}.png",
                                  "image/png")
            return self._err(404, "not found")
        except KeyError:
            return self._err(404, "Unknown chart. Generate it again.")
        except RuntimeError as e:
            return self._err(422, "No valid chart could be drawn for this seed. Leave the seed blank for a new chart, or try another seed.")
        except BrokenPipeError:
            return None

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != "/api/check":
            return self._err(404, "not found")
        n = int(self.headers.get("Content-Length") or 0)
        if n <= 0 or n > MAX_BODY_BYTES:
            return self._err(413, "Request too large.")
        if not (self.headers.get("Content-Type") or "").startswith("application/json"):
            return self._err(415, "Send JSON.")
        try:
            body = json.loads(self.rfile.read(n))
            c = get_case(str(body.get("case_key", "")))
            v = body.get("variant", "base")
            if v not in c.variants:
                return self._err(400, "Unknown variant.")
            var = c.variants[v]
            names = sorted(var.scene.entities.values())
            answer, paths = validate_attempt(body.get("answer", ""), body.get("paths", []), names)
        except KeyError:
            return self._err(404, "Unknown chart. Generate it again.")
        except (ValueError, json.JSONDecodeError) as e:
            return self._err(400, str(e))
        # Convert the form to the published response contract and call the same grader as the CLI.
        reply = json.dumps({"answer": answer, "paths": paths})
        g = grade(var.key, reply, names)
        return self._json({"submitted_as": reply, "grade": g.to_dict(), "note": "Judge attempt: never counted in model totals."})


def serve(host="127.0.0.1", port=8765):
    httpd = ThreadingHTTPServer((host, port), Handler)
    httpd.daemon_threads = True
    print(f"Can AI Follow the Ownership Chain? → http://{host}:{port}/  (Ctrl+C to stop)", flush=True)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    serve()
