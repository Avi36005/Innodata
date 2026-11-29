from ownership_factory import grader_sweep


def test_real_grader_has_no_surprises_on_sample():
    assert grader_sweep.run(max_per_set=15)["surprises"] == 0


def test_sweep_catches_planted_grader_bugs():
    res = grader_sweep.self_check(per_set=15)
    assert all(v["caught"] for k, v in res.items() if k != "real_grader")
    assert res["real_grader"]["surprises"] == 0
