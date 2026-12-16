import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import agent_promotion as A, swarm_memory as SM
d = A.build(write=False); c = []
def t(n, x): c.append((n, bool(x)))
t("99 named", d["counts"]["named"] == 99 and d["counts"]["active"] == 97 and d["counts"]["sealed"] == 2)
t("reconcile", len(d["reconciliation"]["registrySeatIds"]) == 56 and d["reconciliation"]["dropped"] == 0
  and d["reconciliation"]["invented"] == 0 and "51 of the 56 are unnamed" in d["reconciliation"]["extraWho"])
t("identity no loss", d["identityNoLoss"]["same"] and len(d["identityNoLoss"]["before"]) == 99)
t("model", d["model"]["paramsB"] == 4.0 and "apache-2.0" in d["model"]["licence"]
  and "never committed" in d["model"]["where"] and d["capacityAfter"]["paramsPercentOfBefore"] == 260)
t("capacity", d["capacityAfter"]["miniRecords"] == 128 and d["capacityAfter"]["planetRecords"] == 4000
  and SM.PLANET_MEMORY_CAP == {"records": 4000, "bytes": 16 * 1024 * 1024})
t("creative each", all(a["creativeAspect"]["newSpark"] is False for a in d["agents"].values())
  and all(a["creativeAspect"]["sampling"]["gatesCheckersSchemasMoneyRights"]["temperature"] == 0.0
          for a in d["agents"].values()))
t("wiring", d["wiring"]["bad"] == [] and d["wiring"]["injectionRefused"] and d["wiring"]["privateRefused"])
t("sealed", all(d["wiring"]["agents"][n]["refused"] for n in ("Gaia Knot", "SIFT")))
t("memory recognised", SM.species_of("NOVA-7") and SM.species_of("TESSA Intake")
  and SM.species_of("VERA Threshold") and SM.species_of("drone-1") is None)
t("systems", len(d["systemsAudited"]) == 15 and d["registryHonest"]["before"]["PARTIAL"] == 603)
t("tools live", A.call_tool("QUILL", "factory.state")["ok"]
  and A.call_tool("QUILL", "ingredients.list")["result"]["ingredients"]
  and not A.call_tool("QUILL", "publish")["ok"]
  and not A.call_tool("QUILL", "vera.check", {})["ok"])
o = A.order_for("QUILL")
good = {"title": "Margin Lantern Workbook", "ingredient_ids": o["ingredientIds"],
        "idea": "A workbook whose margins carry one check per page.",
        "steps": ["gather the pages", "add the checks", "hand to checker"],
        "label": "DREAM/UNVERIFIED"}
t("checker", A.check_packet(good, o)["status"] == "PASS"
  and A.check_packet(good, o, checker="QUILL")["status"] == "FAIL"
  and A.check_packet({**good, "ingredient_ids": ["X", "Y"]}, o)["status"] == "FAIL")
import os
os.environ.pop("OC_LLM_SERVER", None)
t("fallback", A.model_call("x")["ok"] is False)
p = d["proof"]
t("proof recorded", p.get("summary", {}).get("modelRan") is True
  and p["summary"]["planetMemoryPlanets"] == 16
  and p["summary"]["harnessAgents"] >= 3 and p["summary"]["aceInLoop"] is False)
t("honest", d["factory"]["sales"] == 0 and "not always-on" in d["honest"]
  and "GitHub Pages has no model" in d["runtime"] and d["counts"]["capabilitiesRemoved"] == 0)
t("audit", "MA-2026-12-16-034" in [x["audit_id"] for x in json.loads((A.FAC / "master_audit.json").read_text())["trail"]])
t("registry", "oc.agent_promotion" in {e["id"] for e in json.loads((A.FAC / "capability_registry.json").read_text())["entries"]})
t("hq biggest", d["headquartersThreeBiggest"]["capacity"]["contextUsed"] == 4096 and d["agents"]["ATLAS"]["capacityAfter"]["maxOutputTokens"] == 320 and d["agents"]["QUILL"]["capacityAfter"]["contextUsed"] == 2048)
for n, ok in c: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(v for _, v in c)}/{len(c)}"); sys.exit(0 if all(v for _, v in c) else 1)
