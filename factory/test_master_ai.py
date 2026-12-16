import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, __file__.rsplit('/',1)[0])
import master_ai as M
tmp=Path(tempfile.mkdtemp())/"brain.db"; d=M.build(tmp,write=False); p,t=d["proof"],d["teachingCompiler"]; n=0
def ck(c,msg):
 global n; n+=1; assert c,msg
ck(len(d["tenParts"])==10 and d["contradictions"]["orderedPairsChecked"]==90 and not d["contradictions"]["contradictions"],"10 parts")
ck("Swarm Orchestrator" in d["orchestrator"]["systemPrompt"] and d["orchestrator"]["loops"]==["Orchestrate","Heal","Train"],"exact template")
ck([x["oneThing"] for x in p["microTasks"]]==["Classify this data","Route based on tag"],"one thing each")
ck(not p["attempt1"]["diagnosis"]["ok"] and p["attempt1"]["repair"]["contextFlushed"],"halt diagnose flush")
ck(p["attempt2"]["terminated"] and p["attempt2"]["circuitBreaker"]=="same output twice in a row","loop breaker")
ck(p["fallback"]["to"]=="SEAL-1" and p["fallback"]["templateFlag"] and p["fallback"]["result"]["output"]["tag"]=="held_human_gate","fallback")
ck(p["routed"]["output"]["destination"]=="librarian:human-gate-queue","route")
ck(3<=len(p["lesson"]["examples"])<=5 and len(p["lesson"]["fewShotClean"])==3,"micro lesson")
ck(p["independentSuccess"]["result"]["ok"] and p["auditPreserved"]==2,"solo + audit preserved")
ck(d["dataset"]["rows"]>=1 and "NOT RUN" in d["dataset"]["lora"],"dataset lora honest")
ck(5<=t["goldenCount"]<=10 and all(g["grade"]["pass"] for g in t["golden"]),"golden perfect")
ck({g["task"]["kind"] for g in t["golden"]}=={"classify_data","route_by_tag","color_read","monitor_status"},"tailored kinds")
ck(all(len(v["examples"])==3 for v in t["cheatSheet"]["templates"].values()),"micro templates 3")
ck(t["errorCorrection"]["passed"] and t["errorCorrection"]["cap"]==3,"same input retest finite")
ck(all(x["grade"]["pass"] and "synthetic" in x["label"] for x in t["simulation"]),"simulation labelled")
ck(t["pruning"]["afterBytes"]<t["pruning"]["beforeBytes"] and "human gates" in t["pruning"]["text"],"pruning")
ck(set(t["gradingRubric"])>={"accuracy","speed","formatting"} and t["boundaries"]["escalation"],"rubric boundaries")
a=M.MasterAI(tmp); task=t["golden"][0]["task"]
ck(not a.validate(task,"plain text")["ok"] and not a.validate(task,"")["ok"],"plain empty rejected")
bad=json.loads(a.worker_run(task)); bad["tag"]="ready_for_checker"
ck(a.validate(task,json.dumps(bad))["point"]=="hallucination","hallucination")
ck(not a.decompose("x","OCF-UNKNOWN")["ok"] and not a.fallback(task,1)["ok"],"unknown early fallback")
sid=a.session(task,"retries"); rs=[a.attempt(sid,task,f"bad {i}") for i in range(4)]
ck(rs[-1]["terminated"] and a.attempt(sid,task,"bad 9").get("terminated"),"retry breaker")
ck(a.instructions("assay-monitor")["version"]>=2,"versioned restart persistence")
a.close(); d2=M.build(tmp,write=False)
ck(d2["dataset"]["rows"]==d["dataset"]["rows"] and "no duplicates" in d2["proof"].get("repeatRun",""),"repeat idempotent")
x=d["specificity"]
ck(len(x["tenMore"])==10 and all(set(r)>={"exactFields","threshold","owner","input","output","fail","ocExample","measured"} for r in x["tenMore"]),"10 specific exact")
ck(all(v["afterBytes"]<v["beforeBytes"] and v["cutPct"]>80 for v in x["pruningMeasured"].values()),"measured pruning")
ck(x["tenMore"][6]["measured"]=={"passed":8,"of":8} and len(x["goldenRules"])==5,"golden rules")
print(f"master-ai {n}/{n}")
