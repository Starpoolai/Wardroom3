import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import master_audit as M, quality_gate as Q, swarm_24_more as S24
M.build(); d=json.loads((Q.FAC/"quality_gate.json").read_text()); p=d["proof"]; c=[]
def t(n,x): c.append((n,bool(x)))
t("counts",d["counts"]=={"GOT_LOCAL":9,"PARTIAL":3,"BLOCKED":3})
t("agencies",[a["agent"] for a in d["agencies"]]==["VERA Threshold","MARLO Outway"]
  and all(a["creation"]["ok"] and a["creation"]["currentAtSpawn"] for a in d["agencies"]))
t("mini sheets",all(a["miniLibrarian"]["records"]==128 and len(a["cheatSheets"])==10
  and len(a["schematics"])==10 for a in d["agencies"]))
t("pass lock",p["pass"]["status"]=="PASS" and p["pass"]["state"]=="READY_FOR_NEXT_PATH"
  and not p["pass"]["rewrote"] and p["pass"]["skipFurtherDrafting"])
t("confidence blocked",p["pass"]["confidence"]==9 and p["highConfidenceExternal"]["blocked"]
  and p["highConfidenceExternal"]["cap"]==79 and not p["highConfidenceExternal"]["buyerReady"])
t("fail why",p["fail"]["status"]=="FAIL" and p["fail"]["missingPiece"]=="manifest.json"
  and p["fail"]["failureRetrieval"]["route"])
t("strike3",[x["attempt"] for x in p["strikes"]]==[1,2,3]
  and p["escalation"]["state"]=="HUMAN_REVIEW" and not p["escalation"]["silentDrop"])
t("deliveries",len(p["deliveries"])==32 and len({x["planet"] for x in p["deliveries"]})==16
  and all(x["dronesInTask"]<=4 and x["abilitiesCount"]==1 and x["checkpoint"]["hash"]
          and not x["droneCanon"]["brain"] for x in p["deliveries"]))
t("blocked planet honest",all("honest blocked" in x["packet"]["suggestion"]
  for x in p["deliveries"] if x["planet"] in ("market","patternry","printforge")))
t("visits",len(p["visits"])==2 and all(v["returnTicket"] and "during lease" in v["babyAccess"]
  for v in p["visits"]))
t("refusals",all(not x["ok"] for x in p["refusals"].values()))
t("research",d["research"]["checked"]=="2026-12-16 09:04 PST")
ma=json.loads((Q.FAC/"master_audit.json").read_text())
t("master audit",any(e["audit_id"]=="MA-2026-12-16-003" for e in ma["trail"]) and ma["chain"]["ok"])
t("creation","qualityGate" in json.loads((Q.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); f=S24.UniversalFilter(x,json.loads((Q.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=quality-gate")["count"]==5)
hist=json.loads((Q.FAC/"swarm_24_more.json").read_text())["history"]["entries"]
t("lore",any(h["id"]=="2026-12-16-quality-gate-agencies" for h in hist)); x.close()
t("honest","0 buyer-ready" in d["honest"] and d["settings"]["truthDeleted"]==0)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
