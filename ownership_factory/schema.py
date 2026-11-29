"""Scene and task records, canonical serialization, hashing and graph validity.

Stakes are integers in basis points (100 bp = 1 percentage point, 10_000 bp = 100%).
All arithmetic on stakes uses fractions.Fraction; nothing is rounded until display.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction

from .versions import SCHEMA_VERSION

FAMILIES = ("intermediary", "single_path", "two_path_total")
FAMILY_LABELS = {
    "intermediary": "Name the intermediary",
    "single_path": "One-chain percentage",
    "two_path_total": "Two-path total",
}
VARIANTS = ("base", "rewire", "redraw")
BP_PER_UNIT = 10_000  # 100%


class InvalidGraph(ValueError):
    """Raised when a scene violates the graph contract. `reason` is a short machine code."""

    def __init__(self, reason: str, detail: str = ""):
        super().__init__(f"{reason}: {detail}" if detail else reason)
        self.reason = reason
        self.detail = detail


@dataclass(frozen=True, order=True)
class Edge:
    owner: str  # entity id
    owned: str  # entity id
    bp: int  # basis points, 1..10000

    def as_list(self):
        return [self.owner, self.owned, self.bp]


@dataclass
class Scene:
    entities: dict  # id -> display name
    edges: list  # list[Edge]
    seed: int | None = None
    group_id: str | None = None
    variant: str = "base"
    template: str | None = None
    schema_version: str = SCHEMA_VERSION

    def __post_init__(self):
        self.edges = sorted(Edge(*e) if not isinstance(e, Edge) else e for e in self.edges)

    # ---- canonical forms -------------------------------------------------
    def semantic_dict(self) -> dict:
        """What the graph *means*: names and directed weighted edges. No seed, no layout."""
        return {
            "schema_version": self.schema_version,
            "entities": {k: self.entities[k] for k in sorted(self.entities)},
            "edges": [e.as_list() for e in sorted(self.edges)],
        }

    def semantic_hash(self) -> str:
        return sha256_json(self.semantic_dict())

    def to_dict(self) -> dict:
        d = self.semantic_dict()
        d.update(seed=self.seed, group_id=self.group_id, variant=self.variant, template=self.template,
                 semantic_hash=self.semantic_hash())
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "Scene":
        return cls(entities=dict(d["entities"]), edges=[Edge(*e) for e in d["edges"]], seed=d.get("seed"),
                   group_id=d.get("group_id"), variant=d.get("variant", "base"), template=d.get("template"),
                   schema_version=d.get("schema_version", SCHEMA_VERSION))

    # ---- helpers -----------------------------------------------------------
    def name(self, eid: str) -> str:
        return self.entities[eid]

    def id_of(self, name: str) -> str:
        for k, v in self.entities.items():
            if v == name:
                return k
        raise KeyError(name)

    def edge(self, owner: str, owned: str):
        for e in self.edges:
            if e.owner == owner and e.owned == owned:
                return e
        return None

    def stake_tokens(self) -> list:
        return sorted(format_stake(e.bp) for e in self.edges)


def sha256_json(obj) -> str:
    return hashlib.sha256(canonical_json(obj).encode("utf-8")).hexdigest()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def canonical_json(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def format_stake(bp: int) -> str:
    """Edge label text: 3000 -> '30%', 1250 -> '12.5%'. Labels never show more than 2 decimals."""
    q = Decimal(bp) / Decimal(100)
    s = format(q.normalize(), "f")
    return f"{s}%"


def round_half_up(value: Fraction, places: int = 2) -> Decimal:
    """Decimal half-up rounding of a non-negative exact value (named rule: ROUND_HALF_UP)."""
    value = Fraction(value)
    if value < 0:
        raise ValueError("benchmark values are non-negative")
    # Exact integer arithmetic: no float or decimal-context surprises.
    scale = 10 ** places
    scaled = value * scale
    floor = scaled.numerator // scaled.denominator
    if scaled - floor >= Fraction(1, 2):
        floor += 1
    return (Decimal(floor) / Decimal(scale)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def percent_display(percent: Fraction) -> str:
    """Exact percent (e.g. Fraction(18)) -> '18.00%'. Units are percentage points, never fractions of 1."""
    return f"{round_half_up(percent, 2)}%"


def fraction_str(f: Fraction) -> str:
    return f"{f.numerator}/{f.denominator}"


# ---------------------------------------------------------------------------
# Graph validity (shared contract; both solvers read the same raw schema)
# ---------------------------------------------------------------------------

def validate_scene(scene: Scene) -> None:
    ids = list(scene.entities)
    if len(set(ids)) != len(ids):
        raise InvalidGraph("duplicate_id")
    names = [n.strip() for n in scene.entities.values()]
    if any(not n for n in names):
        raise InvalidGraph("empty_name")
    if len({n.casefold() for n in names}) != len(names):
        raise InvalidGraph("duplicate_display_name")
    seen = set()
    incoming = {i: 0 for i in ids}
    for e in scene.edges:
        if e.owner not in scene.entities or e.owned not in scene.entities:
            raise InvalidGraph("missing_entity", f"{e}")
        if e.owner == e.owned:
            raise InvalidGraph("self_loop", e.owner)
        if (e.owner, e.owned) in seen:
            raise InvalidGraph("repeated_edge", f"{e.owner}->{e.owned}")
        seen.add((e.owner, e.owned))
        if not isinstance(e.bp, int) or not (1 <= e.bp <= BP_PER_UNIT):
            raise InvalidGraph("bad_stake", f"{e}")
        incoming[e.owned] += e.bp
    over = [i for i, v in incoming.items() if v > BP_PER_UNIT]
    if over:
        raise InvalidGraph("incoming_over_100", ",".join(sorted(over)))
    # cycle check (DFS colouring)
    adj = {i: [] for i in ids}
    for e in scene.edges:
        adj[e.owner].append(e.owned)
    state = {i: 0 for i in ids}

    def visit(u):
        state[u] = 1
        for v in adj[u]:
            if state[v] == 1:
                raise InvalidGraph("cycle", f"{u}->{v}")
            if state[v] == 0:
                visit(v)
        state[u] = 2

    for i in sorted(ids):
        if state[i] == 0:
            visit(i)


@dataclass
class TaskKey:
    """Private reference for one image + question. Never enters a blind bundle."""

    item_id: str
    group_id: str
    partition: str
    family: str
    variant: str
    question: str
    source_id: str
    target_id: str
    source_name: str
    target_name: str
    answer_kind: str  # "percent" | "name"
    answer_display: str  # "18.00%" or "Elm"
    answer_exact: str  # exact percent fraction "18/1" (percent kind) or the name
    contributions: list = field(default_factory=list)  # [{"path": [...names], "exact": "a/b", "display": "x.xx%"}]
    paths: list = field(default_factory=list)  # [[names]] ordered owner -> target
    scene_hash: str = ""
    image_hash: str = ""
    pixel_hash: str = ""
    question_hash: str = ""
    seed: int | None = None
    template: str | None = None
    topology_signature: str = ""

    def to_dict(self):
        return dict(self.__dict__)

    @classmethod
    def from_dict(cls, d):
        return cls(**d)
