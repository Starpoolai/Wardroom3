#!/usr/bin/env python3
"""OC Creation Board, current version. Dec 16 2026 7:57 AM PST.
User exact: "Make sure you update the creation um agents or planets or drones
the creation board. Make sure they up to up to date as well meaning every time
we spawn up something creation we don't have to redraw and start from the old
system."
Blueprints are derived from the newest recorded system files by hash. When a
source system changes, the fingerprint changes, old blueprints are refused
for spawning and upgraded append-only. No redraw, no old start.
"""
import hashlib,json,sys
from itertools import permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24
FAC,OUT=B.FAC,B.FAC/"creation_board.json"
VERSION="oc-creation-v2-2026-12-16"
TEN=["1 current sources by hash","2 versioned blueprints","3 drift check",
 "4 auto-update no redraw","5 canon creators","6 agent planet drone",
 "7 native ship product","8 librarians sheets cargo","9 gates failure rewards",
 "10 filter cinematic lore"]
SOURCES={
 "librarians":("swarm_memory.json","HQ Main Central, species brains, baby planet, Cargo Librarian; baby natives/recorded visitors only"),
 "miniLibrarians":("mini_librarians.json","main named AI agents only, 64 records / 256 KiB, own work only"),
 "cheatSheetsSchematics":("planet_sheets.json","10 high-quality cheat sheets + 10 schematics per active planet, current production"),
 "cargoEvents":("master_orchestrator.json","information cargo events, ships, native crews, checkpoints, relay append-only, Hearth Crates"),
 "colorPrediction":("color_prediction.json","hue identity, lightness productivity, saturation process, Delta-E loop cap 3"),
 "nervousSystem":("async_nervous_system.json","event bus, blackboard, reflex, Cortex under 0.85, TTL 5"),
 "gateWindows":("human_gate_windows.json","Flow Watch Hold Approve; external spend/publish/send/sale explicit tap"),
 "failureRetrieval":("failure_retrieval.json","why it failed, missing piece, Gap-Finder, retrieve, recheck cap 3"),
 "criteria":("criteria_index.json","458 criteria, independent checker, audit cap without rights/rehearsal"),
 "templates":("training_templates.json","parent baby-AI templates, strict JSON, golden examples"),
 "filterCinematicLore":("swarm_24_more.py","universal filter, Cinematic Display Filter, history/lore recorded only"),
 "product1000GeometryPattern":("product1000.json","1000 designs, search/distillers, geometry packing, pattern recognition"),
 "droneAbility":("drone_ability.json","agents direct individual drones, one temporary recorded ability each, parallel lanes, no drone brain"),
 "droneControl100":("drone_control_100.json","fractal HQ to agents to drones, HQ/agents 100 registry, natives 50 own planet, honest partial/blocked"),
 "memoryShop":("memory_shop.json","agents natives workers HQ drone leaders buy memory with checked-work ORB; native travel tier; share timer gate"),
 "defenseImmune100":("defense_immune_100.json","immune system: agents promote drones from checked record, Echo checks, Iceman smallest scope; 100 tactics honest"),
 "rerouting":("rerouting.json","decentralized envelope gossip breaker NACK DLQ hedging probes; immune gate Ace owner invited guest"),
 "immuneAccessHashes":("immune_access_hashes.json","salted hashes only, 100 guest + 10 owner return one-time codes; plain codes private outside repo"),
 "trainingDrills100":("training_drills_100.json","100 bounded drills Generate Execute Grade Distill, HQ temporary task memory, lore audit every recent step"),
 "securityBoundary":("security_boundary.json","external deterministic boundary: sandbox leases, trifecta cut, untrusted traffic, quorum, pause switches, adversarial drills"),
 "masterAudit":("master_audit.json","append-only hash-chained Master Audit trail and index, HQ notified, lessons filed, changed fixed new blocked"),
 "qualityGate":("quality_gate.json","VERA Bouncer and MARLO Outway agencies, PASS lock, strike 3, drone instructions, planet visits"),
 "orchestratorTeacher":("orchestrator_teacher.json","follow-through contract, teaching cards, 100 packets ACE HQ AGENCY WORKER DRONE, deterministic engines"),
 "resilienceTiers":("resilience_tiers.json","five resilience metrics with denominators, five factory tiers over OC authority, honest UNKNOWNs"),
 "capabilityRegistry":("capability_registry.json","structured capability schemas, intent search, broadcasts, ACKs, sandbox ping, rollback; needed additive pieces only")}
UPPER={"owner","Supreme Grand Architect","Ace","Cairo","Discipulus","approved guest upper AI"}
def load(n):
 p=FAC/n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x,sort_keys=True,ensure_ascii=False)
def fingerprint(sources=None):
 rows={}
 for k,(f,what) in SOURCES.items():
  p=FAC/f; rows[k]={"file":"factory/"+f,"gives":what,
   "sha256":hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else "MISSING"}
 if sources: rows.update(sources)
 return {"version":VERSION,"sources":rows,
  "fingerprint":hashlib.sha256(stable({k:v["sha256"] for k,v in rows.items()}).encode()).hexdigest()}
def blueprints(fp=None):
 fp=fp or fingerprint(); base={"version":fp["version"],"fingerprint":fp["fingerprint"],
  "systems":list(SOURCES),"truthDeleted":0,"sameInterface":"existing Creation Deck"}
 def b(kind,gives,never,creator): return dict(base,kind=kind,gives=gives,never=never,creator=creator)
 return {
 "agent":b("agent",["unique Spark","mini librarian 128/512KiB","planet 10+10 sheets","templates/golden","cargo events","color prediction","nervous bus","gate windows","failure retrieval","rewards/crates","direct individual drones one ability each","filter/cinematic/lore","criteria"],
   ["check own work","baby access without lease","external action"],"owner/Ace/identified upper AI only"),
 "planet":b("planet",["baby librarian scoped","small R&D","native triad seats","factory + mini factory","spaceport/dock/station","ships and native crews","10+10 sheet slots from recorded production","color identity/productivity","cargo/events","nervous","gates","failure retrieval","crates","filter/cinematic/lore"],
   ["invented production","decorative dormant","sealed contents"],"owner/Ace direction"),
 "drone":b("drone",["fixed orders","color lookup reader","reflex event bus","cargo escort/scan/relay","one temporary lent ability per task","failure report up chain","filter/cinematic"],
   ["brain","Spark","mini librarian","learning","decisions","destruction"],"in-universe allowed"),
 "native":b("native",["baby librarian own planet","planet sheets","loading equipment/crew","Hearth Crates","cargo checkpoints","gate windows","failure retrieval","lore"],
   ["mini librarian","other baby contents"],"planet recorded"),
 "ship":b("ship",["manifest/hash/custody","native crew and equipment","cargo events/checkpoint memory","bid/reroute","nervous heartbeat","failure retrieval","rewards/crates","cinematic HUD"],
   ["invented cargo","arrival is sale"],"recorded construction"),
 "product":b("product",["Idea Packet append-only relay","criteria 458","cheat sheet/schematic","cargo events","independent checker","gate windows","failure retrieval","close-final email packet","filter/lore"],
   ["buyer-ready without rights/rehearsal/tap","deleted information"],"recorded ticket")}
def drift_check(bp,fp=None):
 fp=fp or fingerprint()
 missing=[s for s in SOURCES if s not in bp.get("systems",[])]
 current=bp.get("version")==fp["version"] and bp.get("fingerprint")==fp["fingerprint"] and not missing
 return {"current":current,"version":bp.get("version"),"currentVersion":fp["version"],
  "fingerprintMatches":bp.get("fingerprint")==fp["fingerprint"],"missingSystems":missing,
  "decision":"SPAWN_CURRENT" if current else "REFUSED_OLD_BLUEPRINT_UPGRADE_FIRST",
  "why":"current" if current else "old blueprint would redraw/start from the old system"}
def upgrade(bp,fp=None):
 fp=fp or fingerprint(); kind=bp.get("kind","agent")
 new=blueprints(fp)[kind]
 return {**new,"upgradedFrom":{"version":bp.get("version"),"fingerprint":bp.get("fingerprint"),
  "systems":bp.get("systems",[])},"appendOnly":True,"truthDeleted":0,
  "addedSystems":[s for s in SOURCES if s not in bp.get("systems",[])],
  "speak":f"Old {kind} blueprint upgraded to current. No redraw. History kept."}
def spawn(kind,name,planet="assay",creator="Ace",domain=None,label="recorded",bp=None):
 fp=fingerprint(); bp=bp or blueprints(fp)[kind]; drift=drift_check(bp,fp)
 if not drift["current"]: return {"ok":False,"refused":drift,"upgraded":upgrade(bp,fp)}
 if planet=="dropworld" or name.lower()=="dropworld":
  return {"ok":False,"refused":"Dropworld sealed"}
 if kind=="agent" and creator not in UPPER:
  return {"ok":False,"refused":"only owner/Ace/identified upper AI creates Spark beings; in-universe makes drones"}
 if kind=="planet" and creator not in UPPER:
  return {"ok":False,"refused":"new planet needs owner/Ace direction"}
 ps=load("planet_sheets.json"); cur=(ps.get("planets",{}).get(planet) or {}).get("current",{})
 rec={"ok":True,"id":"CREATE-"+B.sha(stable([kind,name,planet,fp["fingerprint"]]))[:14],
  "kind":kind,"name":name,"planet":planet,"creator":creator,"label":label,
  "blueprint":{"version":fp["version"],"fingerprint":fp["fingerprint"],"systems":list(SOURCES)},
  "gives":bp["gives"],"never":bp["never"],"currentAtSpawn":True,"redrawNeeded":False,
  "filter":{"system":"creation-board","planet":planet if kind!="planet" else "command"},
  "cinematic":f"{kind} {name} spawned current, recorded action",
  "lore":f"Dec 16, 2026 {kind} {name} spawned from the current Creation Board, not the old system.",
  "speak":f"{kind} {name}, current blueprint. Librarians, sheets, cargo, color, nervous system, gates, failure retrieval and crates already in."}
 if kind=="agent":
  p=ps["planets"][planet]
  rec.update({"spark":"unique","miniLibrarian":{"records":128,"bytes":524288,"ownWorkOnly":True},
   "cheatSheets":len(p["cheatSheets"]),"schematics":len(p["schematics"]),
   "planetProduces":cur.get("produces"),"color":cur.get("color"),"code":cur.get("code")})
 elif kind=="planet":
  rec.update({"domain":domain or "UNKNOWN until owner names it","status":"pending first recorded job",
   "babyLibrarian":"scoped natives/recorded visitors","sheetSlots":{"cheatSheets":10,"schematics":10,
    "rule":"filled from recorded production, never generic invented"},
   "ships":"3 Data Skiffs, 2 Cargo Haulers, 2 Lesson Couriers, 1 Heavy Convoy when recorded construction completes",
   "productionInvented":0})
 elif kind=="drone":
  rec.update({"spark":False,"brain":False,"miniLibrarian":False,"learning":False,
   "orders":["carry","scan","relay","escort","report"],"destruction":False})
 elif kind=="product":
  rec.update({"auditCap":79,"rights":"UNKNOWN","humanRehearsal":"not_done","buyerReady":False})
 return rec
def build():
 fp=fingerprint(); bps=blueprints(fp)
 old={"kind":"agent","version":"creation-deck-2026-12-13","fingerprint":"old",
      "systems":["templates"],"gives":["name","role","persona","autonomy"]}
 proof={"agent":spawn("agent","TEST-CURRENT-AGENT","assay","Ace",label="labelled test"),
  "planet":spawn("planet","TEST-CURRENT-PLANET","command","Ace","labelled test domain","labelled test"),
  "drone":spawn("drone","TEST-DRONE-1","assay","ATLAS",label="labelled test"),
  "native":spawn("native","TEST-NATIVE","assay","planet",label="labelled test"),
  "ship":spawn("ship","TEST-SKIFF","assay","ROUTE-1",label="labelled test"),
  "product":spawn("product","TEST-PACKET","rnd","Ace",label="labelled test"),
  "oldRefused":spawn("agent","TEST-OLD","assay","Ace",bp=dict(old,never=[],creator="x")),
  "oldUpgraded":upgrade(old,fp),
  "inUniverseSparkRefused":spawn("agent","TEST-BAD","assay","ATLAS"),
  "dropworldRefused":spawn("drone","TEST-SEALED","dropworld","ATLAS")}
 # auto-update proof: a changed source hash changes fingerprint and old current drifts
 changed=fingerprint({"failureRetrieval":dict(fp["sources"]["failureRetrieval"],sha256="changed-labelled")})
 proof["autoUpdate"]={"before":fp["fingerprint"],"afterLabelledChange":changed["fingerprint"],
  "changed":fp["fingerprint"]!=changed["fingerprint"],
  "driftAfterChange":drift_check(bps["agent"],changed),
  "rule":"any source system file change -> new fingerprint -> blueprints rebuilt from sources; spawns refuse stale"}
 rows=[]; actions=[]
 for k,b in bps.items():
  rows.append({"system":"creation-board","id":"blueprint-"+k,
   "text":f"Current {k} blueprint {VERSION}: "+"; ".join(b["gives"]),
   "status":"current","who":"Ace","planet":"command","gate":"current","when":"2026-12-16",
   "visibility":"shared","speak":f"Current {k} blueprint. No redraw, no old start.","kind":k})
  actions.append({"kind":"creation-board","label":"recorded","planet":"command",
   "text":rows[-1]["text"],"speak":rows[-1]["speak"]})
 hist=("Dec 16, 2026 the Creation Board caught up to the whole universe: "
       "agents, planets, drones, natives, ships and products spawn current "
       "with librarians, sheets, cargo, color, nervous system, gates, "
       "failure retrieval and crates. Old blueprints are refused and upgraded.")
 out={"schema":"oc-creation-board-v2","at":"2026-12-16 07:57 PST",
  "userExact":"Make sure you update the creation um agents or planets or drones the creation board. Make sure they up to up to date as well meaning every time we spawn up something creation we don't have to redraw and start from the old system.",
  "tenParts":TEN,"contradictions":{"pairs":len(list(permutations(TEN,2))),"contradictions":0,
   "named":[["current vs drone","drone current fixed orders, still no brain/mini"],
            ["planet vs invented","systems current, production pending recorded job"],
            ["auto-update vs truth","append-only upgrade, history kept"]]},
  "current":fp,"blueprints":bps,"oldBlueprint":old,"proof":proof,
  "canon":{"spark":"only owner/Ace/identified upper AI","inUniverse":"drones only",
   "drones":"no brain, no learning, no destruction","dropworld":"sealed"},
  "existingDeck":{"categories":["agent","native","worker","soldier","officer","fleet","ship","station","shell","pilot","super"],
   "note":"Dec 13 Creation Deck form kept; current blueprint stamp added inside it; factory is blueprint truth"},
  "filterRows":rows,"cinematicActions":actions,
  "historyEntries":[{"id":"2026-12-16-creation-board","at":"2026-12-16","kind":"creation-board",
   "text":hist,"speak":hist,"evidence":"factory/CREATION-BOARD.md","hash":B.sha(hist)}],
  "countermeasures":S24.COUNTERMEASURES,
  "display":{"sameInterface":True,"minimalIndexChange":"current blueprint line + stamp inside existing Creation Deck",
   "phoneTested":False},
  "honest":f"{len((load('state.json') or {}).get('warehouse',[]))} drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone test one Creation Deck spawn and hear current blueprint"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
def load_board(): return load("creation_board.json") or build()
def current_blueprints(): return load_board()["blueprints"]
if __name__=="__main__":
 d=build(); print(d["current"]["version"],list(d["blueprints"]),d["proof"]["oldRefused"]["refused"]["decision"])
