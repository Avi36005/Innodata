"""Benchmark v2 semantics: dense group structures with longer chains and deliberate traps.

Levels (difficulty ladder; level 0 is benchmark v1):
  L1 dense    : 9-14 entities, chains of 2-4 edges, orthogonal group-chart routing, clean render.
  L2 document : L1 graphs drawn as a "group structure" page with legal names and jurisdictions,
                then printed-and-scanned (tilt, paper tint, blur, noise, JPEG) deterministically.

Traps (each recorded on the case so failures can be attributed):
  reverse_trap  : T owns Y and S owns Y. Reading T->Y backwards invents S->Y->T.
  upstream      : owners of S above it (reading arrows backwards gives spurious chains).
  decoy_branch  : chains from S or from path nodes that never reach T.
  co_owner      : other owners of path entities or of T.
  near_target   : an entity that looks like the end of a chain but is a sibling of T.
The rewire moves the owner end of one path edge to a decoy entity reachable from S, so the
visible words and percentages are unchanged but the answer (and proof) change.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

from .generator import NAME_POOL, sample_stake
from .schema import Edge, InvalidGraph, Scene, format_stake, validate_scene
from .solvers import independent_path_count, primary_solve
from .tasks import InvalidTask

GENERATOR2_VERSION = "2.0"
FAMILY_SHORT = {"intermediary": "int", "single_path": "one", "two_path_total": "two"}
LEGAL_SUFFIX = ["Holdings Ltd", "Capital LLP", "Trading Pte Ltd", "Investments SA", "Ventures Inc", "Industries GmbH",
                "Partners LP", "Group plc", "Finance BV", "Resources Ltd", "Logistics Ltd", "Energy SE"]
JURISDICTIONS = ["Mauritius", "Singapore", "Cayman Islands", "Netherlands", "Luxembourg", "Delaware, US",
                 "United Kingdom", "India", "UAE", "Ireland", "Jersey", "Hong Kong", "Cyprus", "Switzerland"]
PATH_EDGES = {"intermediary": [(2,)], "single_path": [(2,), (3,), (4,)], "two_path_total": [(2, 2), (2, 3), (3, 3)]}
MAX_ATTEMPTS2 = 90


@dataclass
class Group2:
    family: str
    seed: int
    level: int
    attempt: int
    group_id: str
    base: Scene
    rewire: Scene
    source: str
    target: str
    moved_edge: dict
    template: str
    traps: list
    jurisdiction: dict = field(default_factory=dict)
    rejections: list = field(default_factory=list)


def _paths_count(edges, ents, s, t):
    sc = Scene(dict(ents), list(edges))
    try:
        validate_scene(sc)
    except InvalidGraph:
        return None
    return independent_path_count(sc, s, t)


def _sample(family: str, seed: int, level: int, attempt: int) -> Group2:
    rng = random.Random(f"{GENERATOR2_VERSION}|L{level}|{family}|{seed}|{attempt}")
    n_target = rng.randint(9, 14)
    names = rng.sample(NAME_POOL, n_target + 2)
    used = set()
    ent: dict = {}

    def node():
        i = f"n{len(ent)}"
        ent[i] = names[len(ent)]
        return i

    S, T = node(), node()
    edges: list = []
    shape = rng.choice(PATH_EDGES[family])
    paths = []
    for k in shape:
        chain = [S] + [node() for _ in range(k - 1)] + [T]
        paths.append(chain)
    for chain in paths:
        for a, b in zip(chain, chain[1:]):
            edges.append(Edge(a, b, sample_stake(rng, used)))
    path_nodes = {x for c in paths for x in c}
    # decoy reachable from S that does not reach T: the rewire destination
    D = node()
    edges.append(Edge(S, D, sample_stake(rng, used)))
    decoys = [D]
    if rng.random() < 0.5:
        D2 = node()
        edges.append(Edge(D, D2, sample_stake(rng, used)))
        decoys.append(D2)
    traps = ["decoy_branch"]
    base_count = len(paths)

    def try_add(e: Edge, trap: str | None = None) -> bool:
        cand = edges + [e]
        if _paths_count(cand, ent, S, T) != base_count:
            return False
        edges.append(e)
        if trap and trap not in traps:
            traps.append(trap)
        return True

    # traps and distractors until the target size is reached
    menu = ["reverse_trap", "upstream", "decoy_branch", "co_owner", "co_owner", "near_target", "decoy_branch",
            "target_sub", "cross"]
    guard = 0
    while len(ent) < n_target and guard < 80:
        guard += 1
        kind = rng.choice(menu)
        if kind == "reverse_trap":
            Y = node()
            ok = try_add(Edge(S, Y, sample_stake(rng, used)), None) and try_add(Edge(T, Y, sample_stake(rng, used)),
                                                                                   "reverse_trap")
            if not ok:
                del ent[Y]
                edges[:] = [e for e in edges if Y not in (e.owner, e.owned)]
        elif kind == "upstream":
            P = node()
            if not try_add(Edge(P, S, sample_stake(rng, used)), "upstream"):
                del ent[P]
        elif kind == "decoy_branch":
            src = rng.choice(sorted(path_nodes - {T}) + decoys)
            Z = node()
            if try_add(Edge(src, Z, sample_stake(rng, used)), "decoy_branch"):
                decoys.append(Z)
            else:
                del ent[Z]
        elif kind == "co_owner":
            O = node()
            dst = rng.choice(sorted(path_nodes - {S}))
            if not try_add(Edge(O, dst, 100 * rng.randint(3, 25)), "co_owner"):
                del ent[O]
            elif rng.random() < 0.4:
                try_add(Edge(O, rng.choice(decoys), 100 * rng.randint(3, 30)))
        elif kind == "near_target":
            # an entity owned by the last intermediary of a path but not the target
            mid = paths[0][-2]
            Z = node()
            if not try_add(Edge(mid, Z, sample_stake(rng, used)), "near_target"):
                del ent[Z]
        elif kind == "target_sub":
            Z = node()
            if not try_add(Edge(T, Z, sample_stake(rng, used)), "target_sub"):
                del ent[Z]
        elif kind == "cross" and len(decoys) >= 2:
            a, b = rng.sample(decoys, 2)
            try_add(Edge(a, b, sample_stake(rng, used)), None)
    # rewire: move the owner end of one path edge to a decoy reachable from S
    if family == "intermediary":
        moved = next(e for e in edges if e.owner == paths[0][1] and e.owned == T)
    else:
        chain = rng.choice(paths)
        k = rng.randrange(1, len(chain) - 1) if len(chain) > 2 else 1
        a, b = chain[k], chain[k + 1]
        moved = next(e for e in edges if e.owner == a and e.owned == b)
    if family == "intermediary":  # the answer must stay a single intermediary: move to a direct child of S
        direct = [d for d in decoys if any(e.owner == S and e.owned == d for e in edges)]
        new_owner = rng.choice(direct)
    else:
        new_owner = rng.choice(decoys)
    new_edges = [e for e in edges if e is not moved] + [Edge(new_owner, moved.owned, moved.bp)]
    tmpl = f"L{level}-{FAMILY_SHORT[family]}-{'x'.join(map(str, shape))}+" + "+".join(sorted(set(traps)))
    gid = f"g2-L{level}-{FAMILY_SHORT[family]}-{seed}"
    base = Scene(dict(ent), edges, seed=seed, group_id=gid, variant="base", template=tmpl)
    rew = Scene(dict(ent), new_edges, seed=seed, group_id=gid, variant="rewire", template=tmpl)
    if level >= 2:
        sfx = rng.sample(LEGAL_SUFFIX * 2, len(ent))
        jur = {i: rng.choice(JURISDICTIONS) for i in ent}
        for i in ent:
            base.entities[i] = rew.entities[i] = f"{ent[i]} {sfx[int(i[1:]) % len(sfx)]}"
    else:
        jur = {}
    return Group2(family, seed, level, attempt, gid, base, rew, S, T,
                  {"bp": moved.bp, "label": format_stake(moved.bp), "from_owner": moved.owner, "to_owner": new_owner,
                   "owned": moved.owned}, tmpl, sorted(set(traps)), jur)


def check_group2(g: Group2) -> None:
    for sc in (g.base, g.rewire):
        validate_scene(sc)
        if not (9 <= len(sc.entities) <= 16):
            raise InvalidGraph("node_count", str(len(sc.entities)))
        qualify2(sc, g.family, g.source, g.target)
    if g.base.stake_tokens() != g.rewire.stake_tokens():
        raise InvalidTask("pair_tokens_changed")
    if len(set(g.base.edges) ^ set(g.rewire.edges)) != 2:
        raise InvalidTask("pair_not_single_move")
    kb = build_task_key2(g.base, g.family, g.source, g.target, "tmp", "tmp", "base")
    kr = build_task_key2(g.rewire, g.family, g.source, g.target, "tmp", "tmp", "rewire")
    if kb.answer_display == kr.answer_display:
        raise InvalidTask("pair_answer_unchanged")
    if kb.paths == kr.paths:
        raise InvalidTask("pair_proof_unchanged")


ALLOWED_LEN = {"intermediary": {3}, "single_path": {3, 4, 5}, "two_path_total": {3, 4}}


def qualify2(scene, family, s, t):
    """v2 family rules: same solvers and checks as v1, with longer chains allowed per family."""
    from . import tasks

    prim = primary_solve(scene, s, t)
    if scene.edge(s, t) is not None:
        raise InvalidTask("direct_shortcut")
    need = tasks.EXPECTED_PATHS[family]
    if len(prim.paths) != need:
        raise InvalidTask("path_count", f"{len(prim.paths)} != {need}")
    if any(len(p) not in ALLOWED_LEN[family] for p in prim.paths):
        raise InvalidTask("path_length")
    # reuse the v1 independent checks by delegating with a length-agnostic shim
    from .solvers import check_paths, independent_interest, independent_intermediaries, primary_intermediaries

    if independent_path_count(scene, s, t) != len(prim.paths):
        raise InvalidTask("solver_mismatch_count")
    if independent_interest(scene, s, t) != prim.total:
        raise InvalidTask("solver_mismatch_value")
    probs = check_paths(scene, s, t, prim.paths, need)
    if probs:
        raise InvalidTask("path_check", "; ".join(probs))
    if family == "intermediary":
        a, b = primary_intermediaries(scene, s, t), independent_intermediaries(scene, s, t)
        if a != b or len(b) != 1:
            raise InvalidTask("intermediary_not_unique")
    return prim


def build_task_key2(scene, family, s, t, item_id, partition, variant):
    """Task key for v2: identical record shape; path-length rule from qualify2."""
    from .tasks import build_task_key

    return build_task_key(scene, family, s, t, item_id=item_id, partition=partition, variant=variant,
                          qualifier=qualify2)


def generate2(family: str, seed: int, level: int, max_attempts: int = MAX_ATTEMPTS2):
    rejections = []
    for attempt in range(max_attempts):
        try:
            g = _sample(family, seed, level, attempt)
            check_group2(g)
        except (InvalidGraph, InvalidTask, StopIteration, ValueError) as exc:
            rejections.append({"attempt": attempt, "stage": "semantic",
                               "reason": getattr(exc, "reason", type(exc).__name__)})
            continue
        g.rejections = list(rejections)
        yield g
        rejections = []
