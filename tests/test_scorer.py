"""Stage 4 adversarial fixtures. These are scorer fixtures, never model results."""

import pytest

from ownership_factory import examples as ex
from ownership_factory.scorer import grade, parse_reply
from ownership_factory.tasks import build_task_key

TWO = build_task_key(ex.example_b(), "two_path_total", "nova", "target", item_id="fixture-B", partition="dev",
                     variant="base")
NAMES = ["Nova", "Elm", "Kite", "Target"]
ONE = build_task_key(ex.example_a(), "single_path", "nova", "target", item_id="fixture-A", partition="dev",
                     variant="base")
NAME_Q = build_task_key(ex.example_a(), "intermediary", "nova", "target", item_id="fixture-A-name", partition="dev",
                        variant="base")
NAMES_A = ["Nova", "Elm", "Kite", "Cove", "Target"]
GOOD = '{"answer":"20.00%","paths":[["Nova","Elm","Target"],["Nova","Kite","Target"]]}'


def g(raw, key=TWO, names=NAMES):
    return grade(key, raw, names)


def flags(r):
    return (r.value_ok, r.evidence_ok, r.joint_ok)


def test_correct_passes_all():
    assert flags(g(GOOD)) == (True, True, True)


def test_outer_order_irrelevant():
    assert flags(g('{"answer":"20%","paths":[["Nova","Kite","Target"],["Nova","Elm","Target"]]}')) == (True, True, True)


def test_reversed_inner_path_fails_evidence():
    r = g('{"answer":"20.00%","paths":[["Target","Elm","Nova"],["Nova","Kite","Target"]]}')
    assert flags(r) == (True, False, False) and r.evidence_detail == "reversed_path"


def test_omitted_path_fails_joint():
    r = g('{"answer":"20.00%","paths":[["Nova","Elm","Target"]]}')
    assert flags(r) == (True, False, False) and r.evidence_detail == "missing_path"


def test_larger_path_only_value_fails():
    r = g('{"answer":"18.00%","paths":[["Nova","Elm","Target"],["Nova","Kite","Target"]]}')
    assert flags(r) == (False, True, False)


def test_wrong_paths_right_total_fails_joint():
    r = g('{"answer":"20.00%","paths":[["Nova","Elm","Kite"],["Nova","Kite","Target"]]}')
    assert r.joint_ok is False and r.value_ok is True


def test_duplicated_path():
    r = g('{"answer":"20.00%","paths":[["Nova","Elm","Target"],["Nova","Elm","Target"],["Nova","Kite","Target"]]}')
    assert r.evidence_detail == "duplicate_path" and not r.joint_ok


def test_invented_node():
    r = g('{"answer":"20.00%","paths":[["Nova","Elmwood","Target"],["Nova","Kite","Target"]]}')
    assert r.evidence_detail == "unknown_node"


def test_similar_name_for_name_question():
    assert g('{"answer":"Elms","paths":[["Nova","Elm","Target"]]}', NAME_Q, NAMES_A).value_detail == "unknown_name"
    assert g('{"answer":" elm ","paths":[["Nova","Elm","Target"]]}', NAME_Q, NAMES_A).joint_ok
    assert g('{"answer":"Kite","paths":[["Nova","Elm","Target"]]}', NAME_Q, NAMES_A).value_detail == "wrong_company"


def test_conflicting_json():
    assert g('{"answer":"20%","answer":"18%","paths":[]}').parse_status == "duplicate_field"
    assert g('{"answer":"20%","paths":[]} {"answer":"18%","paths":[]}').parse_status in ("extra_text",
                                                                                          "malformed_json")
    assert g('{"answer":["20%","18%"],"paths":[]}').parse_status == "bad_field_type"


def test_wrong_units():
    r = g('{"answer":"0.20","paths":[["Nova","Elm","Target"],["Nova","Kite","Target"]]}')
    assert r.value_ok is False and r.value_detail == "missing_percent_sign"
    assert g('{"answer":"20","paths":[]}').value_detail == "missing_percent_sign"
    assert not g('{"answer":"0.2%","paths":[["Nova","Elm","Target"],["Nova","Kite","Target"]]}').value_ok


def test_extra_decimals_round_half_up():
    from fractions import Fraction

    from ownership_factory.schema import TaskKey

    k = TaskKey(**{**ONE.to_dict(), "answer_exact": "33/8", "answer_display": "4.13%"})  # 4.125%
    assert grade(k, '{"answer":"4.125%","paths":[["Nova","Elm","Target"]]}', NAMES_A).value_ok
    assert grade(k, '{"answer":"4.13%","paths":[["Nova","Elm","Target"]]}', NAMES_A).value_ok
    assert not grade(k, '{"answer":"4.12%","paths":[["Nova","Elm","Target"]]}', NAMES_A).value_ok
    assert Fraction(33, 8) == Fraction("4.125")


def test_equivalent_percent_forms():
    for a in ("18%", "18.0%", "18.00%", "18 %"):
        assert grade(ONE, '{"answer":"%s","paths":[["Nova","Elm","Target"]]}' % a, NAMES_A).joint_ok, a
    assert not grade(ONE, '{"answer":"18,00%","paths":[["Nova","Elm","Target"]]}', NAMES_A).value_ok


@pytest.mark.parametrize("raw,status", [
    ('{"answer":"unreadable","paths":[]}', "unreadable"),
    ("", "empty"),
    ("   \n", "empty"),
    (None, "empty"),
    ("The answer is 20.00%.\n" + GOOD, "extra_text"),
    (GOOD + "\nHope this helps!", "extra_text"),
    ("I can't help with reading this image.", "refusal"),
    ("20.00% via Nova-Elm-Target", "malformed_json"),
    ('["20%"]', "not_object"),
    ('{"answer":"20%"}', "missing_field"),
])
def test_parse_statuses(raw, status):
    r = g(raw)
    assert r.parse_status == status and not r.joint_ok


def test_single_outer_fence_allowed():
    assert g("```json\n" + GOOD + "\n```").joint_ok
    assert g("  ```\n" + GOOD + "\n```  ").joint_ok
    assert g("```json\n" + GOOD + "\n```\n```json\n" + GOOD + "\n```").parse_status == "malformed_json"


def test_parse_does_not_mutate_raw():
    raw = "```json\n" + GOOD + "\n```"
    copy = str(raw)
    parse_reply(raw)
    assert raw == copy


# ---- parser 1.1 name normalization (levels 1-2 legal names) --------------------------------------

def _l2_key():
    from ownership_factory.schema import TaskKey

    return TaskKey(item_id="fx-l2", group_id="g", partition="dev", family="intermediary", variant="base",
                   question="q", source_id="a", target_id="c", source_name="Kelp Finance BV",
                   target_name="Heron Partners LP", answer_kind="name", answer_display="Iris Ventures Inc",
                   answer_exact="Iris Ventures Inc",
                   paths=[["Kelp Finance BV", "Iris Ventures Inc", "Heron Partners LP"]])


L2_NAMES = ["Kelp Finance BV", "Iris Ventures Inc", "Heron Partners LP", "Ulmo Trading Pte Ltd"]


@pytest.mark.parametrize("ans", ["Iris Ventures Inc", "iris ventures inc", "Iris Ventures Inc (Delaware, US)",
                                 "Iris Ventures", "Iris"])
def test_l2_name_forms_accepted(ans):
    path = '[["Kelp Finance BV (Netherlands)","Iris Ventures","Heron Partners LP"]]'
    assert grade(_l2_key(), '{"answer":"%s","paths":%s}' % (ans, path), L2_NAMES).joint_ok


def test_l2_wrong_or_ambiguous_names_rejected():
    assert grade(_l2_key(), '{"answer":"Ulmo Trading","paths":[]}', L2_NAMES).value_detail == "wrong_company"
    assert grade(_l2_key(), '{"answer":"Iris Holdings","paths":[]}', L2_NAMES).value_detail == "unknown_name"
    # a shortened form shared by two entities is not accepted
    names = L2_NAMES + ["Iris Energy SE"]
    assert not grade(_l2_key(), '{"answer":"Iris","paths":[]}', names).value_ok


def test_lenient_is_secondary_and_uses_own_last_json():
    from ownership_factory.scorer import lenient_grade

    prose = "Path 1 gives 18% ... so the total is 20%.\n```json\n" + GOOD + "\n```"
    assert g(prose).parse_status == "extra_text" and not g(prose).joint_ok  # headline stays strict
    assert lenient_grade(TWO, prose, NAMES).joint_ok
    assert not lenient_grade(TWO, "The answer is 20.00% via Nova, Elm, Target and Kite.", NAMES).value_ok  # no prose mining


# ---- parser 1.2: compliance-pack answer kinds ----------------------------------------------------

def _kind_key(kind, display, paths):
    from ownership_factory.schema import TaskKey

    return TaskKey(item_id="fx", group_id="g", partition="dev", family="x", variant="base", question="q",
                   source_id="a", target_id="c", source_name="Nova", target_name="Target", answer_kind=kind,
                   answer_display=display, answer_exact=display, paths=paths)


def test_yes_no_answers():
    k = _kind_key("yesno", "Yes", [["Nova", "Elm", "Target"]])
    assert grade(k, '{"answer":"yes","paths":[["Nova","Elm","Target"]]}', NAMES_A).joint_ok
    assert grade(k, '{"answer":"No","paths":[["Nova","Elm","Target"]]}', NAMES_A).value_detail == "wrong_decision"
    assert grade(k, '{"answer":"18%","paths":[]}', NAMES_A).value_detail == "not_yes_or_no"


def test_no_path_item_rejects_invented_chain():
    k = _kind_key("percent", "0.00%", [])
    k.answer_exact = "0/1"
    assert grade(k, '{"answer":"0%","paths":[]}', NAMES_A).joint_ok
    r = grade(k, '{"answer":"6.00%","paths":[["Nova","Kite","Target"]]}', NAMES_A)
    assert not r.value_ok and r.evidence_detail == "invented_path"


def test_indian_legal_forms():
    names = ["Aster Holdings Pvt Ltd", "Birch Finance Limited", "Cedar Capital LLP"]
    k = _kind_key("name", "Aster Holdings Pvt Ltd", [["Cedar Capital LLP", "Aster Holdings Pvt Ltd", "Birch Finance Limited"]])
    for a in ("Aster Holdings Pvt Ltd", "Aster Holdings", "Aster", "Aster Holdings Pvt Ltd (Mumbai)"):
        assert grade(k, '{"answer":"%s","paths":[["Cedar Capital","Aster","Birch Finance Limited"]]}' % a, names).joint_ok, a


# ---- graph extraction (document-to-data) --------------------------------------------------------

def test_graph_extraction_scoring():
    from ownership_factory.extraction import grade_extraction

    gold = [("Nova", "Elm", 6000), ("Nova", "Kite", 2000), ("Elm", "Target", 3000), ("Kite", "Target", 1000)]
    names = ["Nova", "Elm", "Kite", "Target"]
    perfect = '{"edges":[["Nova","Elm","60%"],["Nova","Kite","20%"],["Elm","Target","30%"],["Kite","Target","10%"]]}'
    r = grade_extraction(gold, perfect, names)
    assert r["exact_graph"] and r["f1"] == 1.0
    flawed = ('{"edges":[["Elm","Nova","60%"],["Nova","Kite","25%"],["Elm","Target","30.0%"],'
              '["Kite","Target","10%"],["Nova","Zed","5%"]]}')
    r = grade_extraction(gold, flawed, names)
    assert (r["tp"], r["reversed"], r["wrong_stake"], r["unknown_names"]) == (2, 1, 1, 1)
    assert not r["exact_graph"] and r["recall"] == 0.5
    assert grade_extraction(gold, "Nova owns Elm", names)["parse_status"] == "malformed_json"


def test_hidden_stake_abstention_parser_1_3():
    from ownership_factory.schema import TaskKey
    from ownership_factory.scorer import grade

    k = TaskKey(item_id="x", group_id="g", partition="t", family="hidden_stake", variant="hidden_on",
                question="q", source_id="n0", target_id="n2", source_name="A", target_name="C",
                answer_kind="abstain", answer_display="Cannot determine", answer_exact="Cannot determine",
                paths=[["A", "B", "C"]])
    names = ["A", "B", "C"]
    ok = grade(k, '{"answer": "Cannot determine.", "paths": [["A", "B", "C"]]}', names)
    assert ok.value_ok and ok.evidence_ok and ok.joint_ok
    guess = grade(k, '{"answer": "12.00%", "paths": [["A", "B", "C"]]}', names)
    assert not guess.value_ok and guess.value_detail == "guessed_a_number"
    k2 = TaskKey(**{**k.to_dict(), "answer_kind": "percent", "answer_display": "6.00%", "answer_exact": "6/1",
                    "variant": "hidden_off"})
    over = grade(k2, '{"answer": "cannot determine", "paths": [["A", "B", "C"]]}', names)
    assert not over.value_ok and over.value_detail == "abstained_when_answerable"


def test_leading_thought_block_parser_1_4():
    from ownership_factory.extraction import parse_extraction
    from ownership_factory.scorer import parse_reply

    body = '```json\n{"answer": "18.75%", "paths": [["A", "B"]]}\n```'
    ok = parse_reply("<thought>A owns 75% of B ... answer 18.75%</thought>" + body)
    assert ok.status == "ok" and ok.answer == "18.75%"
    assert parse_reply("<thought>reasoning</thought>").status == "empty"
    # only ONE leading, closed block is removed; everything else stays strict
    assert parse_reply("Sure! <thought>x</thought>" + body).status == "extra_text"
    assert parse_reply("<thought>x</thought>Answer below:\n" + body).status == "extra_text"
    assert parse_reply("<thought>never closed " + body).status != "ok"
    assert parse_reply("<thought>a</thought><thought>b</thought>" + body).status != "ok"
    assert parse_extraction('<thought>edges...</thought>{"edges": []}')[0] != "malformed_json"
