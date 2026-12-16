#!/usr/bin/env python3
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, training_templates as T
n = 0
def c(name, ok):
    global n; n += 1; print(("PASS " if ok else "FAIL ") + name); assert ok, name
d = T.build(); t = d["templates"]
c("56 registry seats + 4 role types", d["counts"]["registrySeats"] == 56 and len(t) == 60)
c("HQ checkers natives", {"ATLAS","Tova Meridian","ROUTE-1","Echo","SEAL-1"} <= set(t)
      and sum(1 for k in t if k.rsplit("-",1)[-1] in ("monitor","planner","executor")) == 51)
c("Ace parent not baby", "Ace" not in t and all(x["parent"] == "Ace" for x in t.values()))
c("5 sections each", all(all(f"{i} " in x["system_message"] for i in range(1,6)) for x in t.values()))
c("3 few-shot each", all(len(x["fewShot"]) == 3 for x in t.values()))
c("few-shot all validate", all(T.validate_output(k, e["output"], e["input"])["ok"]
                               for k,x in t.items() for e in x["fewShot"]))
c("concise measured", d["counts"]["estTokensMax"] <= 850 and all(x["chars"] == len(x["system_message"]) for x in t.values()))
c("real color criteria tools", "P-GLD2-O1" in t["assay-monitor"]["system_message"]
      and "CRIT-ASSAY-v1" in t["assay-monitor"]["system_message"]
      and "ledger.read" in t["assay-monitor"]["allowed"]["tools"])
c("forbidden boundaries", all("FORBIDDEN" in x["system_message"] and "infinite loop" in x["system_message"] for x in t.values()))
c("escalate rule", all("ESCALATE_TO_PARENT" in x["system_message"] for x in t.values()))
c("sealed honest", t["dropworld-executor"]["fewShot"][0]["output"]["status"] == "FLAG")
c("prose refused", not T.validate_output("assay-monitor", "sure, done")["ok"])
c("wrong role refused", not T.validate_output("assay-monitor",
    {"status":"OK","seat":"assay-monitor","action":"execute_validated","planet":"assay","evidence":[],"next":"x"})["ok"])
c("guessing refused", not T.validate_output("assay-monitor",
    {"status":"OK","seat":"assay-monitor","action":"alert","planet":"assay","evidence":[],"next":"x"},
    {"missing":["provenance"],"errors":0,"facts":{}})["ok"])
c("authority refused", not T.validate_output("assay-monitor",
    {"status":"OK","seat":"assay-monitor","action":"alert","planet":"assay","evidence":["sold"],"next":"x"})["ok"])
c("executor unvalidated refused", not T.validate_output("assay-executor",
    {"status":"OK","seat":"assay-executor","action":"execute_validated","planet":"assay","evidence":[],"next":"x"},
    {"missing":[],"errors":0,"facts":{},"validated":False,"lease":"l"})["ok"])
s = T.synthetic()
c("jsonl 68 each 6 types", s["lines"] == 408 and set(s["perRoleType"].values()) == {68})
lines = [json.loads(x) for x in T.JSONL.read_text().splitlines()]
c("jsonl synthetic verified", all(x["synthetic"] and len(x["messages"]) == 3 for x in lines))
c("jsonl outputs revalidate", all(T.validate_output(x["seat"], json.loads(x["messages"][2]["content"]),
                                  json.loads(x["messages"][1]["content"]))["ok"] for x in lines))
c("not fine-tuned claim", "NOT fine-tuned" in d["use"]["fineTuning"])
cp = T.copy_pass("assay-monitor", "proving")
c("copy pass lineage", cp["ok"] and cp["template"]["lineage"][-1]["to"] == "proving"
      and T.template("assay-monitor")["hash"] == cp["originalHash"])
c("dock active seat only", B.training_system("assay-monitor") == t["assay-monitor"]["system_message"]
      and "social-monitor" not in B.training_system("assay-monitor"))
r = json.loads((T.FAC / "training_rehearsal.json").read_text())
c("model proof template beats plain", r["withTemplate"]["valid"] == 3 and r["plain"]["valid"] == 0)
c("model weakness honest", "judgement is still weak" in r["honest"])
print(f"{n}/{n}")
