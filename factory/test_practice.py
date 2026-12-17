#!/usr/bin/env python3
"""Harness: OC program practice ran, counted right, gates unmoved."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import practice

n = 0
def ok(cond, name):
    global n; n += 1
    assert cond, name

r = practice.run(write=False); state = json.loads((practice.FAC / "state.json").read_text())
ok(r["finite"] and r["roundsPlanned"] == 4 and not r["infiniteLoop"], "finite")
ok([x["score"] for x in r["rounds"]] == ["13/15", "15/15", "8/8", "4/4"], "scores")
ok(r["totals"] == {"passed": 40, "total": 42}, "totals")
ok(r["locals"]["topics"] == 160 and len(r["locals"]["planets"]) == 16, "locals")
ok(r["locals"]["emptyShelf"] == ["dropworld"], "empty shelf")
ok(r["draft"]["sku"] == "OCF-D664499A" and r["draft"]["score_capped"] == 79, "draft")
ok(r["draft"]["humanRehearsal"] == "not_done" and r["draft"]["rights"] == "UNKNOWN"
   and r["draft"]["buyerReady"] is False, "gates")
ok(len(r["remaining"]) == 2 and all("draft tells buyer" in x for x in r["remaining"]), "honest failures kept")
ok(practice.make_packet(state, "dropworld", "x")[1] == "empty_shelf", "dropworld files nothing")
ok(practice.sort_packet(state, {})["sorted"] == "refused", "malformed refused")
ok(practice.validate_row({**practice.FICTIONAL, "rehearsal_status": "done"},
   list(practice.FICTIONAL)) != [], "practice is not human rehearsal")
ok(not any(w["buyerReady"] for w in state["warehouse"]), "0 buyer-ready")
ok((practice.FAC / "practice.json").exists() and (practice.FAC / "PRACTICE.md").exists(), "recorded")
print(f"practice harness {n}/{n}")
