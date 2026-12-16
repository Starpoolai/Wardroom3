import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import orchestrator_teacher as O, swarm_24_more as S24
d=O.build(); c=[]
def t(n,x): c.append((n,bool(x)))
ps=d["packets"]
t("100",len(ps)==100 and [p["n"] for p in ps]==list(range(1,101)))
t("10x10",all(v==10 for v in d["completeness"]["perCategory"].values()))
t("contracts",d["completeness"]["contractsValid"]==100)
t("audiences",set(d["audiences"])=={"ACE","HQ","AGENCY","WORKER","DRONE"} and d["audiences"]["ACE"]==41)
t("ace packets",all("You are Ace" in p["prompt"] for p in ps if p["audience"]=="ACE"))
t("counts",d["counts"]=={"GOT_LOCAL":91,"PARTIAL":8,"BLOCKED":1})
t("cards",all(len(p["teachingCard"]["examples"])==3 and len(p["rubric"])==3 for p in ps))
t("compressed",all(p["workerPacket"]["loreStripped"] and p["workerPacket"]["fullCardHash"]==p["teachingCard"]["hash"] for p in ps))
t("engines",all(p["engine"] in O.ENGINES for p in ps))
t("runs 10 cats",len({r["category"] for r in d["representativeRuns"]})==10)
f=d["followThrough"]
t("hard case",f["contractCheck"]["ok"] and f["workerPass"]["pass"])
t("quarantine",f["badRunQuarantine"]["onlyTheseThree"] and not f["badRunQuarantine"]["systemPromptRewritten"])
t("patched",f["patchedCard"]["version"]==2 and f["rollback"]["appendOnly"] and f["retest"]["cap"]==79)
t("refusals",all(not v["ok"] for v in f["refusals"].values()))
t("honeypot",ps[44]["status"]=="BLOCKED")
t("sla gates",O.run_engine("sla",{"late":True})["gatesSkipped"]==0)
t("creation","orchestratorTeacher" in json.loads((O.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); fl=S24.UniversalFilter(x,json.loads((O.FAC/"swarm_24_more.json").read_text()))
t("filter",fl.query("system=orchestrator-100",limit=200)["count"]==100); x.close()
t("honest","0 buyer-ready" in d["honest"] and not d["settings"]["lora"])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
