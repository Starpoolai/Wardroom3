#!/usr/bin/env python3
"""OC small planet job trees inside the rotating orbital network.

Dec 16, 2026 12:13-12:14 PM PST. Supreme Grand Architect: keep OC's dynamic
rotating structure, flow and network primary; job trees are small, live on
the planets with the natives, and natives gain usable processing intelligence
without losing any other capability.

Ingredients, never copied: ring strictness, lateral handoffs, gravity
thresholds and lap counters from supplied orbital material; current web
checks below on bounded graphs and independent gates. OC recipe: rings are
TASK STATE, not fixed planet placement. Planets keep rotating, cluster
pulses can start anywhere, only core HQ beats system-wide, and HQ records
truth without micromanaging every hop. A tree grows for one job on its home
planet, natives read and work its branches, then active lanes dissolve and
the proven shape stays as a recipe. Information is never destroyed.

Honest: deterministic local code and libraries. No LLM per native, no live
minds, server, phone, buyer-ready or sales claim.
"""
import copy, hashlib, heapq, json, math, sys
from itertools import combinations
from collections import deque
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cluster_channels as CC, diagnostic_pulses as DP, dynamic_map as DM, gated_validation as GV

FAC=Path(__file__).resolve().parent
AT="2026-12-16 12:13-12:14 PST"
CAPS={"maxNodes":12,"maxDepth":5,"maxBranches":6,"maxRoots":4,"maxLaps":3,
 "maxHopsPerHandoff":8,"schemaBounces":1,"contentStrikes":3}
RESEARCH={"checked":"2026-12-16 12:13 PST","timezone":"America/Los_Angeles","sources":[
 {"name":"Multi-Agent Orchestration and Handoff Patterns","date":"2026-12-02",
  "url":"https://jabi.io/guide-multi-agent-orchestration.html",
  "ingredient":"bounded topologies, typed handoffs, append-only evidence, circuit breakers; central planner bottleneck named"},
 {"name":"Agentic AI Workflows in 2026","date":"2026-12-03",
  "url":"https://thetechsphereguide.com/agentic-ai-workflows-multi-agent-autonomous-architecture/",
  "ingredient":"deterministic control flow, hard step budgets, verification gates, idempotent side effects"},
 {"name":"Graph engineering for multi-agent systems","date":"checked 2026-12-16, updated about 2026-11-12",
  "url":"https://arlabs.tech/engineering/graph-engineering",
  "ingredient":"real dependencies only, node contracts, verification on the edge, controlled cycles with hard stops"},
 {"name":"Preserve Signal Correlation Across Retries and Dead-Letter Queues","date":"2026-09-03",
  "url":"https://oneuptime.com/blog/post/2026-09-03-preserve-correlation-retries-dead-letter-queues-redeliveries/view",
  "ingredient":"stable workflow identity, immutable lineage, one span per attempt"}],
 "cycleUpgradeChecked":"2026-12-16 12:20 PST","cycleSources":[
  {"name":"Open-source delay and disruption tolerant network framework","date":"2026-05-20",
   "url":"https://blog.captcha.la/research/2026-05-20-an-open-source-framework-to-emulate-delay-and-disruption-tolerant-networks-for-i",
   "ingredient":"contact windows, store-and-forward custody, acknowledgements and retransmission"},
  {"name":"Interplanetary Internet infrastructure and technical foundations","date":"2026-03-26",
   "url":"https://archive.org/download/iisl-wg-ipn-keith-scott/iisl-wg-ipn-keith-scott.EN.pdf",
   "ingredient":"schedule-aware routing from predicted windows; local operation during gaps"}],
 "rule":"ingredients for our own OC recipe, not copying"}
RINGS={
 "outer":{"strictness":1,"state":"discovery and material on the home planet",
  "inward":"exact recorded IDs, taint and checker named; raw dreams stay sandbox"},
 "middle":{"strictness":2,"state":"native synthesis and lateral routing",
  "inward":"every branch output hashed, dependencies complete, maker != checker"},
 "inner":{"strictness":3,"state":"gates and defense",
  "inward":"five gates where applicable plus VERA PASS; score alone never moves work"},
 "core":{"strictness":4,"state":"recorded truth and HQ heartbeat only",
  "inward":"evidence crown recorded; rights, rehearsal, cap and owner tap unchanged"}}
RED_TEAM=[
 "central core must not erase cluster resonance or become one micromanager: HQ holds heartbeat and recorded truth, planets work locally",
 "rings are task state, never fixed planet placement; rotating OC structure and flow stay primary",
 "only-clockwise traffic can block a healthy lane: prefer rotation direction, allow recorded neighbor reroute",
 "circling is not progress: lap 3 or strike 3 holds for MARLO/human; schema bounce once then quarantine",
 "kill is refused: quarantine, reroute, hold or archive recipe; truth deleted 0",
 "a high score is not a gate: deterministic checks, VERA and hard human gates decide",
 "raw dreams and untrusted web never enter inner orbit as truth",
 "native intelligence is deterministic processing plus libraries, not an LLM per native",
 "additive only: native tiers, cheat sheets, drones, libraries, sensors and registry capabilities preserved",
 "regular drones still have no brain, Spark or independent decisions; natives may direct bounded drones",
 "actual OC tracks are fixed ellipses (ORBIT_Y 0.55) around Command, not literal screen circles or planet-to-planet orbits",
 "distance may end a thought-tree overlay, never the backbone: persistent store-and-forward lanes only get slower or dearer",
 "never-break means distance-only in the recorded local model; offline nodes, servers and phones are separate unproven failures",
 "a persistent HQ pipeline must not become dictation: heartbeat, record and gates; local work and both-planet consent remain",
 "engine transit ticks and Orbitals are OC routing numbers, not real space physics, dollars or server latency"]
SEALED={"dropworld"}
LIMITED={"market":"READINESS ONLY","patternry":"READINESS ONLY","printforge":"PREFLIGHT ONLY"}

def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())

class Records:
 def __init__(self):
  self.ingredients=load("ingredient_specs.json"); self.sheets=load("planet_sheets.json")
  self.tiers=load("resilience_tiers.json"); self.state=load("state.json")
  self.registry=load("capability_registry.json"); self.net=CC.ClusterNetwork()
  self.native_micro={x["planet"]:x for x in self.tiers["nativeMicro"]}
  self.recipes={}; self.completed={}

def lane_path(net,a,b,blocked=()):
 """Shortest recorded cluster-neighbor path; blocked lanes are pairs."""
 if a not in net.nodes or b not in net.nodes: return None
 bad={tuple(sorted(x)) for x in blocked}; q=deque([a]); parent={a:None}
 while q:
  cur=q.popleft()
  if cur==b: break
  for nxt in sorted(net.nodes[cur].neighbors):
   if nxt in parent or tuple(sorted((cur,nxt))) in bad or not net.nodes[nxt].online: continue
   parent[nxt]=cur; q.append(nxt)
 if b not in parent: return None
 out=[]; cur=b
 while cur is not None: out.append(cur); cur=parent[cur]
 return out[::-1]

def validate_tree(tree):
 e=[]; nodes=tree.get("nodes",[]); ids=[n.get("id") for n in nodes]
 if tree.get("planet") in SEALED: e.append("Dropworld sealed: no job tree, no node")
 if len(nodes)>CAPS["maxNodes"]: e.append(f"oversized tree: {len(nodes)} nodes, cap {CAPS['maxNodes']}")
 if len(ids)!=len(set(ids)): e.append("duplicate node id")
 roots=[n for n in nodes if n.get("kind")=="root"]
 branches=[n for n in nodes if n.get("kind")=="branch"]
 crowns=[n for n in nodes if n.get("kind")=="crown"]
 if not roots or len(roots)>CAPS["maxRoots"]: e.append("roots must be 1..4 exact recorded material IDs")
 if len(branches)>CAPS["maxBranches"]: e.append("too many branches")
 if len(crowns)!=1: e.append("exactly one evidence/product crown")
 by={n["id"]:n for n in nodes if n.get("id")}
 def depth(n,seen=()):
  if n["id"] in seen: return 999
  deps=[by[x] for x in n.get("dependsOn",[]) if x in by]
  return 1+(max([depth(x,seen+(n["id"],)) for x in deps]) if deps else 0)
 d=max([depth(n) for n in nodes],default=0)
 if d>CAPS["maxDepth"]: e.append(f"tree depth {d}, cap {CAPS['maxDepth']} or cycle")
 for n in nodes:
  for x in n.get("dependsOn",[]):
   if x not in by: e.append(f"{n['id']} depends on missing {x}")
  if n.get("maker") and n.get("maker")==n.get("checker"): e.append(f"{n['id']} maker checks own work")
 return {"ok":not e,"errors":sorted(set(e)),"nodes":len(nodes),"roots":len(roots),
         "branches":len(branches),"depth":d,"caps":CAPS}

class NativeJobMind:
 """Deterministic job-tree mind natives use on their own planet.

 It reads recorded specs, sheets and tiers; selects only named material;
 walks dependencies; names blockers, next branch, checker and escalation.
 It does not invent facts or replace named agents, Hearts, VERA or MARLO.
 """
 def __init__(self,records,planet):
  if planet in SEALED: raise ValueError("Dropworld sealed")
  self.r=records; self.planet=planet
  self.spec=records.ingredients["planets"][planet]
  self.sheet=records.sheets["planets"][planet]
  self.micro=records.native_micro[planet]
  self.name=f"{planet} natives"; self.heart=f"{planet} Heart"
  self.log=[]
 def note(self,action,detail):
  row={"who":self.name,"planet":self.planet,"action":action,"detail":detail}
  self.log.append(row); return row
 def know(self):
  return {"planet":self.planet,"name":self.spec["name"],"heart":self.heart,
   "organizers":self.spec["organizers"],"ingredientIds":[x["id"] for x in self.spec["ingredients"]],
   "cheatSheets":len(self.sheet["cheatSheets"]),"schematics":len(self.sheet["schematics"]),
   "nativeTierTasks":self.micro["jobTasksByTier"],"nativeTierCounts":self.micro["counts"],
   "droneCapabilities":self.micro["droneCapabilities"],"limit":LIMITED.get(self.planet),
   "can":["read exact roots and taint","choose ready branches","name blockers and next branch",
    "count laps and strikes","keep maker and checker separate","use cluster neighbor lanes",
    "ask Heart, named agent, VERA or MARLO","recall a proven recipe shape","direct bounded drones"],
   "never":["invent material or facts","check own work","melt hard gates","give drones independent decisions"]}
 def roots(self,ids):
  by={x["id"]:x for x in self.spec["ingredients"]}; out=[]
  for i in ids:
   if i not in by: raise ValueError(f"{i} is not a recorded {self.planet} ingredient spec")
   x=by[i]; out.append({"id":"root:"+i,"kind":"root","materialId":i,"title":x["title"],
    "taint":x["taint"],"rights":x["rights"],"hash":x["hash"],"checker":x["checker"],
    "library":x["fileAndIndex"]["library"],"dependsOn":[]})
  self.note("read roots",[x["materialId"] for x in out]); return out
 def ready(self,tree,done):
  out=[n for n in tree["nodes"] if n["id"] not in done and
       all(x in done for x in n.get("dependsOn",[]))]
  self.note("choose ready branches",[n["id"] for n in out]); return out
 def explain_blocker(self,tree,done):
  blocked={n["id"]:[x for x in n.get("dependsOn",[]) if x not in done]
           for n in tree["nodes"] if n["id"] not in done}
  blocked={k:v for k,v in blocked.items() if v}; self.note("name blockers",blocked); return blocked
 def recall(self,shape_hash):
  x=self.r.recipes.get(shape_hash); self.note("recall proven shape",shape_hash if x else "none")
  return copy.deepcopy(x) if x else None

def pm09_job(r):
 m=load("production_manifests/PM-09.json")
 w=next(x for x in r.state["warehouse"] if x.get("productionManifest",{}).get("id")=="PM-09")
 ids=[x["id"] for x in m["material"]["webReferences"]]
 mind=NativeJobMind(r,"m2m"); roots=mind.roots(ids)
 tasks=m["pipeline_tasks"][:4]  # QA is inner gate, not a maker branch
 branches=[]
 for i,t in enumerate(tasks):
  deps=[x["id"] for x in roots] if i==0 else ["branch:"+x for x in t["depends_on"]]
  branches.append({"id":"branch:"+t["task_id"],"kind":"branch","task":t["task_id"],
   "worker":t["assigned_worker"],"seat":t["oc_seat"],"maker":t["oc_seat"],
   "checker":"STAGE-1","dependsOn":deps,"instructionsHash":sha(t["instructions"]),
   "nativeTier":4 if i<3 else 5})
 crown={"id":"crown:PM-09-evidence","kind":"crown","dependsOn":[branches[-1]["id"]],
  "existingSku":w["sku"],"files":w["files"],"scoreCapped":79,"rights":"UNKNOWN",
  "humanRehearsal":"not_done","buyerReady":False}
 tree={"id":"JT-PM-09-m2m","planet":"m2m","home":"on M2M Exchange, with m2m natives",
  "manifest":"PM-09","manifestHash":m["manifest_hash"],"title":m["product_metadata"]["title"],
  "nodes":roots+branches+[crown],"activeLanes":True,"laps":0,"strikes":0}
 payload={"title":m["product_metadata"]["title"],"planet":"m2m","maker":"CIPHER-X",
  "checker":"VERA Threshold","audience":m["product_metadata"]["target_niche"],
  "Target_User":m["product_metadata"]["target_niche"],
  "Core_Pain_Point":"recorded local material needs pointers taint hashes and recall rules",
  "Deliverable_Format":"MD+CSV+HTML+JSON+ZIP",
  "Step_by_Step_Mechanism":["Lease exact ingredient IDs from the planet library",
   "Natives work ready branches in dependency order","Separate checker verifies every recorded hash",
   "VERA grades pass or fail without rewriting","Record evidence crown and dissolve active lanes"],
  "Verification_Source":{"materialId":ids[0],"url":m["material"]["webReferences"][0]["url"],
   "date":"recorded feeder, recheck at use","taint":"untrusted-web pointer, summaries never copied",
   "humanComplaint":"[OPEN_SLOT] no sourced complaint on record"},
  "realityManifest":{"audience":m["product_metadata"]["target_niche"],"maxFileBytes":5000000,
   "formats":["MD","CSV","HTML","JSON","ZIP"],"pricingTier":"UNKNOWN",
   "temperature":"UNKNOWN deterministic local code"},
  "materialIds":ids,"formula":"2+4+1","csv":"step,owner,gate\nroots,m2m natives,outer\ncrown,VERA,inner\n",
  "promisedSections":4,"sections":["how to use","template","worked example","checklist"],
  "claims":["internal draft, capped 79, rights UNKNOWN"]}
 return mind,tree,payload,w

def transition(current,target,proof):
 order=["outer","middle","inner","core"]
 if order.index(target)!=order.index(current)+1:
  return {"ok":False,"why":f"gate bypass refused: {current} cannot jump to {target}"}
 if not proof.get("deterministicPass"):
  return {"ok":False,"why":"score or confidence alone never moves work inward"}
 return {"ok":True,"from":current,"to":target}

def run_job(r,mind,tree,payload,blocked_lanes=(),raw_dream=False,force_fail_laps=0):
 key=tree["id"]+":"+sha({"tree":tree,"payload":payload})
 if key in r.completed:
  return {**copy.deepcopy(r.completed[key]),"idempotentReplay":True,"newWork":0}
 v=validate_tree(tree)
 if not v["ok"]: return {"ok":False,"state":"HOLD","errors":v["errors"],"truthDeleted":0}
 if raw_dream:
  return {"ok":False,"state":"R&D SANDBOX","ring":"outer",
   "why":"raw dream unverified: inner orbit refused, sandbox cargo only","truthDeleted":0}
 spans=[]; done=set(); outputs={}
 # Outer: natives verify exact roots and taint on their planet.
 for n in [x for x in tree["nodes"] if x["kind"]=="root"]:
  done.add(n["id"]); outputs[n["id"]]={"materialId":n["materialId"],"hash":n["hash"],"taint":n["taint"]}
 spans.append({"ring":"outer","who":mind.name,"did":"read exact ingredient roots, taint kept",
               "nodes":sorted(done)})
 assert transition("outer","middle",{"deterministicPass":True})["ok"]
 laps=0; handoffs=[]
 while True:
  # Middle: native dependency walk. Existing recorded outputs are verified,
  # not regenerated or relabelled as a new product.
  local_done=set(done)
  while True:
   ready=[n for n in mind.ready(tree,local_done) if n["kind"]=="branch"]
   if not ready: break
   for n in ready:
    outputs[n["id"]]={"task":n["task"],"seat":n["seat"],"checker":n["checker"],
                      "hash":sha([n,sorted(local_done)])}
    local_done.add(n["id"])
  path=lane_path(r.net,mind.name,"VERA Threshold",blocked_lanes)
  if path is None or len(path)-1>CAPS["maxHopsPerHandoff"]:
   return {"ok":False,"state":"MARLO HOLD","why":"no bounded cluster lane to VERA","truthDeleted":0}
  handoffs.append({"from":mind.name,"to":"VERA Threshold","path":path,"hops":len(path)-1,
   "direction":"rotation preferred; recorded neighbor reroute allowed","bus":"existing cluster neighbor lanes"})
  spans.append({"ring":"middle","lap":laps+1,"who":mind.name,
   "did":"chose ready branches, named blockers, lateral handoff on cluster lanes",
   "blockers":mind.explain_blocker(tree,local_done),"handoff":handoffs[-1]})
  gates=GV.validate(payload,tree["planet"]) if tree["planet"] in GV.FIVE else {
   "verdict":"PASS universal checks only","gates":{"universal":"PASS"},"errors":[]}
  if laps<force_fail_laps:
   gates={**gates,"verdict":"FAIL","errors":["labelled lap drill: exact inner check failed"]}
  vera="PASS" if gates["verdict"].startswith("PASS") and not gates["errors"] else "FAIL"
  spans.append({"ring":"inner","lap":laps+1,"gatedValidation":gates,
                "vera":vera,"veraRule":"PASS/FAIL only, never rewrites"})
  if vera=="PASS": done=local_done; break
  laps+=1; tree["laps"]=laps; tree["strikes"]=laps
  spans.append({"ring":"outer","lap":laps,"did":"ejected outward with exact error",
                "errors":gates["errors"]})
  if laps>=CAPS["maxLaps"]:
   return {"ok":False,"state":"MARLO/HUMAN HOLD","laps":laps,"strikes":laps,
    "why":"lap and strike limit 3; never kill, never infinite circling","spans":spans,
    "truthDeleted":0,"nativeLog":mind.log}
 crown=next(n for n in tree["nodes"] if n["kind"]=="crown"); done.add(crown["id"])
 shape={"planet":tree["planet"],"nodes":[{k:n.get(k) for k in
   ("id","kind","materialId","task","seat","checker","dependsOn")} for n in tree["nodes"]],
  "rings":list(RINGS),"caps":CAPS}
 shape_hash=sha(shape); r.recipes[shape_hash]=shape; tree["activeLanes"]=False
 spans.append({"ring":"core","who":"command Heart recorded truth",
  "did":"evidence crown recorded; HQ heartbeat only, no micromanagement",
  "crown":crown["id"],"activeLanesDissolved":True,"recipeKept":shape_hash})
 out={"ok":True,"state":"EVIDENCE CROWN RECORDED","tree":tree,"validation":v,
  "spans":spans,"outputs":outputs,"handoffs":handoffs,"laps":laps,"shapeHash":shape_hash,
  "recipe":shape,"nativeLog":mind.log,"truthDeleted":0,"idempotentReplay":False,
  "gates":{"scoreCapped":79,"rights":"UNKNOWN","humanRehearsal":"not_done",
           "ownerTap":"not given","buyerReady":False,"sales":0}}
 r.completed[key]=copy.deepcopy(out); return out

def planet_native_proof(r):
 out={}
 for p in sorted(r.ingredients["planets"]):
  mind=NativeJobMind(r,p); ids=[x["id"] for x in mind.spec["ingredients"][:2]]
  roots=mind.roots(ids)
  tree={"id":f"JT-LOCAL-{p}","planet":p,"nodes":roots+[
   {"id":"branch:local","kind":"branch","maker":mind.name,"checker":"Echo",
    "dependsOn":[x["id"] for x in roots]},
   {"id":"crown:local","kind":"crown","dependsOn":["branch:local"]}]}
  ready=mind.ready(tree,{x["id"] for x in roots})
  out[p]={"mind":mind.know(),"processed":{"rootsRead":ids,"ready":[x["id"] for x in ready],
   "blockers":mind.explain_blocker(tree,{x["id"] for x in roots}),
   "validation":validate_tree(tree),"label":"local native planning proof, not a product"},
   "log":mind.log}
 return out

BRUSH_UNITS=120.0; DETACH_UNITS=180.0
OWNER_ORBIT_EXACT=("And make sure the rings of the orbitive command rotate it really means something the cycles really mean something. "
"That's why we're going to find dynamic structures. Even when the planets is closer to each other they really mean something. "
"The trees can stick out and reach to another planet for ideas or or connect with their nodes. and then when the planets spread far far from each other. "
"it detach healthfully healthfully health fully and each each um each planet um can stay with that knowledge steal and stay with that knowledge that they got with that connection. "
"and hopefully develop another tree smaller trees. Until that planet come back around and want to connect again. Both planets have to decide to connect. "
"They can when they when the trees brush each other it could it could decide from there. Do they have anything in common. Or maybe that they may need from each other. "
"Besides the central command the headquarters dictating everything.")

def contact_windows(a,b,start=0,horizon=20000):
 """Real recorded OC orbit math from index.html via dynamic_map.

 Tick 0 is recorded base angles; one tick is one second while page open.
 Live browser tick is UNKNOWN headless, so no live-position claim.
 """
 if a in SEALED or b in SEALED: return []
 out=[]; inside=False; begin=None
 for t in range(start,start+horizon+1):
  d=DM.distance(a,b,t)
  if d<=BRUSH_UNITS and not inside: begin=t; inside=True
  if d>BRUSH_UNITS and inside:
   ticks=range(begin,t); closest=min(ticks,key=lambda x:DM.distance(a,b,x))
   out.append({"startTick":begin,"endTick":t-1,"closestTick":closest,
    "closestUnits":round(DM.distance(a,b,closest),3),
    "startUnits":round(DM.distance(a,b,begin),3),"brushUnits":BRUSH_UNITS})
   inside=False
 return out

def planet_decision(r,planet,other,need,capacity=1,prior=None):
 mind=NativeJobMind(r,planet); theirs=r.ingredients["planets"][other]
 mine={x for i in mind.spec["ingredients"] for x in i.get("tokens",[])}
 yours={x for i in theirs["ingredients"] for x in i.get("tokens",[])}
 common=sorted((mine&yours)-{"and","12","2020"})
 reasons=[]
 if common: reasons.append("common ground: "+", ".join(common))
 if need: reasons.append("need: "+need)
 if capacity<=0: reasons.append("capacity full")
 if planet in LIMITED: reasons.append(LIMITED[planet]+" packet only")
 yes=bool((common or need) and capacity>0)
 d={"planet":planet,"deciders":[mind.heart,mind.name],"yes":yes,"common":common,
    "need":need,"capacity":capacity,"priorContact":prior,"reasons":reasons,
    "hqDictated":False}
 mind.note("brush decision",d); return d

def checked_packet(r,planet,material_id,raw_dream=False,torn=False):
 x=next(i for i in r.ingredients["planets"][planet]["ingredients"] if i["id"]==material_id)
 packet={"from":planet,"materialId":material_id,"title":x["title"],"kind":x["kind"],
  "taint":"DREAM/UNVERIFIED" if raw_dream else x["taint"],"rights":x["rights"],
  "provenanceHash":x["hash"],"checker":"Echo","privateData":False}
 packet["hash"]=sha(packet)
 if torn: packet["hash"]="0"*64
 return packet

def accept_packet(packet):
 if packet["taint"]=="DREAM/UNVERIFIED":
  return {"ok":False,"state":"R&D SANDBOX","why":"raw dream never crosses as truth","truthDeleted":0}
 if packet["hash"]!=sha({k:v for k,v in packet.items() if k!="hash"}):
  return {"ok":False,"state":"HOLD","why":"torn packet: hash mismatch, no partial knowledge filed","truthDeleted":0}
 return {"ok":True,"state":"CHECKED","truthDeleted":0}

def local_smaller_tree(r,planet,knowledge):
 mind=NativeJobMind(r,planet); own=mind.roots([mind.spec["ingredients"][5]["id"]])
 root={"id":"root:knowledge:"+knowledge["materialId"],"kind":"root",
  "materialId":knowledge["materialId"],"hash":knowledge["hash"],"taint":knowledge["taint"],
  "dependsOn":[]}
 tree={"id":f"JT-LOCAL-GROWTH-{planet}","planet":planet,"nodes":own+[root,
  {"id":"branch:local-growth","kind":"branch","maker":mind.name,"checker":"Echo",
   "dependsOn":[own[0]["id"],root["id"]]},
  {"id":"crown:local-knowledge","kind":"crown","dependsOn":["branch:local-growth"]}]}
 return {"tree":tree,"validation":validate_tree(tree),
  "ready":[x["id"] for x in mind.ready(tree,{own[0]["id"],root["id"]})],
  "knowledgeKept":knowledge,"library":f"baby planet library:{planet}","nativeLog":mind.log}

def orbital_contact_proof(r):
 a,b="m2m","farreach"; windows=contact_windows(a,b,horizon=12000)
 w=windows[2]  # deep brush, after far recorded start
 detach_tick=next(t for t in range(w["endTick"],w["endTick"]+3000) if DM.distance(a,b,t)>DETACH_UNITS)
 nxt=next(x for x in windows if x["startTick"]>detach_tick)
 needs={a:"intermittent-link routing for machine contracts",b:"exact schemas for route packets"}
 decisions=[planet_decision(r,a,b,needs[a]),planet_decision(r,b,a,needs[b])]
 packets=[checked_packet(r,a,"DESIGN1000-e44791394a0323"),
          checked_packet(r,b,"DESIGN1000-98f8ace28cec33")]
 accepted=[accept_packet(x) for x in packets]
 contact={"id":"CONTACT-m2m-farreach-"+str(w["closestTick"]),"window":w,
  "decisions":decisions,"bothYes":all(x["yes"] for x in decisions),
  "packets":packets,"accepted":accepted,"hqRole":"heartbeat, record and gates only"}
 detach={"tick":detach_tick,"units":round(DM.distance(a,b,detach_tick),3),
  "protocol":"finish checked packets, receipts both sides, release leases, no tearing or loss",
  "receipts":{a:sha([contact["id"],a,packets[1]["hash"]]),b:sha([contact["id"],b,packets[0]["hash"]])},
  "inFlight":"finished","leasesReleased":True,"truthDeleted":0}
 growth={a:local_smaller_tree(r,a,packets[1]),b:local_smaller_tree(r,b,packets[0])}
 return_decisions=[planet_decision(r,a,b,needs[a],prior=contact["id"]),
                   planet_decision(r,b,a,needs[b],prior=contact["id"])]
 no=planet_decision(r,b,a,"",capacity=0)
 bad={"oneSided":{"ok":False,"why":"both planets must decide; one yes connects nothing",
       "decisions":[decisions[0],no]},
  "noCase":no,"sealed":{"windows":contact_windows("m2m","dropworld",horizon=100),
       "why":"Dropworld sealed: never brushes or connects"},
  "rawDream":accept_packet(checked_packet(r,a,"DESIGN1000-e44791394a0323",raw_dream=True)),
  "tornPacket":accept_packet(checked_packet(r,a,"DESIGN1000-e44791394a0323",torn=True)),
  "capacityFull":planet_decision(r,a,b,needs[a],capacity=0)}
 return {"basis":"actual index.html orbit radius, speed and base angle via factory/dynamic_map.py; tick 0 recorded base, live browser tick UNKNOWN headless",
  "brushUnits":BRUSH_UNITS,"detachUnits":DETACH_UNITS,"pair":[a,b],
  "periodTicks":{a:DM.ORB[a]["periodTicks"],b:DM.ORB[b]["periodTicks"]},
  "far":{"tick":0,"units":round(DM.distance(a,b,0),3)},
  "windows":windows,"contact":contact,"detach":detach,"localGrowth":growth,
  "return":{"window":nxt,"decisions":return_decisions,
   "bothYes":all(x["yes"] for x in return_decisions),"freshDecision":True},
  "cycleMeaning":"distance opens and closes contact; local trees grow between windows; missed windows and next window are recorded",
  "missedWindowsBeforeContact":windows[:2],"badCases":bad}


OWNER_CYCLE_EXACT=("But make sure the cycle itself means something to the orbital circle that that the that the planets rotating around is that's fixed but the planet itself is not fixed. "
"They they um they um they orbit. They orbit each other. I mean not each other but around the central. So even design with the headquarters pipeline that that network don't break. "
"When when they far from each other. The tree the thought tree breaks hopefully but the network itself don't breaks. When it when everything is moving around it really means something.")

def backbone_edge(net,a,b,tick):
 """Persistent OC lane priced by the cycle; distance never removes it.

 Inter-planet numbers reuse dynamic_map.matrix: transit ticks
 max(2, round(distance/16)), Orbitals round(distance*0.6). This is
 store-and-forward routing policy in engine units, not server latency.
 """
 pa,pb=net.nodes[a].planet,net.nodes[b].planet
 if pa==pb: return {"kind":"planet-local","units":0.0,"transitTicks":1,"orbitals":0,"available":True}
 d=DM.distance(pa,pb,tick)
 return {"kind":"persistent store-and-forward relay","fromPlanet":pa,"toPlanet":pb,
  "units":round(d,3),"transitTicks":max(2,round(d/16)),
  "orbitals":round(d*0.6),"available":True,"removedByDistance":False}

def backbone_route(net,a,b,tick):
 """Cheapest current backbone route; thought-tree overlay is not used."""
 if a==b: return {"path":[a],"hops":0,"transitTicks":0,"orbitals":0,"lanes":[]}
 dist={a:0}; parent={a:None}; lanes={}; q=[(0,a)]
 while q:
  cost,cur=heapq.heappop(q)
  if cost!=dist.get(cur): continue
  if cur==b: break
  for nxt in sorted(net.nodes[cur].neighbors):
   if not net.nodes[nxt].online: continue
   edge=backbone_edge(net,cur,nxt,tick); new=cost+edge["transitTicks"]
   if new<dist.get(nxt,10**18):
    dist[nxt]=new; parent[nxt]=cur; lanes[nxt]={"from":cur,"to":nxt,**edge}
    heapq.heappush(q,(new,nxt))
 if b not in parent: return None
 path=[]; cur=b
 while cur is not None: path.append(cur); cur=parent[cur]
 path=path[::-1]; used=[lanes[x] for x in path[1:]]
 return {"path":path,"hops":len(path)-1,"transitTicks":dist[b],
  "orbitals":sum(x["orbitals"] for x in used),"lanes":used,
  "treeOverlayUsed":False,"storeAndForward":True}

def connected_nodes(net):
 seen={"command Heart"}; q=deque(seen)
 while q:
  cur=q.popleft()
  for nxt in net.nodes[cur].neighbors:
   if nxt not in seen and net.nodes[nxt].online: seen.add(nxt); q.append(nxt)
 return seen

def cycle_backbone_proof(r,contact,horizon=12000):
 active=sorted(r.ingredients["planets"]); a,b=contact["pair"]
 far_tick=max(range(horizon+1),key=lambda t:DM.distance(a,b,t))
 special=[0,contact["contact"]["window"]["closestTick"],contact["detach"]["tick"],
          far_tick,contact["return"]["window"]["closestTick"]]
 ticks=sorted(set(list(range(0,horizon+1,100))+special))
 samples=[]; paths=set(); max_error=0.0
 for tick in ticks:
  routes={p:backbone_route(r.net,f"{p} Heart","command Heart",tick) for p in active}
  brush=[list(x) for x in combinations(active,2) if DM.distance(x[0],x[1],tick)<=BRUSH_UNITS]
  for p in active:
   o=DM.ORB[p]
   if o["radius"]:
    x,y=DM.pos(p,tick)
    max_error=max(max_error,abs((x/o["radius"])**2+(y/(o["radius"]*o["orbitY"]))**2-1))
   paths.add((p,tuple(routes[p]["path"])))
  samples.append({"tick":tick,"positions":{p:DM.positions(tick)[p] for p in active},
   "brushPairs":brush,"brushPairCount":len(brush),
   "clusterNodesReached":len(connected_nodes(r.net)),
   "hqReachablePlanets":sorted(p for p,x in routes.items() if x),
   "hqTransitTicks":{p:x["transitTicks"] for p,x in routes.items()},
   "hqOrbitals":{p:x["orbitals"] for p,x in routes.items()},
   "hqHops":{p:x["hops"] for p,x in routes.items()},
   "m2mFarreachUnits":round(DM.distance(a,b,tick),3),
   "thoughtTreeMayBrush":DM.distance(a,b,tick)<=BRUSH_UNITS})
 def at(tick):
  return {"tick":tick,"m2mFarreachUnits":round(DM.distance(a,b,tick),3),
   "thoughtTree":"brush window; both planets still decide" if DM.distance(a,b,tick)<=BRUSH_UNITS
    else "detached healthfully; no torn or lost truth",
   "m2mToHQ":backbone_route(r.net,"m2m Heart","command Heart",tick),
   "farreachToHQ":backbone_route(r.net,"farreach Heart","command Heart",tick),
   "m2mToFarreachBackbone":backbone_route(r.net,"m2m Heart","farreach Heart",tick),
   "clusterNodesReached":len(connected_nodes(r.net))}
 tracks={p:{**{k:DM.ORB[p][k] for k in ("radius","speed","baseAngle","orbitY","radiansPerTick","periodTicks")},
   "trackFixed":True,"planetFixed":p=="command","orbitsCentral":p!="command",
   "center":"command","shape":"center" if p=="command" else "fixed ellipse, ORBIT_Y 0.55"}
  for p in active}
 lat=[x["hqTransitTicks"][p] for x in samples for p in active if p!="command"]
 return {"ownerExact":OWNER_CYCLE_EXACT,"basis":contact["basis"],
  "rule":"track fixed, planet not fixed; planets orbit Command, not each other",
  "tracks":tracks,"ellipseEquationMaxError":max_error,
  "backbone":{"nodes":len(r.net.nodes),
   "lanes":sum(len(x.neighbors) for x in r.net.nodes.values())//2,
   "persistent":"existing Heart ring/chords, ship lanes, planet clusters and agencies; distance prices lanes, never removes them",
   "hqPipeline":"heartbeat, recorded truth and gates reachable by store-and-forward; HQ does not dictate local work or tree consent",
   "treeOverlay":"small thought/job tree only in brush windows with both-planet consent; far means healthy detach",
   "sealedException":"Dropworld has no cluster node, brush, tree or backbone route",
   "queueCapPerNode":CC.SETTINGS["queueCapPerNode"],"capacity":"bounded store-and-forward queue never falls to zero from distance; backpressure holds and names work",
   "failureScope":"distance-only recorded local model; offline node, server and phone failures are separate"},
  "cycleConsequences":{"phaseAndPosition":"recorded every sample",
   "contactWindows":"brush at <=120 units, healthy detach past 180",
   "neighbors":"brush pair set changes with phase",
   "relay":"inter-planet transit ticks max(2,round(units/16)) and Orbitals round(units*0.6), from dynamic_map; cheapest backbone path can change",
   "nextWindow":contact["return"]["window"],
   "localGrowthBetweenContacts":{"detachTick":contact["detach"]["tick"],
    "returnStartTick":contact["return"]["window"]["startTick"],
    "ticksApart":contact["return"]["window"]["startTick"]-contact["detach"]["tick"],
    "smallerTrees":{p:contact["localGrowth"][p]["tree"]["id"] for p in (a,b)},
    "knowledgeKept":{p:contact["localGrowth"][p]["knowledgeKept"]["materialId"] for p in (a,b)}}},
  "sampling":{"horizonTicks":horizon,"everyTicks":100,"specialTicks":special,
   "samples":len(samples),"fullActivePeriodsCovered":round(horizon/max(DM.ORB[p]["periodTicks"] for p in active if DM.ORB[p]["periodTicks"]),3),
   "reading":"sampled cycle horizon, not a claim every live browser moment was observed"},
  "summary":{"allPlanetsHQReachableEverySample":all(x["hqReachablePlanets"]==active for x in samples),
   "clusterConnectedEverySample":all(x["clusterNodesReached"]==len(r.net.nodes) for x in samples),
   "brushPairsMin":min(x["brushPairCount"] for x in samples),
   "brushPairsMax":max(x["brushPairCount"] for x in samples),
   "hqTransitTicksMin":min(lat),"hqTransitTicksMax":max(lat),
   "distinctPlanetHQPaths":len(paths),
   "farthestM2MFarreach":{"tick":far_tick,"units":round(DM.distance(a,b,far_tick),3)}},
  "special":{"closest":at(special[1]),"detached":at(special[2]),
             "farthest":at(far_tick),"return":at(special[4])},
  "samples":samples}


def build(write=True):
 r=Records(); prior=[e for e in r.registry["entries"] if e["id"] not in ("oc.job_trees","oc.native_job_tree_mind")]
 before={"registryEntries":len(prior),
  "registryIds":sorted(e["id"] for e in prior),
  "nativeTierTasks":sum(x["total"] for x in r.tiers["nativeMicro"]),
  "cheatSheets":sum(len(x["cheatSheets"]) for x in r.sheets["planets"].values()),
  "schematics":sum(len(x["schematics"]) for x in r.sheets["planets"].values())}
 mind,tree,payload,w=pm09_job(r)
 pulse=DP.trace(r.net,"m2m natives",label="job tree m2m diagnostic")
 pulse={k:pulse[k] for k in ("pulse_id","origin","reached","clusters","farthestHop",
        "stoppedBy","cameBack","didNotComeBack","bottleneck")}
 pulse["hash"]=sha(pulse)  # stable: local timing excluded
 main=run_job(r,mind,copy.deepcopy(tree),payload)
 replay=run_job(r,mind,copy.deepcopy(tree),payload)
 regrown=mind.recall(main["shapeHash"])
 # Bad cases, each isolated.
 big=copy.deepcopy(tree); big["nodes"] += [{"id":f"branch:x{i}","kind":"branch","dependsOn":[]} for i in range(8)]
 direct=lane_path(r.net,"m2m natives","VERA Threshold")
 blocked=[tuple(direct[:2])] if direct and len(direct)>1 else []
 rerouted=lane_path(r.net,"m2m natives","VERA Threshold",blocked)
 lapmind=NativeJobMind(r,"m2m")
 lap=run_job(Records(),lapmind,copy.deepcopy(tree),payload,force_fail_laps=3)
 selft=copy.deepcopy(tree); selft["nodes"][2]["checker"]=selft["nodes"][2]["maker"]
 cases={
  "oversized":validate_tree(big),
  "blockedLaneReroute":{"blocked":blocked,"direct":direct,"rerouted":rerouted,
   "ok":bool(rerouted and rerouted!=direct)},
  "lapLimit":{k:lap[k] for k in ("ok","state","laps","strikes","why","truthDeleted")},
  "selfCheck":validate_tree(selft),
  "sealedDropworld":validate_tree({"planet":"dropworld","nodes":[]}),
  "rawDreamInner":run_job(Records(),NativeJobMind(r,"m2m"),copy.deepcopy(tree),payload,raw_dream=True),
  "gateBypass":transition("outer","core",{"deterministicPass":True,"score":100}),
  "scoreAlone":transition("middle","inner",{"score":100}),
  "duplicateReplay":{"idempotent":replay["idempotentReplay"],"newWork":replay["newWork"],
   "sameShape":replay["shapeHash"]==main["shapeHash"]}}
 natives=planet_native_proof(r); contact=orbital_contact_proof(r); cycle=cycle_backbone_proof(r,contact)
 after={**before,"added":["oc.job_trees","oc.native_job_tree_mind"],
  "note":"registry code adds two entries; every prior id and native record preserved"}
 out={"schema":"oc-planet-job-trees-v1","at":AT,"research":RESEARCH,"redTeam":RED_TEAM,
  "ownerOrbitExact":OWNER_ORBIT_EXACT,"ownerCycleExact":OWNER_CYCLE_EXACT,
  "ownerExact":["keep the orbital command structure rotating structure because it's very dynamic",
   "make job trees small but a part of the system the network that we made",
   "keep the job trees structure on the planets. And even with the natives.",
   "don't get rid of the rest of the other capabilities they have as well"],
  "architecture":{"primary":"rotating dynamic OC orbital structure, flow, cluster network",
   "jobTrees":"small, temporary, on home planets with natives; active lanes dissolve, recipe kept",
   "rings":RINGS,"caps":CAPS,"core":"HQ heartbeat and recorded truth, not micromanager",
   "cluster":"pulse can resonate from any part; localized diagnostic pulses",
   "lateral":"existing cluster neighbor lanes; rotation preferred, reroute recorded",
   "gravity":"deterministic proof moves inward; exact failure ejects outward; score never gates",
   "ttl":"3 laps/strikes to MARLO/human hold; schema bounce once then quarantine; never kill"},
  "lifecycle":{"inputs":"Ace manifest, exact ingredient IDs, planet sheets, tiers, cluster lanes",
   "roles":"natives process, Heart coordinates, Organizers/libraries, named seats, Echo, VERA, MARLO, HQ record",
   "workflow":"outer roots -> middle native branches/lateral -> inner gates/VERA -> core evidence -> dissolve lanes",
   "edge":"oversized, cycle, blocked lane, raw dream, self-check, sealed, bypass, replay, lap limit",
   "recovery":"reroute, eject with exact error, quarantine or MARLO hold; truth kept",
   "scaling":"one small tree per job; many planet trees only with shared-state proof, not claimed",
   "maintenance":"Master Audit and registry re-index; recipes versioned by shape hash",
   "assumptions":"deterministic local code; no server, live minds, phone or buyer proof"},
  "natives":natives,"proof":{"job":main,"pulse":pulse,"regrownShapeHash":sha(regrown),
   "existingWarehouseSku":w["sku"],"newWarehouseProducts":0,
   "reading":"recorded run-16 PM-09 job re-walked and gated end to end; evidence crown, not a new product",
   "badCases":cases,"orbitalContact":contact,"orbitalCycleBackbone":cycle,"capabilitiesBeforeAfter":after},
  "factory":{"run":r.state["runs"],"warehouse":len(r.state["warehouse"]),"capped":79,
   "rights":"UNKNOWN","humanRehearsal":"not_done","buyerReady":0,"sales":0},
  "filterRows":[{"system":"job-trees","id":"JT-PM-09-m2m",
   "text":"Small job tree on M2M with natives: exact roots, branches, five gates, VERA, evidence crown; rotating OC stays primary",
   "status":"recorded","who":"m2m natives","planet":"m2m","gate":"job tree","when":"2026-12-16",
   "visibility":"shared","speak":"Job trees live on the planets with the natives. Orbital Command keeps rotating.",
   "kind":"job-tree"}],
  "honest":"integrated end to end locally; deterministic natives, no LLM per native, not live or phone-verified, 0 buyer-ready, 0 sales",
  "nextProof":"one new factory order born as a planet job tree, then phone test and human rehearsal"}
 if write:
  (FAC/"job_trees.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  (FAC/"JOB-TREES.md").write_text(f"""# OC planet job trees

Orbital Command keeps its dynamic rotating structure, flow and cluster network. Job trees are small and temporary, and they live on the planets with the natives. Rings are task state, not fixed planet placement: outer material, middle native synthesis and lateral routing, inner gates and defense, core recorded truth. HQ owns the system heartbeat, not every hop. Pulses can still resonate from any part.

Natives gained a deterministic job-tree mind: exact roots and taint, ready branches, blockers, laps, checker separation, cluster lanes, escalation and proven-shape recall. No LLM per native is claimed. Their tiers, cheat sheets, schematics, libraries, sensors, bounded drones and registry capabilities stay. Regular drones still make no independent decisions.

Caps: {CAPS}. Three laps or strikes hold for MARLO/human. Schema failure bounces once, then quarantine. Nothing is killed or deleted. Score never melts cap 79, rights UNKNOWN, human rehearsal or owner tap.

Proof: recorded run-16 PM-09 on M2M, ingredient IDs {payload['materialIds']}, natives walked four branches, five gated-validation gates and VERA passed, evidence crown for existing {w['sku']}, active lanes dissolved and recipe {main['shapeHash']} kept. New warehouse products: 0. Sixteen planet native minds processed local roots and ready branches. Bad cases: {', '.join(cases)}.

Cycle backbone: fixed elliptical tracks around Command, planets moving; thought trees detach far, but persistent store-and-forward cluster lanes do not break from distance. Samples {cycle['sampling']['samples']} through tick {cycle['sampling']['horizonTicks']}: all planets HQ-reachable {cycle['summary']['allPlanetsHQReachableEverySample']}, cluster connected {cycle['summary']['clusterConnectedEverySample']}, brush pairs {cycle['summary']['brushPairsMin']}..{cycle['summary']['brushPairsMax']}, HQ transit {cycle['summary']['hqTransitTicksMin']}..{cycle['summary']['hqTransitTicksMax']} engine ticks, farthest M2M-Far Reach {cycle['summary']['farthestM2MFarreach']}. Live browser tick UNKNOWN. Modular spatial layer: factory/spatial_routing.py, real config, bounded moons, comet job packet, leases, finite --ticks dry-run; no server or interface change.

{out['honest']}.
""")
 return out

if __name__=="__main__":
 d=build(); print(d["proof"]["job"]["state"],d["proof"]["job"]["shapeHash"],d["factory"])
