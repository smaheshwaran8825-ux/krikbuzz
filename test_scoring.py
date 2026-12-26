from scoring import apply, bucket_of, new_state, snapshot


def ball(runs=0, extra=None, wicket=False):
    return {"innings": 1, "batter": "A", "bowler": "B", "runs": runs, "extra": extra, "wicket": wicket}


def test_wide_is_not_a_legal_ball():
    s = new_state(1)
    apply(s, ball(1, "wd"))
    assert (s["runs"], snapshot(s)["overs"]) == (1, "0.0")


def test_over_ends_after_six_legal_balls():
    s = new_state(1)
    results = [apply(s, ball(2)) for _ in range(6)]
    assert results[-1] == {"runs": 12} and results[:5] == [None] * 5
    assert bucket_of(12) == "11+" and snapshot(s)["run_rate"] == 12