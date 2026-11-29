"""Task families: question wording, family qualification and the private answer key."""

from __future__ import annotations

from fractions import Fraction

from .schema import Scene, TaskKey, fraction_str, percent_display, sha256_json
from .solvers import (
    check_paths,
    independent_interest,
    independent_intermediaries,
    independent_path_count,
    primary_intermediaries,
    primary_solve,
)

QUESTION_TEMPLATES = {
    "intermediary": "Through which company does {S} own part of {T}? Give the supporting path.",
    "single_path": "What percentage of {T} does {S} own through the chain shown? Give the supporting path.",
    "two_path_total": "What is {S}'s total percentage interest in {T}, adding every path shown? "
                      "Give the supporting paths.",
}
EXPECTED_PATHS = {"intermediary": 1, "single_path": 1, "two_path_total": 2}


class InvalidTask(ValueError):
    def __init__(self, reason: str, detail: str = ""):
        super().__init__(f"{reason}: {detail}" if detail else reason)
        self.reason = reason
        self.detail = detail


def question_for(family: str, scene: Scene, source: str, target: str) -> str:
    return QUESTION_TEMPLATES[family].format(S=scene.name(source), T=scene.name(target))


def qualify(scene: Scene, family: str, source: str, target: str):
    """Check the scene answers `family` unambiguously; both solvers must agree. Returns PrimaryResult."""
    if source == target or source not in scene.entities or target not in scene.entities:
        raise InvalidTask("bad_query")
    if scene.edge(source, target) is not None:
        raise InvalidTask("direct_shortcut")
    prim = primary_solve(scene, source, target)
    need = EXPECTED_PATHS[family]
    if len(prim.paths) == 0:
        raise InvalidTask("disconnected_target")
    if len(prim.paths) != need:
        raise InvalidTask("path_count", f"{len(prim.paths)} != {need}")
    if any(len(p) != 3 for p in prim.paths):
        raise InvalidTask("path_length", "MVP families use two-edge paths only")
    # independent checks
    if independent_path_count(scene, source, target) != len(prim.paths):
        raise InvalidTask("solver_mismatch_count")
    if independent_interest(scene, source, target) != prim.total:
        raise InvalidTask("solver_mismatch_value")
    problems = check_paths(scene, source, target, prim.paths, need)
    if problems:
        raise InvalidTask("path_check", "; ".join(problems))
    if family == "intermediary":
        a = primary_intermediaries(scene, source, target)
        b = independent_intermediaries(scene, source, target)
        if a != b or len(b) != 1:
            raise InvalidTask("intermediary_not_unique", f"{a} vs {b}")
    return prim


def topology_signature(scene: Scene, source: str, target: str, rounds: int = 3) -> str:
    """Weisfeiler-Lehman style hash of the unlabeled structure with source/target roles.

    Ignores names and stakes so relabelled or re-weighted copies of a structure share a signature.
    (A WL hash can in principle merge non-isomorphic graphs; at 4-8 nodes this is a coverage
    indicator, not a proof of isomorphism.)
    """
    succ = {i: [] for i in scene.entities}
    pred = {i: [] for i in scene.entities}
    for e in scene.edges:
        succ[e.owner].append(e.owned)
        pred[e.owned].append(e.owner)
    label = {i: ("S" if i == source else "T" if i == target else "o") for i in scene.entities}
    for _ in range(rounds):
        label = {
            i: sha256_json([label[i], sorted(label[j] for j in succ[i]), sorted(label[j] for j in pred[i])])[:16]
            for i in scene.entities
        }
    return sha256_json(sorted(label.values()))[:16]


def build_task_key(scene: Scene, family: str, source: str, target: str, *, item_id: str, partition: str,
                   variant: str, qualifier=None) -> TaskKey:
    prim = (qualifier or qualify)(scene, family, source, target)
    names = [[scene.name(i) for i in p] for p in prim.paths]
    contributions = [
        {"path": n, "exact": fraction_str(c * 100), "display": percent_display(c * 100)}
        for n, c in zip(names, prim.contributions)
    ]
    if family == "intermediary":
        mid = prim.paths[0][1]
        kind, display, exact = "name", scene.name(mid), scene.name(mid)
    else:
        kind = "percent"
        display = percent_display(prim.total_percent)
        exact = fraction_str(Fraction(prim.total_percent))
    q = question_for(family, scene, source, target)
    return TaskKey(
        item_id=item_id,
        group_id=scene.group_id or "",
        partition=partition,
        family=family,
        variant=variant,
        question=q,
        source_id=source,
        target_id=target,
        source_name=scene.name(source),
        target_name=scene.name(target),
        answer_kind=kind,
        answer_display=display,
        answer_exact=exact,
        contributions=contributions,
        paths=names,
        scene_hash=scene.semantic_hash(),
        question_hash=sha256_json(q),
        seed=scene.seed,
        template=scene.template,
        topology_signature=topology_signature(scene, source, target),
    )
