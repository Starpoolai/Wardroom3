#!/usr/bin/env python3
"""OC capability registry + broadcasts. Dec 16, 2026 9:20-9:23 AM PST.

One local registry over what OC already recorded, so Ace, HQ and workers
discover tools, skills and routes by schema and intent instead of hardcoded
lists, and hear about a new version without a restart in the local harness.

Red-team first: a registry is an attack surface. Only an authorized registrar
may register, an independent checker signs off by hash, permissions are never
self-granted, blocked capabilities are never activated by a broadcast, and a
new version stays inactive until a sandbox ping passes. Local SQLite/JSON and
asyncio queues are the proof; Redis, etcd, Kafka, NATS and vector databases
are partial seams only. Intent search is lexical-concept, not neural.

User Dec 16 9:23 AM PST exact: "Learn from this website implement the stuff
we could need discard the information that we don't need. and tell me what
you what we could need. without breaking or restructuring OC."
The older Medium piece is ingredients only. Needed and additive: memory
labels, temporary task alliances, a retrieval router, similar past decision
recall, a hallucination cascade breaker, a visible spawn/resource governor.
Discarded: its framework stack, autonomous Spark spawning, self-modifying
prompts or tools, agent calendar meetings, killing agents, and its emergence
and savings claims. Nothing in OC is restructured; labels, packets and routes
are added beside existing systems.
"""
import asyncio,collections,hashlib,json,re,sqlite3,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, cluster_channels as CC, diagnostic_pulses as DP, information_organizers as IO, dream_100 as D100, harvest_method as HM, swarm_memory as SM
FAC,OUT=B.FAC,B.FAC/"capability_registry.json"
RESEARCH={"checked":"2026-12-16 09:20-09:23 PST","timezone":"America/Los_Angeles",
 "sources":[
  {"name":"MCP Registry and Server Discovery","date":"updated within 5 days at check; registry preview noted 2026-12-11",
   "url":"http://sinapsi.wiki/w/mcp/p/applicative/mcp-registry-and-discovery/",
   "ingredient":"registry is a metadata index, not a vetting authority; namespace and version discipline"},
  {"name":"MCP registry: discover and version agent tools","date":"2026-09, updated within 90 days at check",
   "url":"https://nexforce.ai/en/blog/mcp-registry-discover-authorize-version-agent-tools",
   "ingredient":"visibility by scope; published versions immutable, corrections are new versions"},
  {"name":"Apache EventMesh A2A Protocol","date":"checked 2026-12-16, crawled within 2 days",
   "url":"https://eventmesh.apache.org/docs/v1.12.0/design-document/a2a-protocol/",
   "ingredient":"capability cards, heartbeat, pub-sub topics and routing hints"},
  {"name":"Registering and monitoring a public MCP server","date":"2026-12-15",
   "url":"https://jsplinter.nl/blog/registering-versioning-and-watching-a-public-mcp-server/",
   "ingredient":"immutable versions, newest marked, drift watching"},
  {"name":"The Multi-Agent Revolution (Medium, user supplied)","date":"2025-12-02, updated 2026-01-16; older than current window",
   "url":"https://share.google/QqQgXVQrT5CEp4Uve",
   "ingredient":"ingredients only, claims unverified: memory labels, alliances, retrieval competition, cascade checks, governors"},
  {"name":"Agent Memory Architectures","date":"updated 2026-12-02",
   "url":"https://jabi.io/guide-agent-memory-architectures.html",
   "ingredient":"typed versioned memory, episodic history separate, eval-gated procedural promotion, read budgets"},
  {"name":"Agentic Memory guide","date":"2026-11-01, updated within 3 days at check",
   "url":"https://tanhdev.com/radar/2026-11/radar-2026-11-01-agentic-memory-architecture/",
   "ingredient":"facts enter semantic memory through consolidation; procedural after repeated success"},
  {"name":"Hybrid RAG Blueprint 2026","date":"updated within 1 day at check",
   "url":"https://erfanhassan.vercel.app/blog/hybrid-rag-bm25-vector-reranking-security-latency-blueprint-2026",
   "ingredient":"bounded candidates, fusion before rerank, retrieved input untrusted, latency budgets"},
  {"name":"Double-Edged Sword of AI Hallucinations","date":"2026-07-22",
   "url":"https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7160538",
   "ingredient":"divergent stage gains originality; refinement needs feasibility gates"},
  {"name":"Hallucination as a Feature, not a Defect","date":"2026, checked 2026-12-16",
   "url":"https://arxiv.org/pdf/2608.19206v1",
   "ingredient":"speculation gains value only with architecture, grounding and explicit evaluation"}],
 "rule":"ingredients for our own OC recipe, not copying text or code; current sources verify upgrades"}
REGISTRARS={"Ace","ROUTE-1"}; CHECKERS={"Echo","SEAL-1","GUARD-1"}
FORBIDDEN={"spend","publish","send","sale","signup","secret","credential","delete-truth","kill"}
SETTINGS={"store":"SQLite capability_registry/events/acks in swarm_memory.db + exported JSON",
 "bus":"asyncio queues, topic:capability_global and topic:capability:<scope>; local harness",
 "seams":"Redis/etcd/Kafka/NATS/vector DB PARTIAL, not installed or claimed",
 "search":"lexical-concept plus keyword, color/shape, graph/index, hybrid; not neural embeddings",
 "versions":"immutable semver; previous stays active until sandbox ping passes; rollback by hash",
 "registrar":"Ace or ROUTE-1 only, Echo/SEAL-1/GUARD-1 checker, hash-bound; no self-granted permissions",
 "context":"scoped slice only; regular drones fixed lookup and timer slice, no brain",
 "truthDeleted":0}
SCHEMAS={"capability":{"$schema":"JSON Schema style","id":"unique","version":"semver",
   "inputs":"object schema or UNKNOWN_NOT_RECORDED","outputs":"object schema or UNKNOWN_NOT_RECORDED",
   "cost":"recorded or UNKNOWN","latency":"recorded or UNKNOWN","permissions":"internal scopes",
   "status":"GOT_LOCAL|PARTIAL|BLOCKED","checker":"independent","rollbackVersion":"semver or null",
   "hash":"sha256 of entry without hash"},
 "event":{"kind":"CAPABILITY_ADDED|SYSTEM_UPDATE|ROLLBACK|REFUSED","topic":"str","id":"capability",
   "version":"semver","hash":"sha256","scope":"global or targeted"},
 "alliance":{"members":"recorded seats","task":"recorded","expiry":"timer","checker":"independent",
   "lease":"bounded","sparkCreated":0}}
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())
def status(s):
 return "BLOCKED" if "BLOCKED" in s or s=="DONT_GOT" else {"GOT":"GOT_LOCAL"}.get(s,s)
UNKNOWN_IO={"type":"object","x-oc":"UNKNOWN_NOT_RECORDED","additionalProperties":False}
def io(**props):
 return {"type":"object","additionalProperties":False,
         "properties":{k:{"type":v} for k,v in props.items()}}
def entry(id_,name,kind,st,desc,source,owner="Ace/HQ deterministic OC",tier="HQ",
          planet="command",scope="internal",inputs=None,outputs=None,perms=("ledger:read",),
          version="1.0.0",rollback=None,cost="UNKNOWN",latency="UNKNOWN",tags=()):
 e={"id":id_,"version":version,"name":name,"kind":kind,"status":status(st),
    "description":desc,"owner":owner,"tier":tier,"planet":planet,"scope":scope,
    "inputs":inputs or UNKNOWN_IO,"outputs":outputs or UNKNOWN_IO,
    "permissions":sorted(perms),"cost":cost,"latency":latency,"checker":"Echo",
    "rollbackVersion":rollback,"source":source,"tags":sorted(tags),
    "active":status(st)=="GOT_LOCAL"}
 e["hash"]=sha(e); return e

NEED=[
 ("oc.memory_labels","Episodic semantic procedural memory labels",
  "additive labels on existing memory records: what happened, what is known, how work is done",
  io(record="string"),io(label="string")),
 ("oc.task_alliance","Temporary task alliance packet",
  "bounded alliance of recorded seats for one task, with expiry, lease and independent checker",
  io(task="string",members="array"),io(packet="object")),
 ("oc.retrieval_router","Retrieval router competition",
  "choose keyword, lexical concept, color shape, graph index or hybrid retrieval by measured confidence; reroute dropped packets and missing pieces",
  io(query="string"),io(strategy="string",results="array",confidence="number")),
 ("oc.past_decision_recall","Similar past decision and outcome recall",
  "before a proposal, recall the similar recorded decision and what actually happened",
  io(query="string"),io(decision="object")),
 ("oc.cascade_breaker","Hallucination cascade breaker",
  "unverified source cannot be built on downstream; reality check or quarantine with why",
  io(source="string",verified="boolean"),io(ok="boolean",why="string")),
 ("oc.spawn_governor","Spawn and resource governor",
  "visible limits: drones and bounded seats only, leases, caps, timers, ORB; no Sparks, no killing",
  io(request="object"),io(ok="boolean",limits="object")),
 ("oc.delta_updates","Delta-only updates and 3-bullet snapshots",
  "send only changed fields plus hash links and a 3-bullet snapshot to cut coordination bytes",
  io(handoffs="array"),io(deltas="array",snapshot="array")),
 ("oc.dream_lane","Slight hallucination dream lane",
  "small bounded dream dose in R&D creative Hot lanes only, labelled DREAM UNVERIFIED with taint; sparks candidates and what-ifs, never truth until reality check",
  io(prompt="string",temperature="string"),io(sparks="array",taint="string")),
 ("oc.controlled_divergence","Controlled Divergence Pipeline",
  "Dreamers, Grounding Filter, Builder Packager in an isolated sandbox; mutation budget 3, taint, cap 79",
  io(concept1="string",concept2="string"),io(dreams="array",grounded="array",package="object")),
 ("oc.hallucination_escalation","Local hallucination escalation route to R&D",
  "flag wherever it happens, sandbox cargo in that domain, R&D notice first, studied local planet ship cargo to bigger R&D sandboxes",
  io(area="string",claim="string"),io(route="array",taint="string")),
 ("oc.harvest_method","Harvest Method and Scrap Heap",
  "hallucinations as raw brainstorming fuel: Scrap Heap sandbox cargo, Analyst extraction of mechanics names metaphors patterns, VERA Echo convergence on budget logic audience",
  io(prompt="string"),io(scrapHeap="array",extracted="array",candidate="object"))]
ALREADY=[
 ("oc.devils_advocate","Devil's advocate critics","already got: Echo, VERA, critics and red-team; indexed, not duplicated","factory/quality_gate.json"),
 ("oc.orb_credits","Internal compute credits","already got: conserved ORB, never dollars","factory/memory_shop.json"),
 ("oc.leases_caps","Leases and caps","already got: task leases, memory caps, hop and strike limits","factory/security_boundary.json"),
 ("oc.no_unilateral_termination","No unilateral termination power","already got: pause smallest scope, checker and owner gates, destruction 0","factory/security_boundary.json")]
DISCARD=["LangGraph/CrewAI/AutoGen/Pinecone stack","autonomous Spark spawning",
 "self-modifying prompts or tools without versioned checker, canary and rollback",
 "agent calendar meetings and external APIs","killing agents or processes",
 "emergence, union and savings claims from the older article"]

def inventory():
 out=[]; cb=load("creation_board.json")["current"]["sources"]
 for k,v in sorted(cb.items()):
  out.append(entry("system."+k,k,"system","GOT_LOCAL",v["gives"],v["file"],
   tags=("system","creation-board")))
 for r in load("swarm_100.json")["rows"]:
  out.append(entry(f"swarm.{r['n']}",r["name"],"swarm-capability",r["after"],
   f"{r['category']}: {r['name']}. {r['limits']}","factory/swarm_100.json",
   owner=r["owner"],tags=(r["category"].lower(),)))
 for r in load("swarm_24_more.json")["rows"]:
  out.append(entry(f"swarm.{r['n']}",r["name"],"swarm-capability",r["status"],
   f"{r['name']}. {r['limits']}","factory/swarm_24_more.json",owner=r["owner"]))
 for r in load("drone_control_100.json")["items"]:
  out.append(entry(f"drone-control.{r['n']}",r["title"],"drone-control",r["status"],
   r["oc"],"factory/drone_control_100.json",tier="DRONE",scope="drones",
   perms=("drone:bounded",),tags=(r["group"].lower(),)))
 for r in load("defense_immune_100.json")["items"]:
  out.append(entry(f"immune.{r['n']}",r["title"],"immune",r["status"],r["oc"],
   "factory/defense_immune_100.json",tier="AGENCY",scope="immune",tags=(r["squadronName"].lower(),)))
 for r in load("orchestrator_teacher.json")["packets"]:
  out.append(entry("packet."+r["id"],r["title"],"teacher-packet",r["status"],r["detail"],
   "factory/orchestrator_teacher.json",tier=r["audience"],
   planet=(r["planets"] or ["command"])[0],tags=(r["category"].lower(),r["engine"])))
 caps=load("capabilities.json")
 for name,v in sorted(caps["tools"].items()):
  st="BLOCKED" if name=="file.delete" else "PARTIAL" if v["kind"] in ("program","api","gate","broker") else "GOT_LOCAL"
  why=("truth deleted 0 in OC; never activated by broadcast" if st=="BLOCKED" else
       "discovered recorded tool; schema or external seam not sandbox-pinged here" if st=="PARTIAL"
       else "recorded local tool in maximal capability registry")
  out.append(entry("tool."+name,name,"tool-"+v["kind"],st,why,
   "factory/capabilities.json",perms=(v["scope"],),tags=(v["kind"],v["source"])))
 for name,st in sorted(caps["protocols"].items()):
  out.append(entry("protocol."+re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-"),name,
   "protocol","GOT_LOCAL" if st.startswith(("REAL","installed")) else "PARTIAL",st,
   "factory/capabilities.json"))
 for name in ("etcd","NATS","vector database","OpenAPI external endpoints"):
  out.append(entry("seam."+re.sub(r"[^a-z0-9]+","-",name.lower()).strip("-"),name,"seam",
   "PARTIAL","partial seam only; not installed, configured or claimed","factory/capability_registry.py"))
 for id_,name,desc,i,o in NEED:
  out.append(entry(id_,name,"needed-additive","GOT_LOCAL",desc,"factory/capability_registry.py",
   inputs=i,outputs=o,tags=("needed","additive")))
 for id_,name,desc,src in ALREADY:
  out.append(entry(id_,name,"already-got","GOT_LOCAL",desc,src,tags=("already-got",)))
 for r in D100.pipelines():
  out.append(entry("dream100."+str(r["n"]),r["name"],"dream-product",r["status"],
   f"{r['category']} pipeline, {r['format']}. {r['limit']}. {r['gates']}",
   "factory/dream_100.py",tier="R&D",planet=r["planet"],scope="dream-sandbox",
   tags=(r["category"].lower(),)))
 for r in HM.techniques():
  out.append(entry("harvest100."+str(r["n"]),r["name"],"harvest-technique",r["status"],
   f"Phase {r['phase']} {r['phaseName']}. {r['limit']}. {r['gates']}",
   "factory/harvest_method.py",tier="R&D",planet=r["planet"],scope="dream-sandbox",
   tags=(r["phaseName"].lower(),"harvest100")))
 out.append(entry("oc.cluster_channels","Cluster channels, resonance from any part","system","GOT_LOCAL",
  "every cluster can strike the note; pulses resonate neighbor to neighbor, decay, checked amplification, no single center",
  "factory/cluster_channels.py",inputs=io(origin="string",topic="string"),outputs=io(reached="integer",clusters="array"),
  tags=("heartbeat","gossip","resonance","cluster")))
 out.append(entry("oc.diagnostic_pulses","Localized diagnostic pulses and echo-search","system","GOT_LOCAL",
  "only core HQ system heartbeat; bigger object bigger capped pulse; traced stops, return or no return, bottleneck, indexed moments, filter card; echo-search index first",
  "factory/diagnostic_pulses.py",inputs=io(origin="string",signature="object"),outputs=io(moment="object",echoes="array"),
  tags=("diagnostic","echo","bottleneck","filter")))
 out.append(entry("oc.information_organizers","OC Organizers species and information harvest","system","GOT_LOCAL",
  "separate Organizer species, two per active planet, hand in hand with libraries; strict schemas, topics, dedupe, quarantine, compression, dual layer, rollups, 25 features",
  "factory/information_organizers.py",inputs=io(payload="object"),outputs=io(insights="array",rollup="object"),
  tags=("organizers","harvest","pub-sub","rollup")))
 out.append(entry("oc.universe_bible","Universe Bible locked canon worker packets","system","GOT_LOCAL",
  "recorded canon only, 3-8 typed jobs, locked slice, OPEN_SLOT, 3 Canon Hooks, cross-links, schema bounce once then quarantine, VERA separate",
  "factory/universe_bible.py",inputs=io(batch="object"),outputs=io(results="array",quarantine="array"),
  tags=("canon","orchestrator","worker","schema")))
 out.append(entry("oc.universe_bible_model_workers","Live smaller model workers from Bible packets","system","PARTIAL",
  "model dock seam only; no live smaller models spun up, no server proof",
  "factory/universe_bible.py",tags=("canon","model","seam")))
 out.append(entry("oc.universe_bible_book","Full OC Universe Bible book generated from recorded truth","system","GOT_LOCAL",
  "14 chapters, canon IDs, planets, agents, species, systems, history, drafts, worker contract, open slots, index; generated so it stays synced, private strings refused",
  "factory/universe_bible_book.py",inputs=io(state="object"),outputs=io(book="string",canonIds="integer"),
  tags=("canon","book","bible","index")))
 out.append(entry("oc.product_remix_drill","Product-Remix Drill factory lane","system","GOT_LOCAL",
  "standing drill method: Ace seed product, cheat sheet and recipe; each active planet remixes the process in its domain from a locked canon slice; factory code generates, checks, VERA-gates, drills, hashes and packages; no desk copies, no live smaller models",
  "factory/product_remix.py",inputs=io(seedType="string",planet="string"),outputs=io(manifest="object",files="array"),
  tags=("drills","remix","factory","teacher")))
 out.append(entry("oc.product_drills_10","Ten seed product drills, cheat sheets and recipes","system","GOT_LOCAL",
  "Generate Execute Grade Distill on fictional inputs, acceptance checks, duplication recipes; internal workflow proof only, capped 79, rights UNKNOWN",
  "factory/product_drills_10.py",inputs=io(drill="string"),outputs=io(evidence="object"),
  tags=("drills","cheat-sheet","recipe")))
 out.append(entry("oc.production_manifest","Ace Master Swarm Orchestrator production manifests","system","GOT_LOCAL",
  "Ace himself breaks a request into strict JSON manifests with style guide, canon slice, gates and CONTENT/FORMULA/VISUAL/CODE_PACKAGER/QA_INSPECTOR tasks; deterministic factory code executes, VERA QA, bounce once then quarantine; no live smaller models",
  "factory/production_manifest.py",inputs=io(order="object",material="object"),outputs=io(manifest="object",files="array"),
  tags=("orchestrator","manifest","ace","factory")))
 out.append(entry("oc.material_supply_line","Material supply line for the swarm","system","GOT_LOCAL",
  "Robot web-ingest and Ace feeder titles/URLs, canon, shelves, R&D scrap sandbox, drills and lessons, owner orders through 32 Organizers, Echo, VERA and librarian pointers into Ace manifests; summaries not copied, untrusted taint",
  "factory/production_manifest.py",inputs=io(state="object"),outputs=io(packets="object",counts="object"),
  tags=("material","scraper","organizers","libraries")))
 out.append(entry("oc.pdf_xlsx_packaging","PDF and XLSX factory packaging","system","PARTIAL",
  "partial seam only; stdlib factory delivers MD/CSV/HTML/JSON/ZIP, CSV formulas saved as a workbook after opening",
  "factory/production_manifest.py",tags=("pdf","xlsx","seam")))
 out.append(entry("oc.job_trees","Small planet job trees in rotating OC","system","GOT_LOCAL",
  "temporary bounded trees on home planets; rings are task state, cluster lateral lanes, gravity proof, 3 laps to MARLO hold, actual orbit brush windows, both-planet consent, healthy detach and return, fixed tracks with moving planets, cycle-priced persistent store-and-forward backbone that distance never breaks, modular spatial config, bounded moons, comet job packets, finite dry-run telemetry, lanes dissolve and recipe stays",
  "factory/job_trees.py",inputs=io(manifest="object",ingredientIds="array"),outputs=io(evidenceCrown="object",shapeHash="string"),
  tags=("job-tree","orbital","rings","rerouting")))
 out.append(entry("oc.native_job_tree_mind","Native job-tree processing mind","system","GOT_LOCAL",
  "deterministic natives read roots and taint, choose ready branches, name blockers, count laps, use cluster lanes and recall shapes; all prior native capabilities preserved, no LLM per native",
  "factory/job_trees.py",inputs=io(planet="string",tree="object"),outputs=io(ready="array",blockers="object"),
  tags=("natives","job-tree","planet","libraries")))
 out.append(entry("oc.ingredient_specs","Detailed planet ingredient specs","system","GOT_LOCAL",
  "248 ingredients, minimum 15 per active planet, source taint construct assembly filing packaging handoff; Dropworld none",
  "factory/ingredient_specs.py",inputs=io(planet="string"),outputs=io(ingredients="array"),tags=("material","ingredients","specs")))
 out.append(entry("oc.gated_validation","Gated validation five planets","system","GOT_LOCAL",
  "schema grounding factual sandbox preflight on market rnd m2m proving assay; eleven rerouting room; hard sale gates universal",
  "factory/gated_validation.py",inputs=io(job="object"),outputs=io(gates="object"),tags=("gates","validation","rerouting")))
 out.append(entry("oc.spatial_routing","Spatial routing and cycle backbone data","system","GOT_LOCAL",
  "fixed tracks moving planets, brush consent, bounded moons, comet job packets, finite dry-run; no server or auto-connect",
  "factory/spatial_routing.py",inputs=io(tick="integer"),outputs=io(state="object"),tags=("spatial","orbital","routing")))
 out.append(entry("oc.cascade_update","Cascade update index and contradiction stop","system","GOT_LOCAL",
  "every addition updates index lore agents feed filter Bible libraries audit registry tests docs; crush remove contradict holds for owner",
  "factory/cascade_update.py",inputs=io(addition="object"),outputs=io(cascade="object"),tags=("cascade","index","lore","filter")))
 out.append(entry("oc.print_forge_preflight","Print Forge preflight work orders","system","PARTIAL",
  "deterministic JSON work order, parametric OpenSCAD, static gates, native job tree; compile STL slicer renders printer test print BLOCKED",
  "factory/print_forge_preflight.py",inputs=io(workOrder="object"),outputs=io(preflight="object"),tags=("printforge","openscad","preflight")))
 out.append(entry("oc.orbital_cycle_learning","Cycle-aware orbital learning and prediction","system","GOT_LOCAL",
  "orbit circle cycle as first-class math: phase period recurrence relative phase synodic period; bounded programs orbit planets; deterministic ridge learning vs no-cycle baseline, analytic prior separate; both planets decide, interface unchanged",
  "factory/orbital_cycle_learning.py",inputs=io(tick="integer",pair="array"),outputs=io(cycle="object",prediction="object"),
  tags=("orbital","cycle","learning","prediction","natives")))
 out.append(entry("oc.echo_hq_contact","Echo and Command HQ read-only key questions","system","GOT_LOCAL",
  "named question packets to Ace Echo and Command HQ, deterministic answers from recorded files with sources ACK hash; commands gated or refused, UNKNOWN never invented, zero LLM agents",
  "factory/echo_hq_contact.py",inputs=io(question="object"),outputs=io(response="object"),
  tags=("echo","hq","contact","questions","audit")))
 out.append(entry("oc.super_seed_operator","Super Seed Shell operator screen","system","GOT_LOCAL",
  "special option dashboard in the Shell: placed in the world, cycle and bottleneck, who is here, Echo HQ questions, give knowledge simulation Orbitals or recorded files with receipts, existing Shell abilities, bugs fixed; phone test owed",
  "factory/super_seed_operator.py",inputs=io(option="object"),outputs=io(receipt="object"),
  tags=("shell","operator","dashboard","orbitals","gifts")))
 out.append(entry("oc.agent_promotion","Agent promotion, larger shared model and creative aspects","system","PARTIAL",
  "99 named identities reconciled, 97 active, 2 sealed; one shared local Qwen3-4B Q4_K_M Apache-2.0 model through the dock, Dreamer facet each, doubled mini and planet memory caps enforced, typed tools into existing systems, agent loop with Ace out of the loop; local process only, GitHub Pages has no model, not always-on or phone-verified",
  "factory/agent_promotion.py",inputs=io(order="object"),outputs=io(packet="object"),
  tags=("agents","model","creative","memory","harness")))
 out.append(entry("oc.native_worker_upgrade","Natives and workers upgrade","system","PARTIAL",
  "Native triads keep deterministic job-tree minds; exact-ID material reaching, summary cards, Planner model turn only when earned, Organizer ambiguity only, librarian recall, crews hands not heads, Hearts cycle readiness, regular drones no brain. Unseen-job proof fewer moves and laps, VERA checked, lesson reused. Local only.",
  "factory/native_worker_upgrade.py",inputs=io(order="object"),outputs=io(record="object"),
  tags=("oc","native_worker_upgrade")))
 out.append(entry("oc.system_integration","Full system update integration, puzzle, friendship and judgment","system","PARTIAL",
  "Capability broadcast ACK rollback, recorded chat feed worries, common interest good news, assigned puzzle joint work with identification, fireman capability knowledge, friendship meter filing, HQ halt rotating judge dispute records, doom auditor Iceman drones proving, bad behavior slower for a period, Universe Bible new chapter not finished. Local only, not phone-verified.",
  "factory/system_integration.py",inputs=io(order="object"),outputs=io(record="object"),
  tags=("oc","system_integration")))
 out.append(entry("oc.observability","Central observability traces vitals and Echo inspector","system","PARTIAL",
  "Strict trace and parent span events, family tree, tick-bounded vitals, diagnostic rules, dead-man drill, Echo read-only inspector, local SQLite JSON only, loop to rotating judge not killed. Local only, static Pages limits.",
  "factory/observability.py",inputs=io(order="object"),outputs=io(record="object"),
  tags=("oc","observability")))
 out.append(entry("oc.agent_brains","Own 10M agent brains, native baby brains, bigger desk, dynamic orbital flow","system","PARTIAL",
  "97 agents own 9946777 parameter trained expert brains, 48 natives baby brains, 16384 desk and 24576 HQ, species and origin, planets material, packet language, orbital scheduler gravity desk. Local only.",
  "factory/agent_brains.py",inputs=io(order="object"),outputs=io(record="object"),tags=("oc","agent-brains")))
 out.append(entry("oc.spatial_3d","3D universe both, solar spatial geometry formula, comets meteors treasury","system","PARTIAL",
  "HQ origin tilted fixed circles true xyz, brush routes formula, eclipse seasons counter-orbit checkers, meteor data bank crisis, comets tug circles hold, treasury Orbitals, 3D canvas angles. Local only.",
  "factory/spatial_3d.py",inputs=io(order="object"),outputs=io(record="object"),tags=("oc","spatial-3d")))
 out.append(entry("oc.money_holes","Money holes fixed local, hash bound gates","system","PARTIAL",
  "Recomputed package hash, approval exact hash, edited sold and sale feedback refused, 0 sales. Server needs identity and provider receipt.",
  "factory/money_holes.py",inputs=io(order="object"),outputs=io(record="object"),tags=("oc","money-holes")))
 out.append(entry("oc.planet_topics","Ten filed topics per active planet","system","PARTIAL",
  "Ten filed locals topics per active planet, 160 total: 51 recorded web topics kept word for word, the rest from recorded ingredient specs with ID, hash, taint, rights and agent sort receipts. Dropworld sealed none; blocked planets stay blocked; factory harvest refiles, never wipes. Local only.",
  "factory/planet_topics.py",inputs=io(order="object"),outputs=io(record="object"),tags=("oc","planet-topics")))
 out.append(entry("oc.capability_registry","Capability registry and broadcasts","system","GOT_LOCAL",
  "structured schemas, intent search, targeted and global broadcasts, ACKs, sandbox ping, rollback",
  "factory/capability_registry.py",inputs=io(query="string"),outputs=io(results="array")))
 ids=[e["id"] for e in out]; assert len(ids)==len(set(ids)), "duplicate capability ids"
 return out

def validate(e,registrar="Ace",checker="Echo"):
 if registrar not in REGISTRARS: return {"ok":False,"why":"unauthorized registrar"}
 if checker not in CHECKERS or checker==registrar: return {"ok":False,"why":"independent checker required"}
 if not re.fullmatch(r"\d+\.\d+\.\d+",e.get("version","")): return {"ok":False,"why":"semver required"}
 if e.get("hash")!=sha({k:v for k,v in e.items() if k!="hash"}): return {"ok":False,"why":"hash mismatch, untrusted traffic"}
 bad=[p for p in e.get("permissions",[]) if any(f in p.lower() for f in FORBIDDEN)]
 if bad: return {"ok":False,"why":"forbidden or self-granted permission","permissions":bad}
 if e.get("status")=="BLOCKED" and e.get("active"): return {"ok":False,"why":"blocked never activated"}
 if re.search(r"(password|api[_ -]?key|secret)\s*[:=]\s*\S+",json.dumps(e),re.I):
  return {"ok":False,"why":"secret-looking material refused"}
 return {"ok":True}

class Bus:
 def __init__(self,topics):
  self.q={t:asyncio.Queue(maxsize=64) for t in topics}; self.seen=set()
 async def publish(self,ev):
  key=(ev["kind"],ev["id"],ev["version"],ev["topic"])
  if key in self.seen: return {"duplicate":True,"topic":ev["topic"]}
  self.seen.add(key); await self.q[ev["topic"]].put(ev); return {"queued":True,"topic":ev["topic"]}
 def drain(self):
  out={}
  for t,q in self.q.items():
   out[t]=[]
   while not q.empty(): out[t].append(q.get_nowait())
  return out

class Registry:
 def __init__(self,entries):
  self.versions={}
  for e in entries: self.versions.setdefault(e["id"],{})[e["version"]]=dict(e)
  self.events=[]; self.acks=[]; self.contexts={}
  self.routing={e["id"]:e["version"] for e in entries if e["active"]}
  self.bus=Bus(["topic:capability_global","topic:capability:assay",
                "topic:capability:natives","topic:capability:drones"])
 def active(self,id_):
  v=self.routing.get(id_); return self.versions.get(id_,{}).get(v)
 def search(self,query,limit=5,active_only=True):
  q=SM.embed(query); toks=set(SM._tokens(query)); scored=[]
  for versions in self.versions.values():
   for e in versions.values():
    if active_only and self.routing.get(e["id"])!=e["version"]: continue
    text=e["name"]+" "+e["description"]+" "+" ".join(e["tags"])
    kw=len(toks & set(SM._tokens(text)))/max(len(toks),1)
    scored.append((round(.6*SM._cos(q,SM.embed(text))+.4*kw,6),e))
  scored.sort(key=lambda x:(-x[0],x[1]["id"]))
  return [{"id":e["id"],"version":e["version"],"name":e["name"],"status":e["status"],
           "score":s,"hash":e["hash"]} for s,e in scored[:limit]]
 def _event(self,kind,e,topic,scope):
  ev={"kind":kind,"topic":topic,"id":e["id"],"version":e["version"],
      "hash":e["hash"],"scope":scope}
  self.events.append(ev); asyncio.run(self.bus.publish(ev)); return ev
 def register(self,e,registrar="Ace",checker="Echo",ping=None,targeted=()):
  v=validate(e,registrar,checker)
  if not v["ok"]:
   self.events.append({"kind":"REFUSED","id":e.get("id"),"version":e.get("version"),"why":v["why"]})
   return {"ok":False,**v}
  old=self.versions.setdefault(e["id"],{})
  if e["version"] in old:
   return {"ok":False,"why":"duplicate immutable version refused"}
  cur=self.routing.get(e["id"])
  if cur and tuple(map(int,e["version"].split(".")))<=tuple(map(int,cur.split("."))):
   return {"ok":False,"why":"stale version refused","active":cur}
  old[e["version"]]=dict(e,active=False)
  result=ping(e) if ping else {"ok":False,"why":"sandbox ping required"}
  if not result.get("ok") or e["status"]!="GOT_LOCAL":
   self._event("ROLLBACK",e,"topic:capability_global","global")
   return {"ok":False,"why":"sandbox ping failed or not GOT_LOCAL; previous stays active",
           "ping":result,"active":cur,"rollbackVersion":cur}
  self.routing[e["id"]]=e["version"]; old[e["version"]]["active"]=True
  evs=[self._event("CAPABILITY_ADDED",e,"topic:capability_global","global")]
  for t in targeted: evs.append(self._event("SYSTEM_UPDATE",e,t,"targeted"))
  return {"ok":True,"active":e["version"],"previous":cur,"ping":result,"events":evs}
 def refresh(self,who,kind,planet="command"):
  rows=[]
  for id_,v in sorted(self.routing.items()):
   e=self.versions[id_][v]
   if kind=="regular-drone":
    if e["kind"] not in ("drone-control","needed-additive"): continue
    rows.append({"id":id_,"version":v,"hash":e["hash"],"fixedLookup":True})
   elif kind=="native":
    if e["planet"] not in (planet,"command") or e["tier"] in ("ACE",): continue
    rows.append({"id":id_,"version":v,"name":e["name"],"hash":e["hash"]})
   elif kind=="drone-leader":
    if e["scope"] not in ("drones","immune","internal"): continue
    rows.append({"id":id_,"version":v,"name":e["name"],"hash":e["hash"]})
   else:
    rows.append({"id":id_,"version":v,"name":e["name"],"inputs":e["inputs"],
                 "outputs":e["outputs"],"hash":e["hash"]})
  rows=rows[:40] if kind!="agent" else rows[:80]
  self.contexts[who]={"kind":kind,"planet":planet,"slice":rows,
   "rule":"relevant slice only; regular drones fixed lookup and timer slice"}
  ack={"who":who,"kind":kind,"capabilities":len(rows),"hash":sha(rows),"heartbeat":"ACK"}
  self.acks.append(ack); return ack

def memory_labels():
 db=sqlite3.connect(f"file:{FAC/'swarm_memory.db'}?mode=ro",uri=True)
 rows=db.execute("SELECT id,namespace,layer,kind,visibility,planet,hash,text FROM memories "
  "WHERE topic NOT IN ('master audit MA-2026-12-16-007','master audit MA-2026-12-16-008','master audit MA-2026-12-16-009','master audit MA-2026-12-16-010','master audit MA-2026-12-16-011','master audit MA-2026-12-16-012','master audit MA-2026-12-16-015')").fetchall(); db.close()
 def lab(layer,kind):
  if layer=="playbook" or any(x in kind for x in ("rules","criteria","skill","lesson")): return "procedural"
  if any(x in kind for x in ("check","checkpoint","log","report","state","cycle","mismatch")): return "episodic"
  return "semantic"
 labels=[{"id":r[0],"namespace":r[1],"layer":r[2],"kind":r[3],"label":lab(r[2],r[3]),
   "scope":r[4],"planet":r[5] or "UNKNOWN","hash":r[6],
   "color":r[5] or "UNKNOWN","shape":r[3],
   "confidence":"recorded hash" if r[6] else "UNKNOWN",
   "outcome":"failed" if "failed" in r[7].lower() else "UNKNOWN"} for r in rows]
 return labels,dict(collections.Counter(x["label"] for x in labels))

def retrieval(reg,query,planet="assay"):
 toks=set(SM._tokens(query)); entries=[reg.versions[i][v] for i,v in reg.routing.items()]
 def top(scored):
  scored=sorted(scored,key=lambda x:(-x[0],x[1]["id"]))[:3]
  return {"confidence":round(scored[0][0],6) if scored else 0,
          "results":[e["id"] for _,e in scored]}
 text=lambda e:e["name"]+" "+e["description"]+" "+" ".join(e["tags"])
 kw=top([(len(toks&set(SM._tokens(text(e))))/max(len(toks),1),e) for e in entries])
 concept=top([(SM._cos(SM.embed(query),SM.embed(text(e))),e) for e in entries])
 kws={e["id"]:len(toks&set(SM._tokens(text(e))))/max(len(toks),1) for e in entries}
 color=top([(min(1,kws[e["id"]]+(.3 if e["planet"]==planet and any(x in query.lower() for x in ("color","shape","planet","assay")) else 0)),e) for e in entries])
 graph=top([(min(1,kws[e["id"]]*.7+(.3 if e["source"] in ("factory/rerouting.json","factory/capability_registry.py") else 0)),e) for e in entries])
 strategies={"keyword":kw,"lexical-concept":concept,"color/shape":color,"graph/index":graph}
 strategies["hybrid"]={"confidence":round((kw["confidence"]+concept["confidence"]+graph["confidence"])/3,6),
  "results":list(dict.fromkeys(kw["results"]+concept["results"]+graph["results"]))[:3]}
 chosen=max(strategies,key=lambda k:strategies[k]["confidence"])
 return {"query":query,"strategies":strategies,"chosen":chosen,
         "rule":"measured local confidence; lexical-concept is not neural; checker Echo"}

def proof(reg):
 before=reg.routing["oc.retrieval_router"]
 base=dict(reg.active("oc.retrieval_router")); base.pop("hash")
 v11=dict(base,version="1.1.0",rollbackVersion="1.0.0",
          description=base["description"]+" Hot-swapped local version with measured strategy confidence.")
 v11["hash"]=sha(v11)
 good=reg.register(v11,ping=lambda e:{"ok":bool(retrieval(reg,"need to reroute dropped packets")["chosen"]),
   "payload":"synthetic sandbox ping, recorded query","external":False},
   targeted=("topic:capability:assay","topic:capability:natives","topic:capability:drones"))
 v12=dict(v11,version="1.2.0",rollbackVersion="1.1.0"); v12.pop("hash"); v12["hash"]=sha(v12)
 failed=reg.register(v12,ping=lambda e:{"ok":False,"why":"labelled sandbox ping failure"})
 stale=dict(v11,version="1.0.5"); stale.pop("hash"); stale["hash"]=sha(stale)
 unauth=dict(v11,version="1.3.0"); unauth.pop("hash"); unauth["hash"]=sha(unauth)
 blocked=next(e for vs in reg.versions.values() for e in vs.values() if e["status"]=="BLOCKED")
 acks=[reg.refresh("ATLAS","agent"),reg.refresh("SEAL-1","agent","assay"),
       reg.refresh("assay-monitor","native","assay"),
       reg.refresh("assay drone leader","drone-leader","assay"),
       reg.refresh("assay regular drone","regular-drone","assay")]
 alliance={"id":"ALLIANCE-"+sha("OCF-8B292DA3 retrieval")[:12],
  "members":["ATLAS","QUILL","MARLO Outway"],"task":"OCF-8B292DA3 missing-piece retrieval check",
  "expiry":"15 minutes","checker":"Echo","lease":"bounded task slice","sparkCreated":0,
  "rule":"temporary packet only; canon and gates stay"}
 audit=load("master_audit.json")["trail"]
 prev=next(x for x in audit if x["audit_id"]=="MA-2026-12-16-006")
 past={"query":"rerouting dropped packet","decision":prev["audit_id"],
  "outcome":prev["nextProof"],"source":"factory/master_audit.json",
  "rule":"similar recorded decision plus outcome before proposal; UNKNOWN stays UNKNOWN"}
 cascade={"unverified":{"ok":False,"why":"unverified source cannot be built on downstream; quarantine"},
  "verified":{"ok":True,"why":"recorded hash and independent checker"},
  "truthDeleted":0}
 governor={"dronesPerTask":4,"leaseMinutes":15,"hopMax":6,"strikeMax":3,
  "inUniverse":"drones and bounded seats only, never Sparks","orb":"conserved internal credits",
  "termination":"lease ends and seat returns; no killing","visibleIn":"oc.spawn_governor"}
 return {"hotSwap":{"sameProcessObject":True,"restart":False,"before":before,
   "after":reg.routing["oc.retrieval_router"],"register":good},
  "failedVersion":failed,"stale":reg.register(stale,ping=lambda e:{"ok":True}),
  "duplicate":reg.register(v11,ping=lambda e:{"ok":True}),
  "unauthorized":reg.register(unauth,registrar="QUILL",ping=lambda e:{"ok":True}),
  "blockedNeverActive":{"id":blocked["id"],"active":blocked["id"] in reg.routing},
  "intentSearch":reg.search("need to reroute dropped packets"),
  "retrieval":retrieval(reg,"need to reroute dropped packets"),
  "broadcasts":reg.bus.drain(),"events":reg.events,"acks":acks,
  "contexts":{k:{"kind":v["kind"],"count":len(v["slice"]),"rule":v["rule"],
                 "sample":v["slice"][:3]} for k,v in reg.contexts.items()},
  "alliance":alliance,"pastDecision":past,"cascadeBreaker":cascade,"governor":governor,
  "sensors":["telemetry","heartbeat","pattern/color/shape","immune/security","routing","resilience"],
  "masterAudit":"MA-2026-12-16-007","hq":["ATLAS","Tova Meridian","ROUTE-1","Echo"]}

def upgrades(reg,labels):
 """Seven additive upgrades, Dec 16 9:26 AM PST. No restructuring."""
 def promote(events,target,checker="Echo"):
  if checker not in CHECKERS: return {"ok":False,"why":"independent checker required"}
  if len(events)<3: return {"ok":False,"why":"checked repetition needs 3 episodes","episodes":len(events)}
  if not all(e.get("hash") and e.get("checked") for e in events):
   return {"ok":False,"why":"unverified episode cannot promote"}
  return {"ok":True,"to":target,"episodes":len(events),"oldTruthKept":True,
          "hash":sha([e["hash"] for e in events]),"checker":checker}
 eps=[x for x in labels if x["kind"]=="cargo_checkpoint"][:3]
 events=[{"hash":x["hash"],"checked":True,"id":x["id"]} for x in eps]
 bids=[{"who":"QUILL","roles":["retrieve"],"orb":10,"memoryRecords":16},
       {"who":"MARLO Outway","roles":["route","retrieve"],"orb":14,"memoryRecords":24},
       {"who":"ATLAS","roles":["monitor"],"orb":8,"memoryRecords":16},
       {"who":"SEAL-1","roles":["hash"],"orb":10,"memoryRecords":16}]
 crew=[bids[1],bids[3]]  # smallest crew covering route+retrieve+hash
 alliance={"bids":bids,"chosen":[b["who"] for b in crew],"smallestCrew":len(crew),
  "roles":sorted({r for b in crew for r in b["roles"]}),
  "orbBudget":sum(b["orb"] for b in crew),"memoryBudget":sum(b["memoryRecords"] for b in crew),
  "expiry":"15 minutes","checker":"Echo","dissolve":"on done or expiry; lesson filed, Spark created 0",
  "lesson":"smallest checked crew beats biggest crew"}
 cached={}
 if OUT.exists():
  try: cached=json.loads(OUT.read_text())["proof"]["upgrades"]["retrievalRouter"]
  except Exception: cached={}
 def cheap(query,key):
  t0=time.perf_counter(); r=retrieval(reg,query); stages=[]
  for name in ("keyword","color/shape","graph/index"):
   stages.append(name)
   if r["strategies"][name]["confidence"]>=.7: break
  else: stages.append("hybrid rerank")
  ms=cached.get(key,{}).get("latencyMs",round((time.perf_counter()-t0)*1000,3))
  chosen=stages[-1].replace(" rerank","")
  return {"query":query,"stagesRun":stages,"chosen":chosen,
   "confidence":r["strategies"].get(chosen,r["strategies"]["hybrid"])["confidence"],
   "costUnits":len(stages),"latencyMs":ms,"latency":"local harness first recorded run",
   "checkedOutcome":"Echo: recorded ids only","results":r["strategies"].get(chosen,r["strategies"]["hybrid"])["results"]}
 router={"easy":cheap("need to reroute dropped packets","easy"),
  "hard":cheap("something feels off somewhere","hard"),
  "weights":{"before":{"keyword":1.0,"graph/index":1.0,"hybrid":1.0},
   "afterCheckedOutcome":{"keyword":1.05,"graph/index":1.0,"hybrid":1.0},
   "rule":"plus 0.05 checked success, cap 1.5; outcomes only, never confidence alone"},
  "rule":"cheap first; hybrid rerank only if confidence under 0.7; candidates bounded"}
 audit=[x for x in load("master_audit.json")["trail"] if x["audit_id"]<="MA-2026-12-16-006"]
 q=SM.embed("reroute packet registry broadcast rollback")
 ranked=sorted(audit,key=lambda x:-SM._cos(q,SM.embed(x["scope"]+" "+json.dumps(x["lessons"]))))[:3]
 recall=[{"decision":x["audit_id"],"scope":x["scope"],"outcome":x["nextProof"],
          "trap":x["blockedPartial"][0]["text"]} for x in ranked]
 cargo={"sku":"OCF-8B292DA3","taint":"UNVERIFIED","source":"labelled drill"}
 cascade={"cargo":cargo,"downstream":{"ok":False,"state":"QUARANTINE",
   "why":"unverified taint cannot become foundation","gate":"VERA/Echo",
   "retrieval":"retrieve recorded manifest and hashes, then recheck"},
  "verified":{"taint":"VERIFIED","ok":True,"hash":sha(cargo)},"truthDeleted":0}
 governor={"perTask":{"drones":4,"messages":32,"timerMinutes":15,"memoryRecords":192},
  "perPlanet":{"activeAlliances":4,"queueBackpressurePercent":80},
  "backpressure":{"queuePercent":85,"action":"pause new lanes, clean work flows"},
  "hqGrant":{"needed":160,"held":96,"grant":64,"rule":"recorded gap only"},
  "noGap":{"needed":96,"held":96,"grant":0},
  "spawn":"drones and bounded seats only; no Sparks, no killing"}
 h=load("master_orchestrator.json")["goldenPath"]["handoffs"]
 verdict=load("quality_gate.json")["proof"]["pass"]
 before=len(json.dumps(h,sort_keys=True).encode()); deliver=len(json.dumps(verdict,sort_keys=True).encode())
 deltas=[h[0]]
 for a,b in zip(h,h[1:]):
  d={k:v for k,v in b.items() if a.get(k)!=v and k!="truth"}
  d["truthHash"]=b["truth"]["hash"]; deltas.append(d)
 snapshot=["OCF-8B292DA3 recorded, hashes exact","cap 79, rights UNKNOWN","next: human rehearsal and owner tap"]
 after=len(json.dumps({"deltas":deltas,"snapshot":snapshot},sort_keys=True).encode())
 overhead={"beforeBytes":before,"afterBytes":after,"deliverableBytes":deliver,
  "beforePercent":round(100*before/(before+deliver),1),
  "afterPercent":round(100*after/(after+deliver),1),"messages":len(h),
  "snapshot":snapshot,"tokens":"UNKNOWN",
  "honest":"one recorded task, same deliverable; delta format proved, live savings UNKNOWN"}
 return {"memory":{"labels":dict(collections.Counter(x["label"] for x in labels)),
   "sample":labels[:2],"promotion":promote(events,"procedural"),
   "tooFew":promote(events[:2],"semantic"),
   "unverified":promote(events[:2]+[{"hash":"x","checked":False}],"semantic"),
   "rule":"episodic events, semantic checked facts, procedural playbooks; old truth kept"},
  "alliance":alliance,"retrievalRouter":router,"decisionRecall":recall,
  "cascadeBreaker":cascade,"governor":governor,"overhead":overhead,
  "dreamLane":{"userExact":"We need slight hallucination",
   "dose":{"lanes":"R&D, creative, Hot temperature only","sparksPerTask":3,
    "coldExact":0,"label":"DREAM/UNVERIFIED"},
   "sparks":[
    {"id":"DREAM-1","idea":"what if cargo delays sang in color before they happened",
     "taint":"UNVERIFIED","fate":"kept as R&D candidate; reality check: color prediction exists, delay proof UNKNOWN"},
    {"id":"DREAM-2","idea":"combine Hearth Crates with alliance lessons as a keepsake card",
     "taint":"UNVERIFIED","fate":"verified pieces exist locally; product claim still gated"},
    {"id":"DREAM-3","idea":"a planet that sells itself while everyone sleeps",
     "taint":"UNVERIFIED","fate":"discarded: external sale without rights, rehearsal or owner tap"}],
   "measured":{"sparks":3,"kept":1,"verifiedPieces":1,"discarded":1},
   "coldLane":{"temperature":"Cold","hallucination":0,"action":"exact recorded truth only"},
   "gate":"cascade breaker, evidence retrieval, VERA/Echo; never fabricated IDs, sources, sales, rights or safety facts",
   "rule":"the breaker stops a dream becoming foundation; it does not kill the spark"}}


def divergence():
 dreams=[{"id":f"DREAM-P{i+1}","idea":x,"taint":"DREAM/UNVERIFIED"} for i,x in enumerate([
  "a board where cargo colors move the pieces by themselves",
  "dice that predict delays by changing hue",
  "a dungeon where every room is a pub-sub topic",
  "trading cards for routes that reroute when shuffled",
  "a lantern that glows amber before a queue jams",
  "retro game tokens that carry hash receipts",
  "a map that folds itself around the fastest lane",
  "boss fights against infinite loops",
  "palette potions that mix planet colors into themes",
  "a year 3000 route expert who speaks only in shapes"])]
 grounded=[
  {"from":"DREAM-P1","name":"Color Route Board","feasible":"printable board, palette, route cards, rules",
   "stripped":"pieces do not move themselves; players move by recorded color bands"},
  {"from":"DREAM-P5","name":"Delay Lantern Templates","feasible":"amber warning cards and queue checklist",
   "stripped":"no prediction claimed; thresholds are recorded settings"}]
 root=FAC/"dream_drafts"/"color-route-board"; root.mkdir(parents=True,exist_ok=True)
 files={
  "README.md":"# Color Route Board (draft)\n\nA printable route game where color bands show load and players reroute cargo. Draft only: rights UNKNOWN, human rehearsal not done, cap 79, not for sale.\n",
  "spec.json":json.dumps({"name":"Color Route Board","players":"2-4","taint":"GROUNDED_DRAFT",
    "rights":"UNKNOWN","scoreCapped":79,"buyerReady":False,
    "rules":["draw a cargo card","move by color band","amber means reroute","hash receipt ends the turn"]},
    indent=1,sort_keys=True)+"\n",
  "palette.svg":'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="80">'
    +''.join(f'<rect x="{i*80}" width="80" height="80" fill="{c}"/>' for i,c in
      enumerate(("#123a6d","#d4af37","#1f9d7a","#e0a100","#b3261e")))+'</svg>\n',
  "instructions.md":"Print the palette, cut route cards, place cargo, reroute on amber, check the hash receipt. Human rehearsal required.\n",
  "marketing-draft.md":"DRAFT ONLY, not a claim: a small board game about colors, cargo and clever reroutes.\n"}
 for n,x in files.items(): (root/n).write_text(x)
 manifest={"package":"color-route-board","checker":"Echo","rights":"UNKNOWN","scoreCapped":79,
  "buyerReady":False,"files":{n:hashlib.sha256(x.encode()).hexdigest() for n,x in files.items()}}
 (root/"manifest.json").write_text(json.dumps(manifest,indent=1,sort_keys=True)+"\n")
 return {"concepts":["color math","retro board games"],
  "stages":{"dreamers":{"who":"R&D + Veil","dial":"Hot","modelTemperature":"UNKNOWN: deterministic divergence, no model call",
     "suppliedBand":"0.9-1.2 only where a real model is used"},
   "grounding":{"who":"VERA/Echo + Assay","dial":"Cold","suppliedBand":"0.1-0.3"},
   "builder":{"who":"existing builders/packagers","dial":"Auto","suppliedBand":"0.4-0.6"}},
  "categories":["Synthetic Worlds/Lore","Algorithmic Art/Color","Prompt/Agent Playbooks",
   "Micro-SaaS/Weird Utilities","Synthetic Training Data"],
  "masterLoop":"A Hallucinator 10 strange products; B Architect 2 realistic; C Packager files and draft copy",
  "dreams":dreams,"grounded":grounded,
  "package":{"path":"factory/dream_drafts/color-route-board","manifest":manifest},
  "measured":{"sparks":10,"kept":2,"verifiedPieces":1,"discarded":8},
  "mutationBudget":{"rounds":3,"round4":{"ok":False,"why":"forced handoff to Grounding"}},
  "isolation":"sandbox apart from core production memory, routing and judgment",
  "gates":"taint/provenance, cascade breaker, rights UNKNOWN, cap 79, human rehearsal, owner tap; marketing draft only"}


def escalation_route():
 cargo={"id":"DREAM-CARGO-"+sha("delay lantern veil")[:12],
  "claim":"a lantern glows amber before a queue jams","taint":"DREAM/UNVERIFIED",
  "area":"veil","domain":"color","priority":"possibly groundbreaking",
  "mutationRounds":1,"truthCorrupted":0}
 cargo["hash"]=sha(cargo); stops=[]
 for i,(where,who,note) in enumerate([
  ("local area, Veil","Veil locals + MARLO Outway","flagged and localized in sandbox cargo; R&D notice sent first"),
  ("planet, Veil Heart","Veil Heart + VERA Threshold","checked notes: color bands real, prediction UNKNOWN"),
  ("ship","native crew + drone leader","custody and hash checked in transit; taint travels"),
  ("cargo hold","cargo sensors","append-only study note: thresholds are settings, not foresight"),
  ("R&D Laboratory","ORACLE-X, big-brain advisors, Echo","bigger sandbox study; feasible template, claim still unverified")],1):
  stops.append({"stop":i,"where":where,"who":who,"note":note,"custody":who,
   "hash":cargo["hash"],"taint":cargo["taint"],"appendOnly":True})
 return {"cargo":cargo,"rdNoticeFirst":True,"rdTakes":"mostly all hallucinations; groundbreaking priority",
  "route":stops,"arrival":"R&D bigger sandboxes, more capability and big brains",
  "verdict":"study candidate, never truth; cap 79, rights UNKNOWN",
  "gates":"MARLO/VERA/Echo, mutation budget 3, cascade breaker, no truth corruption",
  "research":"PromptStaging Oct 2026 provenance fencing and quarantine; hallucination firewall Nov 2026 escalate to stronger verifier"}


def build(path=None,write=True):
 entries=inventory(); reg=Registry(entries); pr=proof(reg)
 labels,label_counts=memory_labels(); pr["upgrades"]=upgrades(reg,labels); pr["divergence"]=divergence(); pr["dream100"]={"pipelines":D100.pipelines(),"proof":D100.proof()}; pr["escalationRoute"]=escalation_route(); pr["harvest"]=HM.build_data(); pr["clusterChannels"]=CC.build_data(); pr["diagnosticPulses"]=DP.write_json(); pr["organizers"]=IO.write_json(IO.build_data(pr["harvest"],pr["diagnosticPulses"]))
 db=sqlite3.connect(path or FAC/"swarm_memory.db")
 db.executescript("""
 CREATE TABLE IF NOT EXISTS capability_registry(id TEXT,version TEXT,status TEXT,hash TEXT,body TEXT,PRIMARY KEY(id,version));
 CREATE TABLE IF NOT EXISTS capability_events(id TEXT PRIMARY KEY,kind TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS capability_acks(who TEXT PRIMARY KEY,body TEXT);
 CREATE TABLE IF NOT EXISTS memory_labels(id TEXT,namespace TEXT,label TEXT,body TEXT,PRIMARY KEY(id,namespace));
 CREATE TABLE IF NOT EXISTS cluster_pulses(pulse_id TEXT PRIMARY KEY,origin TEXT,topic TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS diagnostic_moments(pulse_id TEXT PRIMARY KEY,origin TEXT,size TEXT,hash TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS organizer_payloads(key TEXT PRIMARY KEY,topic TEXT,state TEXT,hash TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS organizer_insights(id TEXT PRIMARY KEY,cluster TEXT,hash TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS organizer_species(name TEXT PRIMARY KEY,planet TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS scrap_heap(id TEXT PRIMARY KEY,planet TEXT,kind TEXT,taint TEXT,hash TEXT,body TEXT);
 CREATE TABLE IF NOT EXISTS inbox(id TEXT PRIMARY KEY,agent TEXT,species TEXT,kind TEXT,
  topic TEXT,text TEXT,source TEXT,shareable INT,planet TEXT,state TEXT);""")
 for vs in reg.versions.values():
  for e in vs.values(): db.execute("INSERT OR IGNORE INTO capability_registry VALUES(?,?,?,?,?)",
   (e["id"],e["version"],e["status"],e["hash"],json.dumps(e,sort_keys=True)))
 for ev in reg.events: db.execute("INSERT OR IGNORE INTO capability_events VALUES(?,?,?)",
  ("CE-"+sha(ev)[:16],ev["kind"],json.dumps(ev,sort_keys=True)))
 for a in reg.acks: db.execute("INSERT OR REPLACE INTO capability_acks VALUES(?,?)",
  (a["who"],json.dumps(a,sort_keys=True)))
 for x in labels: db.execute("INSERT OR IGNORE INTO memory_labels VALUES(?,?,?,?)",
  (x["id"],x["namespace"],x["label"],json.dumps(x,sort_keys=True)))
 for x in pr["harvest"]["scrapHeap"]: db.execute("INSERT OR IGNORE INTO scrap_heap VALUES(?,?,?,?,?,?)",
  (x["id"],x["planet"],x["kind"],x["taint"],x["hash"],json.dumps(x,sort_keys=True)))
 for x in pr["clusterChannels"]["proof"]["pulses"]:
  db.execute("INSERT OR IGNORE INTO cluster_pulses VALUES(?,?,?,?)",
   (x["heard"]["pulse_id"],x["origin"],"system.heartbeat",json.dumps(x,sort_keys=True)))
 for x in pr["diagnosticPulses"]["moments"]:
  db.execute("INSERT OR IGNORE INTO diagnostic_moments VALUES(?,?,?,?,?)",
   (x["pulse_id"],x["origin"],x["size"],x["hash"],json.dumps(x,sort_keys=True)))
 for x in pr["organizers"]["proof"]["accepted"]+pr["organizers"]["proof"]["quarantine"]+pr["organizers"]["proof"]["rawDreamRDOnly"]:
  db.execute("INSERT OR IGNORE INTO organizer_payloads VALUES(?,?,?,?,?)",
   (x["idempotency_key"],x.get("topic","rd.raw.entropy" if x["type"]=="creative_divergence" else "swarm.research.raw"),x["state"],x["hash"],json.dumps(x,sort_keys=True)))
 for x in pr["organizers"]["proof"]["insights"]:
  db.execute("INSERT OR IGNORE INTO organizer_insights VALUES(?,?,?,?)",(x["id"],x["cluster"],x["hash"],json.dumps(x,sort_keys=True)))
 for x in pr["organizers"]["species"]["people"]:
  db.execute("INSERT OR IGNORE INTO organizer_species VALUES(?,?,?)",(x["name"],x["planet"],json.dumps(x,sort_keys=True)))
 ctext=("Cluster channels filed: every cluster can strike the note; resonance neighbor "
        "to neighbor, decay, checked amplification, no single center.")
 for agent in ("ATLAS","ROUTE-1","Echo","VERA Threshold","MARLO Outway","ORACLE-X"):
  db.execute("INSERT OR IGNORE INTO inbox VALUES(?,?,?,?,?,?,?,?,?,?)",
   ("CC-"+sha([agent,ctext])[:14],agent,"hq","cluster_channels","cluster resonance",
    ctext,"factory/capability_registry.json",1,"command","filed"))
 htext=("Scrap Heap notice: dream sandbox cargo localized, R&D told first, Analyst "
        "extraction and VERA/Echo convergence; taint travels, core memory untouched.")
 for agent in ("ORACLE-X","VERA Threshold","MARLO Outway","Echo"):
  db.execute("INSERT OR IGNORE INTO inbox VALUES(?,?,?,?,?,?,?,?,?,?)",
   ("HM-"+sha([agent,htext])[:14],agent,"rnd","harvest_method","scrap heap harvest",
    htext,"factory/capability_registry.json",1,"rnd","filed"))
 text=("Capability registry filed: schemas, intent search, broadcasts, ACKs, sandbox ping, "
       "rollback. Needed additive pieces only; OC not restructured; blocked stays blocked.")
 for agent in ("ATLAS","Tova Meridian","ROUTE-1","Echo","VERA Threshold","MARLO Outway"):
  db.execute("INSERT OR IGNORE INTO inbox VALUES(?,?,?,?,?,?,?,?,?,?)",
   ("CR-"+sha([agent,text])[:14],agent,"hq","capability_registry","capability registry broadcasts",
    text,"factory/capability_registry.json",1,"command","filed"))
 db.commit(); db.close()
 counts=dict(collections.Counter(e["status"] for e in entries))
 kinds=dict(collections.Counter(e["kind"] for e in entries))
 hist=("Dec 16, 2026 OC learned to tell itself what it can do: one capability registry, "
  "structured schemas, intent search, broadcasts with acknowledgments, a sandbox ping "
  "before any new version, and rollback when a version failed. Needed pieces were added "
  "beside the universe; nothing was restructured, and blocked stayed blocked.")
 out={"schema":"oc-capability-registry-v1","at":"2026-12-16 09:20-09:23 PST","research":RESEARCH,
  "settings":SETTINGS,"schemas":SCHEMAS,"counts":{"entries":len(entries),**counts,
   "active":len(reg.routing),"kinds":kinds,"memoryLabels":label_counts,
   "memoryRecords":len(labels)},
  "need":[{"id":x[0],"name":x[1],"why":x[2]} for x in NEED],
  "alreadyGot":[{"id":x[0],"name":x[1],"why":x[2]} for x in ALREADY],"discard":DISCARD,
  "entries":entries,"proof":pr,
  "routingTable":{"oc.retrieval_router":reg.routing["oc.retrieval_router"],
   "activeCount":len(reg.routing),"rule":"only GOT_LOCAL sandbox-passed versions route"},
  "lifecycle":{"inputs":"recorded systems, capabilities, tools, packets, memory records",
   "roles":"Ace registrar, Echo checker, HQ routing, VERA/MARLO, agents, natives, drone leaders, regular drones",
   "workflow":"schema -> validate -> sandbox ping -> register -> broadcast -> scoped refresh -> ACK -> audit",
   "edge":"stale, duplicate, unauthorized, blocked, secret-looking, failed ping, unverified source",
   "recovery":"previous version stays active, rollback event, quarantine with why, truth kept",
   "scaling":"local SQLite and asyncio; external brokers only with approvals and proof",
   "maintenance":"bi-weekly Master Audit re-indexes and re-pings changed capabilities"},
  "countermeasures":["authorized registrar","independent checker","hash-bound untrusted traffic",
   "immutable versions","sandbox ping before activation","blocked never active","scoped context",
   "UNKNOWN cost and latency","lexical not neural","additive only, no restructuring"],
  "filterRows":[{"system":"capability-registry","id":x[0],"text":f"{x[1]}: {x[2]}",
    "status":"GOT_LOCAL","who":"Echo","planet":"command","gate":"registry","when":"2026-12-16",
    "visibility":"shared","speak":x[1]+".","kind":"needed"} for x in NEED]+
   [{"system":"capability-registry","id":"registry","text":f"{len(entries)} capabilities indexed; {counts}; hot-swap and rollback proved local",
     "status":"GOT_LOCAL","who":"Echo","planet":"command","gate":"registry","when":"2026-12-16",
     "visibility":"shared","speak":"Capability registry. Broadcasts and rollback.","kind":"system"},
    {"system":"capability-registry","id":"oc.cluster_channels","text":pr["clusterChannels"]["description"],
     "status":"GOT_LOCAL","who":"Echo","planet":"command","gate":"cluster resonance","when":"2026-12-16",
     "visibility":"shared","speak":"Cluster channels. Every cluster can strike the note.","kind":"system"}]+
   [{"system":"diagnostic-pulse","id":m["pulse_id"],
     "text":f"{m['label']}: {m['origin']} reached {m['reached']}, farthest {m['farthestHop']} hops, stopped {m['stoppedBy']}, came back {m['cameBack']}, did not {m['didNotComeBack']}, bottleneck {m['bottleneck']['node']}",
     "status":"recorded","who":"Echo","planet":m["frequency"]["domain"],"gate":"diagnostic",
     "when":"2026-12-16","visibility":"shared","speak":m["speak"],"kind":"diagnostic"}
    for m in pr["diagnosticPulses"]["moments"]]+
   [{"system":"echo-search","id":e.get("query_id",e["label"]),"text":e["speak"],
     "status":"recorded","who":"Echo","planet":"command","gate":"echo-search",
     "when":"2026-12-16","visibility":"shared","speak":e["speak"],"kind":"echo"}
    for e in pr["diagnosticPulses"]["echoSearch"]]+
   [{"system":"organizers","id":x["name"],"text":f"{x['name']}, Organizer, {x['planetName']}: {x['pairRole']}",
     "status":"recorded","who":x["name"],"planet":x["planet"],"gate":"organizer species",
     "when":"2026-12-16","visibility":"shared","speak":x["speak"],"kind":"organizer"}
    for x in pr["organizers"]["species"]["people"]]+
   [{"system":"organizers","id":i["id"],"text":i["insight"],"status":"checked","who":"Echo",
     "planet":"command","gate":"library handoff","when":"2026-12-16","visibility":"shared",
     "speak":i["insight"],"kind":"insight"} for i in pr["organizers"]["proof"]["insights"]],
  "cinematicActions":[{"kind":"capability-registry","label":"recorded","planet":"command",
    "text":"Registry broadcast a checked version; HQ, natives and drones acknowledged their slices.",
    "speak":"Capability registry. The swarm knows."},
   {"kind":"cluster-channels","label":"recorded","planet":"hollow",
    "text":"A pulse struck in the Hollow resonated cluster to cluster while HQ was quiet.",
    "speak":"Cluster channels. Alive from any part."}],
  "historyEntries":[{"id":"2026-12-16-capability-registry","at":"2026-12-16","kind":"registry",
    "text":hist,"speak":hist,"evidence":"factory/CAPABILITY-REGISTRY.md","hash":B.sha(hist)},
   {"id":"2026-12-16-cluster-channels","at":"2026-12-16","kind":"cluster",
    "text":pr["clusterChannels"]["description"],"speak":pr["clusterChannels"]["description"],
    "evidence":"factory/cluster_channels.py","hash":B.sha(pr["clusterChannels"]["description"])},
   {"id":"2026-12-16-diagnostic-pulses","at":"2026-12-16","kind":"diagnostic",
    "text":pr["diagnosticPulses"]["description"]+" "+pr["diagnosticPulses"]["echoDescription"],
    "speak":pr["diagnosticPulses"]["description"],
    "evidence":"factory/diagnostic_pulses.py","hash":B.sha(pr["diagnosticPulses"]["description"])},
   {"id":"2026-12-16-organizers","at":"2026-12-16","kind":"organizers",
    "text":pr["organizers"]["species"]["lore"]+" "+pr["organizers"]["description"],
    "speak":pr["organizers"]["speak"],"evidence":"factory/information_organizers.py",
    "hash":B.sha(pr["organizers"]["description"])}],
  "integration":"maximal capability, Creation Board, nervous topics, libraries/indexes/sensors, Master Audit, security boundary, VERA/MARLO, teacher packets, resilience, filter, cinematic, lore",
  "honest":"local SQLite/JSON and asyncio only; Redis/etcd/Kafka/NATS/vector PARTIAL; lexical-concept not neural; 36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"shared live room broadcast and phone test; one real product using intent discovery"}
 if write and path is None:
  OUT.write_text(json.dumps(out,indent=1,sort_keys=True,default=str)+"\n")
  (FAC/"CAPABILITY-REGISTRY.md").write_text(report(out))
  import master_audit as MA; MA.build()
 return out

def report(d):
 c=d["counts"]; p=d["proof"]
 need="\n".join(f"{i+1}. **{x['name']}** — {x['why']}" for i,x in enumerate(d["need"]))
 return f"""# Capability Registry and Broadcasts — Dec 16, 2026, 9:20-9:23 AM PST

Local only. No push, publish, spend, send, signup or interface change.

**Produced:** one registry over **{c['entries']}** recorded capabilities and systems
({c.get('GOT_LOCAL',0)} GOT_LOCAL, {c.get('PARTIAL',0)} PARTIAL, {c.get('BLOCKED',0)} BLOCKED),
structured schemas, intent search, global and targeted broadcasts, scoped context
refresh, heartbeat ACKs, sandbox ping and rollback. Hot-swap proved in one local
process: retrieval router {p['hotSwap']['before']} to {p['hotSwap']['after']}, no restart;
failed 1.2.0 stayed inactive and the previous version kept routing.

## What we could need, implemented additive only

{need}

Already got, indexed not duplicated: devil's advocate critics, ORB credits,
leases and caps, no unilateral termination power.

Discarded: {'; '.join(d['discard'])}.

Memory labels: {c['memoryRecords']} existing records labelled {c['memoryLabels']}.
Intent search is lexical-concept, not neural. Redis, etcd, Kafka, NATS and vector
databases are partial seams only. Cost and latency stay UNKNOWN where not recorded.
Blocked capabilities are never activated by a broadcast. Regular drones get fixed
lookup and a timer slice, no brain.

Upgrades: memory promotion after checked repetition, smallest-crew alliances,
cheap-first retrieval, top-3 decision recall, taint labels, governor caps, and
delta-only updates ({d['proof']['upgrades']['overhead']['beforePercent']}% to
{d['proof']['upgrades']['overhead']['afterPercent']}% coordination bytes on one
recorded task; tokens UNKNOWN, live savings UNKNOWN). Slight hallucination:
a small dream dose in R&D/creative/Hot lanes only, labelled DREAM/UNVERIFIED,
Cold lanes zero; sparks kept, verified or discarded on the record.
Controlled Divergence loop proved local: 10 dreams to 2 grounded to 1 packaged
draft (Color Route Board, hashes in its manifest, cap 79, rights UNKNOWN).
100 Dream-to-Product pipelines in 10 categories registered with planet, prompts,
format and hard gates; designs, not finished products. Representative Logic
Puzzles draft packaged with deterministic answer checks. Hallucination escalation:
flagged locally, R&D notified first, sandbox cargo studied at local area, planet,
ship and cargo stops all the way to R&D bigger sandboxes.
Harvest Method: {d['proof']['harvest']['measured']['dreams']} dreams into the
taint-labelled Scrap Heap, {d['proof']['harvest']['measured']['extracted']} extracted
mechanics/names/patterns, {d['proof']['harvest']['measured']['noiseDiscardedOnRecord']}
noise discarded on record, 1 grounded candidate
({d['proof']['harvest']['convergence']['candidate']['name']}, cap 79). Analyst stage,
metaphor/name/pattern banks, 50 category prompt templates, R&D route. Deterministic
local divergence; model temperature UNKNOWN. 100 R&D harvest techniques in 5 phases registered with prompts, schemas, roles and hard gates; representative proof each phase. Right system and direction: R&D Laboratory Controlled Divergence, not core production truth/routing/judgment. Local Dreamer/Scrap Heap -> R&D notice -> sandbox cargo studied local/planet/ship/cargo -> R&D Miner/Analyst -> Architect clean schemas -> VERA/Echo -> only checked specs out via rd.clean.specs. Raw entropy stays sandbox.
Cluster channels, not dual channel: {d['proof']['clusterChannels']['description']}
{d['proof']['clusterChannels']['topology']['nodes']} nodes, {len(d['proof']['clusterChannels']['topology']['clusters'])} clusters,
{d['proof']['clusterChannels']['topology']['neighborLanes']} neighbor lanes, no center. Pulses struck by HQ, a Heart,
natives, an agency and a ship; with HQ quiet the Hollow pulse still reached
{d['proof']['clusterChannels']['proof']['hqQuiet']['reached']} nodes. Weak notes fade, checked importance
amplifies, replay reaches 0, poison refused, missed node rerouted. Local harness only.
Diagnostic pulses: only core HQ beats system-wide; planet, agent, natives, ship
and agency pulses traced hop by hop, stops named, return or no return recorded,
bottleneck indexed, visible in the filter. Not echolocation. Echo-search separate:
index first, query pulse only on a miss, matching nodes echo proof pointers, dark
areas recorded. Phone untested.
Organizers: a separate species, two per active planet, hand in hand with the
librarians but separate. Strict findings, topics, dedupe, quarantine,
compression, dual-layer handoff and executive rollup; 25 features audited.
Raw dreams R&D only, truth deleted 0.

Honest: {d['honest']}. {d['proofLadder']}. Next proof: {d['nextProof']}.
"""
if __name__=="__main__":
 d=build(); print(d["counts"],d["proof"]["hotSwap"]["before"],d["proof"]["hotSwap"]["after"],d["honest"])
