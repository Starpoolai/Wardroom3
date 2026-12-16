import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import swarm_24_more as S24, training_drills_100 as T
d=T.build(); r=d["drills"]; c=[]
def t(n,x): c.append((n,bool(x)))
t("100 drills",len(r)==100 and [x["n"] for x in r]==list(range(1,101)))
t("all pass",d["counts"]["passed"]==100 and all(x["pass"] for x in r))
t("parts",d["counts"]["byPart"]=={str(i):20 for i in range(1,6)})
t("honest partial",d["counts"]["GOT_LOCAL"]==89 and d["counts"]["PARTIAL"]==11)
t("ground truth",all(x["groundTruth"]==x["output"] and x["checker"]=="Echo" for x in r))
t("bus",d["bus"]["messages"]==200)
t("chaos guardrails",all("blastRadius" in x["detail"] and "abort" in x["detail"] for x in r if x["part"]==3))
t("no real harm",r[40]["detail"]["processesKilled"]==0 and r[42]["detail"]["network"]==0 and r[51]["detail"]["credentials"]==0)
t("distilled",len(d["distilled"]["template"])==5 and d["distilled"]["rules"] and len(d["distilled"]["triplets"])==3)
t("jsonl",len((T.FAC/"drill_fine_tuning.jsonl").read_text().splitlines())==3)
t("readiness",d["readiness"]["syntheticGate"] and not d["readiness"]["99of100"] and not d["readiness"]["sandboxExit"])
t("research",d["research"]["checked"]=="2026-12-16 08:55 PST" and len(d["research"]["sources"])==4)
g=d["hqTaskMemory"]
t("hq explain",len(g["explainGreatDetail"])==10)
t("hq grant",g["grant"]["temporary"]=={"records":64,"bytes":131072,"context":2048}
  and g["grant"]["effective"]["records"]==160 and g["grant"]["gatesBypassed"]==[])
t("hq work",g["work"]["files"]==4 and g["work"]["mismatches"]==[] and g["work"]["cap"]==79)
t("hq return",g["returned"]["status"]=="returned" and not g["afterTimer"]["ok"])
t("hq refusals",all(not x["ok"] for x in g["refusals"].values()))
t("lore audit",d["loreAudit"]["counts"]=={"recentSteps":36,"already":18,"filled":18,"missingAfter":0})
t("lore clean",all(x["private"]==0 and x["invented"]==0 for x in d["loreAudit"]["steps"]))
t("creation","trainingDrills100" in json.loads((T.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); f=S24.UniversalFilter(x,json.loads((T.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=training-drills-100")["count"]==100)
hist=json.loads((T.FAC/"swarm_24_more.json").read_text())["history"]["entries"]
t("history woven",any(h["id"]=="2026-12-16-training-drills-100" for h in hist)
  and any(h["id"]=="2026-12-16-step-2be9ad7" for h in hist)
  and any(h["id"]=="2026-12-16-rerouting-immune-gate" for h in hist)); x.close()
t("honest","0 buyer-ready" in d["honest"] and d["settings"]["truthDeleted"]==0)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
