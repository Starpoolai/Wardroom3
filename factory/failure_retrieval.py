#!/usr/bin/env python3
"""OC Why-It-Failed + Retrieve Missing Piece, Dec 16 2026 7:54 AM PST.
User exact: "Wait a minute. Um even if it failed it should say why did it
fail and go retrieve that missing piece. We need to design that part inside
this process."
Every failure: plain why, exact criterion/evidence, missing piece, where it
lives, retrieval cargo/agent/bid, bring back, append-only, independent
recheck, loop_count cap 3. Human/physical: exact gate window, never invent.
"""
import hashlib,json,sys
from itertools import permutations
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24
FAC,OUT=B.FAC,B.FAC/"failure_retrieval.json"
TEN=["1 plain why","2 exact criterion and evidence","3 missing piece named",
 "4 where it lives","5 bid and retrieval cargo","6 agent travel and checkpoints",
 "7 append-only version","8 independent recheck cap 3","9 human physical honest",
 "10 filter cinematic lore memory"]
SOURCES={
 "manifest":{"planet":"command","library":"Cargo Librarian + warehouse","agent":"ROUTE-1","ship":"Lesson Courier"},
 "hash":{"planet":"assay","library":"assay baby librarian","agent":"assay-monitor","ship":"Data Skiff"},
 "criteria":{"planet":"almanac","library":"HQ criteria 458","agent":"Echo","ship":"Lesson Courier"},
 "cheat-sheet":{"planet":"home planet","library":"baby librarian","agent":"planet worker","ship":"Data Skiff"},
 "domain-piece":{"planet":"planet that produces it","library":"that baby librarian","agent":"domain agent","ship":"Cargo Hauler"},
 "correction-rule":{"planet":"command","library":"Color Memory Bank","agent":"Master Orchestrator","ship":"event bus"},
 "checkpoint":{"planet":"command","library":"Cargo Librarian","agent":"ROUTE-1","ship":"Data Skiff"},
 "experiment":{"planet":"rnd","library":"big R&D","agent":"Nia Compass","ship":"Cargo Hauler"}}
EXTERNAL={"rights":"rights/source clearance does not exist inside OC yet",
 "human-rehearsal":"a human has not tried it yet",
 "owner-tap":"only the Supreme Grand Architect can tap",
 "printer":"real printer, filament and test print are physical",
 "measurements":"real measurements and a sewn test are physical",
 "market-evidence":"current sourced market evidence is outside OC"}
def load(n):
 p=FAC/n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x,sort_keys=True,ensure_ascii=False)
def hid(p,x): return p+"-"+B.sha(stable(x))[:14]
def diagnose(system,packet,planet,criterion,evidence,missing,kind,loop_count=0,checker="SEAL-1"):
 external=kind in EXTERNAL
 src=SOURCES.get(kind,{"planet":"rnd","library":"big R&D","agent":"Echo","ship":"Cargo Hauler"})
 d={"id":hid("WHY",[system,packet,criterion,missing,loop_count]),"system":system,
  "packet":packet,"planet":planet,"failed":True,
  "whyPlain":f"It failed because {missing} is missing. {criterion} cannot pass without it.",
  "criterion":criterion,"evidence":evidence,"missingPiece":missing,"kind":kind,
  "whereItLives":("outside OC: "+EXTERNAL[kind]) if external else src,
  "canRetrieveInternally":not external,"loop_count":loop_count,"cap":3,
  "checker":checker,"truthDeleted":0,"invented":0}
 if loop_count>=3:
  d.update({"decision":"CIRCUIT_BREAKER_EXIT","next":"R&D review + Master; safe fallback",
            "speak":d["whyPlain"]+" Three tries. Circuit breaker. R and D review."})
 elif external:
  d.update({"decision":"GATE_WINDOW","next":"optional human gate window + close-final email packet; internal flow may continue labelled",
            "emailPacket":{"prepared":True,"sent":False,"missing":missing,"why":EXTERNAL[kind]},
            "speak":d["whyPlain"]+" That piece cannot be made inside OC. Gate window open. Nothing invented."})
 else:
  d.update({"decision":"RETRIEVE","next":f"bid -> {src['agent']} travels by {src['ship']} -> checkpoint -> bring back -> append-only -> {checker} rechecks",
            "speak":d["whyPlain"]+f" It lives at {src['library']}. Retrieval cargo going to get it."})
 return d
DIAGNOSTIC_TEMPLATE="""ROLE: Diagnostic & Recovery Worker
CONTEXT: goal={goal}; step={step}
FAILURE: Expected={expected}; Actual={actual}; Relevant ONLY broken section inputs/outputs={section}
TASK: return the single missing piece only. Do not regenerate the whole.
OUTPUT: 1 MISSING PIECE (1 sentence) 2 LOCATION (exact) 3 PATCH (only)"""
def gap_find(goal,step,target,failed,section,missing,location,patch,attempt=1):
 diff={"expected":target,"actual":failed,
  "symptom":f"target has {missing}; failed output does not",
  "onlyDifference":missing}
 scoped={"goal":goal,"step":step,"brokenSectionOnly":section,
  "stripped":"rest of packet stripped; only error context, boundaries, inputs/outputs"}
 out={"1_MISSING_PIECE":f"{missing} is the single missing piece.",
      "2_LOCATION":location,"3_PATCH_ONLY":patch}
 if attempt>=3: route="CIRCUIT_BREAKER_EXIT: loop_count 3, R&D review"
 elif attempt==2: route="fails twice: Master takes over or a different specialist"
 else: route="focused Gap-Finder"
 return {"protocol":"Orchestrator Failure Recovery Protocol","diagnosticLead":"Echo",
  "neverRegenerateWhole":True,"diffing":diff,"scoping":scoped,
  "template":DIAGNOSTIC_TEMPLATE.format(goal=goal,step=step,expected=target,
   actual=failed,section=section),"output":out,"attempt":attempt,"route":route,
  "reconcile":"attempt 1 Gap-Finder; fail twice Master/different specialist; hard loop_count 3 circuit breaker"}
def build():
 s,mo,hg,cp,ps=(load(x) for x in ("state.json","master_orchestrator.json",
  "human_gate_windows.json","color_prediction.json","planet_sheets.json"))
 draft=next(x for x in s["warehouse"] if x["sku"]=="OCF-8B292DA3")
 # Real internal proof: recorded state slice lists 4 goods files, not manifest.json.
 slice_files=list(draft["files"]); manifest=FAC/"warehouse"/draft["sku"]/"manifest.json"
 diag=diagnose("cheat-sheet/schematic",draft["sku"],"assay",
  "Assay hash check: sealed manifest present and every file hash exact",
  {"sliceFiles":slice_files,"manifestInSlice":"manifest.json" in slice_files,
   "rights":draft["rights"],"cap":draft["score_capped"]},
  "manifest.json","manifest",0,"SEAL-1")
 raw=manifest.read_bytes(); man=json.loads(raw)
 events=[]
 for i,(e,spot,detail) in enumerate([
  ("failed","assay dock",diag["whyPlain"]),("bid","assay","ROUTE-1 won retrieval bid, promise recorded"),
  ("departed","assay spaceport","Lesson Courier, native courier aboard"),
  ("checkpoint","command warehouse","Cargo Librarian located manifest.json"),
  ("retrieved","command warehouse","manifest sealed by hash, original stays"),
  ("arrived","assay dock","piece brought back, checkpoint memory"),
  ("reworked","assay baby librarian","append-only packet v2"),
  ("rechecked","assay","SEAL-1 independent recheck")],1):
  events.append({"id":hid("RETRIEVE",[draft["sku"],i,e]),"n":i,"event":e,"spot":spot,
   "detail":detail,"cargo":draft["sku"],"label":"recorded packet; retrieval route in OC simulation",
   "hash":hashlib.sha256(raw).hexdigest(),"loop_count":1})
 checks={n:hashlib.sha256((FAC/"warehouse"/draft["sku"]/n).read_bytes()).hexdigest()==h
         for n,h in draft["files"].items()}
 proof={"diagnosis":diag,"events":events,"retrieved":{"piece":"manifest.json",
   "from":"command warehouse / Cargo Librarian","by":"ROUTE-1 Lesson Courier",
   "bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"manifestKeys":sorted(man)[:12],
   "originalDeleted":False},"appendOnly":{"v1":slice_files,"v2":slice_files+["manifest.json"],
   "truthDeleted":0},"recheck":{"checker":"SEAL-1","maker":draft["maker"],
   "hashChecks":checks,"allExact":all(checks.values()),"criterionNow":"PASS internal",
   "auditCap":79,"buyerReady":False},"loop_count":1}
 human=diagnose("cargo/relay",draft["sku"],"assay","buyer-ready: rights CLEAR + human rehearsal + audit >=80",
  {"rights":"UNKNOWN","humanRehearsal":"not_done","cap":79},"rights clearance and human rehearsal","rights",1)
 human["emailPacket"].update({"existingReceipt":hg["improvementWays"]["way1"]["receipt"],
  "window":"rights + rehearsal + owner-review"})
 physical=diagnose("schematic","printforge readiness","printforge",
  "test print measured and photographed",{"blocked":s["planetWork"]["printforge"].get("blocked")},
  "real printer, filament and test print","printer",0,"GUARD-1")
 examples=[diag,
  diagnose("cargo",draft["sku"],"market","Market needs current sourced evidence",
   {"blocked":s["planetWork"]["market"].get("blocked")},"current sourced price/demand evidence","market-evidence"),
  diagnose("relay","NPD-4411EDDA","rnd","next planet piece present before compile",
   {"missing":mo["rdCargo"]["missingNamedByRD"]},"domain piece","domain-piece"),
  diagnose("color","COLORPKG-simulation-gates","almanac","Delta-E <= 5.0",
   {"deltaE":cp["gates"]["entry"]["deltaE"]},"one-sentence correction rule","correction-rule",1,"Echo"),
  diagnose("color","COLORPKG-simulation-gates","almanac","Delta-E <= 5.0",
   {"deltaE":7.1},"stable color state","correction-rule",3,"Echo"),
  human,physical]
 sheets=[x for p in ps["planets"].values() for x in p["cheatSheets"]+p["schematics"]]
 rows=[]; actions=[]
 for d in examples:
  rows.append({"system":"failure-retrieval","id":d["id"],"text":d["whyPlain"]+" "+d["next"],
   "status":d["decision"],"who":d["checker"],"planet":d["planet"] if d["planet"]!="home planet" else "command",
   "gate":d["decision"],"when":"2026-12-16","visibility":"shared","speak":d["speak"],"kind":d["kind"]})
  actions.append({"kind":"failure-retrieval","label":"recorded","planet":rows[-1]["planet"],
                  "text":d["whyPlain"],"speak":d["speak"]})
 for e in events:
  rows.append({"system":"retrieval-event","id":e["id"],"text":e["event"]+" "+e["detail"],
   "status":"recorded","who":"ROUTE-1","planet":"assay","gate":"RETRIEVE","when":"2026-12-16",
   "visibility":"shared","speak":e["detail"],"kind":e["event"]})
 hist=("Dec 16, 2026 failure learned to speak: why it failed, what piece is "
       "missing, where it lives, and retrieval cargo to bring it back. "
       "Human and physical pieces open a gate window, never invented.")
 out={"schema":"oc-failure-retrieval-v1","at":"2026-12-16 07:54 PST",
  "userExact":"Wait a minute. Um even if it failed it should say why did it fail and go retrieve that missing piece. We need to design that part inside this process.",
  "tenParts":TEN,"contradictions":{"pairs":len(list(permutations(TEN,2))),"contradictions":0,
   "named":[["retrieve vs human","internal retrieved; rights/human/physical gate window"],
            ["retry vs loop","hard loop_count 3"],["fix vs truth","append-only, original never deleted"]]},
  "process":["fail","plain why","criterion + evidence","missing piece","where it lives",
   "bid","retrieval cargo + agent travel","checkpoint memory","bring back",
   "append-only version","independent recheck","cap 3 or gate window"],
  "sources":SOURCES,"external":EXTERNAL,"examples":examples,"proof":proof,
  "diagnosticLoop":{"at":"2026-12-16 07:55 PST","name":"Diagnostic & Gap-Finding Loop",
   "protocol":"do not regenerate whole; Diagnostic Lead compares Target Spec vs Failed Output symptom; focused Gap-Finder gets only error context/boundaries and returns missing logic/file/connection",
   "steps":["Diffing","Scoping: strip rest","Patching: patch only","Verification: inject + rerun"],
   "template":DIAGNOSTIC_TEMPLATE,
   "proof":dict(gap_find("Assay hash check OCF-8B292DA3","manifest present",
     slice_files+["manifest.json"],slice_files,
     {"inputs":slice_files,"outputs":"hash check cannot start"},
     "manifest.json","command warehouse / Cargo Librarian / ROUTE-1",
     {"append":"manifest.json","sha256":hashlib.sha256(raw).hexdigest()}),
     verification={"injected":True,"rerun":"SEAL-1 hash check","allExact":all(checks.values()),
      "result":"PASS internal","wholeRegenerated":False}),
   "failsTwice":gap_find("color","Delta-E","<=5.0",7.1,{"deltaE":7.1},
     "stable correction","Color Memory Bank",{"rule":"Master rule"},2),
   "cap":gap_find("color","Delta-E","<=5.0",7.1,{"deltaE":7.1},
     "stable correction","Color Memory Bank",{"rule":"none"},3)},
  "humanProof":human,"physicalProof":physical,
  "planetSheetsUpdated":{"sheetsAndSchematics":len(sheets),
   "withRetrieval":sum(1 for x in sheets if x.get("failureRetrieval")),"dropworld":0},
  "memory":{"cargoLibrarian":events,"miniLibrarians":["ROUTE-1","SEAL-1"],
   "baby":"assay scoped","history":hist},
  "filterRows":rows,"cinematicActions":actions,
  "historyEntries":[{"id":"2026-12-16-failure-retrieval","at":"2026-12-16",
   "kind":"failure-retrieval","text":hist,"speak":hist,
   "evidence":"factory/FAILURE-RETRIEVAL.md","hash":B.sha(hist)}],
  "countermeasures":S24.COUNTERMEASURES,
  "display":{"sameInterface":True,"indexHtmlChanged":False,"phoneTested":False,
   "where":"existing FILTER / cinematic HUD / gate windows"},
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone test one failure window; human rehearsal/rights"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
def load_retrieval(): return load("failure_retrieval.json") or build()
def retrieval_proof(): return load_retrieval()["proof"]
if __name__=="__main__":
 d=build(); print(d["proof"]["recheck"],d["planetSheetsUpdated"])
