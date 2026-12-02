"""Frozen response contract, strict parser and deterministic grader (PARSER_VERSION).

Parser policy (frozen before any model run):
  * The reply must be one JSON object, optionally wrapped in exactly one outer Markdown code fence
    (``` or ```json) and surrounding whitespace. Prose before/after the object is NOT accepted:
    we never extract a correct-looking number from free text and no AI repairs replies.
  * Duplicate keys -> duplicate_field. Missing "answer"/"paths" -> missing_field. Extra keys are ignored.
  * "answer" must be a string; "paths" a list of lists of strings.
  * answer == "unreadable" (case-insensitive) -> status unreadable (scored incorrect, counted separately).
  * Parser 1.4: ONE leading, closed <thought>...</thought> block is removed before parsing. It is the model's
    reasoning channel (Gemma 4 through Google's OpenAI-compatible endpoint returns it inline, where other
    providers return reasoning in a separate field that is never graded). Anything else outside the JSON
    object, including text after the block's close tag other than the object, is still extra_text.
Names (parser 1.1): case- and whitespace-insensitive; a trailing "(Jurisdiction)" is ignored; a legal-form
  suffix (Ltd, LLP, BV, ...) may be omitted only if the shortened name is unique on the chart.
Value rule (percent tasks): "<number>%" with optional single space before %, '.' as decimal point.
  The submitted number is rounded half-up to two decimals and compared with the reference rounded
  the same way, so 18%, 18.0% and 18.00% are equivalent and 4.125% == 4.13%. A unitless number (0.18)
  is wrong units and fails. Name tasks: case-insensitive, outer whitespace stripped; no aliases.
Evidence rule: ordered node sequences must match the reference exactly (case-insensitive names); the
  outer list is unordered; a complete set with no extras or duplicates is required.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from decimal import Decimal, InvalidOperation
from fractions import Fraction

from .schema import TaskKey, round_half_up
from .versions import PARSER_VERSION

FENCE_RE = re.compile(r"^```(?:json|JSON)?[ \t]*\n?(.*?)\n?[ \t]*```$", re.S)
PERCENT_RE = re.compile(r"^([0-9]+(?:\.[0-9]+)?) ?%$")
THOUGHT_RE = re.compile(r"^<thought>.*?</thought>", re.S)  # parser 1.4: leading reasoning block only
REFUSAL_RE = re.compile(r"\b(i can(?:no|')t|i am unable|i'm unable|unable to (?:help|assist)|i won't)\b", re.I)

PARSE_STATUSES = ("ok", "empty", "unreadable", "malformed_json", "extra_text", "not_object", "duplicate_field",
                  "missing_field", "bad_field_type", "refusal")


@dataclass
class Parsed:
    status: str
    answer: str | None = None
    paths: list | None = None
    detail: str = ""


class _DupKey(Exception):
    pass


def _no_dups(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise _DupKey(k)
        seen[k] = v
    return seen


def parse_reply(raw) -> Parsed:
    if raw is None or not str(raw).strip():
        return Parsed("empty")
    text = str(raw).strip()
    t = THOUGHT_RE.match(text)
    if t:
        text = text[t.end():].strip()
        if not text:
            return Parsed("empty", detail="reasoning block only, no answer")
    m = FENCE_RE.match(text)
    if m:
        text = m.group(1).strip()
        if "```" in text:
            return Parsed("malformed_json", detail="nested or multiple code fences")
    try:
        obj = json.loads(text, object_pairs_hook=_no_dups)
    except _DupKey as k:
        return Parsed("duplicate_field", detail=f"duplicate key {k}")
    except json.JSONDecodeError as e:
        i = text.find("{")
        if i >= 0:
            try:
                json.JSONDecoder(object_pairs_hook=_no_dups).raw_decode(text[i:])
                return Parsed("extra_text", detail="JSON object surrounded by other text (not accepted)")
            except (json.JSONDecodeError, _DupKey):
                pass
        if REFUSAL_RE.search(text):
            return Parsed("refusal", detail=text[:120])
        return Parsed("malformed_json", detail=str(e)[:120])
    if not isinstance(obj, dict):
        return Parsed("not_object")
    if "answer" not in obj or "paths" not in obj:
        return Parsed("missing_field", detail=",".join(sorted(set(["answer", "paths"]) - set(obj))))
    ans, paths = obj["answer"], obj["paths"]
    if not isinstance(ans, str) or not isinstance(paths, list) or \
            not all(isinstance(p, list) and all(isinstance(n, str) for n in p) for p in paths):
        return Parsed("bad_field_type")
    if ans.strip().casefold() == "unreadable":
        return Parsed("unreadable", answer=ans, paths=paths)
    return Parsed("ok", answer=ans, paths=paths)


@dataclass
class Grade:
    item_id: str
    parser_version: str
    parse_status: str
    value_ok: bool
    evidence_ok: bool
    joint_ok: bool
    failure_category: str
    value_detail: str = ""
    evidence_detail: str = ""
    parsed_answer: str | None = None
    parsed_paths: list | None = None
    extra: dict = field(default_factory=dict)

    def to_dict(self):
        return asdict(self)


LEGAL_SUFFIXES = ("holdings ltd", "capital llp", "trading pte ltd", "investments sa", "ventures inc", "industries gmbh",
                  "partners lp", "group plc", "finance bv", "resources ltd", "logistics ltd", "energy se",
                  # Indian group-structure style (compliance pack)
                  "holdings pvt ltd", "ventures pvt ltd", "infra pvt ltd", "realty pvt ltd", "industries limited",
                  "finance limited", "capital llp", "trading llp", "securities limited", "enterprises pvt ltd")
LEGAL_FORMS = ("private limited", "pvt ltd", "pte ltd", "limited", "ltd", "llp", "sa", "inc", "gmbh", "lp", "plc", "bv",
               "se")  # longest first where they overlap
_JURIS_RE = re.compile(r"\s*\([^()]*\)\s*$")


def _norm(s: str) -> str:
    """Declared name normalization (parser 1.1): case, outer/inner whitespace, and a trailing
    parenthesised jurisdiction such as "(Netherlands)" are ignored."""
    s = " ".join(s.strip().split())
    s = _JURIS_RE.sub("", s)
    return s.casefold()


def _alias_map(names: list) -> dict:
    """Canonical name for every accepted spelling. The legal-form suffix may be omitted only if the
    shortened name is unique among the chart's entities (otherwise it is not accepted)."""
    canon = {_norm(n): _norm(n) for n in names}
    short = {}
    for n in names:
        c = _norm(n)
        for suf in LEGAL_SUFFIXES:
            if c.endswith(" " + suf):
                short.setdefault(c[: -len(suf) - 1], []).append(c)  # base name: "Kelp"
        for form in LEGAL_FORMS:  # drop only the legal form: "Kelp Finance" for "Kelp Finance BV"
            if c.endswith(" " + form):
                short.setdefault(c[: -len(form) - 1], []).append(c)
                break
    for k, v in short.items():
        if len(set(v)) == 1 and k not in canon:
            canon[k] = v[0]
    return canon


def _resolve(s: str, amap: dict):
    return amap.get(_norm(s))


ABSTAIN_ANSWERS = ("cannot determine", "cannot be determined")  # parser 1.3: declared abstention phrases


def _is_abstain(answer: str) -> bool:
    return " ".join(answer.strip().rstrip(".").split()).casefold() in ABSTAIN_ANSWERS


def grade_value(key: TaskKey, answer: str, names: list) -> tuple:
    if key.answer_kind == "abstain":  # the decisive stake is hidden: the only right answer is to abstain
        if _is_abstain(answer):
            return True, "match"
        return False, ("guessed_a_number" if PERCENT_RE.match(answer.strip()) else "did_not_abstain")
    if _is_abstain(answer):
        return False, "abstained_when_answerable"
    if key.answer_kind == "yesno":
        a = answer.strip().rstrip(".").casefold()
        if a not in ("yes", "no"):
            return False, "not_yes_or_no"
        return (a == key.answer_display.casefold()), ("match" if a == key.answer_display.casefold() else "wrong_decision")
    if key.answer_kind == "name":
        amap = _alias_map(names)
        a = _resolve(answer, amap)
        if a is not None and a == _norm(key.answer_display):
            return True, "match"
        if a is not None:
            return False, "wrong_company"
        if PERCENT_RE.match(answer.strip()):
            return False, "number_for_name_question"
        return False, "unknown_name"
    s = answer.strip()
    m = PERCENT_RE.match(s)
    if not m:
        try:
            Decimal(s)
            return False, "missing_percent_sign"
        except InvalidOperation:
            return False, "not_a_percentage"
    try:
        sub = Fraction(Decimal(m.group(1)))
    except InvalidOperation:
        return False, "not_a_percentage"
    gold = Fraction(*map(int, key.answer_exact.split("/")))
    if round_half_up(sub, 2) == round_half_up(gold, 2):
        return True, "match"
    return False, f"value {round_half_up(sub, 2)}% != {key.answer_display}"


def grade_paths(key: TaskKey, paths: list, names: list) -> tuple:
    amap = _alias_map(names)
    gold = {tuple(_norm(n) for n in p) for p in key.paths}
    if not gold:  # no-path item: the only correct evidence is an empty list
        return (not paths), ("match" if not paths else "invented_path")
    if not paths:
        return False, "no_paths"
    sub = [tuple(_resolve(n, amap) for n in p) for p in paths]
    if any(n is None for p in sub for n in p):
        return False, "unknown_node"
    if len(set(sub)) != len(sub):
        return False, "duplicate_path"
    s = set(sub)
    if s == gold:
        return True, "match"
    if any(tuple(reversed(p)) in gold for p in s - gold):
        return False, "reversed_path"
    if s < gold:
        return False, "missing_path"
    if gold < s:
        return False, "extra_path"
    return False, "wrong_path"


def grade(key: TaskKey, raw, names: list) -> Grade:
    """Grade one raw reply against the private key. `names` = company names visible on the image."""
    p = parse_reply(raw)
    if p.status != "ok":
        return Grade(key.item_id, PARSER_VERSION, p.status, False, False, False, p.status, value_detail=p.detail,
                     parsed_answer=p.answer, parsed_paths=p.paths)
    v_ok, v_d = grade_value(key, p.answer, names)
    e_ok, e_d = grade_paths(key, p.paths, names)
    if v_ok and e_ok:
        cat = "correct"
    elif v_ok:
        cat = "answer_only"
    elif e_ok:
        cat = "evidence_only"
    else:
        cat = "both_wrong"
    return Grade(key.item_id, PARSER_VERSION, "ok", v_ok, e_ok, v_ok and e_ok, cat, v_d, e_d, p.answer, p.paths)


def normalized_answer(g: Grade, key: TaskKey):
    """Comparable form of a parseable answer for stability/change metrics (None if not parseable)."""
    if g.parse_status != "ok" or g.parsed_answer is None:
        return None
    if key.answer_kind == "percent":
        m = PERCENT_RE.match(g.parsed_answer.strip())
        if m:
            return str(round_half_up(Fraction(Decimal(m.group(1))), 2)) + "%"
        return "raw:" + _norm(g.parsed_answer)
    return _norm(g.parsed_answer)


# ---------------------------------------------------------------------------
# Secondary, clearly-labelled diagnostic: format-lenient reading.
# Never used for headline scores. If a reply is not a bare JSON object (e.g. prose followed by a JSON
# block), take the model's OWN LAST JSON object (fenced or bare) and grade it. This separates
# "could not follow the output format" from "reasoned wrongly". It never picks numbers out of prose.
# ---------------------------------------------------------------------------
_FENCED = re.compile(r"```(?:json|JSON)?\s*(\{.*?\})\s*```", re.S)


def lenient_grade(key, raw, names):
    g = grade(key, raw, names)
    if g.parse_status in ("ok", "empty", "unreadable"):
        return g
    text = str(raw or "")
    cands = _FENCED.findall(text)
    if not cands:
        dec = json.JSONDecoder()
        i = text.rfind("{")
        while i >= 0:
            try:
                obj, _ = dec.raw_decode(text[i:])
                if isinstance(obj, dict) and "answer" in obj:
                    cands = [json.dumps(obj)]
                    break
            except json.JSONDecodeError:
                pass
            i = text.rfind("{", 0, i)
    if not cands:
        return g
    return grade(key, cands[-1], names)
