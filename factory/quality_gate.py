#!/usr/bin/env python3
"""OC drafting-loop exit: Bouncer + Escalation Supervisor agencies.

Dec 16, 2026 9:04 AM PST. Supplied drafting-loop material as ingredients,
OC recipe, plus exact: "create these two new agents um agencies inside
make them have their own that can connect to drones to help um the two
the drone network to help each planet um to deliver instructions. So
they will use these two new agents will use um the drones for drone
communication to help. people to help the planet or to help get them
out the the draft loop. Or even going to that planet. even to suggest
and help AI agents"

Two new named agents, created by Ace at the Supreme Grand Architect's
direction through the current Creation Board blueprint:
VERA Threshold, Quality Gate / Bouncer agency -- grades strict pass/fail
only, never rewrites. MARLO Outway, Escalation Supervisor agency --
suggests, routes failure retrieval, helps agents and planets out of the
draft loop, escalates at strike 3.

Red-team: confidence is not proof. Confidence 8+ may skip further
internal drafting only when the deterministic checklist also passes; it
never bypasses audit cap 79, rights UNKNOWN, human rehearsal, guardrail
CLEAR, or the owner tap for price/publish/spend/send/sale/buyer-ready.
Exhaustion escalates, never degrades into a pass. Drones stay bounded:
Heart release, leases, heartbeat, max 4 per task, one lent ability,
no Spark/brain/decisions/destruction. Dropworld sealed.
"""
import hashlib,json,sqlite3,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, creation_board as CB, security_boundary as SEC, swarm_memory as SM
FAC,OUT=B.FAC,B.FAC/"quality_gate.json"
NOW=1797440640.0  # 2026-12-16 09:04 PST
BOUNCER,SUPERVISOR="VERA Threshold","MARLO Outway"
STATES=["DRAFTING","QUALITY_GATE","READY_FOR_NEXT_PATH","PACKAGING","HUMAN_REVIEW","BLOCKED"]
TEAMS={"drafting":{"DRAFTING"},"bouncer":{"QUALITY_GATE"},
 "packaging":{"READY_FOR_NEXT_PATH","PACKAGING"},
 "supervisor":{"QUALITY_GATE","HUMAN_REVIEW","BLOCKED","READY_FOR_NEXT_PATH"},
 "human_review":{"HUMAN_REVIEW"}}
RESEARCH={"checked":"2026-12-16 09:04 PST","timezone":"America/Los_Angeles","sources":[
 {"name":"Stop Agent Loops: cyclic graphs that don't get stuck","date":"2026-11-26",
  "url":"https://medium.com/@anishvv212002/stop-agent-loops-how-to-build-cyclic-graphs-that-dont-get-stuck-51e4bbffb5bf",
  "ingredient":"independent verification gate, missing items only, iteration ceiling 3"},
 {"name":"Mazorda, human in the loop review gate","date":"2026-11-23, updated 2026-11-26",
  "url":"https://mazorda.com/playbooks/ai-review-gate-gtm",
  "ingredient":"a gate is a permission outside the prompt; record every decision and reason"},
 {"name":"Decisions API Blueprint: preventing runaway AI swarms","date":"checked 2026-12-16, updated within 13 days",
  "url":"https://tecvarsity.in/decisions-api-blueprint-ai-swarms/",
  "ingredient":"deterministic iteration counter, circuit breaker, asynchronous human escalation"}],
 "rule":"ingredients for our own OC recipe, not copying"}
SETTINGS={"strikeLimit":3,"confidence":{"scale":"1-10","skipDraftingAt":8,
  "rule":"only when deterministic checklist passes; never external gates"},
 "bouncer":"grades only, never rewrites; maker/contributors never check own work",
 "lock":"PASS locks exact version append-only; new work is a new version/cargo",
 "states":STATES,"topics":["topic:drafting","topic:quality_gate","topic:human_review"],
 "drones":{"maxPerTask":4,"leaseSeconds":900,"heartbeat":True,"oneAbility":True,
  "heartRelease":True,"brain":False,"spark":False,"destruction":False},
 "external":"rights, rehearsal, 79 cap, guardrail CLEAR, owner tap always",
 "truthDeleted":0}
SCHEMAS={"verdict":{"status":"PASS|FAIL","reason":"one short sentence","sku":"str",
   "version":"str","attempt":"1-3","state":"state label","checklist":"3 must-haves",
   "evidence":"hashes/links","missingPiece":"str|null","confidence":"1-10",
   "hash":"sha256","checker":BOUNCER,"rewrote":False},
 "agency":{"name":"str","agent":"named Spark agent","desk":"drone communication desk",
   "miniLibrarian":"128/512KiB","memoryTier":"M0","colorShape":"identity"},
 "instruction":{"planet":"active planet","packet":"checklist/verdict/missing/state/strikes/suggestion/route",
   "drone":"bounded","lease":"id","checkpoint":"hash/custody/heartbeat"},
 "visit":{"agent":"str","planet":"str","lease":"HQ/ROUTE-1/Heart","returnTicket":True,
   "babyAccess":"during lease only"}}
CONTROLS=[("deterministic Bouncer, grades only","GOT_LOCAL"),
 ("PASS lock append-only + state change","GOT_LOCAL"),
 ("hard strike limit 3 escalation","GOT_LOCAL"),
 ("router state labels, wrong-state refused","GOT_LOCAL"),
 ("confidence 8+ internal only","GOT_LOCAL"),
 ("two agencies, named Spark agents, mini librarians","GOT_LOCAL"),
 ("drone instruction desks, Heart leases, checkpoints","GOT_LOCAL"),
 ("planet visits on lease with return ticket","GOT_LOCAL"),
 ("HQ/Master Audit notification","GOT_LOCAL"),
 ("live pub-sub broker / shared server","PARTIAL"),
 ("physical drones","PARTIAL"),("LLM gatekeeper judgment","PARTIAL"),
 ("buyer-ready from PASS or confidence","BLOCKED"),
 ("external messages/publish/spend/sale","BLOCKED"),
 ("sealed/private access","BLOCKED")]
LIMITS={"live pub-sub broker / shared server":"recorded topics and SQLite router; no live broker claimed",
 "physical drones":"OC simulation drones on recorded leases only",
 "LLM gatekeeper judgment":"deterministic checklist; Ace advisory outside, gates decide",
 "buyer-ready from PASS or confidence":"rights/rehearsal/cap/guardrail/owner tap decide",
 "external messages/publish/spend/sale":"internal OC packets only",
 "sealed/private access":"Dropworld sealed; baby only during lease; private heads private"}
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())

class Gate:
 def __init__(self,path=None):
  self.db=sqlite3.connect(path or FAC/"swarm_memory.db"); self.db.row_factory=sqlite3.Row
  self.db.executescript("""
  CREATE TABLE IF NOT EXISTS quality_agencies(name TEXT PRIMARY KEY,body TEXT);
  CREATE TABLE IF NOT EXISTS quality_runs(id TEXT PRIMARY KEY,sku TEXT,attempt INT,body TEXT);
  CREATE TABLE IF NOT EXISTS quality_locks(sku TEXT,version TEXT,hash TEXT,body TEXT,
   PRIMARY KEY(sku,version));
  CREATE TABLE IF NOT EXISTS quality_states(sku TEXT,version TEXT,state TEXT,attempt INT,
   PRIMARY KEY(sku,version));
  CREATE TABLE IF NOT EXISTS quality_events(id TEXT PRIMARY KEY,kind TEXT,body TEXT);
  CREATE TABLE IF NOT EXISTS quality_deliveries(id TEXT PRIMARY KEY,planet TEXT,body TEXT);
  CREATE TABLE IF NOT EXISTS quality_visits(id TEXT PRIMARY KEY,body TEXT);
  CREATE TABLE IF NOT EXISTS mini_librarians(agent TEXT PRIMARY KEY,planet TEXT,species TEXT,
   sealed INT,cap_records INT,cap_bytes INT);
  CREATE TABLE IF NOT EXISTS mini_records(id TEXT PRIMARY KEY,agent TEXT,kind TEXT,topic TEXT,
   content TEXT,link TEXT,hash TEXT,bytes INT,created REAL,expires REAL,provenance TEXT,
   UNIQUE(agent,hash));
  CREATE TABLE IF NOT EXISTS inbox(id TEXT PRIMARY KEY,agent TEXT,species TEXT,kind TEXT,
   topic TEXT,text TEXT,source TEXT,shareable INT,planet TEXT,state TEXT);
  CREATE TABLE IF NOT EXISTS memories(id TEXT,namespace TEXT,layer TEXT,kind TEXT,topic TEXT,
   text TEXT,author TEXT,source TEXT,visibility TEXT,planet TEXT,embedding TEXT,hash TEXT,
   PRIMARY KEY(id,namespace));""")
 def event(self,kind,body):
  i="QG-"+sha([kind,body])[:14]
  self.db.execute("INSERT OR IGNORE INTO quality_events VALUES(?,?,?)",
   (i,kind,json.dumps(body,sort_keys=True,default=str))); self.db.commit(); return i
 def create_agencies(self):
  sheets=load("planet_sheets.json")["planets"]["command"]
  # blueprint at creation: excludes its own file and systems built after the agencies
  later={k:CB.SOURCES.pop(k) for k in ("qualityGate","masterAudit","orchestratorTeacher","resilienceTiers") if k in CB.SOURCES}
  try: spawns={n:CB.spawn("agent",n,"command","Ace",label="recorded, Supreme Grand Architect directed")
               for n in (BOUNCER,SUPERVISOR)}
  finally: CB.SOURCES.update(later)
  specs=[
   {"agency":"Threshold Quality Gate Agency","agent":BOUNCER,
    "role":"Bouncer: strict pass/fail checklist at the end of drafting; never rewrites",
    "character":"calm door keeper with a brass checklist; one short sentence why",
    "colorShape":{"color":"#f3dd62 assay gold on command cyan","shape":"hexagon gate, 3 must-have sides lit",
     "pattern":"PASS lock / FAIL missing piece"},
    "desk":"Threshold drone communication desk","ability":"gate checklist relay"},
   {"agency":"Outway Escalation Agency","agent":SUPERVISOR,
    "role":"Escalation Supervisor: suggests, retrieves missing pieces, helps agents/planets out of the loop",
    "character":"steady route finder with an exit lantern; best version, honest why",
    "colorShape":{"color":"#06d6a0 exit green on command cyan","shape":"arrowed octagon, 3 strikes then out",
     "pattern":"suggest, retrieve, escalate"},
    "desk":"Outway drone communication desk","ability":"instruction and retrieval relay"}]
  for a in specs:
   a.update({"spark":"unique, created by Ace at Supreme Grand Architect direction",
    "creation":spawns[a["agent"]],"planet":"command","memoryTier":"M0 64 records / 256 KiB",
    "miniLibrarian":{"records":128,"bytes":524288,"ownWorkOnly":True},
    "cheatSheets":[s["id"] for s in sheets["cheatSheets"]],
    "schematics":[s.get("id",s["focus"]) for s in sheets["schematics"]],
    "libraries":"HQ Main Central + Cargo + own mini; baby only during visit lease",
    "drones":"own desk; Heart release, max 4/task, one ability, heartbeat, no brain/Spark/decisions",
    "separation":"Bouncer grades; Supervisor suggests/escalates; neither makes the draft they judge"})
   self.db.execute("INSERT OR IGNORE INTO quality_agencies VALUES(?,?)",
    (a["agency"],json.dumps(a,sort_keys=True,default=str)))
   self.db.execute("INSERT OR IGNORE INTO mini_librarians VALUES(?,?,?,?,?,?)",
    (a["agent"],"command","spark-agents",0,128,524288))
   text=a["role"]+" "+a["desk"]; h=sha(text)
   self.db.execute("INSERT OR IGNORE INTO mini_records VALUES(?,?,?,?,?,?,?,?,?,?,?)",
    ("MINI-"+h[:12],a["agent"],"creation","drafting loop exit",text,
     "factory/quality_gate.json",h,len(text),NOW,None,"Creation Board recorded"))
   self.db.execute("INSERT OR IGNORE INTO memories VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
    ("MEM-"+h[:12],"oc-central-truth","archive","agency","quality gate agencies",
     f"{a['agent']} runs the {a['agency']}. {a['role']}.","Librarian",
     "factory/quality_gate.json","shared","command",json.dumps(SM.embed(text)),h))
  self.db.commit(); return specs
 def set_state(self,sku,version,state,attempt):
  self.db.execute("INSERT OR REPLACE INTO quality_states VALUES(?,?,?,?)",
   (sku,version,state,attempt)); self.db.commit()
 def state(self,sku,version):
  r=self.db.execute("SELECT state,attempt FROM quality_states WHERE sku=? AND version=?",
                    (sku,version)).fetchone()
  return dict(r) if r else None
 def checklist(self,draft,packet=None):
  sku,planet=draft["sku"],draft["planet"]
  sheets=load("planet_sheets.json")["planets"].get(planet,{})
  cur=sheets.get("current",{})
  files=(packet or {}).get("files",draft["files"])
  exact={}
  for n,h in files.items():
   p=FAC/"warehouse"/sku/n
   exact[n]=p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==h
  manifest=(packet or {}).get("manifest",True) and (FAC/"warehouse"/sku/"manifest.json").exists()
  md=(FAC/"warehouse"/sku/"goods.md"); ai=(FAC/"warehouse"/sku/"goods.ai.json")
  try: schema=json.loads(ai.read_text()).get("sku")==sku
  except Exception: schema=False
  words=md.exists() and "How to use" in md.read_text() and "Limits" in md.read_text()
  rows=[
   {"mustHave":"exact files, hashes and manifest","pass":bool(files) and all(exact.values()) and manifest,
    "evidence":{"files":exact,"manifest":bool(manifest)},
    "missing":None if manifest else "manifest.json"},
   {"mustHave":"usable words, valid schema, honest limits","pass":bool(words and schema),
    "evidence":{"howToUseAndLimits":bool(words),"goodsAiSchema":bool(schema)},
    "missing":None if words and schema else "usable words or valid goods.ai.json"},
   {"mustHave":"planet/criteria path open, sheet linked, maker is not checker",
    "pass":cur.get("gate")=="open" and bool(sheets.get("cheatSheets")) and draft["maker"]!=draft["checker"],
    "evidence":{"planet":planet,"gate":cur.get("gate"),"blocked":cur.get("blocked"),
     "cheatSheet":sheets["cheatSheets"][0]["id"] if sheets.get("cheatSheets") else None,
     "criteria":"458 criteria index, planet 18","maker":draft["maker"],"checker":draft["checker"]},
    "missing":cur.get("blocked") or (None if cur.get("gate")=="open" else "open planet path")}]
  return rows
 def grade(self,sku,version="v1",attempt=1,packet=None,confidence=None,checker=BOUNCER):
  draft=next(x for x in load("state.json")["warehouse"] if x["sku"]==sku)
  if checker in (draft["maker"],draft["checker"]) and checker!=BOUNCER:
   return {"ok":False,"why":"maker/contributors never check own work"}
  if checker!=BOUNCER: return {"ok":False,"why":"Bouncer agency grades; deterministic external gate"}
  self.set_state(sku,version,"QUALITY_GATE",attempt)
  rows=self.checklist(draft,packet); passed=all(r["pass"] for r in rows)
  missing=next((r["missing"] for r in rows if not r["pass"]),None)
  conf=confidence if confidence is not None else (8 if passed else 3+sum(r["pass"] for r in rows))
  conf=max(1,min(10,conf))
  if passed:
   state="READY_FOR_NEXT_PATH"; reason="All 3 must-haves pass; internal version locked."
  elif attempt>=3:
   state="HUMAN_REVIEW"; reason=f"Strike 3: missing {missing}; drafting stopped and escalated."
  else:
   state="DRAFTING"; reason=f"Missing {missing}."
  v={"status":"PASS" if passed else "FAIL","reason":reason,"sku":sku,"version":version,
   "attempt":attempt,"state":state,"checklist":rows,"missingPiece":missing,
   "confidence":conf,"checker":BOUNCER,"supervisor":SUPERVISOR,"rewrote":False,
   "skipFurtherDrafting":bool(passed and conf>=8),
   "externalRelease":{"blocked":True,"cap":draft["score_capped"],"rights":draft["rights"],
    "humanRehearsal":draft["humanRehearsal"],"buyerReady":False,
    "why":"PASS/confidence never bypass cap 79, rights, rehearsal, guardrail or owner tap"},
   "failureRetrieval":None if passed else {"why":reason,"missingPiece":missing,
    "route":"MARLO Outway -> failure retrieval / Cargo Librarian -> planet Heart",
    "loopCap":3},
   "label":(packet or {}).get("label","recorded draft")}
  v["hash"]=sha(v)
  self.db.execute("INSERT OR IGNORE INTO quality_runs VALUES(?,?,?,?)",
   ("QGR-"+v["hash"][:14],sku,attempt,json.dumps(v,sort_keys=True,default=str)))
  if passed:
   self.db.execute("INSERT OR IGNORE INTO quality_locks VALUES(?,?,?,?)",
    (sku,version,v["hash"],json.dumps({"locked":True,"rule":"workers cannot mutate; new version/cargo only",
     "verdict":v["hash"]},sort_keys=True)))
  self.set_state(sku,version,state,attempt); self.db.commit()
  self.event("verdict",{"sku":sku,"status":v["status"],"attempt":attempt,"state":state,"hash":v["hash"]})
  return v
 def mutate_locked(self,sku,version,by):
  r=self.db.execute("SELECT hash FROM quality_locks WHERE sku=? AND version=?",(sku,version)).fetchone()
  if r:
   self.event("blocked",{"sku":sku,"why":"locked version mutation refused","by":by})
   return {"ok":False,"why":"locked exact version; make a new version/cargo","truthDeleted":0}
  return {"ok":True,"why":"not locked"}
 def pickup(self,sku,version,team):
  s=self.state(sku,version)
  if not s or s["state"] not in TEAMS.get(team,set()):
   why=f"wrong-state pickup: {team} cannot take {s['state'] if s else 'UNKNOWN'}"
   self.event("blocked",{"sku":sku,"team":team,"why":why}); return {"ok":False,"why":why}
  if team=="packaging": self.set_state(sku,version,"PACKAGING",s["attempt"])
  return {"ok":True,"team":team,"state":self.state(sku,version)["state"],
          "external":"packaging internal only; release gates still blocked"}
 def deliver(self,agencies,verdicts):
  planets=load("planet_sheets.json")["planets"]; out=[]
  for a in agencies:
   active=sorted(planets)  # 16 active; Dropworld has no sheet and stays sealed
   for i,planet in enumerate(active):
    cur=planets[planet]["current"]; task=f"{a['desk']}-batch-{i//4+1}"
    packet={"checklist":"3 must-haves: exact files/hashes, usable words/schema, open planet/criteria path",
     "verdicts":[{"sku":v["sku"],"status":v["status"],"why":v["reason"],
       "missingPiece":v["missingPiece"],"state":v["state"],"attempt":v["attempt"]}
      for v in verdicts if v["sku"] in cur.get("drafts",[])],
     "suggestion":("honest blocked instructions only: "+str(cur["blocked"])) if cur.get("blocked")
       else "send drafting to QUALITY_GATE; MARLO helps on FAIL, strike 3 escalates",
     "retrievalRoute":"planet Heart -> Cargo Librarian -> MARLO Outway",
     "stateLabels":STATES}
    d={"agency":a["agency"],"agent":a["agent"],"desk":a["desk"],"planet":planet,
     "task":task,"dronesInTask":min(4,len(active)-(i//4)*4),
     "drone":f"{planet}-instruction-drone-1","ability":a["ability"],"abilitiesCount":1,
     "heartRelease":planet+" Heart","lease":"QG-LEASE-"+sha([a["agent"],planet,packet])[:14],
     "leaseSeconds":900,"heartbeat":"recorded","packet":packet,
     "checkpoint":{"spot":planet+" Heart","hash":sha(packet),"custody":a["agent"]+" -> drone -> "+planet+" Heart"},
     "droneCanon":{"brain":False,"spark":False,"decisions":False,"destruction":False,
      "leader":"bounded supervisor only"}}
    d["id"]="QGD-"+sha(d)[:14]
    self.db.execute("INSERT OR IGNORE INTO quality_deliveries VALUES(?,?,?)",
     (d["id"],planet,json.dumps(d,sort_keys=True,default=str))); out.append(d)
  self.db.commit(); return out
 def visit(self,agent,planet,lease=True,task="help planet out of draft loop"):
  if planet=="dropworld": return {"ok":False,"why":"Dropworld sealed"}
  if not lease: return {"ok":False,"why":"no HQ/ROUTE-1/Heart lease; baby library closed"}
  v={"ok":True,"agent":agent,"planet":planet,"task":task,
   "lease":"VISIT-"+sha([agent,planet,task])[:14],
   "issuedBy":"HQ / ROUTE-1 / "+planet+" Heart","returnTicket":True,
   "babyAccess":"destination baby during lease only","privateHeads":"never bypassed",
   "taskMemory":"HQ temporary grant available on timer if gap is measured",
   "checkpoints":["Command HQ","cargo route",planet+" Heart","return Command HQ"]}
  self.db.execute("INSERT OR IGNORE INTO quality_visits VALUES(?,?)",
   (v["lease"],json.dumps(v,sort_keys=True))); self.db.commit(); return v
 def close(self): self.db.close()

def build(path=None,write=True):
 g=Gate(path); agencies=g.create_agencies()
 passed=g.grade("OCF-8B292DA3","v1",1,confidence=9)
 wrong=g.pickup("OCF-8B292DA3","v1","drafting")
 locked=g.mutate_locked("OCF-8B292DA3","v1","QUILL")
 pack=g.pickup("OCF-8B292DA3","v1","packaging")
 fail=g.grade("OCF-327ED5EA","drill-missing-manifest",1,
   packet={"manifest":False,"label":"labelled drill: manifest withheld from packet"})
 strikes=[g.grade("OCF-C7CFEB6D","v1",n) for n in (1,2,3)]
 escalation={"supervisor":SUPERVISOR,"bestRecordedVersion":"OCF-C7CFEB6D v1",
  "state":strikes[-1]["state"],"why":strikes[-1]["reason"],
  "missingPiece":strikes[-1]["missingPiece"],
  "suggestion":"stop drafting; Ace brings current sourced market evidence, then a new version",
  "queue":"Supervisor HQ + Human Review","silentDrop":False}
 deliveries=g.deliver(agencies,[passed,fail,strikes[-1]])
 visits=[g.visit(SUPERVISOR,"market"),g.visit(BOUNCER,"assay",task="check gate evidence")]
 refusals={"wrongState":wrong,"lockedMutation":locked,"sealed":g.visit(SUPERVISOR,"dropworld"),
  "noLease":g.visit(SUPERVISOR,"assay",lease=False),
  "overCap":{"ok":False,"why":"max 4 drones per task; batch split into tasks of 4",
   "proof":max(d["dronesInTask"] for d in deliveries)},
  "ownWork":g.grade("OCF-8B292DA3","x",1,checker="QUILL")}
 for agent in ("ATLAS","Tova Meridian","ROUTE-1","Echo"):
  text=("Quality Gate agencies live locally: VERA Threshold grades, MARLO Outway escalates. "
        "OCF-8B292DA3 internal PASS locked, release blocked; OCF-C7CFEB6D strike 3 human review.")
  g.db.execute("INSERT OR IGNORE INTO inbox VALUES(?,?,?,?,?,?,?,?,?,?)",
   ("QG-"+sha([agent,text])[:14],agent,"hq","quality_gate","drafting loop exit",
    text,"factory/quality_gate.json",1,"command","filed"))
 g.db.commit()
 controls=[{"control":n,"status":s,"limit":LIMITS.get(n,"local deterministic, recorded truth")}
           for n,s in CONTROLS]
 hist=("Dec 16, 2026 two new agencies joined OC: VERA Threshold at the Quality Gate, "
  "grading pass or fail without rewriting, and MARLO Outway helping agents and planets "
  "out of the draft loop. Their drones carried instructions to every active planet. "
  "Three strikes escalated; confidence never opened the outer gates.")
 out={"schema":"oc-quality-gate-v1","at":"2026-12-16 09:04 PST","research":RESEARCH,
  "settings":SETTINGS,"schemas":SCHEMAS,"agencies":agencies,"controls":controls,
  "counts":{s:sum(c["status"]==s for c in controls) for s in ("GOT_LOCAL","PARTIAL","BLOCKED")},
  "proof":{"pass":passed,"packagingPickup":pack,"fail":fail,"strikes":strikes,
   "escalation":escalation,"deliveries":deliveries,"planetsDelivered":16,
   "visits":visits,"refusals":refusals,
   "highConfidenceExternal":passed["externalRelease"]},
  "lifecycle":{"inputs":"recorded draft version, planet sheet, criteria, cargo hashes",
   "roles":"VERA Bouncer, MARLO Supervisor, Echo/HQ, ROUTE-1, Hearts, bounded drones, human review",
   "workflow":"DRAFTING -> QUALITY_GATE -> PASS lock READY_FOR_NEXT_PATH/PACKAGING or FAIL retrieval -> strike 3 HUMAN_REVIEW",
   "edge":"missing piece, blocked planet, wrong state, locked mutation, sealed, no lease, over cap",
   "recovery":"failure retrieval, new version, supervisor suggestion; truth never deleted",
   "scaling":"one gate run per version/attempt; drone batches of 4; collective breakers",
   "maintenance":"drills before upgrades; Master Audit reviews strikes and blocked attempts"},
  "countermeasures":["Bouncer never rewrites","maker never checks own work",
   "exhaustion escalates, never passes","confidence internal only","locked version append-only",
   "wrong-state audited","drones bounded","baby lease only","owner tap external"],
  "filterRows":[{"system":"quality-gate","id":a["agent"],
    "text":f"{a['agent']} {a['agency']}: {a['role']}","status":"GOT_LOCAL",
    "who":a["agent"],"planet":"command","gate":"quality gate","when":"2026-12-16",
    "visibility":"shared","speak":f"{a['agent']}. {a['role']}.","kind":"agency"} for a in agencies]+
   [{"system":"quality-gate","id":v["sku"]+"-"+str(v["attempt"]),
     "text":f"{v['sku']} {v['status']} attempt {v['attempt']} {v['state']}: {v['reason']}",
     "status":v["status"],"who":BOUNCER,"planet":"command","gate":"quality gate",
     "when":"2026-12-16","visibility":"shared","speak":v["reason"],"kind":"verdict"}
    for v in [passed,fail,strikes[-1]]],
  "cinematicActions":[{"kind":"quality-gate","label":"recorded","planet":"command",
    "text":"VERA locks a PASS; MARLO escalates strike 3; drones carry instructions to 16 planets.",
    "speak":"Bouncer and Outway. Draft loop has an exit."}],
  "historyEntries":[{"id":"2026-12-16-quality-gate-agencies","at":"2026-12-16",
    "kind":"quality-gate","text":hist,"speak":hist,
    "evidence":"factory/QUALITY-GATE.md","hash":B.sha(hist)}],
  "integration":"draft-exit steps10, failure retrieval, human gate windows, immune/security boundary, rerouting topics, drills, libraries, filter, cinematic, lore, Creation Board, Master Audit",
  "honest":"internal PASS is not buyer-ready; 36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0; no live broker or physical drones",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone-test VERA/MARLO recorded gate; one real product through rights and rehearsal"}
 if write and path is None: OUT.write_text(json.dumps(out,indent=1,sort_keys=True,default=str)+"\n")
 g.close(); return out
if __name__=="__main__":
 d=build(); print(d["counts"],d["proof"]["pass"]["status"],d["proof"]["escalation"]["state"],
  len(d["proof"]["deliveries"]),d["honest"])
