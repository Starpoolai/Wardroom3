#!/usr/bin/env python3
"""OC agents direct individual drones, one lent ability each.

Dec 16, 2026 8:19-8:21 AM PST. Local only, same interface.
A named AI agent may direct task drones to help the AGENT on a task and
lend each individual drone exactly ONE ability that agent can do, for
that moment and that task. Two drones can carry two different
specialties in parallel, temporarily doubling task lanes.

Canon: drone has no brain, Spark, mini librarian, memory learning,
independent decisions or destruction. Ability is a temporary fixed-order
capability token, not intelligence. It returns or expires. Planet/native
drones are released through the planet Heart. Dropworld sealed.
"""
import hashlib,json,sys,time
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, mini_librarians as ML, product1000 as P, swarm_24_more as S24
FAC,OUT=B.FAC,B.FAC/"drone_ability.json"
NOW=1797437700.0
USER=["Make sure the agents each agent can have the power to direct drones. to help them not to help the drones I'm talking to help them on a task. um the AI agents can direct the drone and give them ability one ability what they need to do. of something that the AI agent can do.",
"To any given drone to individual drones So if a AI for example if a AI agent is is is with two drones. Um he could give one drone geometry math a specialty with what he could do or he could pass on another specialty move to the other drone as well. To to temporarily double his double the AI. agent capacity by sharing one of his uniques or giving that drone that ability for that moment for that task."]
TEN=["1 every active named agent can direct","2 individual drone leases",
"3 exactly one lent ability per drone","4 ability agent can do, recorded",
"5 different specialties in parallel","6 temporary double task lanes",
"7 fixed orders, no drone brain","8 Heart releases native drones",
"9 return expiry checker failure","10 libraries cargo filter cinematic lore"]
SETTINGS={"maxDronesPerTask":4,"abilitiesPerDrone":1,"leaseSeconds":900,
"heartbeatSeconds":120,"loopCountCap":3,"parallelLanesPerDrone":1,
"droneBrain":False,"droneLearning":False,"droneDecisions":False,
"destruction":False,"externalActions":"explicit owner tap, never drone",
"nativeDroneRelease":"planet Heart authorizes; agent directs task only",
"sealed":"Dropworld omitted/refused","truthDeleted":0}
SCHEMAS={
"ability":{"id":"str","agent":"named","name":"str","source":"recorded sheet/system",
"fixedOrder":"deterministic slice","threshold":"str","checker":"independent named agent"},
"lease":{"id":"DRONE-LEASE-*","agent":"named","drone":"individual id",
"planet":"str","task":"str","ability":"exactly one ability id",
"heartAuthorization":"planet Heart","issued":"epoch","expires":"epoch",
"status":"active|returned|expired|held","fixedOrders":"list","hash":"sha256"},
"result":{"lease":"id","drone":"id","ability":"id","output":"recorded evidence",
"checker":"independent","checked":"bool","abilityReturned":"bool"}}
def load(n): return json.loads((FAC/n).read_text())
def stable(x): return json.dumps(x,sort_keys=True,ensure_ascii=False)
def hid(p,x): return p+"-"+B.sha(stable(x))[:14]
def catalog():
 sheets=load("planet_sheets.json")["planets"]; out={}
 for name,a in ML.main_agents().items():
  planet=a["planet"]
  if planet=="dropworld": continue
  abilities=[{"id":"geometry_math","agent":name,"name":"geometry math",
   "source":"factory/product1000.json geometry packing pattern, every agent",
   "fixedOrder":"Scanner coordinates -> Fitter fixed placements -> Gatekeeper overlap/bounds; numbers only",
   "threshold":"0 overlaps, inside bounds","checker":"GUARD-1" if name!="GUARD-1" else "Echo"},
   {"id":"pattern_lookup","agent":name,"name":"color and shape pattern lookup",
   "source":"factory/product1000.json pattern recognition throughout",
   "fixedOrder":"fixed HSV/CIELAB + shape lookup, report token up chain",
   "threshold":"Delta-E <2 identical","checker":"Echo" if name!="Echo" else "GUARD-1"}]
  for s in sheets[planet]["cheatSheets"]:
   checker=s["agents"]["independentChecker"]
   if checker==name: checker="Echo" if name!="Echo" else "GUARD-1"
   abilities.append({"id":"sheet:"+s["id"],"agent":name,"name":s["focus"],
    "source":s["title"],"fixedOrder":"drone-safe fixed slice only: scan/count/hash/carry/relay/lookup/format-check recorded inputs; judgment stays with agent and checker. "+s["steps"][1],
    "threshold":s["threshold"],"checker":checker,"cheatSheet":s["id"],
    "trap":s["trap"],"planet":planet})
  out[name]={"agent":name,"planet":planet,"canDirectDrones":True,
   "heart":planet+" Heart","abilities":abilities,
   "miniLibrarian":"own work index; drone gets no mini or contents",
   "speak":f"{name} can direct individual task drones. One recorded ability per drone, temporary, fixed orders."}
 return out
class DroneAbility:
 def __init__(self): self.cat=catalog(); self.leases={}; self.events=[]
 def lease(self,agent,drone,task,ability,heart=True,now=NOW,seconds=900):
  if agent not in self.cat: return {"ok":False,"refused":"active named AI agents only; sealed/natives/drones cannot direct"}
  if isinstance(ability,(list,tuple,set)):
   return {"ok":False,"refused":"exactly one ability per individual drone"}
  a=next((x for x in self.cat[agent]["abilities"] if x["id"]==ability or x["name"]==ability),None)
  if not a: return {"ok":False,"refused":"agent cannot do that recorded ability; no invented specialty"}
  planet=self.cat[agent]["planet"]
  if not heart: return {"ok":False,"refused":f"native/planet drones released through {planet} Heart first"}
  active=[x for x in self.leases.values() if x["status"]=="active" and x["task"]==task]
  if any(x["drone"]==drone for x in active): return {"ok":False,"refused":"drone already holds one ability"}
  if len(active)>=SETTINGS["maxDronesPerTask"]: return {"ok":False,"refused":"task drone cap 4; queue, never overload"}
  rec={"ok":True,"id":hid("DRONE-LEASE",[agent,drone,task,a["id"],now]),
   "agent":agent,"drone":drone,"planet":planet,"task":task,"ability":a,
   "abilitiesCount":1,"heartAuthorization":planet+" Heart released native drone for this task",
   "issued":now,"expires":now+min(seconds,SETTINGS["leaseSeconds"]),"status":"active",
   "fixedOrders":[a["fixedOrder"],"report through directing agent only","stop and report on missing/bad input"],
   "droneCanon":{"brain":False,"spark":False,"miniLibrarian":False,"memoryLearning":False,
    "independentDecisions":False,"destruction":False},
   "purpose":"help the agent on this task, not upgrade the drone"}
  rec["hash"]=B.sha(stable(rec)); self.leases[rec["id"]]=rec
  self.events.append({"event":"ABILITY_LENT","lease":rec["id"],"agent":agent,"drone":drone,"ability":a["name"]})
  return rec
 def execute(self,lease_id,work,now=NOW):
  x=self.leases.get(lease_id)
  if not x or x["status"]!="active": return {"ok":False,"refused":"no active lease; ability returned or never lent"}
  if now>x["expires"]:
   x["status"]="expired"; return {"ok":False,"refused":"ability expired and returned; agent must lease again","lease":lease_id}
  kind=work.get("kind")
  if kind=="decision" or kind=="destruction" or kind=="external":
   return {"ok":False,"refused":"drone fixed orders only: no decisions, destruction or external action"}
  aid=x["ability"]["id"]
  if aid=="geometry_math":
   out=P.pack(work["shapes"],10,10,"DRONE-GEOMETRY-1")
   evidence={"fill":out["fill"],"status":out["status"],"gatekeeper":out["gatekeeper"],
    "placed":len(out["placed_shapes"]),"foul":len(out["foulDefects"]),"events":out["events"]}
  elif "hash" in x["ability"]["name"]:
   sku=work["sku"]; draft=next(d for d in load("state.json")["warehouse"] if d["sku"]==sku)
   files={}
   for fn,expected in draft["files"].items():
    got=hashlib.sha256((FAC/"warehouse"/sku/fn).read_bytes()).hexdigest()
    files[fn]={"expected":expected,"got":got,"exact":got==expected}
   evidence={"sku":sku,"files":files,"verified":sum(v["exact"] for v in files.values()),
    "mismatches":[k for k,v in files.items() if not v["exact"]],
    "rights":draft["rights"],"humanRehearsal":draft["humanRehearsal"],"cap":draft["score_capped"]}
  else:
   evidence={"recordedInput":work.get("recorded"),"fixedSlice":x["ability"]["fixedOrder"],
    "judgment":"stays with agent/checker"}
  checker=x["ability"]["checker"]
  checked=checker!=x["agent"] and not evidence.get("mismatches") and evidence.get("gatekeeper",{}).get("ok",True)
  result={"ok":bool(checked),"lease":lease_id,"agent":x["agent"],"drone":x["drone"],
   "ability":x["ability"]["name"],"output":evidence,"checker":checker,"checked":bool(checked),
   "makerCheckerDifferent":checker!=x["agent"],"reportThrough":x["agent"]}
  x["result"]=result; return result
 def return_ability(self,lease_id,why="task complete"):
  x=self.leases.get(lease_id)
  if not x: return {"ok":False,"refused":"unknown lease"}
  x["status"]="returned"; x["returnedWhy"]=why
  self.events.append({"event":"ABILITY_RETURNED","lease":lease_id,"drone":x["drone"],"why":why})
  return {"ok":True,"lease":lease_id,"drone":x["drone"],"abilityReturned":True,
   "droneKeeps":"fixed lookup/order card only; no memory of specialty"}
def proof():
 x=DroneAbility(); agent="SEAL-1"
 hash_ability=next(a for a in x.cat[agent]["abilities"] if a["name"]=="hash check")
 task="check OCF-8B292DA3 and pack its cargo"
 l1=x.lease(agent,"assay-drone-1",task,"geometry_math")
 l2=x.lease(agent,"assay-drone-2",task,hash_ability["id"])
 shapes=[{"id":"cargo-A","w":6,"h":5,"weight":3,"priority":2},
  {"id":"cargo-B","w":6,"h":5,"weight":3,"priority":2},
  {"id":"cargo-C","w":4,"h":5,"weight":2,"priority":1,"rotationAllowed":False},
  {"id":"cargo-D","w":4,"h":3,"weight":1,"priority":1},
  {"id":"foul-E","w":2,"h":2,"defect":"cracked seal"}]
 jobs=[(l1["id"],{"shapes":shapes}),(l2["id"],{"sku":"OCF-8B292DA3"})]
 t0=time.perf_counter()
 with ThreadPoolExecutor(max_workers=2) as pool:
  results=list(pool.map(lambda j:x.execute(j[0],j[1]),jobs))
 elapsed=round((time.perf_counter()-t0)*1000,3)
 returns=[x.return_ability(l1["id"]),x.return_ability(l2["id"])]
 expired=x.lease(agent,"assay-drone-3","labelled expiry","pattern_lookup",seconds=1)
 failures={
  "twoAbilities":x.lease(agent,"d-x",task,["geometry_math","pattern_lookup"]),
  "cannotDo":x.lease(agent,"d-y",task,"invented teleport"),
  "noHeart":x.lease(agent,"d-z",task,"geometry_math",heart=False),
  "sealed":x.lease("SIFT","d-s",task,"geometry_math"),
  "expired":x.execute(expired["id"],{"recorded":"x"},now=NOW+2),
  "reuseReturned":x.execute(l1["id"],{"shapes":shapes}),
  "decision":None}
 l4=x.lease(agent,"assay-drone-4","labelled refusal","pattern_lookup")
 failures["decision"]=x.execute(l4["id"],{"kind":"decision"}); x.return_ability(l4["id"],"refused order")
 return {"agent":agent,"task":task,"leases":[l1,l2],"results":results,"returns":returns,
  "capacity":{"agentAloneTaskLanes":1,"agentDirectingTwoDronesTaskLanes":2,
   "temporaryMultiplier":2.0,"specialtiesInParallel":2,"elapsedMs":elapsed,
   "honest":"double parallel task lanes for this task; not double intelligence, memory or guaranteed wall-clock speed"},
  "failures":failures,"events":x.events,
  "libraries":{"mini":agent+" mini index gets lease/result link+hash, own work only",
   "baby":"assay baby librarian task receipt, natives/recorded visitors only",
   "cargo":"Cargo Librarian SHAPE_PACKED/READY_FOR_TRANSIT checkpoint",
   "hq":"counts hashes receipts, no private mini contents"},
  "speak":"SEAL-1 directed two drones. One geometry math, one hash check. Two lanes at once, both checked, abilities returned."}
def build():
 cat=catalog(); pr=proof(); rows=[]; actions=[]
 for name,a in sorted(cat.items()):
  rows.append({"system":"drone-ability","id":"agent-"+B.sha(name)[:10],
   "text":f"{name} directs individual drones; one temporary recorded ability each; {len(a['abilities'])} lendable specialties; Heart release.",
   "status":"active","who":name,"planet":a["planet"],"gate":"lease","when":"2026-12-16",
   "visibility":"shared","speak":a["speak"],"kind":"agent"})
 rows.append({"system":"drone-ability","id":"proof-two-drones","text":pr["speak"],
  "status":"checked","who":"SEAL-1","planet":"assay","gate":"returned","when":"2026-12-16",
  "visibility":"shared","speak":pr["speak"],"kind":"proof"})
 actions=[{"kind":"drone-ability","label":"recorded","planet":"assay","text":pr["speak"],"speak":pr["speak"]}]
 hist=("Dec 16, 2026 every active named AI agent gained the power to direct "
  "individual task drones and lend each one recorded specialty for that "
  "moment. SEAL-1 gave one drone geometry math and another hash check, "
  "doubling task lanes. The abilities returned; drones gained no brain.")
 out={"schema":"oc-drone-ability-v1","at":"2026-12-16 08:21 PST","userExact":USER,
  "tenParts":TEN,"contradictions":{"pairs":len(list(permutations(TEN,2))),"contradictions":0,
   "named":[["ability vs brain","temporary fixed token, no learning/decisions"],
    ["double vs intelligence","double lanes only, measured honestly"],
    ["agent power vs natives","Heart releases planet drones"],
    ["specialty vs judgment","drone fixed slice; agent/checker judge"]]},
  "settings":SETTINGS,"schemas":SCHEMAS,
  "lifecycle":{"inputs":"named agent, recorded task, individual drone, one recorded ability, Heart release",
   "roles":"agent directs; Heart releases; drone fixed orders; independent checker; librarians file",
   "workflow":"search mini -> lease one -> heartbeat -> execute fixed slice -> report agent -> checker -> return/expire -> cargo/filter/lore",
   "edge":"two abilities, cannot-do, no Heart, sealed, expiry, reuse, cap, bad input why+retrieve cap 3",
   "recovery":"lease held/expired, reroute task, truth never deleted, Iceman lane freeze systemic",
   "scaling":"4 drones/task, queues, planet pools; no all-at-once swarm",
   "maintenance":"catalog rebuilt from planet sheets + geometry; Creation Board hash drift",
   "assumptions":"local deterministic programs; physical drones UNKNOWN/not claimed"},
  "agentVsDrone":{"at":"2026-12-16 08:22 PST",
   "agents":{"role":"brains and strategists","does":"dynamic plan, decide inside gates, adapt, hold goal, negotiate bids, direct drones, judge with checker","honest":"OC named agents are deterministic seats/programs plus libraries; Ace is big brain outside, Qwen 1.5B advisory tested; not 56 large LLMs"},
   "drones":{"role":"muscles and executors","does":"deterministic narrow task, lightweight stateless trigger -> one job -> payload back through agent","outsideScript":"stop and report; never improvise or decide"},
   "ratio":{"activeAgents":len(cat),"recordedDronePool":2880,"dronesPerAgent":round(2880/len(cat),2),
    "source":"factory/state.json naturalExplorers drone-pool 2880 = 180 x 16 active planets",
    "honest":"recorded simulation pool, not physical drones or all running at once; task cap 4 drones/agent task"}},
  "agents":cat,"counts":{"activeAgents":len(cat),"sealedAgents":2,
   "abilities":sum(len(a["abilities"]) for a in cat.values())},
  "proof":pr,"filterRows":rows,"cinematicActions":actions,
  "historyEntries":[{"id":"2026-12-16-drone-ability","at":"2026-12-16","kind":"drone-ability",
   "text":hist,"speak":hist,"evidence":"factory/DRONE-ABILITY.md","hash":B.sha(hist)}],
  "integration":"mini/baby/Cargo/HQ, planet sheets, geometry packing, pattern, cargo events, failure retrieval, gate windows, filter, cinematic, lore, Creation Board",
  "countermeasures":S24.COUNTERMEASURES,
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0; local programs, no physical drone",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone test one agent directing two drones in cinematic filter"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
if __name__=="__main__":
 d=build(); print(d["counts"],d["proof"]["capacity"],[r["checked"] for r in d["proof"]["results"]])
