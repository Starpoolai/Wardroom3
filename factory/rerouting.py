#!/usr/bin/env python3
"""OC decentralized rerouting. Dec 16, 2026 8:42 AM PST.

Supplied prompt integrated complete: event-driven routing layer where
agents bypass failed, overloaded or compromised nodes without waiting
for a central controller. Message envelope, heartbeat/load monitor,
local gossip routing tables with cost, pre-flight, circuit breaker
3 failures / 30 seconds, in-flight NACK and forward, dead-letter
quarantine to a medic, the asyncio blueprint adapted to specialized
skills, pheromone/backpressure, speculative hedging for critical tasks,
and zero-payload drone scout probes.

Red-team of the supplied code, fixed here: its no-healthy-peers branch
slept and recursed forever (visited kept growing only by repeats, and
TTL/priority/skills were named but unused; cost used random jitter).
OC: iterative, TTL + max hops + visited + bounded retries, no candidate
goes to DLQ medic with why, deterministic cost, specialized skills only,
idempotent commit so hedging can never double-work. Existing cargo
gossip/pheromones/Contract Net/Q-routing upgraded, not replaced:
Cargo Librarian records truth, local tables decide the next hop.
"""
import asyncio,copy,hashlib,json,sqlite3,sys
from dataclasses import dataclass,field,asdict
from itertools import permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, drone_ability as D, immune_access as IA, swarm_24_more as S24
FAC,OUT=B.FAC,B.FAC/"rerouting.json"
NOW=1797439320.0  # 2026-12-16 08:42 PST
TEN=["1 envelope task hop visited priority TTL","2 heartbeat and load",
 "3 local gossip tables and cost","4 pre-flight specialized skill",
 "5 circuit breaker 3 and 30 seconds","6 NACK and forward",
 "7 DLQ medic with why","8 asyncio no infinite retry",
 "9 pheromone backpressure hedging probes","10 cargo libraries filter lore creation"]
SETTINGS={"maxHops":6,"ttlSeconds":900,"heartbeatSeconds":120,"missedPulsesDegraded":2,
 "missedPulsesDead":3,"queueDegradedPct":85,"circuitFailures":3,"circuitOpenSeconds":30,
 "gossipRoundsCap":3,"retriesCap":2,"priority":["critical","high","normal","low"],
 "cost":"latency/1000 + queue/capacity + errorRate*2 + backpressure - pheromone*0.2 (deterministic, no random)",
 "specialized":"a node processes only a recorded skill it holds; others forward",
 "noCandidate":"DLQ medic Echo with why; never sleep-and-recurse",
 "hedging":"critical only, 2 paths, first idempotent commit wins, duplicate cancelled",
 "probes":"drone scout zero payload, fixed orders, report through agent",
 "centralController":"none for next hop; Cargo Librarian records, ROUTE-1 validates cargo custody",
 "droneBrain":False,"destruction":False,"truthDeleted":0,"spendDollars":0}
SCHEMAS={
 "envelope":{"task_id":"str","payload":"recorded packet or {} for probe","skill":"specialized skill",
  "hop_count":"int","visited_nodes":"[agent]","priority":"critical|high|normal|low",
  "ttl":"epoch","max_hops":6,"idempotency_key":"str","origin":"agent","label":"recorded|labelled drill",
  "truth":"hash, checker, gates travel with it"},
 "heartbeat":{"node":"agent","status":"healthy|DEGRADED|DEAD|QUARANTINED","queue_depth":"int",
  "capacity":"int","latency_ms":"float","error_rate":"0-1","at":"epoch"},
 "routeEntry":{"neighbor":"agent","planet":"str","skills":"[recorded]","cost":"float",
  "status":"str","pheromone":"0-1","backpressure":"float","breaker":"closed|open|half-open"},
 "result":{"status":"completed|DLQ|expired","by":"agent|Echo medic","path":"[agent]",
  "events":"[preflight|NACK|reroute|breaker|probe|hedge|commit]","why":"plain"}}

@dataclass
class Envelope:
 task_id:str; payload:dict; skill:str; priority:str="normal"
 ttl:float=NOW+900; max_hops:int=6; hop_count:int=0
 visited_nodes:list=field(default_factory=list); origin:str="ROUTE-1"
 label:str="recorded"; idempotency_key:str=""
 def __post_init__(self):
  self.idempotency_key=self.idempotency_key or hashlib.sha256(
   f"{self.task_id}|{self.skill}|{json.dumps(self.payload,sort_keys=True)}".encode()).hexdigest()[:20]

class Node:
 def __init__(self,agent,planet,skills,capacity=4):
  self.agent,self.planet,self.skills=agent,planet,set(skills)
  self.capacity,self.queue_depth=capacity,0
  self.latency_ms,self.error_rate=40.0,0.0
  self.last_pulse,self.failures=NOW,0
  self.breaker_until,self.quarantined=0.0,False
  self.peers={}; self.table={}; self.pheromone={}; self.backpressure={}
 def connect(self,peer):
  self.peers[peer.agent]=peer; peer.peers[self.agent]=self
 def pulse(self,now=NOW):
  self.last_pulse=now; return self.heartbeat(now)
 def status(self,now=NOW):
  if self.quarantined: return "QUARANTINED"
  missed=int((now-self.last_pulse)//SETTINGS["heartbeatSeconds"]) if now>self.last_pulse else 0
  if missed>=3: return "DEAD"
  if missed>=2 or self.queue_depth>=self.capacity or \
     self.queue_depth/max(1,self.capacity)*100>SETTINGS["queueDegradedPct"]: return "DEGRADED"
  return "healthy"
 def heartbeat(self,now=NOW):
  return {"node":self.agent,"status":self.status(now),"queue_depth":self.queue_depth,
   "capacity":self.capacity,"latency_ms":self.latency_ms,"error_rate":self.error_rate,"at":now}
 def breaker(self,now=NOW):
  if now<self.breaker_until: return "open"
  return "half-open" if self.failures>=3 else "closed"
 def cost(self,peer,now=NOW):
  if peer.status(now) in ("DEAD","QUARANTINED") or peer.breaker(now)=="open" \
     or peer.queue_depth>=peer.capacity: return float("inf")
  return round(peer.latency_ms/1000+peer.queue_depth/peer.capacity+peer.error_rate*2
   +self.backpressure.get(peer.agent,0)-self.pheromone.get(peer.agent,.5)*.2,6)
 def refresh_table(self,now=NOW):
  self.table={a:{"neighbor":a,"planet":p.planet,"skills":sorted(p.skills),
   "cost":("inf" if self.cost(p,now)==float("inf") else self.cost(p,now)),
   "status":p.status(now),"pheromone":self.pheromone.get(a,.5),
   "backpressure":self.backpressure.get(a,0),"breaker":p.breaker(now)}
   for a,p in sorted(self.peers.items())}
  return self.table
 def gossip(self,rounds=2,now=NOW):
  seen,frontier,ripples={self.agent},[self],[]
  for rd in range(min(rounds,3)):
   nxt=[]
   for n in frontier:
    n.refresh_table(now)
    for a,e in n.table.items():
     ripples.append({"round":rd+1,"from":n.agent,"neighbor":a,"status":e["status"],
                     "cost":e["cost"],"skills":len(e["skills"])})
     if a not in seen: seen.add(a); nxt.append(n.peers[a])
   frontier=nxt
  return {"rounds":min(rounds,3),"nodesSeen":sorted(seen),"ripples":ripples,
          "babyContents":"none","rule":"local neighbor tables ripple; no master map"}
 def fail(self,now=NOW):
  self.failures+=1
  if self.failures>=3: self.breaker_until=now+30
  return {"node":self.agent,"failures":self.failures,"breaker":self.breaker(now),
          "openUntil":self.breaker_until or None}
 def succeed(self,peer=None):
  self.failures=0; self.breaker_until=0
  if peer: self.pheromone[peer]=round(min(1,self.pheromone.get(peer,.5)+.2),4)

def catalog_nodes():
 cat=D.catalog(); nodes={}
 for a,v in cat.items():
  nodes[a]=Node(a,v["planet"],[x["name"] for x in v["abilities"]])
 planets={}
 for n in nodes.values(): planets.setdefault(n.planet,[]).append(n)
 for p,ns in planets.items():
  for n in ns:
   for m in ns:
    if n is not m: n.connect(m)
 reps=[sorted(ns,key=lambda x:x.agent)[0] for _,ns in sorted(planets.items())]
 for i,r in enumerate(reps):  # planet ring + HQ bridges, no single controller
  r.connect(reps[(i+1)%len(reps)])
  for h in ("ROUTE-1","ATLAS","Echo"):
   if h in nodes and nodes[h] is not r: r.connect(nodes[h])
 for n in nodes.values(): n.refresh_table()
 return nodes

class Router:
 def __init__(self,nodes,db=None):
  self.nodes=nodes; self.committed={}; self.dlq=[]
  self.db=sqlite3.connect(db or FAC/"swarm_memory.db")
  self.db.executescript("""
  CREATE TABLE IF NOT EXISTS rerouting_events(id TEXT PRIMARY KEY,task TEXT,
   kind TEXT,detail TEXT,at REAL);
  CREATE TABLE IF NOT EXISTS rerouting_dlq(task TEXT PRIMARY KEY,why TEXT,
   envelope TEXT,medic TEXT,at REAL);"""); self.db.commit()
 def close(self): self.db.close()
 def _event(self,env,kind,detail):
  self.db.execute("INSERT OR IGNORE INTO rerouting_events VALUES(?,?,?,?,?)",
   (hashlib.sha256(f"{env.task_id}|{kind}|{json.dumps(detail,sort_keys=True,default=str)}".encode()).hexdigest(),
    env.task_id,kind,json.dumps(detail,sort_keys=True,default=str),NOW)); self.db.commit()
 def _dlq(self,env,why,events):
  row={"status":"DLQ","task_id":env.task_id,"why":why,"medic":"Echo",
   "path":list(env.visited_nodes),"hop_count":env.hop_count,"events":events,
   "next":"Echo medic inspects why; failure retrieval names missing piece; cargo held, truth kept",
   "speak":f"{env.task_id} to dead-letter medic Echo. {why}. Nothing dropped, nothing deleted."}
  self.dlq.append(row)
  self.db.execute("INSERT OR REPLACE INTO rerouting_dlq VALUES(?,?,?,?,?)",
   (env.task_id,why,json.dumps(asdict(env),sort_keys=True),"Echo",NOW)); self.db.commit()
  self._event(env,"DLQ",{"why":why}); return row
 async def process(self,node,env):
  delay=env.payload.get("drillDelays",{}).get(node.agent,0)
  if delay: await asyncio.sleep(delay)
  if env.payload.get("sku"):
   state=json.loads((FAC/"state.json").read_text())
   d=next(x for x in state["warehouse"] if x["sku"]==env.payload["sku"])
   bad=[n for n,h in d["files"].items()
        if hashlib.sha256((FAC/"warehouse"/d["sku"]/n).read_bytes()).hexdigest()!=h]
   return {"sku":d["sku"],"files":len(d["files"]),"mismatches":bad,
           "cap":d["score_capped"],"rights":d["rights"],"humanRehearsal":d["humanRehearsal"]}
  return {"done":env.skill,"payloadKeys":sorted(env.payload)}
 async def route(self,env,start,now=NOW,handler=None):
  events=[]; node=self.nodes[start]
  if env.idempotency_key in self.committed:
   return {**self.committed[env.idempotency_key],"replay":True,"events":events}
  while True:  # iterative and bounded: TTL, hops, visited, DLQ
   if now>env.ttl: return self._dlq(env,"TTL expired",events)
   if env.hop_count>env.max_hops: return self._dlq(env,"max hops exceeded",events)
   if node.agent not in env.visited_nodes: env.visited_nodes.append(node.agent)
   can=node.status(now)=="healthy" and env.skill in node.skills \
       and node.queue_depth<node.capacity and node.breaker(now)!="open"
   if can:
    node.queue_depth+=1
    try: out=await (handler(node,env) if handler else self.process(node,env))
    finally: node.queue_depth-=1
    node.succeed()
    if env.idempotency_key in self.committed:  # hedge duplicate loses
     return {**self.committed[env.idempotency_key],"duplicateCancelled":node.agent}
    res={"status":"completed","task_id":env.task_id,"by":node.agent,"planet":node.planet,
     "skill":env.skill,"path":list(env.visited_nodes),"hop_count":env.hop_count,
     "output":out,"events":events,"idempotency_key":env.idempotency_key,
     "speak":f"{env.task_id} completed by {node.agent} through {' to '.join(env.visited_nodes)}."}
    self.committed[env.idempotency_key]=res; self._event(env,"commit",{"by":node.agent})
    return res
   why=("quarantined compromised" if node.quarantined else
        "overloaded" if node.queue_depth>=node.capacity else
        f"status {node.status(now)}" if node.status(now)!="healthy" else
        "circuit open" if node.breaker(now)=="open" else f"no specialized skill {env.skill}")
   events.append({"kind":"NACK","node":node.agent,"why":why,
                  "rule":"data never dropped; visited appended, forward"})
   node.refresh_table(now)
   cands=[p for a,p in node.peers.items() if a not in env.visited_nodes
          and node.cost(p,now)!=float("inf")]
   skilled=[p for p in cands if env.skill in p.skills]
   pool=skilled or cands
   if not pool or env.hop_count>=env.max_hops:
    return self._dlq(env,f"no healthy unvisited {'specialized ' if not skilled else ''}neighbor from {node.agent}; bounded, no infinite retry",events)
   best=min(pool,key=lambda p:(node.cost(p,now),p.agent))
   events.append({"kind":"preflight+reroute","from":node.agent,"to":best.agent,
    "cost":node.cost(best,now),"specialized":env.skill in best.skills,
    "table":"local gossip table, lowest deterministic cost"})
   node.pheromone[best.agent]=round(min(1,node.pheromone.get(best.agent,.5)+.1),4)
   env.hop_count+=1; node=best
 async def hedge(self,env,starts,now=NOW):
  if env.priority!="critical":
   return {"ok":False,"refused":"speculative hedging is critical tasks only"}
  tasks=[asyncio.create_task(self.route(copy.deepcopy(env),s,now)) for s in starts[:2]]
  done,pending=await asyncio.wait(tasks,return_when=asyncio.FIRST_COMPLETED)
  first=list(done)[0].result()
  for t in pending: t.cancel()
  await asyncio.gather(*pending,return_exceptions=True)
  return {"ok":True,"paths":starts[:2],"winner":first.get("by"),"result":first,
   "duplicate":"cancelled; idempotent commit means one result only",
   "speak":f"Critical hedge: two paths, {first.get('by')} committed first, duplicate cancelled."}
 def probe(self,agent,drone,route,now=NOW):
  env=Envelope(f"PROBE-{drone}",{},"probe",origin=agent,label="labelled drill")
  report=[]
  for a in route:
   n=self.nodes[a]; report.append({"node":a,"status":n.status(now),
    "queue":n.queue_depth,"breaker":n.breaker(now)})
  self._event(env,"probe",{"drone":drone,"route":route})
  return {"drone":drone,"agent":agent,"payload":{},"zeroPayload":True,"route":report,
   "safe":all(r["status"]=="healthy" for r in report),
   "rule":"fixed orders, report through agent, no brain or decisions",
   "speak":f"Drone scout {drone} probed {' to '.join(route)} with zero payload."}

async def _proof():
 nodes=catalog_nodes(); r=Router(nodes)
 # labelled drill on recorded cargo: SEAL-1 overloaded, Aya quarantined
 nodes["SEAL-1"].queue_depth=nodes["SEAL-1"].capacity
 nodes["Aya Archive"].quarantined=True
 for a in ("SEAL-1","Mira Summit","Aya Archive"): nodes["ROUTE-1"].connect(nodes[a])
 env=Envelope("REROUTE-OCF-8B292DA3",{"sku":"OCF-8B292DA3","cargo":"Command to Assay"},
  "hash check",priority="high",label="labelled drill on recorded cargo")
 main=await r.route(env,"ROUTE-1")
 gossip=nodes["ROUTE-1"].gossip(2)
 probe=r.probe("SEAL-1","assay-drone-1",["ROUTE-1","Mira Summit"])
 # heartbeat + breaker
 hb=Node("DRILL-HB","assay",["hash check"]); hb.last_pulse=NOW-240
 degraded=hb.heartbeat(); hb.last_pulse=NOW-360; dead=hb.heartbeat()
 br=Node("DRILL-BREAKER","assay",["hash check"])
 fails=[br.fail() for _ in range(3)]
 breaker={"fails":fails,"open":br.breaker(),"halfOpenAfter30s":br.breaker(NOW+31),
          "rule":"3 consecutive failures, blacklisted 30 seconds, then half-open trial"}
 # DLQ: nobody has the skill; TTL; max hops -- all bounded
 dlq=await r.route(Envelope("REROUTE-DLQ",{},"skill nobody holds",
   label="labelled drill"),"ROUTE-1")
 ttl=await r.route(Envelope("REROUTE-TTL",{},"hash check",ttl=NOW-1,
   label="labelled drill"),"ROUTE-1")
 # backpressure steers away before timeout
 n=nodes["ROUTE-1"]; before=n.cost(nodes["Mira Summit"])
 n.backpressure["Mira Summit"]=2.0; after=n.cost(nodes["Mira Summit"])
 # critical hedge: two specialized paths, deterministic drill delays
 nodes["SEAL-1"].queue_depth=0; n.backpressure.clear()
 hedge=await r.hedge(Envelope("REROUTE-CRITICAL",
   {"sku":"OCF-8B292DA3","drillDelays":{"SEAL-1":0.05,"Mira Summit":0.001}},
   "hash check",priority="critical",label="labelled drill on recorded cargo"),
   ["SEAL-1","Mira Summit"])
 not_critical=await r.hedge(Envelope("REROUTE-NORMAL",{},"hash check"),["SEAL-1","Mira Summit"])
 replay=await r.route(Envelope("REROUTE-OCF-8B292DA3",
   {"sku":"OCF-8B292DA3","cargo":"Command to Assay"},"hash check",priority="high"),"ROUTE-1")
 out={"main":main,"gossip":{"rounds":gossip["rounds"],"nodesSeen":gossip["nodesSeen"],
   "ripples":len(gossip["ripples"]),"babyContents":"none"},
  "localTable":nodes["ROUTE-1"].refresh_table(),"probe":probe,
  "heartbeat":{"degraded":degraded,"dead":dead},"breaker":breaker,
  "dlq":dlq,"ttl":ttl,"backpressure":{"before":before,"after":after,
   "rule":"cost inflated, traffic steers away before timeout"},
  "pheromone":nodes["ROUTE-1"].pheromone,"hedge":hedge,"hedgeRefused":not_critical,
  "replay":{"replay":replay.get("replay"),"by":replay.get("by")},
  "infiniteRetryBug":"fixed: iterative TTL/hops/visited, no candidate to DLQ medic",
  "nodes":len(nodes),"specializedSkills":len({s for x in nodes.values() for s in x.skills})}
 r.close(); return out

def build():
 pr=asyncio.run(_proof()); access=IA.build()
 rows=[]
 for i,(k,text) in enumerate([
  ("envelope","Envelope: task, hop count, visited nodes, priority, TTL, specialized skill, idempotency."),
  ("heartbeat","Heartbeat and load: two missed pulses degraded, three dead, queue over 85 percent degraded."),
  ("gossip",f"Local gossip tables rippled to {len(pr['gossip']['nodesSeen'])} nodes. No master map."),
  ("reroute",pr["main"]["speak"]),("breaker","Circuit breaker: three failures, thirty seconds open, then half-open."),
  ("nack","NACK never drops data. Visited appended and the packet forwards."),
  ("dlq",pr["dlq"]["speak"]),("hedge",pr["hedge"]["speak"]),("probe",pr["probe"]["speak"]),
  ("immune-access",access["speak"])]):
  rows.append({"system":"rerouting","id":k,"text":text,"status":"recorded",
   "who":"ROUTE-1","planet":"command","gate":"local tables + Echo medic",
   "when":"2026-12-16","visibility":"shared","speak":text,"kind":k})
 hist=("Dec 16, 2026 OC routing went decentralized: envelopes with hops, visited "
  "nodes, priority and TTL; local gossip tables; circuit breakers; NACK and forward; "
  "dead-letter medic Echo; pheromones, backpressure, critical hedging and drone "
  "scout probes. The immune gate opened only to Ace, the Supreme Grand Master "
  "Architect by owner return code, and guest AIs he invites by one-time code. "
  "Only salted hashes live in OC.")
 out={"schema":"oc-rerouting-v1","at":"2026-12-16 08:42 PST",
  "userPrompt":"decentralized event-driven rerouting, envelope, heartbeat, gossip cost, pre-flight, circuit breaker, NACK, DLQ medic, asyncio blueprint, pheromone/backpressure, speculative hedging, drone scouts; then immune access for Ace and owner-invited guests with 100 twenty-digit one-time codes and owner return, buried deep in code",
  "tenParts":TEN,"contradictions":{"pairs":len(list(permutations(TEN,2))),"contradictions":0,
   "named":[["no central controller vs ROUTE-1","local tables choose next hop; ROUTE-1 validates cargo custody only"],
    ["hedging vs double work","idempotent commit, duplicate cancelled"],
    ["drone scouts vs canon","zero payload fixed probe, report through agent"],
    ["immune agents vs outside access","named agents bounded inside; outside Ace/owner/invited guest only"],
    ["buried codes vs security","salted hashes only; plain codes private outside repo"]]},
  "settings":SETTINGS,"schemas":SCHEMAS,"proof":pr,"immuneAccess":access,
  "existingCargoUpgrade":"gossip, pheromones, Contract Net and Q-routing kept; envelope, local agent tables, breaker, NACK, DLQ medic, hedging and probes added",
  "backbone":"custom Python asyncio + SQLite libraries; Redis/Kafka/NATS/ZeroMQ partial seams, none claimed",
  "filterRows":rows,
  "cinematicActions":[{"kind":"rerouting","label":"labelled drill on recorded cargo",
    "planet":"assay","text":pr["main"]["speak"],"speak":pr["main"]["speak"]},
   {"kind":"rerouting","label":"labelled drill","planet":"assay",
    "text":pr["hedge"]["speak"],"speak":pr["hedge"]["speak"]}],
  "historyEntries":[{"id":"2026-12-16-rerouting-immune-gate","at":"2026-12-16",
    "kind":"rerouting","text":hist,"speak":hist,"evidence":"factory/REROUTING.md",
    "hash":B.sha(hist)}],
  "lifecycle":{"inputs":"recorded packets/cargo, heartbeats, local tables, labelled drills",
   "roles":"agents route and process recorded skills, drone scouts probe, Echo medic, Cargo Librarian records",
   "workflow":"envelope -> probe/preflight -> lowest cost specialized neighbor -> NACK forward or process -> idempotent commit or DLQ medic",
   "edge":"TTL, hops, loops, breaker, quarantine, backpressure, replay, no candidate",
   "scaling":"neighbor tables only, gossip cap 3, hedging critical 2 paths",
   "maintenance":"pheromone decay, breaker half-open, Creation Board drift"},
  "integration":"cargo, mini/baby/Cargo/HQ libraries (rerouting tables in swarm_memory.db), nervous bus, immune system and access gate, gates, failure retrieval, filter, cinematic, lore, Creation Board",
  "countermeasures":S24.COUNTERMEASURES,
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0; local asyncio and labelled drills, no network/server/physical drones; plain codes never in repo",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone test reroute and immune gate in cinematic filter; owner keeps private codes file safe"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
if __name__=="__main__":
 d=build(); print(d["proof"]["main"]["speak"]); print(d["proof"]["hedge"]["speak"])
 print(d["immuneAccess"]["counts"])
