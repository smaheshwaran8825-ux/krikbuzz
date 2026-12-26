BUCKETS = ["0-5", "6-10", "11+"]


def bucket_of(runs):
    return BUCKETS[0 if runs <= 5 else 1 if runs <= 10 else 2]


def new_state(game, innings=1, target=None):
    return {"game": game, "innings": innings, "target": target, "runs": 0, "wickets": 0, "legal": 0,
            "over_runs": 0, "in_over": False, "closed": False, "finished": False,
            "striker": 0, "other": 1, "batters": {}, "bowlers": {}}


def advance(s):
    if s["closed"] and s["innings"] == 1:
        s.update(new_state(s["game"], 2, s["runs"] + 1))


def apply(s, b):
    """Apply one delivery. Returns {"runs": n} when it ends an over."""
    if b["innings"] != s["innings"]:
        advance(s)
    extra, runs = b["extra"], b["runs"]
    s["runs"] += runs
    s["over_runs"] += runs
    s["in_over"] = True
    s["batters"].setdefault(b["batter"], 0)
    s["bowlers"].setdefault(b["bowler"], 0)
    if not extra:
        s["legal"] += 1
        s["batters"][b["batter"]] += runs
        if runs % 2:
            s["striker"], s["other"] = s["other"], s["striker"]
    if b["wicket"]:
        s["wickets"] += 1
        s["bowlers"][b["bowler"]] += 1
        s["striker"] = min(s["wickets"] + 1, 10)
    over_done = not extra and s["legal"] % 6 == 0
    s["closed"] = (s["wickets"] == 10 or s["legal"] == 120
                   or bool(s["target"] and s["runs"] >= s["target"]))
    s["finished"] = s["closed"] and s["innings"] == 2
    if not (over_done or s["closed"]):
        return None
    done = {"runs": s["over_runs"]}
    s["over_runs"], s["in_over"] = 0, False
    if over_done:
        s["striker"], s["other"] = s["other"], s["striker"]
    return done


def snapshot(s):
    legal = s["legal"]
    nxt = {"game": s["game"], "innings": s["innings"], "over": legal // 6 + (2 if s["in_over"] else 1)}
    if s["finished"]:
        nxt = {"game": s["game"] + 1, "innings": 1, "over": 1}
    elif s["closed"] or nxt["over"] > 20 and s["innings"] == 1:
        nxt = {"game": s["game"], "innings": 2, "over": 1}
    return {"game": s["game"], "innings": s["innings"], "runs": s["runs"], "wickets": s["wickets"],
            "overs": f"{legal // 6}.{legal % 6}", "run_rate": round(s["runs"] * 6 / legal, 2) if legal else 0,
            "target": s["target"], "next_over": nxt}