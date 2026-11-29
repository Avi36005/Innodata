"""Hand-checked worked examples A, B, C (development / judge education only).

These graphs and their twins are excluded from held-out evaluation. Their expected answers in
the comments were calculated by hand; tests assert the solvers reproduce them.
"""

from __future__ import annotations

from .schema import Edge, Scene

ENT = {"nova": "Nova", "elm": "Elm", "kite": "Kite", "cove": "Cove", "target": "Target"}


def example_a() -> Scene:
    # Nova->Elm 60%, Nova->Kite 20%, Elm->Target 30%, Kite->Cove 10%. Nova in Target: 60%*30% = 18.00%
    return Scene(dict(ENT), [Edge("nova", "elm", 6000), Edge("nova", "kite", 2000), Edge("elm", "target", 3000),
                             Edge("kite", "cove", 1000)], group_id="worked-A", variant="base", template="worked")


def example_a_rewire() -> Scene:
    # Source of the 30% arrow moves from Elm to Kite: 20%*30% = 6.00%, path Nova->Kite->Target
    return Scene(dict(ENT), [Edge("nova", "elm", 6000), Edge("nova", "kite", 2000), Edge("kite", "target", 3000),
                             Edge("kite", "cove", 1000)], group_id="worked-A", variant="rewire", template="worked")


ENT_B = {"nova": "Nova", "elm": "Elm", "kite": "Kite", "target": "Target"}


def example_b() -> Scene:
    # Two paths: 60%*30% = 18% and 20%*10% = 2% -> 20.00%
    return Scene(dict(ENT_B), [Edge("nova", "elm", 6000), Edge("nova", "kite", 2000), Edge("elm", "target", 3000),
                               Edge("kite", "target", 1000)], group_id="worked-B", variant="base", template="worked")


ENT_B_LARK = {**ENT_B, "lark": "Lark"}


def example_b_with_lark() -> Scene:
    # Same as B plus a distractor Nova->Lark 40%; still 20.00%
    return Scene(dict(ENT_B_LARK), [Edge("nova", "elm", 6000), Edge("nova", "kite", 2000),
                                    Edge("nova", "lark", 4000), Edge("elm", "target", 3000),
                                    Edge("kite", "target", 1000)], group_id="worked-B", variant="base",
                 template="worked")


def example_b_rewire() -> Scene:
    # 30% edge source moves Elm -> Lark: 40%*30% = 12% plus 20%*10% = 2% -> 14.00%
    return Scene(dict(ENT_B_LARK), [Edge("nova", "elm", 6000), Edge("nova", "kite", 2000),
                                    Edge("nova", "lark", 4000), Edge("lark", "target", 3000),
                                    Edge("kite", "target", 1000)], group_id="worked-B", variant="rewire",
                 template="worked")


# Example C reuses example_b's graph with a different layout (positions of Elm and Kite swapped).
WORKED = {
    "A": {"family_value": "single_path", "family_name": "intermediary", "source": "nova", "target": "target"},
    "B": {"family": "two_path_total", "source": "nova", "target": "target"},
}
