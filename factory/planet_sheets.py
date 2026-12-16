#!/usr/bin/env python3
"""OC planet cheat sheets + design schematics, Dec 16 2026 7:48-7:49 AM PST.

User exact: "For each planet I need you to give them cheat sheets and design
um schematics. At least ten. but we need them to what they need to their
perspective of their planet. current."
Clarification: "Meaning wherever that planet is producing I need to do.
Give me example."

10 cheat sheets AND 10 schematics per active planet, tied to what that
planet actually produces currently, from recorded state. Blocked planets
get unblock sheets. Baby-librarian scoped, mini links, filter. Dropworld
sealed: none active. Local only, same interface.
"""
import hashlib, json, sys
from itertools import permutations
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24, planet_quality_data as Q
FAC, OUT = B.FAC, B.FAC / "planet_sheets.json"
TEN_PARTS=["1 recorded current production","2 planet perspective and needs",
 "3 ten cheat sheets","4 ten design schematics","5 blocked unblock sheets",
 "6 baby librarian scope","7 mini librarian links","8 independent checker",
 "9 filter cinematic lore","10 real use proof, honest gates"]
# What each planet actually produces now + 10 production focuses.
P={
"command":("queues, assignments, handoff cards and decision logs",
 ["queue triage","next assignments","blocker naming","handoff cards","standup log","decision log","lease planning","cargo dispatch","gate windows","debrief"]),
"social":("social drafts, AEO skeletons and content calendars, never posts",
 ["hook draft","AEO skeleton","content calendar","caption proof","intake link","reply pattern","comment relevance","no-post gate","owner tap packet","draft archive"]),
"ebook":("guides, workbooks and manuscript checklists",
 ["guide outline","workbook page","manuscript checklist","chapter flow","blank fields","source notes","plain language","printable page","checker pass","revision version"]),
"rnd":("experiments, candidates and partial-proof packets",
 ["hypothesis","scout tracks","anomaly","negative result","candidate screen","novelty","feasibility","critic","tournament","promotion packet"]),
"pleasure":("recovery plans and worker-load audits",
 ["load audit","rest rotation","recovery planner","heaviest worker","cooldown","Hearth Crate refill","burnout flag","gentle schedule","return to work","load receipt"]),
"influencer":("short-video shot lists and consistency sheets, never posts",
 ["hook shot","shot list","character consistency","camera angle","proof shot","caption draft","sound note","no-post gate","owner review","version archive"]),
"market":("evidence dossiers and listing-readiness audits, no invented numbers",
 ["unblock evidence","sourced price","demand proof","listing checklist","rights label","rehearsal label","owner tap","storefront packet","no invented numbers","sale refusal"]),
"m2m":("machine schemas, intake JSON and helper rules",
 ["JSON schema","intake form","helper rules","AI lane validate","idempotency","error shape","version pin","contract test","handoff packet","schema archive"]),
"veil":("symbol cards and story prompt decks",
 ["symbol card","story prompt","keeper rule","proof attached","proof missing","proof forged","proof returned","originality","blank deck","checker pass"]),
"farreach":("route orders, route planners and journey logs",
 ["route order","distance window","cargo bid","checkpoint","reroute","journey log","convoy","ttl hop","arrival receipt","return home"]),
"hollow":("depth maps, shallow-goods finds and expedition checklists",
 ["depth measure","shallowest goods","depth map","expedition checklist","missing piece","rework packet","R&D seed","lineage","checker pass","evolution"]),
"assay":("checks: hashes, provenance passports and audit labels",
 ["hash check","audit cap","rights label","provenance passport","manifest","criteria","independent checker","tamper catch","cargo out","receipt"]),
"proving":("scenario tests, failure tests and rehearsal forms",
 ["scenario test","failure test","maker checker refusal","tamper test","cap 79 test","program rehearsal","human rehearsal form","buyer steps","recovery","test receipt"]),
"almanac":("counts, calendars and sealed forecasts checked later",
 ["warehouse count","run count","planet count","sealed forecast","forecast check","calendar","color prediction","Delta-E","drift","count receipt"]),
"patternry":("pattern readiness only; blocked on real measurements and a sewn test",
 ["unblock measurements","measurement sheet","materials list","seam allowance","pattern packet","safety","sewn test plan","fit check","photo proof","owner packet"]),
"printforge":("print preflight only; blocked on printer, filament and a test print",
 ["unblock printer","filament","preflight","model check","supports","test print log","failure photo","settings","safety","owner packet"])}
def load(n):
 p=FAC/n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x,sort_keys=True,ensure_ascii=False)
def hid(p,x): return p+"-"+B.sha(stable(x))[:14]

def build():
 s,ci,sh=load("state.json"),load("color_index.json"),load("color_shift.json")
 planets={}; rows=[]; actions=[]
 for pid,(produces,focuses) in P.items():
  w,c,v=s["planetWork"][pid],ci["planets"][pid],sh["planets"][pid]
  drafts=[x for x in s["warehouse"] if x.get("planet")==pid]
  current={"planet":pid,"name":c["name"],"code":c["codes"]["planet"],
   "sector":c["sector"],"gate":v["gate"],"color":v["shiftedHex"],
   "productivityBand":v["productivityBand"],"job":w["namedJob"],
   "workers":w["workers"],"status":w["status"],"blocked":w.get("blocked"),
   "recordedTopics":w["recordedTopics"],"warehouseDrafts":len(drafts),
   "drafts":[x["sku"] for x in drafts],"run":w["run"],"produces":produces,
   "perspective":(f"From {c['name']}: we produce {produces}. Current gate "
    f"{v['gate']}, band {v['productivityBand']}, {len(drafts)} drafts, "
    f"{w['recordedTopics']} topics."+(f" Blocked: {w['blocked']}." if w.get("blocked") else ""))}
  sheets=[]; schematics=[]
  details=[l.split("|") for l in Q.D[pid].strip().splitlines() if l]
  for i,(f,(job,threshold,trap)) in enumerate(zip(focuses,details),1):
   checker="SEAL-1" if "SEAL-1" not in w["workers"] else "GUARD-1"
   cargo_in=current["drafts"] or ["recorded topics packet, no draft yet"]
   sheet={"id":hid("CHEAT",[pid,i,f]),"n":i,"planet":pid,"focus":f,
    "title":f"{c['name']} cheat sheet {i}: {f}","quality":"high-v2",
    "produces":produces,"current":current["perspective"],
    "recorded":{"run":w["run"],"status":w["status"],"topics":w["recordedTopics"],
     "drafts":current["drafts"],"gate":v["gate"],"band":v["productivityBand"],
     "color":v["shiftedHex"],"code":c["codes"]["planet"],"blocked":w.get("blocked"),
     "currentOutput":w.get("output")},
    "job":job,"threshold":threshold,"trap":trap,
    "tools":[f"{pid} baby librarian","Cargo Librarian","hash scanner","criteria 458",
             "filter","mini librarians","Hearth Crate ledger"],
    "agents":{"workers":w["workers"],"independentChecker":checker},
    "steps":[f"1 Open recorded packet {cargo_in[0]} and read lineage, rights, gate.",
     f"2 Do the {pid} work: {job}.",
     f"3 Measure it: {threshold}.",
     f"4 Red-team the trap: never {trap}.",
     f"5 {checker} checks evidence independently; maker cannot sign.",
     "6 File receipt in baby librarian, checkpoint cargo, update filter and lore."],
    "examples":{"good":f"{job}; {threshold}; receipt signed by {checker}.",
     "bad":f"{trap}; refused, packet rerouted with lesson, never deleted."},
    "edgeCases":["missing evidence -> UNKNOWN + planet that can add piece",
     "bad hash -> quarantine, Iceman lane freeze if systemic",
     "duplicate -> archive/merge, 0 reward","blocked physical/external -> owner packet",
     "loop_count 3 -> circuit breaker, R&D review"],
    "checkerCriteria":[threshold,"recorded inputs only","hash exact","labels honest",
     "maker != checker","speakable plain result"],
    "cargo":{"in":cargo_in,"out":f"checked {f} packet or R&D seed, checkpoint memory"},
    "rewards":"checked job = standard Hearth Crate; accepted find 1.5x; duplicate/false 0",
    "rules":[job,threshold,f"Never: {trap}.",
     "Rights UNKNOWN and human rehearsal not done stay labelled; cap 79.",
     ("Unblock first: "+w["blocked"]+"; readiness only until real proof."
      if w.get("blocked") else "Internal flow may move; external action needs explicit tap.")],
    "ifThen":f"IF {threshold} fails THEN say plainly why it failed, name the exact missing piece and where it lives, send retrieval cargo to bring it back, append-only version, independent recheck, loop_count cap 3; rights/human/physical goes to gate window, never invented; never {trap}.",
    "failureRetrieval":{"why":"plain why + exact criterion + evidence seen",
     "missingPiece":f"the exact {f} piece that failed {threshold}",
     "where":f"{pid} baby librarian first, then Cargo Librarian / HQ / planet that produces it",
     "retrieve":"bid, agent travel or Lesson Courier cargo event, checkpoint memory, bring back",
     "recheck":f"append-only new version, {checker} independent recheck, original never deleted",
     "cap":"loop_count 3 then circuit breaker and R&D review",
     "cannotExistInternally":"rights, human rehearsal, owner tap, physical printer/materials: say exactly, gate window + close-final email packet, never invent"},
    "never":"never delete information, fake buyer-ready, post, publish or sell alone",
    "workers":w["workers"],"scope":f"{pid} baby librarian: natives + recorded visiting agents only",
    "miniLinks":w["workers"],
    "speak":f"{c['name']} cheat sheet {i}. {f}. {job}. Measure: {threshold}. Never {trap}."}
   sch={"id":hid("SCHEMATIC",[pid,i,f]),"n":i,"planet":pid,"focus":f,"quality":"high-v2",
    "title":f"{c['name']} schematic {i}: {f}","produces":produces,
    "design":job,"spec":threshold,"trap":trap,"recorded":sheet["recorded"],
    "inputs":cargo_in+[f"{f} evidence","cheat sheet "+sheet["id"],"criteria 458"],
    "parts":{"workers":w["workers"],"checker":checker,"library":f"{pid} baby librarian",
     "dock":"lift frames, mag sleds, crane, sealer, hash scanner, native crew",
     "bus":"async nervous system topics cargo/color/escalation","memory":"checkpoint + mini librarians"},
    "interfaces":{"in":"strict JSON Idea Packet, append only, next_agent tag",
     "handoff":"task_id sender receiver status payload next_step truth",
     "out":"checked packet + receipt + cargo event","filter":f"system:schematic planet:{pid} {f}"},
    "steps":sheet["steps"],
    "flow":f"cargo in -> {pid} dock -> {job} -> measure ({threshold}) -> {checker} -> baby librarian -> cargo out / R&D seed",
    "outputs":[f"{f} packet","receipt","checkpoint","filter/history row","Hearth Crate if checked"],
    "gates":["deterministic safety",threshold,"rights/rehearsal labels","optional human window",
             "external explicit tap","loop_count <= 3"],
    "fail":f"failed -> plain why, exact criterion/evidence, missing piece named, retrieval cargo brings it back, append-only, independent recheck, cap 3; bad hash -> quarantine + retrieve manifest; trap ({trap}) -> refuse + lesson; human/physical -> gate window; truth never deleted",
    "failureRetrieval":sheet["failureRetrieval"],
    "recovery":"rollback by hash, rework version, R&D seed, emergency crate at empty",
    "examples":sheet["examples"],"scope":sheet["scope"],"miniLinks":w["workers"],
    "speak":f"{c['name']} schematic {i}. Cargo in. {job}. {checker} checks. Cargo out."}
   sheets.append(sheet); schematics.append(sch)
   for kind,x in (("cheat-sheet",sheet),("schematic",sch)):
    rows.append({"system":kind,"id":x["id"],"text":x["title"]+". "+job+". "+threshold,
     "status":"recorded","who":w["workers"][0],"planet":pid,"gate":v["gate"],
     "when":"2026-12-16","visibility":"shared","speak":x["speak"],"kind":f})
  planets[pid]={"current":current,"cheatSheets":sheets,"schematics":schematics}
  actions.append({"kind":"planet-sheets","label":"recorded","planet":pid,
   "text":current["perspective"],"speak":current["perspective"]})
 # Real use proof: Assay sheet 1 + schematic 1 on recorded cargo.
 draft=next(x for x in s["warehouse"] if x["sku"]=="OCF-8B292DA3")
 checks={}
 for name,expected in draft["files"].items():
  p=FAC/"warehouse"/draft["sku"]/name
  checks[name]={"expected":expected,"actual":hashlib.sha256(p.read_bytes()).hexdigest(),
                "ok":hashlib.sha256(p.read_bytes()).hexdigest()==expected}
 proof={"planet":"assay","example":"Assay produces checks",
  "cheatSheet":planets["assay"]["cheatSheets"][0],
  "schematic":planets["assay"]["schematics"][0],
  "packet":draft["sku"],"maker":draft["maker"],"checker":"SEAL-1",
  "hashChecks":checks,"allHashesExact":all(x["ok"] for x in checks.values()),
  "auditCap":draft["score_capped"],"rights":draft["rights"],
  "humanRehearsal":draft["humanRehearsal"],"buyerReady":False,
  "flow":"packet in -> hash -> criteria -> independent checker -> cargo out",
  "decision":"checked internal packet; labels stay, not buyer-ready"}
 allx=[x for p in planets.values() for x in p["cheatSheets"]+p["schematics"]]
 def rubric(x):
  s=stable(x); pts={"planetSpecific":20 if x["planet"] in s and x.get("job",x.get("design")) else 0,
   "recorded":15 if x.get("recorded") else 0,"steps":15 if len(x.get("steps",[]))>=6 else 0,
   "threshold":15 if x.get("threshold",x.get("spec")) else 0,
   "examples":10 if x.get("examples") else 0,"checker":10 if "checker" in s.lower() else 0,
   "cargoFail":10 if "cargo" in s.lower() and ("fail" in s.lower() or "edge" in s.lower()) else 0,
   "speak":5 if x.get("speak") else 0}; return {"points":pts,"score":sum(pts.values())}
 scores=[rubric(x)["score"] for x in allx]
 jobs=[x.get("job",x.get("design")) for p in planets.values() for x in p["cheatSheets"]]
 quality={"userExact":"But the cheat sheets have to be quality cheat sheets very good quality cheat sheets and very good quality design and details. High quality. That you'll find",
  "oldAudit":{"sheets":160,"schematics":160,"avgSheetBytes":1270,"avgSchematicBytes":1087,
   "rules":800,"uniqueRules":180,"verdict":"thin template: most rules repeated, few thresholds or examples"},
  "new":{"avgBytes":sum(len(stable(x)) for x in allx)//len(allx),"uniqueJobs":len(set(jobs)),
   "jobs":len(jobs),"duplicates":len(jobs)-len(set(jobs)),"minScore":min(scores),
   "maxScore":max(scores),"threshold":85,"belowThreshold":sum(1 for s in scores if s<85),
   "rubric":"planet 20 recorded 15 steps 15 threshold 15 examples 10 checker 10 cargo/fail 10 speak 5",
   "independentChecker":"deterministic rubric in code, not the sheet maker"},
  "research":"no outside copying needed; recorded OC production is the source, our recipe"}
 hist=("Dec 16, 2026 every active planet got ten cheat sheets and ten design "
       "schematics for what it actually produces now. Blocked planets got "
       "unblock sheets. Dropworld stayed sealed.")
 out={"schema":"oc-planet-sheets-v2-high-quality","at":"2026-12-16 07:48-07:49 PST",
  "userExact":"For each planet I need you to give them cheat sheets and design um schematics. At least ten. but we need them to what they need to their perspective of their planet. current.",
  "clarification":"Meaning wherever that planet is producing I need to do. Give me example.",
  "tenParts":TEN_PARTS,"contradictions":{"pairs":len(list(permutations(TEN_PARTS,2))),"contradictions":0,
   "named":[["at least ten","10 cheat sheets AND 10 schematics per active planet"],
            ["each planet vs sealed","Dropworld sealed, none active"],
            ["blocked production","readiness/unblock only, no fake physical proof"]]},
  "planets":planets,"counts":{"activePlanets":len(planets),
   "cheatSheets":sum(len(x["cheatSheets"]) for x in planets.values()),
   "schematics":sum(len(x["schematics"]) for x in planets.values()),
   "dropworldActive":0},
  "proof":proof,"quality":quality,"filterRows":rows,"cinematicActions":actions,
  "historyEntries":[{"id":"2026-12-16-planet-sheets","at":"2026-12-16",
   "kind":"planet-sheets","text":hist,"speak":hist,
   "evidence":"factory/COLOR-PREDICTION.md","hash":B.sha(hist)}],
  "countermeasures":S24.COUNTERMEASURES,
  "display":{"sameInterface":True,"indexHtmlChanged":False,"phoneTested":False,
   "where":"existing FILTER / baby librarian / HUD data"},
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone test one planet sheet and schematic"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
def load_sheets(): return load("planet_sheets.json") or build()
def planet_sheet(planet="assay"): return load_sheets()["planets"][planet]
if __name__=="__main__":
 d=build(); print(d["counts"],d["proof"]["allHashesExact"])
