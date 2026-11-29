"""Mistake map: the exact wrong answer each common error produces for an item.

Used only to *explain* wrong answers after scoring (never to grade, never shown to a model). A wrong
answer is attributed to every mistake whose predicted answer it equals; if none matches it is
"unexplained". Several mistakes can predict the same value (reported as ambiguous attribution).
"""

from __future__ import annotations

from fractions import Fraction

from .schema import BP_PER_UNIT, Scene, percent_display, round_half_up
from .solvers import primary_solve


def _paths(edges, s, t):
    out = {}
    for a, b, bp in edges:
        out.setdefault(a, []).append((b, Fraction(bp, BP_PER_UNIT)))
    res = []

    def dfs(n, path, prod):
        if n == t:
            res.append((list(path), prod))
            return
        for m, w in out.get(n, []):
            if m not in path:
                path.append(m)
                dfs(m, path, prod * w)
                path.pop()

    dfs(s, [s], Fraction(1))
    return res


def mistake_answers(scene: Scene, family: str, s: str, t: str) -> dict:
    """{mistake_name: display answer} for this item (excluding the correct answer itself)."""
    E = [(e.owner, e.owned, e.bp) for e in scene.edges]
    st = {(e.owner, e.owned): Fraction(e.bp, BP_PER_UNIT) for e in scene.edges}
    prim = primary_solve(scene, s, t)
    correct = percent_display(prim.total_percent) if family != "intermediary" else scene.name(prim.paths[0][1])
    m: dict = {}
    if family == "intermediary":
        mid = prim.paths[0][1]
        for a, b, _ in E:
            if a == s and b != mid:
                m.setdefault("other_child_of_source", scene.name(b))
            if b == t and a != mid:
                m.setdefault("other_owner_of_target", scene.name(a))
        rev = _paths([(b, a, bp) for a, b, bp in E], s, t)
        if rev and len(rev[0][0]) == 3:
            m["reverse_reading"] = scene.name(rev[0][0][1])
        return {k: v for k, v in m.items() if v != correct}

    contribs = [c * 100 for c in prim.contributions]
    if len(contribs) > 1:
        m["largest_path_only"] = percent_display(max(contribs))
        m["smallest_path_only"] = percent_display(min(contribs))
    m["added_not_multiplied"] = percent_display(sum(sum(st[(a, b)] for a, b in zip(p, p[1:])) * 100 for p in prim.paths))
    m["first_stake_only"] = percent_display(sum(st[(p[0], p[1])] for p in prim.paths) * 100)
    m["last_stake_only"] = percent_display(sum(st[(p[-2], p[-1])] for p in prim.paths) * 100)
    early = sum(Fraction(round_half_up(c, 2)) for c in contribs)
    m["premature_rounding"] = percent_display(early)
    trunc = sum(Fraction(int(c * 100), 100) for c in contribs)
    m["truncated_not_rounded"] = percent_display(trunc)
    rev = _paths([(b, a, bp) for a, b, bp in E], s, t)
    if rev:
        m["reverse_reading"] = percent_display(sum(p for _, p in rev) * 100)
    # reverse trap: S -> Y <- T read as S -> Y -> T
    trap = [st[(s, y)] * st[(t, y)] for (a, y) in st if a == s and (t, y) in st]
    if trap:
        m["reverse_trap_path"] = percent_display((prim.total + sum(trap)) * 100)
        m["reverse_trap_only"] = percent_display(sum(trap) * 100)
    # an upstream owner P of S multiplied in
    ups = [st[(p, s)] for (p, b) in st if b == s]
    if ups:
        m["included_upstream_owner"] = percent_display(prim.total * ups[0] * 100)
    # all paths of any direction-agnostic two-step neighbour (target co-owner confusion)
    return {k: v for k, v in m.items() if v != correct}


def attribute(answer_norm: str | None, mistakes: dict) -> list:
    if not answer_norm:
        return []
    a = answer_norm.strip().casefold()
    return sorted(k for k, v in mistakes.items() if v.strip().casefold() == a)


__all__ = ["mistake_answers", "attribute", "round_half_up"]
