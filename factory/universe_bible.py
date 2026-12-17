#!/usr/bin/env python3
"""OC Universe Bible + worker packets. Dec 16, 2026 11:07 AM PST.

Central feature merged into Master Orchestrator/Teacher, VERA/MARLO,
Organizers, libraries and registry. Deterministic packets only: no large
model spins up live smaller models or a server here; model dock is a seam.

Red-team: a Bible a worker can rewrite is drift with a cover. Canon comes
from recorded OC state only, each job gets a locked slice by exact ID,
universe_delta is proposed and owner-gated, private data never enters a
slice, maker never checks own work, modular drafts are not SKUs for sale.
Schema/format failure bounces once with the exact error, then quarantine;
that is the boundary gate. VERA drafting quality keeps its separate
3-strike MARLO escalation for content that passes schema.
"""
import copy,csv,hashlib,io,json,re,sys
from pathlib import Path
FAC=Path(__file__).resolve().parent; OUT=FAC/"universe_bible.json"
RESEARCH={"checked":"2026-12-16 11:07 PST","timezone":"America/Los_Angeles","sources":[
 {"name":"Structured Output Validation in Multi-Agent Workflows","date":"2026-06-21",
  "url":"https://zylos.ai/research/2026-06-21-structured-output-validation-multi-agent-workflows/",
  "ingredient":"schemas enforced at handoffs, semantic checks, lineage, circuit breakers"},
 {"name":"Orchestrating Autonomous Research Agents with Structured Output Schemas","date":"updated 34 days before check",
  "url":"https://systemaiblueprint.com/orchestrating-autonomous-research-agents-with-structured-output-schemas/",
  "ingredient":"supervisor typed tasks, narrow workers, structured aggregation"},
 {"name":"Building an Autonomous Software Factory","date":"2026-06-07",
  "url":"https://www.elegantsoftwaresolutions.com/blog/autonomous-software-factory-orchestrator-worker-pipeline",
  "ingredient":"least privilege, typed retry, approval in infrastructure, escalate not loop"}],
 "rule":"ingredients for our own OC recipe, not copying"}
ROLES={"lore_writer","asset_spec","template_builder","qa_critic"}
FORMATS={"markdown","json","csv","svg_spec"}
PRIVATE=re.compile(r"(password|api[_ -]?key|secret|token)\s*[:=]|\b\d{3}[- ]\d{3}[- ]\d{4}\b|[\w.+-]+@[\w-]+\.[\w.]+",re.I)
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def state(): return json.loads((FAC/"state.json").read_text())
def canon(s=None):
 s=s or state(); facts={}
 facts["canon:oc"]={"id":"canon:oc","kind":"universe","text":"Orbital Command: living simulation, real digital-product factory, agent swarm, dashboard and content engine on one recorded truth; not a video game."}
 facts["canon:gates"]={"id":"canon:gates","kind":"rule","text":"Audit 80+ and CLEAR guardrail before storefront; sale needs rights CLEAR, human rehearsal and owner tap. Drafts capped 79."}
 facts["canon:information"]={"id":"canon:information","kind":"rule","text":"Information is cargo in packets, never destroyed; rerouted and reworked. This is how ideas flow around."}
 facts["canon:dropworld"]={"id":"canon:dropworld","kind":"planet","text":"Dropworld is sealed."}
 facts["canon:checker"]={"id":"canon:checker","kind":"rule","text":"Maker and contributors never check their own work; VERA grades PASS or FAIL without rewriting."}
 facts["canon:ingredients"]={"id":"canon:ingredients","kind":"rule","text":"Outside material is ingredients for our own recipe, never copying."}
 facts["canon:truth"]={"id":"canon:truth","kind":"rule","text":"Missing state is UNKNOWN. Confidence never becomes truth."}
 facts["canon:product-remix"]={"id":"canon:product-remix","kind":"method","text":"Product-Remix Drill, standing method: Ace makes a seed product with cheat sheet and recipe, each active planet remixes the process in its domain from a locked canon slice, and the product comes out of the OC factory code with checker, VERA, drills, hashes and gates. Ace authors templates in code; deterministic factory code replicates. No desk copies, no live smaller models claimed."}
 facts["canon:production-manifest"]={"id":"canon:production-manifest","kind":"method","text":"Ace himself is Master Swarm Orchestrator, not the inhabitants or ATLAS: Ace breaks a request into a strict JSON production manifest (style guide, canon slice, gates, CONTENT/FORMULA/VISUAL/CODE_PACKAGER/QA_INSPECTOR tasks with dependencies, schemas and QA criteria) and does not write the final product in that role; named OC seats and deterministic factory code execute, VERA is QA, schema failure bounces once then quarantine."}
 facts["canon:material-supply"]={"id":"canon:material-supply","kind":"method","text":"They need material: Robot web-ingest and Ace feeder titles/URLs, canon, locals shelves and libraries, R&D scrap in sandbox taint, drills failures and lessons, and owner orders go through the 32 Organizers who clean dedupe taint and compress packets, Echo check, VERA grade, librarians index pointers, then Ace manifests and planet jobs. Web summaries are not copied; untrusted taint travels."}
 facts["canon:job-trees"]={"id":"canon:job-trees","kind":"method","text":"Small temporary job trees on the planets with the natives, inside the rotating dynamic Orbital Command network. Fixed tracks, moving planets around the central; cycle and distance mean something; trees brush, both planets decide, healthy detach, knowledge kept, smaller local trees, return. HQ pipeline and cluster network do not break from distance."}
 facts["canon:ingredient-specs"]={"id":"canon:ingredient-specs","kind":"method","text":"248 detailed ingredient specs, minimum 15 per active planet, with taint, construct, assembly, filing, packaging and handoff. Gated validation on five planets; eleven keep rerouting room."}
 facts["canon:cascade-update"]={"id":"canon:cascade-update","kind":"rule","text":"Cascade rule: every addition updates system and index, history characters and lore, agents and natives, feed, filter, Bible, libraries, audit, registry, tests and docs. If an update would crush, remove or contradict something else, stop that part and tell the owner."}
 facts["canon:print-forge-preflight"]={"id":"canon:print-forge-preflight","kind":"method","text":"Print Forge preflight only: deterministic work order and parametric OpenSCAD, static gates. No compiler, STL, slicer, render, printer, filament or test print claimed."}
 facts["canon:orbital-cycle-learning"]={"id":"canon:orbital-cycle-learning","kind":"method","text":"The orbit itself means something: Headquarters in the middle, planets in their own fixed circles, bounded programs orbiting planets. The system knows phase, period and recurrence, so it can learn faster and predict better. Prediction schedules preparation only; both planets decide; display bridge needs owner tap."}
 facts["canon:echo-hq-contact"]={"id":"canon:echo-hq-contact","kind":"method","text":"Ace asks Ace Echo and Command HQ named read-only key system questions; deterministic seat answers come from recorded files with sources, ACK and hash. Echo advises, never commands. A question never becomes a command; UNKNOWN is an answer."}
 facts["canon:super-seed-operator"]={"id":"canon:super-seed-operator","kind":"method","text":"In the Super Seed Shell the Supreme Grand Architect is placed in the world with a special option operator screen: cycle, who is here, Echo and HQ questions, and giving knowledge, simulation Orbitals or recorded files with receipts. Honest gates stay; phone test owed."}
 facts["canon:agent-promotion"]={"id":"canon:agent-promotion","kind":"method","text":"The named identities keep their name, home, job, bonds, lore and history. Promotion is added beside identity: one larger shared local model in rotation, a Dreamer facet in the Controlled Divergence sandbox, doubled memory caps and typed tools into the systems they were supposed to use anyway. Ace is not the runtime; deterministic OC and the owner gates decide. Dropworld sealed; drones never brain or Spark."}
 facts["canon:native_worker_upgrade"]={"id":"canon:native_worker_upgrade","kind":"method","text":"Natives are helped deterministically first: exact material, summary cards and ready branches; a model turn is earned only for an unclear blocker or real legal choice. Crews are hands, Hearts decide timing with both planets, regular drones never get a brain."}
 facts["canon:system_integration"]={"id":"canon:system_integration","kind":"method","text":"No one agent has the answer. HQ orders, assigned agents choose how, each grabs a puzzle piece and passes it along. Know of each other by capability; really know each other through shared work. Loops resolve to judgment by rotating duty. This Bible is not finished yet."}
 facts["canon:observability"]={"id":"canon:observability","kind":"method","text":"Every order can be traced as a family tree of recorded pieces. Only HQ has the system-wide heartbeat. Echo inspects records and advises, never commands. Loops resolve to judgment; cargo is preserved."}
 facts["canon:planet-topics"]={"id":"canon:planet-topics","kind":"method","text":"Every active planet has ten filed locals topics, 160 total, all recorded material: the recorded web topics kept word for word, the rest filed from recorded ingredient specs with ID, hash, taint and rights. Dropworld sealed, none. Blocked planets stay blocked; pointers are ingredients, not verified knowledge."}
 for p,w in s["planetWork"].items():
  facts[f"planet:{p}"]={"id":f"planet:{p}","kind":"planet",
   "text":str(w.get("namedJob") or w.get("job") or w.get("work") or w.get("role") or f"{p} recorded planet work")[:240],
   "status":w.get("status","recorded")}
 for d in s["warehouse"][:8]:
  facts[f"draft:{d['sku']}"]={"id":f"draft:{d['sku']}","kind":"draft",
   "text":f"{d['title']} on {d['planet']}, maker {d['maker']}, checker {d['checker']}, capped {d['score_capped']}, rights {d['rights']}, rehearsal {d['humanRehearsal']}."}
 return {"name":"Orbital Command","premise":facts["canon:oc"]["text"],
  "visualTone":{"palette":"recorded planet color; color says who and how hard, shape says what and how it connects",
   "mood":"plain, speakable, proof over motion","forbidden":["video-game framing","invented sales","private data","new major factions or timelines without owner tap"]},
  "audienceFormats":["guides","checklists","templates","schemas","cards","trackers","asset specs"],
  "facts":facts,"source":"factory/state.json recorded truth","run":s["runs"]}
def slice_canon(bible,ids):
 missing=[i for i in ids if i not in bible["facts"]]
 if missing: raise ValueError(f"unknown canon IDs: {missing}")
 out=[copy.deepcopy(bible["facts"][i]) for i in ids]
 if PRIVATE.search(json.dumps(out)): raise ValueError("private data refused in canon slice")
 return out
def job(n,role,ptype,ids,fmt,maker):
 return {"job_id":f"UB-{n:03d}","role":role,"product_type":ptype,"inputs_needed":ids,
  "deliverable_format":fmt,"maker":maker,"checker":"VERA Threshold",
  "acceptance_checks":["schema exact, no extra fields","only locked canon IDs cited; missing is [OPEN_SLOT]",
   "product first, exactly 3 Canon Hooks lines, cap 79 rights UNKNOWN"]}
def batch(bible=None):
 b=bible or canon(); d=list(b["facts"])[-1]
 jobs=[job(1,"lore_writer","planet dossier",["canon:oc","planet:command","canon:information"],"markdown","QUILL"),
  job(2,"template_builder","handoff tracker",["canon:gates",d],"csv","SCRIBE-1"),
  job(3,"asset_spec","planet card spec",["planet:assay","canon:oc"],"svg_spec","BRAM"),
  job(4,"qa_critic","continuity checklist",["canon:gates","canon:dropworld"],"json","Echo")]
 return {"schema":"oc-universe-bible-batch-v1","batch_id":"UB-BATCH-001",
  "universe_delta":{"status":"PROPOSED_OWNER_GATE","added":[],"note":"minimal; nothing overwrites recorded canon"},
  "worker_jobs":jobs,
  "cross_links":[{"from":"UB-001","to":"UB-002","why":"dossier names the tracker gate"},
   {"from":"UB-003","to":"UB-001","why":"same recorded color/shape language"},
   {"from":"UB-004","to":"UB-001","why":"continuity critic checks all three drafts"}],
  "bundle":{"status":"DRAFT_MODULES_ONLY","note":"modular drafts compound; no SKU, price, listing or sale claim"}}
def validate_batch(x,bible):
 errs=[]
 if set(x)!={"schema","batch_id","universe_delta","worker_jobs","cross_links","bundle"}: errs.append("batch fields exact")
 if not 3<=len(x.get("worker_jobs",[]))<=8: errs.append("worker_jobs must be 3-8")
 for j in x.get("worker_jobs",[]):
  if j["role"] not in ROLES: errs.append(j["job_id"]+" role")
  if j["deliverable_format"] not in FORMATS: errs.append(j["job_id"]+" format")
  if len(j["acceptance_checks"])!=3: errs.append(j["job_id"]+" needs 3 checks")
  try: slice_canon(bible,j["inputs_needed"])
  except Exception as e: errs.append(j["job_id"]+" "+str(e))
 if x["universe_delta"]["status"]!="PROPOSED_OWNER_GATE": errs.append("delta owner-gated")
 return errs
def worker_packet(j,bible):
 return {"job":j,"locked_canon_slice":slice_canon(bible,j["inputs_needed"]),
  "rules":["one product only","no new major factions, timelines or contradictions",
   "missing detail is [OPEN_SLOT]","finished draft first, then 3-line Canon Hooks"],
  "modelSeam":"deterministic packet; no live smaller model spun up"}
def deterministic_worker(p,flaw=None):
 j=p["job"]; ids=j["inputs_needed"]; facts=" ".join(f["text"] for f in p["locked_canon_slice"])
 if j["deliverable_format"]=="csv":
  buf=io.StringIO(); w=csv.writer(buf); w.writerow(["job","canon","status","missing"])
  w.writerow([j["job_id"],";".join(ids),"draft capped 79","[OPEN_SLOT] human rehearsal"]); product=buf.getvalue()
 elif j["deliverable_format"]=="json":
  product=json.dumps({"job":j["job_id"],"checks":j["acceptance_checks"],"missing":"[OPEN_SLOT] rights"},sort_keys=True)
 elif j["deliverable_format"]=="svg_spec":
  product=f"SVG SPEC {j['job_id']}: recorded planet card, text from {', '.join(ids)}. [OPEN_SLOT] final artwork."
 else: product=f"# {j['product_type']}\n\n{facts}\n\nMissing: [OPEN_SLOT] human rehearsal."
 out={"job_id":j["job_id"],"maker":j["maker"],"product":product,"canon_ids":ids,
  "canon_hooks":[f"Hook: {ids[0]}",f"Hook: {ids[-1]}","Hook: cap 79, rights UNKNOWN, owner gate"],
  "status":"DRAFT","scoreCapped":79,"rights":"UNKNOWN","humanRehearsal":"not done"}
 if flaw=="extra": out["invented_faction"]="drill only"
 if flaw=="hooks": out["canon_hooks"]=out["canon_hooks"][:2]
 return out
FIELDS={"job_id","maker","product","canon_ids","canon_hooks","status","scoreCapped","rights","humanRehearsal"}
def boundary(out,j):
 errs=[]
 if set(out)!=FIELDS: errs.append(f"schema fields exact: extra={sorted(set(out)-FIELDS)} missing={sorted(FIELDS-set(out))}")
 if out.get("canon_ids")!=j["inputs_needed"]: errs.append("canon_ids must equal locked slice")
 if len(out.get("canon_hooks",[]))!=3: errs.append("Canon Hooks must be exactly 3 lines")
 if out.get("maker")==j["checker"]: errs.append("maker never checks own work")
 if out.get("scoreCapped")!=79 or out.get("rights")!="UNKNOWN": errs.append("cap/rights gate")
 if PRIVATE.search(json.dumps(out)): errs.append("private data refused")
 return errs
def run_batch():
 b=canon(); x=batch(b); assert not validate_batch(x,b)
 results=[]; quarantine=[]
 for j in x["worker_jobs"]:
  p=worker_packet(j,b)
  # labelled drills: UB-002 fails once then fixes; UB-003 fails twice
  flaw="hooks" if j["job_id"]=="UB-002" else "extra" if j["job_id"]=="UB-003" else None
  out=deterministic_worker(p,flaw); errs=boundary(out,j); bounces=[]
  if errs:
   bounces.append({"attempt":1,"exactError":errs,"action":"bounce back once"})
   out=deterministic_worker(p,"extra" if j["job_id"]=="UB-003" else None); errs=boundary(out,j)
  if errs:
   quarantine.append({"job_id":j["job_id"],"exactError":errs,"bounces":bounces,"truthDeleted":0}); continue
  results.append({**out,"checker":j["checker"],"continuity":"Echo critic separate from creation: PASS schema/canon",
   "vera":"content quality separate: 3 strikes to MARLO","bounces":bounces,"hash":sha(out)})
 return {"bible":{k:v for k,v in b.items() if k!="facts"},"canonFactCount":len(b["facts"]),
  "batch":x,"packets":[worker_packet(j,b) for j in x["worker_jobs"]],
  "results":results,"quarantine":quarantine}
def build(write=True):
 r=run_batch(); s=state()
 out={"schema":"oc-universe-bible-v1","at":"2026-12-16 11:07 PST","research":RESEARCH,
  "centralFeature":"Master Orchestrator/Teacher + VERA/MARLO + Organizers/libraries/registry; no parallel universe system",
  "redTeam":["OC is a real factory, not only fiction","no live model spin-up/server claimed",
   "canon recorded only; delta proposed","schema bounce once then quarantine vs VERA 3-strike content",
   "modular drafts never sold as SKUs","private slice refused","maker never checks own"],
  "proof":r,"counts":{"jobs":4,"passed":len(r["results"]),"quarantined":len(r["quarantine"]),
   "bounced":sum(bool(x["bounces"]) for x in r["results"])+len(r["quarantine"])},
  "factory":{"run":s["runs"],"drafts":len(s["warehouse"]),"scoreCapped":79,"rights":"UNKNOWN",
   "humanRehearsal":"not done","buyerReady":0,"sales":0,"dollars":0},
  "honest":"deterministic packets and model seam locally; no live smaller AIs, server, SKU, price or sale; 0 buyer-ready",
  "nextProof":"one approved model-dock worker on one locked packet, same boundary, then human rehearsal"}
 if write:
  OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  # UNIVERSE-BIBLE.md is written only by universe_bible_book.py (full book)
 return out
if __name__=="__main__":
 d=build(); print(d["counts"],d["honest"])
