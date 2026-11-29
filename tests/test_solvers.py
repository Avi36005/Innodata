"""Stage 2 gates: worked examples, faults caught by independent checks, determinism, rounding."""

from fractions import Fraction

import pytest

from ownership_factory import examples as ex
from ownership_factory.generator import generate_semantic
from ownership_factory.schema import (Edge, InvalidGraph, Scene, percent_display, round_half_up, validate_scene)
from ownership_factory.solvers import (independent_interest, independent_intermediaries, independent_path_count,
                                       primary_solve, verify_claim)
from ownership_factory.tasks import InvalidTask, build_task_key, qualify


def key(scene, fam):
    return build_task_key(scene, fam, "nova", "target", item_id="t", partition="dev", variant=scene.variant)


def test_example_a_pair():
    assert key(ex.example_a(), "single_path").answer_display == "18.00%"
    assert key(ex.example_a(), "single_path").paths == [["Nova", "Elm", "Target"]]
    assert key(ex.example_a_rewire(), "single_path").answer_display == "6.00%"
    assert key(ex.example_a_rewire(), "single_path").paths == [["Nova", "Kite", "Target"]]
    assert key(ex.example_a(), "intermediary").answer_display == "Elm"
    assert key(ex.example_a_rewire(), "intermediary").answer_display == "Kite"


def test_example_b_pair_and_c():
    kb = key(ex.example_b(), "two_path_total")
    assert kb.answer_display == "20.00%"
    assert [c["display"] for c in kb.contributions] == ["18.00%", "2.00%"]
    assert key(ex.example_b_with_lark(), "two_path_total").answer_display == "20.00%"
    kr = key(ex.example_b_rewire(), "two_path_total")
    assert kr.answer_display == "14.00%"
    assert sorted(kr.paths) == [["Nova", "Kite", "Target"], ["Nova", "Lark", "Target"]]


# ---- deliberate faults: each must be caught by the independent checks -------------------------

def _claim(scene, fam, paths_names, total):
    ids = [[scene.id_of(n) for n in p] for p in paths_names]
    from ownership_factory.tasks import EXPECTED_PATHS

    return verify_claim(scene, "nova", "target", ids, total, EXPECTED_PATHS[fam])


def test_fault_edge_direction_caught():
    # A solver that reads arrows backwards claims the path Target<-Elm<-Nova reversed.
    sc = ex.example_a()
    assert _claim(sc, "single_path", [["Target", "Elm", "Nova"]], Fraction(18, 100))


def test_fault_missing_second_path_caught():
    sc = ex.example_b()
    assert _claim(sc, "two_path_total", [["Nova", "Elm", "Target"]], Fraction(18, 100))


def test_fault_double_counting_caught():
    sc = ex.example_b()
    prim = primary_solve(sc, "nova", "target")
    assert _claim(sc, "two_path_total", [["Nova", "Elm", "Target"], ["Nova", "Kite", "Target"]], prim.total * 2)
    assert _claim(sc, "two_path_total", [["Nova", "Elm", "Target"], ["Nova", "Elm", "Target"]], prim.total)


def test_fault_early_rounding_caught():
    # 12.5% x 33% = 4.125% and 37.5% x 15% = 5.625%: exact total 9.75%; rounding each first gives 9.76%.
    sc = Scene({"s": "Aster", "a": "Birch", "b": "Cedar", "t": "Dune"},
               [Edge("s", "a", 1250), Edge("a", "t", 3300), Edge("s", "b", 3750), Edge("b", "t", 1500)])
    prim = primary_solve(sc, "s", "t")
    assert prim.total_percent == Fraction(975, 100)
    early = sum(Fraction(round_half_up(c * 100, 2)) for c in prim.contributions) / 100
    assert percent_display(early * 100) == "9.76%"
    assert verify_claim(sc, "s", "t", prim.paths, early, 2)
    assert not verify_claim(sc, "s", "t", prim.paths, prim.total, 2)


def test_halfway_rounding_is_half_up():
    assert str(round_half_up(Fraction(4125, 1000))) == "4.13"
    assert str(round_half_up(Fraction(4124, 1000))) == "4.12"
    assert str(round_half_up(Fraction(5, 1000))) == "0.01"
    assert percent_display(Fraction(18)) == "18.00%"


def test_units_are_percentage_points():
    sc = ex.example_a()
    k = key(sc, "single_path")
    assert k.answer_exact == "18/1"  # 18 percentage points, never 0.18


# ---- graph contract ---------------------------------------------------------------------------

@pytest.mark.parametrize("edges,reason", [
    ([Edge("a", "a", 100)], "self_loop"),
    ([Edge("a", "b", 100), Edge("a", "b", 200)], "repeated_edge"),
    ([Edge("a", "b", 100), Edge("b", "a", 100)], "cycle"),
    ([Edge("a", "z", 100)], "missing_entity"),
    ([Edge("a", "b", 6000), Edge("c", "b", 5000)], "incoming_over_100"),
    ([Edge("a", "b", 0)], "bad_stake"),
])
def test_invalid_graphs_rejected(edges, reason):
    sc = Scene({"a": "Aster", "b": "Birch", "c": "Cedar"}, [])
    sc.edges = edges
    with pytest.raises(InvalidGraph) as e:
        validate_scene(sc)
    assert e.value.reason == reason


def test_duplicate_display_name_rejected():
    with pytest.raises(InvalidGraph):
        validate_scene(Scene({"a": "Aster", "b": "aster"}, [Edge("a", "b", 100)]))


def test_disconnected_target_excluded():
    sc = Scene({"nova": "Nova", "elm": "Elm", "target": "Target"}, [Edge("nova", "elm", 5000)])
    with pytest.raises(InvalidTask) as e:
        qualify(sc, "single_path", "nova", "target")
    assert e.value.reason == "disconnected_target"
    assert independent_interest(sc, "nova", "target") == 0


def test_direct_shortcut_rejected():
    sc = Scene({"nova": "Nova", "elm": "Elm", "target": "Target"},
               [Edge("nova", "elm", 5000), Edge("elm", "target", 5000), Edge("nova", "target", 1000)])
    with pytest.raises(InvalidTask):
        qualify(sc, "single_path", "nova", "target")


# ---- generator: determinism and solver agreement on unlisted seeds ------------------------------

@pytest.mark.parametrize("family", ["intermediary", "single_path", "two_path_total"])
def test_generation_is_deterministic(family):
    a = next(generate_semantic(family, 987654))
    b = next(generate_semantic(family, 987654))
    assert a.base.semantic_hash() == b.base.semantic_hash()
    assert a.rewire.semantic_hash() == b.rewire.semantic_hash()


@pytest.mark.parametrize("family", ["intermediary", "single_path", "two_path_total"])
def test_solvers_agree_on_fresh_seeds(family):
    for seed in range(500, 540):
        g = next(generate_semantic(family, seed))
        for sc in (g.base, g.rewire):
            prim = primary_solve(sc, g.source, g.target)
            assert prim.total == independent_interest(sc, g.source, g.target)
            assert len(prim.paths) == independent_path_count(sc, g.source, g.target)
            if family == "intermediary":
                assert [p[1] for p in prim.paths] == independent_intermediaries(sc, g.source, g.target)


def test_rewire_preserves_tokens_and_changes_answer():
    for fam in ("intermediary", "single_path", "two_path_total"):
        for seed in range(20):
            g = next(generate_semantic(fam, seed))
            assert g.base.stake_tokens() == g.rewire.stake_tokens()
            assert sorted(g.base.entities.values()) == sorted(g.rewire.entities.values())
            kb = build_task_key(g.base, fam, g.source, g.target, item_id="x", partition="p", variant="base")
            kr = build_task_key(g.rewire, fam, g.source, g.target, item_id="x", partition="p", variant="rewire")
            assert kb.answer_display != kr.answer_display
            assert kb.question == kr.question
