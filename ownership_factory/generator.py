"""Seeded semantic generator: base graph + answer-changing rewire for each family.

No hand-authored answers live here: every answer comes from the solvers in tasks.qualify().
A seed deterministically drives a bounded sequence of attempts; the first attempt that passes
every check is used, and every rejection reason is logged.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, field

from .schema import Edge, InvalidGraph, Scene, format_stake, validate_scene
from .tasks import InvalidTask, qualify
from .versions import GENERATOR_VERSION

NAME_POOL = [
    "Aster", "Birch", "Cedar", "Dune", "Ember", "Flint", "Grove", "Haven", "Iris", "Juno", "Kestrel", "Larch",
    "Moss", "Nimbus", "Opal", "Pike", "Quill", "Rowan", "Sable", "Thorn", "Umber", "Vale", "Wren", "Yarrow",
    "Zephyr", "Alder", "Brook", "Corvo", "Delta", "Fable", "Garnet", "Heron", "Indigo", "Jasper", "Kelp", "Lumen",
    "Maple", "Nettle", "Orchid", "Pebble", "Quartz", "Ridge", "Sorrel", "Tansy", "Ulmo", "Vesper", "Willow",
]
# Names used by the worked examples are excluded from generated graphs.
RESERVED = {"Nova", "Elm", "Kite", "Cove", "Lark", "Target"}
assert not RESERVED & set(NAME_POOL)
assert len({n.casefold() for n in NAME_POOL}) == len(NAME_POOL)

FAMILY_SHORT = {"intermediary": "int", "single_path": "one", "two_path_total": "two"}
MAX_ATTEMPTS = 40

ADDONS = {
    "intermediary": ["sib_tail", "mid_tail", "co_owner_target", "co_owner_mid", "extra_sibling", "co_owner_sib"],
    "single_path": ["sib_tail", "mid_tail", "co_owner_target", "co_owner_mid", "extra_sibling", "co_owner_sib"],
    "two_path_total": ["sib_tail", "mid_tail", "co_owner_target", "co_owner_mid", "co_owner_sib"],
}


@dataclass
class SemanticGroup:
    family: str
    seed: int
    attempt: int
    group_id: str
    base: Scene
    rewire: Scene
    source: str
    target: str
    moved_edge: dict  # {"bp":..., "label":..., "from_owner": id, "to_owner": id, "owned": id}
    template: str
    rejections: list = field(default_factory=list)


def sample_stake(rng: random.Random, used: set) -> int:
    for _ in range(200):
        r = rng.random()
        if r < 0.6:
            bp = 500 * rng.randint(2, 18)  # 10%..90% in 5% steps
        elif r < 0.85:
            bp = 100 * rng.randint(6, 89)  # any whole percent
        else:
            bp = 50 * rng.choice([25, 35, 45, 75, 125, 175])  # 12.5%, 17.5%, 22.5%, 37.5%, 62.5%, 87.5%
        if format_stake(bp) not in used:
            used.add(format_stake(bp))
            return bp
    raise RuntimeError("could not sample a distinct stake")


def _sample_once(family: str, seed: int, attempt: int) -> SemanticGroup:
    rng = random.Random(f"{GENERATOR_VERSION}|{family}|{seed}|{attempt}")
    names = rng.sample(NAME_POOL, 8)
    used: set = set()
    ent = {}
    edges = []

    def node(role):
        nid = f"n{len(ent)}"
        ent[nid] = names[len(ent)]
        return nid

    S, T = node("S"), node("T")
    if family in ("intermediary", "single_path"):
        X = node("X")
        D = node("D")  # sibling owned by S; the rewire target
        edges += [Edge(S, X, sample_stake(rng, used)), Edge(X, T, sample_stake(rng, used)),
                  Edge(S, D, sample_stake(rng, used))]
        mids, move_from = [X], X
    else:
        X1, X2 = node("X"), node("X")
        D = node("D")
        edges += [Edge(S, X1, sample_stake(rng, used)), Edge(X1, T, sample_stake(rng, used)),
                  Edge(S, X2, sample_stake(rng, used)), Edge(X2, T, sample_stake(rng, used)),
                  Edge(S, D, sample_stake(rng, used))]
        mids = [X1, X2]
        move_from = rng.choice(mids)

    chosen = sorted(a for a in ADDONS[family] if rng.random() < 0.45)
    rng.shuffle(chosen)
    applied = []
    O = None
    for a in chosen:
        if len(ent) >= 8:
            break
        if a == "sib_tail":
            E = node("E")
            edges.append(Edge(D, E, sample_stake(rng, used)))
        elif a == "mid_tail":
            F = node("F")
            edges.append(Edge(rng.choice(mids), F, sample_stake(rng, used)))
        elif a in ("co_owner_target", "co_owner_mid", "co_owner_sib"):
            if O is None:
                O = node("O")
            dest = {"co_owner_target": T, "co_owner_mid": rng.choice(mids), "co_owner_sib": D}[a]
            edges.append(Edge(O, dest, sample_stake(rng, used)))
        elif a == "extra_sibling":
            D2 = node("D2")
            edges.append(Edge(S, D2, sample_stake(rng, used)))
        applied.append(a)
    template = f"{FAMILY_SHORT[family]}-core+" + "+".join(sorted(applied)) if applied else f"{FAMILY_SHORT[family]}-core"

    group_id = f"g-{FAMILY_SHORT[family]}-{seed}"
    base = Scene(ent, edges, seed=seed, group_id=group_id, variant="base", template=template)
    # Rewire: re-attach the owner end of the final-hop arrow move_from->T to the sibling D.
    moved = next(e for e in base.edges if e.owner == move_from and e.owned == T)
    new_edges = [e for e in base.edges if e is not moved] + [Edge(D, T, moved.bp)]
    rewire = Scene(dict(ent), new_edges, seed=seed, group_id=group_id, variant="rewire", template=template)
    return SemanticGroup(family=family, seed=seed, attempt=attempt, group_id=group_id, base=base, rewire=rewire,
                         source=S, target=T, template=template,
                         moved_edge={"bp": moved.bp, "label": format_stake(moved.bp), "from_owner": move_from,
                                     "to_owner": D, "owned": T})


def check_group(g: SemanticGroup) -> None:
    """Validate both members from scratch and the pair contract. Raises InvalidGraph/InvalidTask."""
    from .tasks import build_task_key

    for sc in (g.base, g.rewire):
        validate_scene(sc)
        if not (4 <= len(sc.entities) <= 8):
            raise InvalidGraph("node_count", str(len(sc.entities)))
        qualify(sc, g.family, g.source, g.target)
    if sorted(g.base.entities.values()) != sorted(g.rewire.entities.values()):
        raise InvalidTask("pair_names_changed")
    if g.base.stake_tokens() != g.rewire.stake_tokens():
        raise InvalidTask("pair_tokens_changed")
    diff = set(g.base.edges) ^ set(g.rewire.edges)
    if len(diff) != 2:
        raise InvalidTask("pair_not_single_move", str(len(diff)))
    kb = build_task_key(g.base, g.family, g.source, g.target, item_id="tmp", partition="tmp", variant="base")
    kr = build_task_key(g.rewire, g.family, g.source, g.target, item_id="tmp", partition="tmp", variant="rewire")
    if kb.answer_display == kr.answer_display:
        raise InvalidTask("pair_answer_unchanged", kb.answer_display)
    if kb.paths == kr.paths:
        raise InvalidTask("pair_proof_unchanged")


def generate_semantic(family: str, seed: int, start_attempt: int = 0, max_attempts: int = MAX_ATTEMPTS):
    """Yield candidate semantic groups that pass all semantic checks, in attempt order.

    The caller (factory.build_group) may still reject a candidate for layout/render reasons and ask
    for the next one. Rejections are recorded on the yielded object.
    """
    rejections = []
    for attempt in range(start_attempt, max_attempts):
        try:
            g = _sample_once(family, seed, attempt)
            check_group(g)
        except (InvalidGraph, InvalidTask) as exc:
            rejections.append({"attempt": attempt, "stage": "semantic", "reason": exc.reason, "detail": exc.detail})
            continue
        g.rejections = list(rejections)
        yield g
        rejections = []
    return
