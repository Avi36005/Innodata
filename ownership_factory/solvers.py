"""Two independent truth calculations plus an independent path checker.

primary_*      : enumerate directed paths, multiply exact fractions along each, sum at the end.
independent_*  : propagate interest in topological order (Kahn), count paths by dynamic
                 programming, and find intermediaries by set intersection. It never calls the
                 primary path enumeration and never reuses its contributions.
Both read only the raw versioned scene schema.
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from fractions import Fraction

from .schema import BP_PER_UNIT, Scene

# ---------------------------------------------------------------------------
# Primary solver: path enumeration
# ---------------------------------------------------------------------------


@dataclass
class PrimaryResult:
    paths: list  # list[list[id]] in deterministic order
    contributions: list  # list[Fraction] as fraction of 1, aligned with paths
    total: Fraction  # fraction of 1

    @property
    def total_percent(self) -> Fraction:
        return self.total * 100


def primary_solve(scene: Scene, source: str, target: str) -> PrimaryResult:
    out = defaultdict(list)
    for e in scene.edges:
        out[e.owner].append((e.owned, Fraction(e.bp, BP_PER_UNIT)))
    for k in out:
        out[k].sort()
    paths, contribs = [], []

    def dfs(node, path, prod):
        if node == target:
            paths.append(list(path))
            contribs.append(prod)
            return
        for nxt, w in out.get(node, []):
            if nxt in path:  # graphs are acyclic; defensive
                continue
            path.append(nxt)
            dfs(nxt, path, prod * w)
            path.pop()

    if source != target:
        dfs(source, [source], Fraction(1))
    return PrimaryResult(paths=paths, contributions=contribs, total=sum(contribs, Fraction(0)))


def primary_intermediaries(scene: Scene, source: str, target: str) -> list:
    """Intermediaries according to path enumeration: interior nodes of two-edge paths."""
    res = primary_solve(scene, source, target)
    return sorted({p[1] for p in res.paths if len(p) == 3})


# ---------------------------------------------------------------------------
# Independent solver: topological propagation + DP path count + set intersection
# ---------------------------------------------------------------------------


def _kahn_order(scene: Scene) -> list:
    indeg = {i: 0 for i in scene.entities}
    succ = {i: [] for i in scene.entities}
    for e in scene.edges:
        indeg[e.owned] += 1
        succ[e.owner].append(e.owned)
    queue = deque(sorted(i for i, d in indeg.items() if d == 0))
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in sorted(succ[u]):
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    if len(order) != len(scene.entities):
        raise ValueError("graph has a cycle")
    return order


def independent_interest(scene: Scene, source: str, target: str) -> Fraction:
    """Economic interest of `source` in `target` along displayed paths (fraction of 1)."""
    order = _kahn_order(scene)
    by_owner = defaultdict(list)
    for e in scene.edges:
        by_owner[e.owner].append(e)
    interest = {i: Fraction(0) for i in scene.entities}
    interest[source] = Fraction(1)
    for u in order:
        if interest[u] == 0:
            continue
        for e in by_owner[u]:
            interest[e.owned] += interest[u] * Fraction(e.bp, BP_PER_UNIT)
    return interest[target] if target != source else Fraction(0)


def independent_path_count(scene: Scene, source: str, target: str) -> int:
    order = _kahn_order(scene)
    preds = defaultdict(list)
    for e in scene.edges:
        preds[e.owned].append(e.owner)
    count = {i: 0 for i in scene.entities}
    count[source] = 1
    for v in order:
        if v == source:
            continue
        count[v] = sum(count[u] for u in preds[v])
    return count[target]


def independent_intermediaries(scene: Scene, source: str, target: str) -> list:
    succ_s = {e.owned for e in scene.edges if e.owner == source}
    pred_t = {e.owner for e in scene.edges if e.owned == target}
    return sorted(succ_s & pred_t)


def check_paths(scene: Scene, source: str, target: str, paths_ids: list, expected_count: int) -> list:
    """Independently verify a reference path set. Returns a list of problems (empty = ok)."""
    problems = []
    edges = {(e.owner, e.owned): e.bp for e in scene.edges}
    seen = set()
    total = Fraction(0)
    for p in paths_ids:
        t = tuple(p)
        if t in seen:
            problems.append(f"duplicate path {t}")
        seen.add(t)
        if not p or p[0] != source or p[-1] != target:
            problems.append(f"path {t} does not run source->target")
            continue
        prod = Fraction(1)
        for a, b in zip(p, p[1:]):
            if (a, b) not in edges:
                problems.append(f"path {t} uses a non-edge {a}->{b}")
                break
            prod *= Fraction(edges[(a, b)], BP_PER_UNIT)
        else:
            total += prod
    if len(seen) != expected_count:
        problems.append(f"path set has {len(seen)} paths, expected {expected_count}")
    dp = independent_path_count(scene, source, target)
    if dp != len(seen):
        problems.append(f"DP finds {dp} paths, reference lists {len(seen)}")
    if not problems and total != independent_interest(scene, source, target):
        problems.append("sum of reference path products differs from propagated interest")
    return problems


def verify_claim(scene: Scene, source: str, target: str, paths_ids: list, total: Fraction, expected_count: int) -> list:
    """Independent audit of a claimed (paths, total) answer from any solver. Empty list = agrees."""
    problems = check_paths(scene, source, target, paths_ids, expected_count)
    if total != independent_interest(scene, source, target):
        problems.append("claimed total differs from propagated interest")
    return problems
