"""Compliance pack (benchmark v3): review decisions on Indian-style group-structure charts.

Families
  threshold_screen : "Applying a 10% reporting threshold ..., does S reach it?"  -> Yes/No + all S->T paths
  largest_owner    : "Among A, B (and C), which holds the largest total interest in T?" -> name + winner's paths
  no_path          : "What percentage of T does Q own ...? If Q has no ownership path, answer 0%." -> 0.00% + []
The controlled twin for every family comes from one generic search: move the OWNER end of one arrow
(same owned entity, same stake, same names, same tokens, still a valid acyclic chart) so that the
decision flips (Yes<->No, a different winner, 0% -> a real chain). Base graphs come from the dense
level-1 sampler (traps included). The threshold is stated in the question; no legal claim is made.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from fractions import Fraction

from .generator import sample_stake
from .generator2 import _sample
from .schema import Edge, InvalidGraph, Scene, TaskKey, format_stake, fraction_str, percent_display, sha256_json, \
    validate_scene
from .solvers import check_paths, independent_interest, independent_path_count, primary_solve
from .tasks import topology_signature

GENERATOR3_VERSION = "3.0"
PACK_FAMILIES = ("threshold_screen", "largest_owner", "no_path")
THRESHOLD = Fraction(10)  # percent
SUFFIX_IN = ["Holdings Pvt Ltd", "Ventures Pvt Ltd", "Infra Pvt Ltd", "Realty Pvt Ltd", "Industries Limited",
             "Finance Limited", "Capital LLP", "Trading LLP", "Securities Limited", "Enterprises Pvt Ltd"]
CITY_IN = ["Mumbai", "Bengaluru", "Pune", "Ahmedabad", "Chennai", "Hyderabad", "Gurugram", "Kolkata", "Kochi",
           "Noida", "Mauritius", "Singapore", "UAE"]
QUESTION = {
    "threshold_screen": "Applying a 10% reporting threshold to {S}'s total interest in {T}, adding every path shown, "
                        "does {S} reach the threshold? Answer Yes or No and give the supporting paths.",
    "largest_owner": "Among {CANDS}, which holds the largest total interest in {T}, adding every path shown? Give "
                     "that entity's supporting paths.",
    "no_path": "What percentage of {T} does {S} own through the chains shown? If {S} has no ownership path to {T}, "
               "answer 0% with no paths.",
}


class Reject(ValueError):
    def __init__(self, reason):
        super().__init__(reason)
        self.reason = reason


@dataclass
class Group3:
    family: str
    seed: int
    attempt: int
    group_id: str
    base: Scene
    rewire: Scene
    query: dict  # {"source": id} or {"candidates": [ids]} + target
    moved_edge: dict
    template: str
    traps: list
    jurisdiction: dict = field(default_factory=dict)
    rejections: list = field(default_factory=list)


def total_pct(scene: Scene, s: str, t: str) -> Fraction:
    return primary_solve(scene, s, t).total * 100


def single_moves(scene: Scene):
    """Every 'move the owner end of one arrow' variant that is still a valid chart."""
    ids = sorted(scene.entities)
    for e in scene.edges:
        for n in ids:
            if n in (e.owner, e.owned) or scene.edge(n, e.owned) is not None:
                continue
            edges = [x for x in scene.edges if x != e] + [Edge(n, e.owned, e.bp)]
            sc = Scene(dict(scene.entities), edges)
            try:
                validate_scene(sc)
            except InvalidGraph:
                continue
            yield e, n, sc


def _winner(scene, cands, t):
    totals = sorted(((total_pct(scene, c, t), c) for c in cands), reverse=True)
    return totals[0][1], totals[0][0] - totals[1][0], totals


def _decision(g_family, scene, q, t):
    if g_family == "threshold_screen":
        tot = total_pct(scene, q["source"], t)
        return ("Yes" if tot >= THRESHOLD else "No"), tot
    if g_family == "largest_owner":
        w, margin, _ = _winner(scene, q["candidates"], t)
        return w, margin
    tot = total_pct(scene, q["source"], t)
    return ("none" if tot == 0 else "some"), tot


def _ok_state(fam, scene, q, t):
    """Family-level validity for one chart (both solvers agree; unambiguous answer)."""
    srcs = q["candidates"] if fam == "largest_owner" else [q["source"]]
    for s in srcs:
        if scene.edge(s, t) is not None:
            raise Reject("direct_shortcut")
        prim = primary_solve(scene, s, t)
        if independent_path_count(scene, s, t) != len(prim.paths) or independent_interest(scene, s, t) != prim.total:
            raise Reject("solver_mismatch")
        if prim.paths and check_paths(scene, s, t, prim.paths, len(prim.paths)):
            raise Reject("path_check")
        if any(len(p) > 5 for p in prim.paths):
            raise Reject("path_too_long")
        if fam != "no_path" and not prim.paths:
            raise Reject("no_path_for_candidate")
    if fam == "largest_owner":
        _, margin, _ = _winner(scene, q["candidates"], t)
        if margin < 1:
            raise Reject("winner_margin_below_1pp")
    if fam == "threshold_screen":
        tot = total_pct(scene, q["source"], t)
        if abs(tot - THRESHOLD) < Fraction(1, 20):  # never within 0.05 pp of the line (rounding ambiguity)
            raise Reject("too_close_to_threshold")
        if len(primary_solve(scene, q["source"], t).paths) > 3:
            raise Reject("too_many_paths")


def _name_in(ent, rng):
    sfx = rng.sample(SUFFIX_IN * 2, len(ent))
    return {i: f"{ent[i]} {sfx[k]}" for k, i in enumerate(sorted(ent))}, {i: rng.choice(CITY_IN) for i in ent}


def _sample3(family: str, seed: int, attempt: int) -> Group3:
    rng = random.Random(f"{GENERATOR3_VERSION}|{family}|{seed}|{attempt}")
    base_fam = rng.choice(["single_path", "two_path_total"])
    g = _sample(base_fam, seed * 7 + 3, 1, attempt)  # dense level-1 graph with traps (names re-styled below)
    ent, edges = dict(g.base.entities), list(g.base.edges)
    S, T = g.source, g.target
    used = {format_stake(e.bp) for e in edges}
    placeholders = set()
    if family == "threshold_screen":
        q = {"source": S, "target": T}
    elif family == "largest_owner":
        # add one or two competing owners that reach T through existing or new intermediaries
        cands = [S]
        mids = sorted({e.owner for e in edges if e.owned == T})
        for _ in range(rng.choice([1, 2])):
            r = f"n{len(ent)}"
            ent[r] = f"Cand{len(ent)}"
            placeholders.add(r)
            m = rng.choice(mids)
            edges.append(Edge(r, m, sample_stake(rng, used)))
            if rng.random() < 0.5:  # a second route for this candidate
                w = f"n{len(ent)}"
                ent[w] = f"Mid{len(ent)}"
                placeholders.add(w)
                edges += [Edge(r, w, sample_stake(rng, used)), Edge(w, T, 100 * rng.randint(3, 20))]
            cands.append(r)
        q = {"candidates": cands, "target": T}
    else:  # no_path: a new owner Q of a decoy that does not reach T, plus a reverse trap near T
        dec = [e.owned for e in edges if e.owner == S and independent_path_count(Scene(ent, edges), e.owned, T) == 0]
        if not dec:
            raise Reject("no_decoy")
        Q = f"n{len(ent)}"
        ent[Q] = f"Q{len(ent)}"
        placeholders.add(Q)
        edges.append(Edge(Q, rng.choice(dec), sample_stake(rng, used)))
        y = f"n{len(ent)}"
        ent[y] = f"Y{len(ent)}"
        placeholders.add(y)
        edges += [Edge(Q, y, sample_stake(rng, used)), Edge(T, y, sample_stake(rng, used))]
        q = {"source": Q, "target": T}
    # rename placeholders with unused pool words, then Indian legal styling
    from .generator import NAME_POOL

    pool = [n for n in NAME_POOL if n not in set(ent.values())]
    rng.shuffle(pool)
    for i in sorted(placeholders):
        ent[i] = pool.pop()
    names, jur = _name_in(ent, rng)
    base = Scene(names, edges, seed=seed, group_id=f"g3-{family[:5]}-{seed}", variant="base",
                 template=f"pack-{family}-{base_fam}")
    validate_scene(base)
    _ok_state(family, base, q, T)
    d0, v0 = _decision(family, base, q, T)
    if family == "threshold_screen" and rng.random() < 0.5 and abs(v0 - THRESHOLD) > Fraction(5, 2):
        raise Reject("not_near_threshold")  # half the cases must sit within 2.5 pp of the threshold
    if family == "no_path" and d0 != "none":
        raise Reject("query_already_has_path")
    # search for the single-arrow move that flips the decision
    moves = list(single_moves(base))
    rng.shuffle(moves)
    for e, n, sc in moves:
        try:
            _ok_state(family, sc, q, T)
        except Reject:
            continue
        d1, v1 = _decision(family, sc, q, T)
        if d1 == d0:
            continue
        if family == "no_path" and len(primary_solve(sc, q["source"], T).paths) != 1:
            continue
        rew = Scene(dict(names), list(sc.edges), seed=seed, group_id=base.group_id, variant="rewire",
                    template=base.template)
        moved = {"bp": e.bp, "label": format_stake(e.bp), "from_owner": e.owner, "to_owner": n, "owned": e.owned}
        return Group3(family, seed, attempt, base.group_id, base, rew, q, moved, base.template, list(g.traps), jur)
    raise Reject("no_flipping_move")


def generate3(family: str, seed: int, max_attempts: int = 60):
    rej = []
    for a in range(max_attempts):
        try:
            g = _sample3(family, seed, a)
        except (Reject, InvalidGraph, ValueError, StopIteration, IndexError) as ex:
            rej.append({"attempt": a, "stage": "semantic", "reason": getattr(ex, "reason", type(ex).__name__)})
            continue
        g.rejections = list(rej)
        yield g
        rej = []


def build_key3(scene: Scene, family: str, q: dict, item_id: str, partition: str, variant: str) -> TaskKey:
    T = q["target"]
    if family == "largest_owner":
        w, _, totals = _winner(scene, q["candidates"], T)
        prim = primary_solve(scene, w, T)
        names = sorted(scene.name(c) for c in q["candidates"])  # alphabetical: the order gives no hint
        cands = ", ".join(names[:-1]) + " and " + names[-1]
        question = QUESTION[family].format(CANDS=cands, T=scene.name(T))
        kind, display, exact, src = "name", scene.name(w), scene.name(w), w
    else:
        src = q["source"]
        prim = primary_solve(scene, src, T)
        question = QUESTION[family].format(S=scene.name(src), T=scene.name(T))
        if family == "threshold_screen":
            kind = "yesno"
            display = "Yes" if prim.total * 100 >= THRESHOLD else "No"
            exact = fraction_str(prim.total * 100)
        else:
            kind, display, exact = "percent", percent_display(prim.total * 100), fraction_str(prim.total * 100)
    paths = [[scene.name(i) for i in p] for p in prim.paths]
    contribs = [{"path": n, "exact": fraction_str(c * 100), "display": percent_display(c * 100)}
                for n, c in zip(paths, prim.contributions)]
    return TaskKey(item_id=item_id, group_id=scene.group_id or "", partition=partition, family=family, variant=variant,
                   question=question, source_id=src, target_id=T, source_name=scene.name(src), target_name=scene.name(T),
                   answer_kind=kind, answer_display=display, answer_exact=exact, contributions=contribs, paths=paths,
                   scene_hash=scene.semantic_hash(), question_hash=sha256_json(question), seed=scene.seed,
                   template=scene.template, topology_signature=topology_signature(scene, src, T))
