#!/usr/bin/env python3
"""Proof: 17 planets, named jobs, R&D experiments + new product pipeline."""
import json, pathlib, sys
F = pathlib.Path(__file__).resolve().parent
s = json.loads((F/"state.json").read_text()); p = s["planetWork"]
checks = []
def c(n, ok): checks.append((n, bool(ok)))
c("17 planets", len(p) == 17)
c("every planet output+workers+file", all(r["output"] and r["workers"] and (F/"planets"/f"{k}.json").exists() for k,r in p.items()))
c("no decorative: working or blocked plainly", all(r["status"].startswith("working") or r["blocked"] for r in p.values()))
c("physical blocked not faked", p["patternry"]["blocked"] and p["printforge"]["blocked"])
c("market no invented numbers", "none invented" in p["market"]["output"]["externalPricesOrDemand"])
c("social/influencer no posting", p["social"]["output"]["draftOnlyNoPosting"] and p["influencer"]["output"]["draftOnlyNoPosting"])
c("assay hashes clean", p["assay"]["output"]["mismatches"] == [] and p["assay"]["output"]["filesHashVerified"] > 0)
c("m2m schemas valid", p["m2m"]["output"]["invalid"] == [])
c("proving scenarios true", all(p["proving"]["output"]["scenarios"].values()))
e = p["rnd"]["output"]["experiment"]
c("R&D hypothesis/measurement/result/verdict", all(e[k] for k in ("hypothesis","measurement","result","verdict")))
c("R&D group ORACLE-X+Nia+Granite", p["rnd"]["workers"] == ["ORACLE-X","Nia Compass","Granite Seat"])
c("NPD pipeline candidates", len(s["rndPipeline"]) >= 2 and all(c_["screenScore"] for c_ in s["rndPipeline"]))
c("prototype draft exists", any(c_["stage"]=="prototype_draft" and (F/"rnd"/f"{c_['id']}-prototype.md").exists() for c_ in s["rndPipeline"]))
c("Ace packet planets+blockers", "planetWork" in json.loads((F/"ace-followup.json").read_text()))
c("drafts capped not buyer-ready", all(x["score_capped"]<=79 and not x["buyerReady"] for x in s["warehouse"]))
c("no model files", not list(F.rglob("*.gguf")))
for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(o for _,o in checks)}/{len(checks)}")
sys.exit(0 if all(o for _,o in checks) else 1)
