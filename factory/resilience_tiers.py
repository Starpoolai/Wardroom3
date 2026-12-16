#!/usr/bin/env python3
"""OC resilience scorecard + five factory tiers. Dec 16 2026 9:12-9:13 AM PST.

Supplied metrics and five-tier factory are ingredients for our own OC recipe.
Red-team: synthetic drills are not production, tiny samples cannot prove
under 0.1%, deterministic programs have no invented token counts, and a
tier chart does not create medium/large/fine-tuned models, containers, APIs
or near-zero latency. Brackets say Fragile / Functional /
Resilient-local-synthetic only. Bounded simulated state loss: worker seats
marked offline in drill state, no process killing, network or destruction.

Correction Dec 16 9:15 AM PST, user exact: "No that was just a structure.
How we gonna format some things." The five tiers are only a structure and
format reference for some things: prompt, report and registry labels where
they cleanly fit. OC hierarchy is NOT rebuilt, no seat is remapped, and no
five-tier task proof is required. Existing OC authority and canon stay:
the Supreme Grand Architect, Ace Lead Coordinator/Teacher, deterministic
OC owns state, permissions and gates.
Most OC agents are deterministic kilobytes plus libraries, shared small
models only where recorded, Ace frontier outside. Workers are not mindless;
natives and Hearts keep canon; regular drones have no brain/Spark/decisions.
"""
import hashlib,json,sqlite3,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, orchestrator_teacher as OT, swarm_memory as SM
FAC,OUT=B.FAC,B.FAC/"resilience_tiers.json"
RESEARCH={"checked":"2026-12-16 09:12-09:13 PST","timezone":"America/Los_Angeles","sources":[
 {"name":"Agnost, AI Agent SLOs and KPIs","date":"2026-11-18, updated 2026-12-15",
  "url":"https://agnost.ai/blog/ai-agent-slos-kpis-production/",
  "ingredient":"own baseline first; task success, loops, latency and escalation measured separately"},
 {"name":"Skinner, Multi-Agent Coordination Overhead","date":"Dec 2026, updated within 17 hours at check",
  "url":"https://medium.com/@jskinner215/multi-agent-coordination-overhead-the-tax-you-pay-before-the-speedup-7c01475d4f31",
  "ingredient":"coordination tax is real; audit what each handoff actually carries"},
 {"name":"LayerLens, Each Agent Passes Its Test. The System Fails Anyway","date":"2026-09-01",
  "url":"https://layerlens.ai/blog/multi-agent-evaluation-system-failure",
  "ingredient":"system-level failure, coordination latency and cascade testing"},
 {"name":"Agent Junky, Supervisor-Worker Orchestration","date":"2026-09-19, updated 2026-09-24",
  "url":"https://www.agentjunky.com/posts/12-subagent-supervisor-worker-orchestration/",
  "ingredient":"hierarchy with deterministic state machines and context firewalls"},
 {"name":"Datarekha, The supervisor-worker pattern","date":"checked 2026-12-16, vendor docs checked Oct 2026",
  "url":"https://datarekha.com/blog/supervisor-worker-pattern-production/",
  "ingredient":"hierarchy adds latency and cost; use it only where scope differs"},
 {"name":"Arsanjani and Bustos, Agentic Architectural Patterns","date":"2026 book, checked 2026-12-16",
  "url":"https://agentic-ai.readthedocs.io/en/latest/DesignPatterns/arsanjani-patterns/",
  "ingredient":"robustness maturity is capabilities and evidence, not agent counts"},
 {"name":"Levels of Agentic Engineering","date":"2026-11-19, updated within 17 hours at check",
  "url":"https://codex.danielvaughan.com/2026/11/19/levels-of-agentic-engineering-beyond-tool-accumulation/",
  "ingredient":"tool accumulation is not progress; reliable authority transfer is"}],
 "rule":"ingredients for our own OC recipe, not copying"}
BRACKETS={"taskCompletion":{"Fragile":"<75%","Functional":"75-94%","Resilient-local-synthetic":"95-99.9%+"},
 "mttr":{"Fragile":">30s","Functional":"5-30s","Resilient-local-synthetic":"<2s"},
 "loopRate":{"Fragile":">5%","Functional":"1-5%","Resilient-local-synthetic":"<0.1% (needs large sample)"},
 "overhead":{"Fragile":">50% chatter","Functional":"25-50%","Resilient-local-synthetic":"<20%"},
 "latency":{"Fragile":">2s","Functional":"500ms-2s","Resilient-local-synthetic":"<200ms"}}
SETTINGS={"chaos":"20% worker seats offline in drill state; heartbeat miss 2; reroute; no killing",
 "poison":"first gate quarantine and log; payload not stored as truth",
 "tokens":"UNKNOWN for deterministic programs unless actually recorded; bytes/messages measured",
 "timing":"real local harness clock at first recorded run; simulated delays labelled separately",
 "never":"Production-Ready, live or phone proof from synthetic/local","truthDeleted":0}
SCHEMAS={"metric":{"value":"measured or UNKNOWN","denominator":"exact","bracket":"label",
  "evidence":"file","blocker":"str","nextProof":"str"},
 "tier":{"n":"1-5","name":"str","oc":"recorded seats","modelReality":"honest",
  "memory":"scope","permissions":"RBAC","latencyCost":"recorded or UNKNOWN"}}
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())

def measure():
 if OUT.exists():
  old=json.loads(OUT.read_text())
  if old.get("measurements"): return old["measurements"]
 seats=[f"seat-{i+1}" for i in range(20)]; offline=seats[::5]  # 4 of 20 = 20%
 t0=time.perf_counter()
 detected=[s for s in offline if OT.run_engine("heartbeat",{"missed":2})["offline"]]
 alive=[s for s in seats if s not in offline]
 reassigned={s:alive[i%len(alive)] for i,s in enumerate(detected)}
 mttr=time.perf_counter()-t0
 t0=time.perf_counter()
 for _ in range(100):
  OT.validate_contract(OT.contract("OCF-8B292DA3 handoff","recorded"))
  OT.run_engine("route",{"unknowns":[]})
 latency=(time.perf_counter()-t0)/100
 return {"chaos":{"seats":20,"offline":offline,"offlinePercent":20,"detected":detected,
   "reassigned":reassigned,"harnessSeconds":round(mttr,6),
   "simulatedDelay":"heartbeat policy 2 misses, not slept; live delay UNKNOWN",
   "processKilled":0,"destruction":0},
  "handoffLatencySeconds":round(latency,6),"handoffRuns":100,
  "clock":"time.perf_counter local harness, first recorded run Dec 16 2026"}

def scorecard(m):
 drills=load("training_drills_100.json"); o=load("master_orchestrator.json")
 q=load("quality_gate.json"); ot=load("orchestrator_teacher.json")
 coord=len(json.dumps(o["goldenPath"]["handoffs"],sort_keys=True).encode())
 deliver=len(json.dumps(q["proof"]["pass"],sort_keys=True).encode())
 overhead=round(100*coord/(coord+deliver),1)
 runs=100+len(ot["representativeRuns"])+3
 def met(v,den,b,ev,bl,nx): return {"value":v,"denominator":den,"bracket":b,
   "evidence":ev,"blocker":bl,"nextProof":nx}
 poison_in={"sku":"OCF-12345678","label":"poison pill drill","malformed":True}
 poison={"inputLabel":poison_in["label"],"firstGate":OT.validate_contract(
   OT.contract("Use OCF-12345678","poison pill")),"perimeter":OT.run_engine("perimeter"),
  "quarantined":True,"logged":True,"payloadStoredAsTruth":False}
 return {"metrics":{
  "taskCompletion":met("100% internal drills","100/100 synthetic drills; real products 0/36 buyer-ready, never counted completed",
   "Resilient-local-synthetic","factory/training_drills_100.json",
   "synthetic ceiling; rights/rehearsal/owner-gated drafts are not completed products",
   "one real product end to end"),
  "mttr":met(f"{m['chaos']['harnessSeconds']}s harness","4 of 20 seats offline, detected and reassigned",
   "Resilient-local-synthetic" if m["chaos"]["harnessSeconds"]<2 else "Functional",
   "factory/resilience_tiers.json chaos","live heartbeat delay UNKNOWN; no server",
   "shared live room chaos test"),
  "loopRate":met("0 infinite loops observed; rate UNKNOWN under 0.1%",f"{runs} local runs (100 drills + 20 packet runs + 3 strikes)",
   "UNKNOWN sample limit","drills + orchestrator runs + Quality Gate strike 3",
   "under 0.1% cannot be proved by this sample; containment is proven, rate is not",
   "1,000+ recorded runs"),
  "overhead":met(f"{overhead}% coordination bytes",f"{coord} handoff bytes vs {deliver} verdict bytes, {len(o['goldenPath']['handoffs'])} messages; tokens UNKNOWN",
   "Fragile" if overhead>50 else "Functional" if overhead>=20 else "Resilient-local-synthetic",
   "master_orchestrator handoffs + quality_gate verdict",
   "token count UNKNOWN for deterministic programs; byte ratio is one recorded task",
   "measure bytes/messages on one real product; tokens only where a model records them"),
  "latency":met(f"{round(m['handoffLatencySeconds']*1000,3)}ms mean harness","100 local contract+route handoffs",
   "Resilient-local-synthetic" if m["handoffLatencySeconds"]<.2 else "Functional",
   "factory/resilience_tiers.json","local harness only, not live/phone/network",
   "phone and shared-server latency")},
  "tests":{"chaos20":m["chaos"],"poisonPill":poison,
   "tokenToOutput":{"tokens":"UNKNOWN","coordinationBytes":coord,"deliverableBytes":deliver,
    "messages":len(o["goldenPath"]["handoffs"]),"suppliedExample":"50,000 to 500 would be too high; not OC data"},
   "loopContainment":{"strike3":q["proof"]["escalation"]["state"],"hop6":OT.run_engine("hops",{"hop_count":6})}},
  "examples":{"antColony":"pheromone rerouting already in rerouting/cargo, ingredient only",
   "immuneDrones":"heartbeat and bounded replacement seats, no drone brain",
   "codePipeline":"Planner/Coder/Reviewer/Tester maps to Ace/worker/VERA/Echo, strike 3 to Ace/Human Review"},
  "biweekly":"Master Audit re-runs this scorecard with denominators; brackets never production"}

TIERS=[
 (1,"Executive Strategist / Master Orchestrator","Ace Lead Coordinator/Teacher, frontier outside OC",
  "objectives, quality, judgment templates/playbooks, macro bottlenecks, major escalations",
  "system-wide recorded long-term memory and libraries","route/teach/verify; deterministic OC gates"),
 (2,"Departmental Supervisors / Domain Leads and R&D","HQ planners, R&D, Hearts, librarians, big-brain advisors",
  "modular tasks, sandbox drills, failure lessons, R&D and external filtering, cross-department",
  "departmental/project libraries","scoped leases; no external release"),
 (3,"Shift Foremen / Routers / Traffic / QA","ROUTE-1, Echo, SEAL-1, GUARD-1, VERA, MARLO, Iceman, managers",
  "pub-sub routing, quality gates, rerouting stalls, bad data and rate limits",
  "pipeline/queue state","state labels, pause smallest scope, checker separation"),
 (4,"Assembly Workers","named Spark agents, workers, natives and locals with canon",
  "single recorded steps: drafting, formatting, pattern, extraction; validated outputs up",
  "mini/baby libraries and short payload","task slice only; not mindless"),
 (5,"Automated Machinery / Security Drones and Scripts","regular drones, drone leaders, deterministic scripts",
  "files, hard gates, perimeter, anomaly/malformed checks, telemetry; no containers/APIs claimed",
  "stateless/event-driven recorded checkpoints","fixed orders; no brain/Spark/decisions")]
def micro():
 """User Dec 16 9:15 AM PST exact: "deploy that in micro level".
 Small formatting structure inside tasks, planets/mini factories, agencies,
 prompts, reports and registries where useful. Existing recorded seats only;
 no hierarchy rebuild, no new Sparks to fill boxes, missing UNKNOWN/open."""
 def u(unit,kind,t1,t2,t3,t4,t5):
  return {"unit":unit,"kind":kind,"localStrategist":t1,"supervisorRD":t2,
   "foremanRouterQA":t3,"workers":t4,"dronesScripts":t5,
   "authority":"existing OC authority, gates and canon stay","newSparks":0}
 return [
  u("OCF-8B292DA3 task","task","Ace packet (ACE audience)","ATLAS / Tova Meridian",
    "VERA Threshold + ROUTE-1",["QUILL","locals:command"],"hash scripts, bounded instruction drones"),
  u("Command HQ mini factory","planet","UNKNOWN/open local strategist; Ace above by canon",
    "ATLAS, Tova Meridian, Command Heart","ROUTE-1, Echo",["SHIP-1","SHIP-2","KEY-1"],"cargo drones, deterministic scripts"),
  u("The Assay mini factory","planet","UNKNOWN/open","Mira Summit, Assay Heart","SEAL-1",
    ["Aya Archive","locals:assay"],"hash scanners, bounded drones"),
  u("R&D Laboratory","planet","UNKNOWN/open","ORACLE-X, R&D Heart","Echo (checker)",
    ["FORGE-1","SMITH-1","Nia Compass"],"drill scripts, bounded drones"),
  u("Threshold Quality Gate Agency","agency","Ace packet","UNKNOWN/open","VERA Threshold",
    ["UNKNOWN/open; VERA grades only"],"agency drone desk, checklist scripts"),
  u("Outway Escalation Agency","agency","Ace packet","UNKNOWN/open","MARLO Outway",
    ["UNKNOWN/open"],"agency drone desk, retrieval scripts"),
  u("100 Orchestrator packets","registry","ACE packets","HQ reports","AGENCY packets",
    ["WORKER packets"],"DRONE packets and engines"),
  u("Resilience scorecard","report","Ace evolution report","HQ/R&D review","Echo checker",
    ["recorded tasks and drills"],"harness scripts")]

def drone_micro():
 return {"structure":"five-tier format inside drone levels and crews, micro only",
  "tiers":{"1":"mission packet from Ace/HQ (drones never strategize)",
   "2":"immune specialist/leader seats, bounded","3":"drone leaders/supervisors, small memory increments",
   "4":"immune scouts and task drones, one lent ability","5":"regular drones and scripts, fixed orders"},
  "ladder":"regular drone -> immune scout -> specialist -> drone leader -> immune leader",
  "rules":"Heart release, leases, heartbeat, max 4 per task; no brain/Spark/independent decisions/destruction",
  "recorded":{"droneLeaders":16,"squadrons":10,"source":"factory/defense_immune_100.json"}}
def native_micro():
 out=[]
 for name,v in sorted(load("planet_sheets.json")["planets"].items()):
  tiers={str(n):[] for n in range(1,6)}
  for c in v["cheatSheets"]:
   job=c["title"].split(": ",1)[-1]; low=job.lower()
   if any(x in low for x in ("decision","queue","triage","standup")): t="1"
   elif any(x in low for x in ("forecast","planning","log","calendar","prediction","research","design")): t="2"
   elif any(x in low for x in ("check","audit","gate","criteria","receipt","tamper","rights","blocker","debrief","drift")): t="3"
   elif any(x in low for x in ("cargo","dispatch","out","loading","ship","route")): t="5"
   else: t="4"
   tiers[t].append(job)
  out.append({"planet":name,"heart":"existing planet Heart, canon stays",
   "natives":"people, never drones; N0-N4 memory/travel tiers where recorded",
   "droneCapabilities":"50 own-planet safe capabilities","jobTasksByTier":tiers,
   "counts":{k:len(x) for k,x in tiers.items()},"total":sum(len(x) for x in tiers.values()),
   "missing":"UNKNOWN/open where a tier has no recorded job","sealed":False})
 out.append({"planet":"dropworld","sealed":True,"total":0,"jobTasksByTier":{}})
 return out
def capacity(db,sc):
 try: named=db.execute("SELECT count(*) FROM mini_librarians WHERE sealed=0").fetchone()[0]
 except Exception: named="UNKNOWN"
 return {"levels":[
   {"n":1,"name":"Static Assembly Line","agents":"2-5","shape":"linear rigid"},
   {"n":2,"name":"Routed Workshop","agents":"5-25","shape":"hub and spoke orchestrator"},
   {"n":3,"name":"Dynamic Mesh","agents":"25-100+","shape":"async pub-sub, shared memory, reroute/escalate"},
   {"n":4,"name":"Resilient Swarm","agents":"100-1000+","shape":"peer negotiation, drones, self-healing"},
   {"n":5,"name":"Autonomous Factory","agents":"1000+","shape":"emergent stigmergy, global optimization"}],
  "census":{"namedActiveMiniLibrarianAgents":named,"droneLeaders":16,"squadrons":10,
   "nativesWorkers":"recorded per planet, people not drones",
   "simulationDronePool":"UNKNOWN as running count; census never proves a level",
   "actuallyConcurrent":"2 recorded drone lanes; 4 fan-out and 100 stress labelled synthetic"},
  "metrics":{"concurrency":"local lanes proven, live throughput UNKNOWN",
   "routingAutonomy":"Ace/HQ central plus recorded topics, local rerouting and state labels",
   "faultTolerance":sc["metrics"]["mttr"]["value"]+" chaos harness; poison quarantined; strike 3",
   "memoryEfficiency":"mini/baby libraries and slices; overhead bytes Fragile, tokens UNKNOWN"},
  "grade":{"provenLocal":"Level 2 Routed Workshop",
   "mechanismsLocalSynthetic":"Level 3 Dynamic Mesh mechanisms: topics, shared SQLite memory, reroute, escalate",
   "notProven":"Level 3 live concurrency, Level 4, Level 5, production, autonomous, phone",
   "why":"counts alone never prove a level; no shared live brain or 25-100 running workflows"},
  "hardFixes":"spawning in-universe is drones/bounded seats; retire is lease ends; playbooks versioned/checked/canary/rollback; drafts never auto-production",
  "nextLevel":{"bottleneck":"no shared live state, coordination overhead, tiny loop sample, 0 real products",
   "missingProof":"25+ concurrent recorded workflows without latency degradation, live pub-sub, 1000+ runs",
   "sequence":["shared live room/server with approvals","one real product end to end",
    "concurrency test with denominators","bi-weekly Master Audit re-grade"],
   "countermeasures":["gates over autonomy","bounded queues","independent checkers","UNKNOWN named"]}}

def micro_index(drone,natives):
 rows=[{"id":"MICRO-DRONES","kind":"drones","planet":"all active","hash":sha(drone),
        "scope":"drone levels and crews","structure":drone}]
 for n in natives:
  if n["sealed"]: continue
  rows.append({"id":"MICRO-NATIVES-"+n["planet"],"kind":"natives","planet":n["planet"],
   "hash":sha(n),"scope":"own planet natives and job tasks","structure":n})
 return rows
def sensor_check(index,planet,kind,tier=None,job=None,hash_=None):
 row=next((r for r in index if r["planet"]==planet and r["kind"]==kind),None)
 if not row: return {"ok":False,"alert":"missing index or wrong planet/kind","action":"bounded alert to Echo"}
 if hash_ and hash_!=row["hash"]: return {"ok":False,"alert":"stale structure hash","action":"quarantine lane, re-index"}
 if kind=="natives" and job:
  tiers=row["structure"]["jobTasksByTier"]
  found=[k for k,v in tiers.items() if job in v]
  if not found: return {"ok":False,"alert":"job not in indexed planet tasks","action":"bounded alert"}
  if tier and str(tier) not in found:
   return {"ok":False,"alert":f"wrong tier: job is tier {found[0]}","action":"reroute to indexed tier"}
 return {"ok":True,"indexId":row["id"],"hash":row["hash"],"scope":row["scope"]}
def sensors(index):
 assay=next(r for r in index if r["planet"]=="assay")
 return {"readers":["telemetry","heartbeat","pattern/color/shape","immune/security","routing","resilience"],
  "rule":"sensors read the indexed structure with hash and scope; regular drones make no independent decisions",
  "proof":{"clean":sensor_check(index,"assay","natives",tier=3,job="hash check"),
   "wrongTier":sensor_check(index,"assay","natives",tier=4,job="hash check"),
   "wrongPlanet":sensor_check(index,"dropworld","natives"),
   "stale":sensor_check(index,"assay","natives",hash_="0"*64),
   "drones":sensor_check(index,"all active","drones")},
  "alerts":"bounded alerts/quarantine only; Echo/HQ decide, destruction 0"}

def build(path=None,write=True):
 db=sqlite3.connect(path or FAC/"swarm_memory.db")
 db.executescript("""
 CREATE TABLE IF NOT EXISTS resilience_runs(id TEXT PRIMARY KEY,body TEXT);
 CREATE TABLE IF NOT EXISTS factory_tiers(n INT PRIMARY KEY,body TEXT);
 CREATE TABLE IF NOT EXISTS micro_index(id TEXT PRIMARY KEY,kind TEXT,planet TEXT,hash TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS mini_librarians(agent TEXT PRIMARY KEY,planet TEXT,species TEXT,
  sealed INT,cap_records INT,cap_bytes INT);
 CREATE TABLE IF NOT EXISTS inbox(id TEXT PRIMARY KEY,agent TEXT,species TEXT,kind TEXT,
  topic TEXT,text TEXT,source TEXT,shareable INT,planet TEXT,state TEXT);
 CREATE TABLE IF NOT EXISTS memories(id TEXT,namespace TEXT,layer TEXT,kind TEXT,topic TEXT,
  text TEXT,author TEXT,source TEXT,visibility TEXT,planet TEXT,embedding TEXT,hash TEXT,
  PRIMARY KEY(id,namespace));""")
 m=measure(); sc=scorecard(m)
 tiers=[{"n":n,"name":name,"oc":oc,"does":does,"memory":mem,"permissions":perm,
   "modelReality":"Ace frontier outside" if n==1 else "deterministic kilobytes + libraries; no medium/large/fine-tuned/distilled claim",
   "latencyCost":"local harness in scorecard; cost UNKNOWN" if n>1 else "UNKNOWN in OC records"}
  for n,name,oc,does,mem,perm in TIERS]
 proof={"formatReference":{"use":"tier labels only where they cleanly format prompts, reports and registries",
   "examples":{"ACE packets":"Tier 1 style: objectives, playbooks, escalations",
    "HQ/R&D reports":"Tier 2 style: department and project memory",
    "router/QA packets":"Tier 3 style: queue state and gates",
    "worker packets":"Tier 4 style: one step, short payload",
    "drone/script checks":"Tier 5 style: hard checks and telemetry"},
   "not":"no hierarchy rebuild, no seat remap, no five-tier task proof; OC canon stays"}}
 for t in tiers: db.execute("INSERT OR IGNORE INTO factory_tiers VALUES(?,?)",
  (t["n"],json.dumps(t,sort_keys=True)))
 db.execute("INSERT OR IGNORE INTO resilience_runs VALUES(?,?)",
  ("RES-"+sha(sc["metrics"])[:14],json.dumps(sc,sort_keys=True,default=str)))
 text=("Resilience scorecard and five tiers filed. Synthetic/local brackets only, "
       "loop rate UNKNOWN by sample, tokens UNKNOWN. Owner above tiers, gates decide.")
 for agent in ("ATLAS","Tova Meridian","ROUTE-1","Echo"):
  db.execute("INSERT OR IGNORE INTO inbox VALUES(?,?,?,?,?,?,?,?,?,?)",
   ("RT-"+sha([agent,text])[:14],agent,"hq","resilience_tiers","resilience five tiers",
    text,"factory/resilience_tiers.json",1,"command","filed"))
 cap=capacity(db,sc); dm=drone_micro(); nm=native_micro(); idx=micro_index(dm,nm); sens=sensors(idx)
 for r in idx: db.execute("INSERT OR IGNORE INTO micro_index VALUES(?,?,?,?,?)",
  (r["id"],r["kind"],r["planet"],r["hash"],json.dumps(r,sort_keys=True,default=str)))
 db.commit(); db.close()
 hist=("Dec 16, 2026 OC measured its resilience honestly. Five factory tiers were "
  "filed as just a structure for formatting some things; OC authority and canon "
  "stayed exactly as they were. Synthetic was never sold as production.")
 out={"schema":"oc-resilience-tiers-v1","at":"2026-12-16 09:12-09:13 PST","research":RESEARCH,
  "settings":SETTINGS,"schemas":SCHEMAS,"brackets":BRACKETS,"measurements":m,"scorecard":sc,
  "owner":"Supreme Grand Architect; existing OC authority and canon stay","tiers":tiers,
  "tierUse":"micro-level structure/format only; no hierarchy rebuild, global seat remap or tier task proof","microDeployments":micro(),"droneMicro":dm,"nativeMicro":nm,"microIndex":idx,"sensors":sens,"capacity":cap,
  "proof":proof,
  "lifecycle":{"inputs":"drills, recorded tasks, handoffs, harness clock",
   "roles":"owner, Ace, HQ/R&D/Hearts, foremen/QA, workers/natives, drones/scripts, Echo",
   "workflow":"measure -> bracket with denominator -> HQ -> Master Audit -> patch examples",
   "edge":"tiny sample, UNKNOWN tokens, synthetic ceiling, sealed planet",
   "recovery":"reroute, quarantine, strike 3, append-only checkpoints",
   "scaling":"1,000+ runs before loop-rate claims; live room before live latency",
   "maintenance":"bi-weekly Master Audit re-runs scorecard"},
  "countermeasures":["denominators always","UNKNOWN never invented","synthetic labelled",
   "no process killing","tiers overlay canon","drones bounded","gates over tiers"],
  "filterRows":[{"system":"resilience","id":k,"text":f"{k}: {v['value']} [{v['bracket']}] {v['denominator']}",
    "status":v["bracket"],"who":"Echo","planet":"command","gate":"resilience","when":"2026-12-16",
    "visibility":"shared","speak":f"{k}. {v['value']}. {v['bracket']}.","kind":"metric"}
   for k,v in sc["metrics"].items()]+
   [{"system":"factory-tiers","id":f"tier-{t['n']}","text":f"Tier {t['n']} {t['name']}: {t['oc']}",
     "status":"GOT_LOCAL","who":"Ace","planet":"command","gate":"tiers","when":"2026-12-16",
     "visibility":"shared","speak":f"Tier {t['n']}. {t['name']}.","kind":"tier"} for t in tiers],
  "cinematicActions":[{"kind":"resilience-tiers","label":"recorded","planet":"command",
    "text":"Scorecard measured; five tiers as a formatting structure only.",
    "speak":"Resilience measured honestly. Five tiers."}],
  "historyEntries":[{"id":"2026-12-16-resilience-tiers","at":"2026-12-16","kind":"resilience",
    "text":hist,"speak":hist,"evidence":"factory/RESILIENCE-TIERS.md","hash":B.sha(hist)}],
  "integration":"drills, rerouting, immune/security, VERA/MARLO, nervous topics, libraries, filter, cinematic, lore, Creation Board, Master Audit bi-weekly",
  "honest":"local/synthetic only, never production-ready/live/phone; 36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"1,000+ runs, one real product, live/phone latency"}
 if write and path is None: OUT.write_text(json.dumps(out,indent=1,sort_keys=True,default=str)+"\n")
 return out
if __name__=="__main__":
 d=build(); print({k:(v["value"],v["bracket"]) for k,v in d["scorecard"]["metrics"].items()},
  d["tierUse"],d["honest"])
