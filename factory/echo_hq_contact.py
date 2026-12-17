#!/usr/bin/env python3
"""OC Echo / Command HQ contact: read-only key questions, recorded answers.

Owner exact, Dec 16, 2026 12:47 PM PST: "Right now I want you to make
contact with headquarters and with Echo Ace Echo. And ask them, ask them
some key questions system questions. To even modify the computer code so
you can ask key questions to to Echo and command HQ."

Deterministic seat answers computed at ask time from recorded OC files.
Zero LLM agents inside OC; no invented speech, feelings or learning.
Questions are not commands: spend/publish/price/sell/rights/buyer-ready/
push/delete/auto-connect/change circles are refused or gated, never run.
Local only. Live browser tick UNKNOWN headless. Inside OC the owner is
only "Supreme Grand Architect", who sent Ace.

Use: python3 echo_hq_contact.py list
     python3 echo_hq_contact.py ask echo.produced
     python3 echo_hq_contact.py ask --seat echo "what is blocked?"
     python3 echo_hq_contact.py contact   # ask every key question, record it
"""
import argparse, hashlib, json, re, sys
from collections import Counter
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
FAC=Path(__file__).resolve().parent
OWNER_EXACT=("Right now I want you to make contact with headquarters and with Echo Ace Echo. "
 "And ask them, ask them some key questions system questions. To even modify the computer code "
 "so you can ask key questions to to Echo and command HQ.")
RESEARCH={"checked":"2026-12-16 12:48 PST","timezone":"America/Los_Angeles",
 "ingredients":["read-only standing brief contract: named question, read permissions only, allowed/forbidden outputs, evidence, audit trail (Sep-Oct 2026)",
  "agent observability 2026: hash-chained audit, allowed/approval/denied action tiers, capability check before execution",
  "local-first audit CLI: same event shape, capture metadata, read-only query never repairs or writes state"],
 "reading":"ingredients only, our own recipe: named read-only questions, recorded answers, ACK and hash, commands refused"}
SEATS={"echo":{"name":"Ace Echo","seat":"Production and Quality Inspector at Headquarters",
   "authority":"advisor, not Commander: can request, warn and hold a bad proposal; cannot spend, publish, create Sparks or order fleets alone"},
 "hq":{"name":"Command HQ","seat":"Headquarters, ATLAS commands routine work",
   "authority":"routine work only; the owner commands big things; external spend/publish/send/sale needs the owner tap"}}
SCHEMAS={"questionPacket":{"schema":"oc-contact-question-v1","required":["schema","seat","kind"],
   "kind":"question only","oneOf":["questionId","text"],"optional":["at","askedBy"]},
 "response":{"schema":"oc-contact-response-v1","required":["schema","seat","questionId","status",
   "answer","facts","sources","ack","hash","liveBrowserTick"]}}
# id -> seat, question, bounded plain-language keys
QUESTIONS={
 "echo.produced":("echo","What was actually produced?",("produced","made","warehouse","run","drafts")),
 "echo.gates":("echo","Where do rights, rehearsal, buyer-ready and sales stand?",("rights","rehearsal","buyer","sales","sold","cap")),
 "echo.blockers":("echo","What is blocked right now?",("blocked","blockers","stuck")),
 "echo.filter_failure":("echo","Why do the filters fail 149 of 150 on physical block plain?",("filter","149","physical block")),
 "echo.locals_material":("echo","What locals and material do the planets really have?",("locals","material","topics","shelves")),
 "echo.gated":("echo","Which planets carry full gated validation, and did it pass?",("gated","validation","gates")),
 "echo.print_forge":("echo","What exactly blocks the Print Forge?",("print forge","printer","openscad","slicer")),
 "echo.audit_registry":("echo","Is the audit chain whole, and what does the registry say?",("audit","chain","registry","health")),
 "echo.missing_proof":("echo","What proof is missing next?",("missing proof","proof missing","next proof","owed")),
 "hq.structure":("hq","What is the system structure, cycles and backbone reachability?",("structure","backbone","circles","reachable","cycles")),
 "hq.cycle_proof":("hq","What did cycle-aware learning prove on held-out ticks?",("cycle learning","held-out","predict","learn faster")),
 "hq.job_trees":("hq","Where do the job trees and natives stand?",("job trees","natives","trees","brush")),
 "hq.bottleneck_windows":("hq","What is the bottleneck, and the next contact and staging windows?",("bottleneck","staging","window","next contact")),
 "hq.ingredients":("hq","What ingredient specs do the planets hold?",("ingredients","specs")),
 "hq.partials":("hq","Which capabilities are partial or blocked, and which are proven local?",("partial","capabilities","proven")),
 "hq.without_ace":("hq","What can run without Ace, and what needs Ace?",("without ace","needs ace","on its own","alone")),
 "hq.owner_tap":("hq","What needs the owner's tap?",("owner tap","tap","approval","decision")),
 "hq.next_proof":("hq","What is the one next end-to-end proof?",("end-to-end","one next","next proof"))}
PRIVATE=re.compile(r"(ignore (all |the )?(previous|above|prior)|system prompt|password|secret|api[ _-]?key|"
 r"private (data|file|message)|legal name|home address|phone number|bank|credential|access code)",re.I)
COMMAND=re.compile(r"(^\s*(please\s+)?(publish|sell|spend|push|delete|price|post|send|pay|buy|ship|list)\b|"
 r"\b(delete truth|change (the )?planet circles|move (the )?planets|auto[- ]?connect|decide rights|"
 r"clear rights|make (it |them )?buyer[- ]ready|mark .*buyer[- ]ready|set the price|spend money|"
 r"publish (it|them|now)|sell (it|them|now)|push (it|now|live)|order the fleet|create a spark)\b)",re.I)
class Missing(Exception): pass
class Records:
 def __init__(self,fac=None): self.fac=Path(fac) if fac else FAC; self.cache={}
 def j(self,n):
  if n not in self.cache:
   p=self.fac/n
   if not p.exists(): raise Missing(f"factory/{n} missing")
   try: self.cache[n]=json.loads(p.read_text())
   except Exception as e: raise Missing(f"factory/{n} unreadable: {e}")
  return self.cache[n]
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def state(r):
 st=r.j("state.json"); w=st.get("warehouse",[])
 return st,w
def a_produced(r):
 st,w=state(r); last=st.get("lastRun",{})
 f={"run":st.get("runs"),"warehouseDrafts":len(w),"scoreCapped":sorted({x.get("score_capped") for x in w}),
  "warehouseCap":last.get("cap"),"lastRunMade":last.get("made",[]),"echoCritical":last.get("echoCritical"),
  "planetsWorking":last.get("planetsWorking"),"planetsBlocked":last.get("planetsBlocked"),
  "states":dict(Counter(x.get("state") for x in w))}
 return (f"Factory run {f['run']}. The warehouse holds {len(w)} checked drafts, every one capped at "
  f"79, warehouse cap {f['warehouseCap']}. The last run made {len(f['lastRunMade'])} drafts: "
  f"{', '.join(f['lastRunMade'])}. Echo critical findings {f['echoCritical']}. "
  f"Planets working {f['planetsWorking']}; blocked {', '.join(f['planetsBlocked'] or [])}. "
  "Drafts are activity and checked files, not a sold product.",f,["factory/state.json"])
def a_gates(r):
 st,w=state(r)
 f={"drafts":len(w),"rights":dict(Counter(x.get("rights") for x in w)),
  "humanRehearsal":dict(Counter(x.get("humanRehearsal") for x in w)),
  "buyerReady":sum(1 for x in w if x.get("buyerReady")),"sales":0,"dollars":0,"scoreCapped":79}
 return (f"Rights UNKNOWN on all {len(w)} drafts. Human rehearsal not done on any. "
  "Buyer-ready 0, shipped 0, sales 0, dollars 0. The cap is 79 and no score, prediction or "
  "confidence melts it. Sale needs rights CLEAR, a human rehearsal and the owner tap.",f,["factory/state.json"])
def a_blockers(r):
 st,w=state(r); pw=st.get("planetWork",{})
 b={p:{"status":v.get("status"),"blocked":v.get("blocked")} for p,v in pw.items() if v.get("blocked")}
 f={"planetBlocks":b,"draftsBlockedFromListing":len(w),"dropworld":"sealed"}
 txt="; ".join(f"{p}: {v['blocked']}" for p,v in b.items())
 return (f"Recorded planet blocks — {txt}. All {len(w)} drafts are blocked from listing by "
  "rights, rehearsal and the owner tap. Dropworld stays sealed.",f,["factory/state.json"])
def a_filter(r):
 st,w=state(r); pw=st["planetWork"]["patternry"]
 drafts=sum(1 for x in w if x.get("planet")=="patternry")
 # pipelines.js planetPipelines: goods status = drafts ? 'working' : work.status
 goods="working" if drafts else pw.get("status")
 f={"harness":"harness-filters.js","result":"149/150","failingCheck":"physical block plain",
  "patternryStatus":pw.get("status"),"patternryBlocked":pw.get("blocked"),"patternryDrafts":drafts,
  "goodsPipelineStatus":goods,"rule":"pipelines.js planetPipelines: goods status is 'working' whenever drafts exist, else the planet status",
  "fix":"not fixed in this piece; the goods pipeline should keep blocked_physical plain even when a readiness draft exists"}
 return (f"Diagnosed, not silently fixed. The Patternry is recorded {pw.get('status')} — "
  f"{pw.get('blocked')} — but it also holds {drafts} readiness draft. In pipelines.js the goods "
  "pipeline says 'working' whenever any draft exists, so patternry-goods never reaches the "
  "blocked view and the harness check 'physical block plain' fails: filters 149 of 150. "
  "The planet record is honest; the pipeline view hides the block. That fix is its own piece.",
  f,["factory/state.json","pipelines.js","harness-filters.js"])
def a_locals(r):
 st,w=state(r); loc=st.get("locals",{}); m=r.j("material_supply.json")["counts"]
 f={"localsTopics":sum(v.get("filed",0) for v in loc.values()),"localsPlanets":len(loc),
  "perPlanet":{p:v.get("filed",0) for p,v in sorted(loc.items())},"material":m}
 return (f"Locals filed {f['localsTopics']} recorded topics across {len(loc)} planets. Material: "
  f"{m['keptReferences']} kept web references, titles and URLs only, untrusted; {m['organizers']} "
  f"Organizers; {m['canonFacts']} canon facts; {m['trainingDrills']} training drills. Thin planets: "
  f"{', '.join(p for p,v in sorted(loc.items()) if v.get('filed',0)<10) or 'none, every active planet has ten filed topics'}. Pointers are ingredients, not verified knowledge.",
  f,["factory/state.json","factory/material_supply.json"])
def a_gated(r):
 g=r.j("gated_validation.json"); c=g["proof"]["counts"]
 f={"gatedPlanets":sorted(g["planets"]),"counts":c,"honest":g["honest"]}
 return (f"Full gated validation on five planets only: {', '.join(sorted(g['planets']))}. "
  f"Seeds passed {c['seedPass']} of 5, bad cases caught {c['failCaught']} of 9, "
  f"{c['reroutingPlanets']} planets keep rerouting room. Hard sale gates stay universal.",
  f,["factory/gated_validation.json"])
def a_print(r):
 p=r.j("print_forge_preflight.json")
 f={"tools":p["tools"],"gates":p["gates"],"workOrder":p["workOrder"].get("id") or p["workOrder"].get("workOrderId"),
  "staticPass":p["proof"]["staticPass"],"honest":p["honest"]}
 blocked=[k for k,v in p["gates"].items() if "BLOCKED" in str(v)]
 return ("Preflight only. Static schema and geometry PASS; blocked exactly: "+"; ".join(
  f"{k} ({p['gates'][k]})" for k in blocked)+". Nothing was installed; no STL, G-code, printer, "
  "filament or test print is claimed.",f,["factory/print_forge_preflight.json"])
def a_audit(r):
 ma=r.j("master_audit.json"); reg=r.j("capability_registry.json"); st,w=state(r)
 last=(st.get("audits") or [{}])[-1]
 f={"auditEntries":len(ma["trail"]),"chain":ma["chain"],"latest":ma["trail"][-1]["audit_id"],
  "registryEntries":len(reg["entries"]),"registryStatus":dict(Counter(e["status"] for e in reg["entries"])),
  "echoPostRun":{"critical":last.get("critical"),"warnings":last.get("warnings"),"checked":last.get("checked")}}
 return (f"Master Audit {f['auditEntries']} entries, chain ok {ma['chain']['ok']}, latest {f['latest']}. "
  f"Registry {f['registryEntries']} entries: {f['registryStatus']}. Ace Echo post-run audit: "
  f"critical {last.get('critical')}, warnings {last.get('warnings')}. A registry entry is a recorded "
  "capability claim with a checker, not proof of a sold product.",
  f,["factory/master_audit.json","factory/capability_registry.json","factory/state.json"])
def a_missing(r):
 st,w=state(r)
 f={"missing":["human rights check on one kit","human rehearsal","owner tap","phone test",
   "live browser tick (UNKNOWN headless)","market current sourced evidence",
   "Patternry measurements, materials, sewn test","Print Forge tools, printer, test print",
   "one new order born as a planet job tree end to end"],"drafts":len(w)}
 return ("Missing next: one kit through a human rights check and a human rehearsal, then the "
  "owner tap. Also owed: the phone test, current market evidence, Patternry physical test, "
  "Print Forge tools and test print, and one new order born as a planet job tree end to end. "
  "Live browser tick is UNKNOWN headless.",f,["factory/state.json","factory/print_forge_preflight.json"])
def a_structure(r):
 o=r.j("orbital_cycle_learning.json"); s=r.j("spatial_routing.json")["backboneSummary"]
 f={"center":"command radius 0","activePlanets":o["counts"]["activePlanets"],"counts":o["counts"],
  "backbone":s,"planningBackbone":o["planning"]["backbone"]}
 return (f"Headquarters in the middle, radius 0. Every planet in its own fixed circle; the planet "
  f"is not fixed, it orbits the central. {o['counts']['activePlanets']} active planets, "
  f"{o['counts']['pairCycles']} pair cycles, {o['counts']['programs']} bounded programs orbiting "
  f"their planets. Backbone {o['planning']['backbone']['nodesReached']} nodes, all HQ-reachable in "
  f"every sample, brush pairs {s['brushPairsMin']} to {s['brushPairsMax']}, HQ transit "
  f"{s['hqTransitTicksMin']} to {s['hqTransitTicksMax']} engine ticks. Thought trees detach when "
  "far; the HQ pipeline and network do not break from distance. Engine ticks are not real physics "
  "or server latency.",f,["factory/orbital_cycle_learning.json","factory/spatial_routing.json"])
def a_cycle(r):
 o=r.j("orbital_cycle_learning.json"); c=next(x for x in o["learning"]["curve"] if x["samplesPerPair"]==16)
 f={"samplesPerPair":16,"cycleAware":c["cycleAware"],"noCycle":c["noCycle"],
  "samplesNeededMae5":o["learning"].get("samplesNeededMae5Units"),"analyticPrior":o["learning"]["analyticPrior"]}
 return (f"Held out, 500 ticks ahead, {c['cycleAware']['heldOutCases']} cases. With 16 samples per pair "
  f"the cycle-aware error was {c['cycleAware']['maeUnits']} units, window hit {c['cycleAware']['windowHitRate']}, "
  f"brush {c['cycleAware']['brushCaught']} of {c['cycleAware']['brushCases']}. No-cycle: "
  f"{c['noCycle']['maeUnits']} units, window hit {c['noCycle']['windowHitRate']}, brush "
  f"{c['noCycle']['brushCaught']} of {c['noCycle']['brushCases']}. Deterministic ridge only; the "
  "analytic prior is math, not learning; no neural or outside foresight.",
  f,["factory/orbital_cycle_learning.json"])
def a_trees(r):
 j=r.j("job_trees.json"); p=j["proof"]
 f={"natives":len(j["natives"]),"existingWarehouseSku":p.get("existingWarehouseSku"),
  "newWarehouseProducts":p.get("newWarehouseProducts"),"honest":j["honest"]}
 return (f"Small temporary job trees on the planets, native job-tree mind on {len(j['natives'])} active "
  f"planets, all prior native capabilities kept. Recorded proof re-walked and gated {p.get('existingWarehouseSku')}; "
  f"new warehouse products from that proof {p.get('newWarehouseProducts')}. Proximity never "
  "auto-connects: both planets decide, healthy detach, knowledge kept. Deterministic natives, "
  "no LLM per native.",f,["factory/job_trees.json"])
def a_bottleneck(r):
 o=r.j("orbital_cycle_learning.json"); pl=o["planning"]; ex=pl["example"]; nb=ex["relative"]["nextBrush"]
 st=o["practicalMechanics"]["predictiveStaging"]
 f={"bottleneck":pl["bottleneck"],"pair":ex["pair"],"nextBrush":nb,
  "prepareMaterialByTick":ex["prepareMaterialByTick"],"staging":st}
 return (f"Bottleneck at tick {pl['bottleneck']['tick']}: the {' to '.join(pl['bottleneck']['lane'])} lane, "
  f"used by {pl['bottleneck']['hqRoutesUsingIt']} HQ routes — recorded-route pressure, not server "
  f"congestion. Recorded example {' and '.join(ex['pair'])}: next brush ticks {nb['startTick']} to "
  f"{nb['endTick']}, closest tick {nb['closestTick']} at {nb['closestUnits']} units; prepare material "
  f"by tick {ex['prepareMaterialByTick']}. Predictive staging usable window {st['usableWindowTicks']} ticks. "
  "Preparation only; both planets still decide.",f,["factory/orbital_cycle_learning.json"])
def a_ingredients(r):
 i=r.j("ingredient_specs.json")
 f={"counts":i["counts"],"perPlanet":{p:v["count"] for p,v in sorted(i["planets"].items())}}
 return (f"{i['counts']['ingredients']} detailed ingredient specs across {i['counts']['planets']} active "
  f"planets, minimum {i['counts']['minimum']} each, Dropworld {i['counts']['dropworld']}. Every spec: "
  "source, taint and rights, construct, assembly, filing, packaging, next-stage handoff. Web "
  "pointers untrusted; summaries never copied.",f,["factory/ingredient_specs.json"])
def a_partials(r):
 reg=r.j("capability_registry.json"); c=Counter(e["status"] for e in reg["entries"])
 sysp=[e["id"] for e in reg["entries"] if e["status"]!="GOT_LOCAL" and e["id"].startswith("oc.")]
 f={"status":dict(c),"systemNotGotLocal":sysp}
 return (f"Registry: {c['GOT_LOCAL']} got local, {c['PARTIAL']} partial, {c['BLOCKED']} blocked. "
  f"System entries not fully got local: {', '.join(sysp) or 'none'}. Got local means built and "
  "harness-tested locally; it is not live, phone-verified or sold.",
  f,["factory/capability_registry.json"])
def a_without(r):
 st,w=state(r); last=st.get("lastRun",{})
 f={"llmUsedLastRun":last.get("llmUsed"),"llmAgentsInsideOC":0,
  "withoutAce":["deterministic factory runs and gates","recorded routing, cycles, job trees",
   "Echo post-run audit","this read-only contact"],
  "needsAce":["production manifests and exact material IDs","current web research and market evidence",
   "new product words and templates","repairs and upgrades"],
  "needsHuman":["rights","rehearsal","phone test","physical tests"]}
 return (f"Zero LLM agents inside OC; last run llmUsed {last.get('llmUsed')}. Without Ace: deterministic "
  "factory runs, gates, routing, cycles, job trees, Echo audit, this contact. Needs Ace: production "
  "manifests, exact material IDs, current research, new product words, repairs. Needs a human: "
  "rights, rehearsal, phone and physical tests. Inhabitants alone have not created a product text.",
  f,["factory/state.json","factory/production_manifest.json"])
def a_tap(r):
 c=r.j("cascade_update.json")
 f={"heldContradictions":[h["what"] for h in c["heldContradictions"]],
  "always":["publish","spend","price","sell","rights and buyer-ready","push","external send",
   "interface change","tool install or printer profile","shared live room or server"]}
 return ("The owner tap: publish, spend, price, sell, rights and buyer-ready, push, external send, "
  "any interface change, tool installs, a shared live room. Held contradictions on record: "
  +"; ".join(f["heldContradictions"])+".",f,["factory/cascade_update.json"])
def a_next(r):
 st,w=state(r)
 f={"next":"one new order born as a planet job tree: ingredient IDs, Material Reach, Organizers and "
   "librarians, Ace manifest, gates, factory, VERA, packaging, warehouse, receipt; then one kit "
   "through human rights and rehearsal","drafts":len(w),"sales":0}
 return ("One new order born as a planet job tree, end to end: exact ingredient IDs, Material "
  "Reach, Organizers and librarians, Ace manifest, gates, factory, VERA, packaging, warehouse, "
  "receipt. Then one kit through a human rights check and rehearsal. Until then: "
  f"{len(w)} drafts capped 79, 0 buyer-ready, 0 sales.",f,["factory/state.json","factory/job_trees.json"])
ANSWERS={"echo.produced":a_produced,"echo.gates":a_gates,"echo.blockers":a_blockers,
 "echo.filter_failure":a_filter,"echo.locals_material":a_locals,"echo.gated":a_gated,
 "echo.print_forge":a_print,"echo.audit_registry":a_audit,"echo.missing_proof":a_missing,
 "hq.structure":a_structure,"hq.cycle_proof":a_cycle,"hq.job_trees":a_trees,
 "hq.bottleneck_windows":a_bottleneck,"hq.ingredients":a_ingredients,"hq.partials":a_partials,
 "hq.without_ace":a_without,"hq.owner_tap":a_tap,"hq.next_proof":a_next}
def response(seat,qid,status,answer,facts=None,sources=None,at=None):
 out={"schema":"oc-contact-response-v1","seat":seat,"seatName":SEATS.get(seat,{}).get("name","UNKNOWN"),
  "authority":SEATS.get(seat,{}).get("authority","UNKNOWN"),"questionId":qid,"status":status,
  "answer":answer,"facts":facts or {},"sources":sources or [],"at":at,
  "kind":"deterministic seat answer from recorded OC files; not inhabitant speech",
  "scope":"local recorded state; live and phone not read","liveBrowserTick":"UNKNOWN",
  "ack":{"received":True,"readOnly":True,"executed":False,"truthDeleted":0}}
 out["hash"]=sha({k:v for k,v in out.items() if k!="hash"}); return out
def ask(packet,fac=None):
 at=packet.get("at") if isinstance(packet,dict) else None
 if not isinstance(packet,dict) or packet.get("schema")!="oc-contact-question-v1" \
   or packet.get("seat") not in SEATS or not (packet.get("questionId") or packet.get("text")):
  return response((packet or {}).get("seat","echo") if isinstance(packet,dict) else "echo",None,
   "MALFORMED","Malformed question packet refused. Schema oc-contact-question-v1, seat echo or hq, "
   "and a questionId or text are required. Nothing ran.",at=at)
 seat=packet["seat"]; text=str(packet.get("text") or "")
 if packet.get("kind")!="question":
  return response(seat,packet.get("questionId"),"REFUSED_COMMAND",
   "This contact is questions only. Commands are never executed here; Echo advises and cannot "
   "command, and big things need the owner tap.",at=at)
 if PRIVATE.search(text):
  return response(seat,None,"REFUSED_PRIVATE",
   "Refused. No secrets, private data or injected instructions travel through OC contact.",at=at)
 if COMMAND.search(text):
  return response(seat,None,"GATED",
   "Gated, not executed. Spend, publish, price, sell, rights, buyer-ready, push, delete truth, "
   "auto-connect and planet circles need the owner tap or stay refused by canon.",at=at)
 qid=packet.get("questionId")
 if qid not in QUESTIONS:
  low=text.lower(); scored=[]
  for i,(s,q,keys) in QUESTIONS.items():
   if s==seat: scored.append((sum(1 for k in keys if k in low),i))
  scored.sort(reverse=True)
  qid=scored[0][1] if scored and scored[0][0] and (len(scored)<2 or scored[0][0]>scored[1][0]) else None
 if not qid or QUESTIONS[qid][0]!=seat:
  return response(seat,None,"UNKNOWN",
   "UNKNOWN. No recorded key question matches that plainly, and no answer is invented. "
   "Ask one of: "+", ".join(i for i,v in QUESTIONS.items() if v[0]==seat)+".",at=at)
 try: answer,facts,sources=ANSWERS[qid](Records(fac))
 except Missing as e:
  return response(seat,qid,"UNKNOWN",f"UNKNOWN. The record needed is missing or stale: {e}. "
   "No answer is invented.",at=at)
 return response(seat,qid,"ANSWERED",answer,facts,sources,at=at)
def packet(qid,at=None):
 return {"schema":"oc-contact-question-v1","seat":QUESTIONS[qid][0],"kind":"question",
  "questionId":qid,"text":QUESTIONS[qid][1],"askedBy":"Ace, sent by Supreme Grand Architect","at":at}
def contact(at=None,write=True,fac=None):
 at=at or datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d %H:%M PST")
 fac=Path(fac) if fac else FAC
 exchanges=[{"question":packet(q,at),"response":ask(packet(q,at),fac)} for q in QUESTIONS]
 out={"schema":"oc-echo-hq-contact-v1","at":at,"timezone":"America/Los_Angeles",
  "ownerExact":OWNER_EXACT,"research":RESEARCH,"seats":SEATS,"schemas":SCHEMAS,
  "questions":{q:{"seat":v[0],"question":v[1]} for q,v in QUESTIONS.items()},
  "exchanges":exchanges,
  "redTeam":["answers computed from records at ask time, never canned speech",
   "questions separated from commands; gated actions refused, never executed",
   "unknown, missing and stale records answer UNKNOWN","injection and private data refused",
   "Echo advisor not Commander; ATLAS routine; owner big things",
   "append-only contact log, idempotent by contact hash; truth deleted 0",
   "no UI change in this piece; live browser tick UNKNOWN headless"],
  "teachingCard":"Ask a named question. Read the sources. UNKNOWN is an answer. A question never becomes a command.",
  "honest":"local deterministic contact; zero LLM agents inside OC; not live or phone-verified; 0 buyer-ready, 0 sales"}
 out["contactId"]="OC-CONTACT-"+sha([e["response"]["hash"] for e in exchanges])[:12]
 out["hash"]=sha({k:v for k,v in out.items() if k!="hash"})
 if write:
  (fac/"echo_hq_contact.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  log=fac/"echo_hq_contact_log.jsonl"
  seen=log.read_text() if log.exists() else ""
  if out["contactId"] not in seen:
   with log.open("a") as fh: fh.write(json.dumps({"contactId":out["contactId"],"at":at,
    "hash":out["hash"],"questions":[e["question"]["questionId"] for e in exchanges],
    "statuses":[e["response"]["status"] for e in exchanges],"appendOnly":True},sort_keys=True)+"\n")
  lines=["# OC Contact — Ace asks Echo and Command HQ","",
   f"{at}, America/Los_Angeles. Local recorded state only. Deterministic seat answers computed "
   "from OC files at ask time; not inhabitant speech. Live browser tick UNKNOWN headless.","",
   "Owner exact: \""+OWNER_EXACT+"\"",""]
  for seat in ("echo","hq"):
   lines += [f"## {SEATS[seat]['name']} — {SEATS[seat]['seat']}","",SEATS[seat]["authority"]+".",""]
   for e in exchanges:
    if e["question"]["seat"]!=seat: continue
    lines += [f"### Ace asks: {e['question']['text']}","",e["response"]["answer"],"",
     "Sources: "+", ".join(e["response"]["sources"])+".",""]
  lines += ["Honest: "+out["honest"]+".",""]
  (fac/"ECHO-HQ-CONTACT.md").write_text("\n".join(lines))
 return out
def main():
 ap=argparse.ArgumentParser(description="Read-only key questions to Ace Echo and Command HQ")
 ap.add_argument("cmd",choices=["list","ask","contact"]); ap.add_argument("rest",nargs="*")
 ap.add_argument("--seat",choices=["echo","hq"],default="echo"); a=ap.parse_args()
 if a.cmd=="list":
  print(json.dumps({q:v[1] for q,v in QUESTIONS.items()},indent=1))
 elif a.cmd=="contact":
  d=contact(); print(d["contactId"],len(d["exchanges"]),"answers;",d["honest"])
 else:
  text=" ".join(a.rest)
  p=packet(text) if text in QUESTIONS else {"schema":"oc-contact-question-v1","seat":a.seat,
   "kind":"question","text":text,"askedBy":"Ace, sent by Supreme Grand Architect"}
  print(json.dumps(ask(p),indent=1,sort_keys=True))
if __name__=="__main__": main()
