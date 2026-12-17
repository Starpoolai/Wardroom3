#!/usr/bin/env python3
"""Run-14 locals drop regression: Robot snapshot (5 planets) must never
empty the Ace feeder shelves (11 planets). Dec 16, 2026."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import run_factory as R

c = []
def t(n, x): c.append((n, bool(x)))

web = json.loads((R.ROOT / "data/web-ingest.json").read_text())["topics"]
feeder = json.loads((R.ROOT / "data/ace-feeder-2026-12-15.json").read_text())["topics"]
s = {"locals": {}}; topics = R.harvest(s)
t("robot five only", len(web) == 5)
t("feeder eleven", len(feeder) == 11 and not set(web) & set(feeder))
t("ten each 160/16", sum(v["filed"] for v in s["locals"].values()) == 160 and len(s["locals"]) == 16 and all(v["filed"] == 10 for v in s["locals"].values()))
t("feeder shelves intact", all(s["locals"][k]["topics"][:len(v)] == [i["topic"] for i in v] for k, v in feeder.items()))
t("robot shelves intact", all(s["locals"][k]["topics"][:len(v)] == [i["topic"] for i in v] for k, v in web.items()))
t("urls deduped", all(len({i["url"] for i in v}) == len(v) for v in topics.values()))
t("dropworld sealed empty", "dropworld" not in s["locals"])
state = json.loads(R.STATE.read_text())
t("state restored", state["locals"] == s["locals"] and state["runs"] == 17 and len(state["warehouse"]) == 71)
s2 = {"locals": {}}; R.harvest(s2)
t("idempotent", s2["locals"] == s["locals"])

bad = [n for n, ok in c if not ok]
print(f"locals-harvest {len(c)-len(bad)}/{len(c)}" + (f" FAIL {bad}" if bad else ""))
sys.exit(1 if bad else 0)
