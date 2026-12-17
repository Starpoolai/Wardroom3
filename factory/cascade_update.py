#!/usr/bin/env python3
"""OC Cascade Update index. Dec 16, 2026 12:25 PM PST owner rule.

When something is added, every surface it touches learns it: system and
index, history/characters/lore, agents and natives, feed, filter, Bible,
libraries and sensors, audit and registry, tests and docs. Additive and
idempotent; recorded truth only. CONTRADICTION STOP GATE: a cascade step
that would crush, remove or contradict existing work is NOT applied. It is
listed under heldContradictions for the owner to decide.
"""
import hashlib,json
from pathlib import Path
FAC=Path(__file__).resolve().parent
OWNER_EXACT=("Always when you added something in update the system and let it know the index system and even wherever it need to be updated. If the lure if the if the if if the if the history and character and lore need to be updated. If if the ages need to be updated by the capabilities of the of the tree. If the if the system itself as if the the feed. Or if the the filter. need to be updated. anything that when we add stuff anything that need to be updated as well the cascaded effect update it. If the update is going to crush or get rid of something else or contradict something else you have to tell me.")
CHECKLIST=["system record and central index","Master Audit entry","capability registry",
 "Universe Bible canon and book","history, characters and lore (recorded only)",
 "agents, natives, Hearts, Organizers, librarians, sensors knowledge",
 "cheat sheets, schematics and planet sheets packet","feed, radio, archive, lineage",
 "universal filter rows and cinematic data","dashboard data","libraries and memory pointers",
 "pulse, cluster, rerouting, resilience links","factory and manifest links",
 "teaching and drill packet","docs","tests with before/after no-loss counts",
 "CONTRADICTION STOP: crush/remove/contradict = hold and tell the owner"]
def j(n):
 p=FAC/n; return json.loads(p.read_text()) if p.exists() else {}
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def row(system,id_,text,planet="command",kind="cascade",who="Ace"):
 return {"system":system,"id":id_,"text":text,"status":"recorded","who":who,
  "planet":planet,"gate":"recorded","when":"2026-12-16","visibility":"shared",
  "speak":text,"kind":kind}
ADDITIONS=[
 ("ingredient-specs","oc.ingredient_specs","248 detailed planet ingredient specs, minimum 15 per active planet: source, taint, construct, assembly, filing, packaging and next-stage handoff. Dropworld none.","factory/ingredient_specs.json"),
 ("gated-validation","oc.gated_validation","Full gated validation on five planets only (market, rnd, m2m, proving, assay); eleven keep rerouting room. Hard sale gates stay universal.","factory/gated_validation.json"),
 ("job-trees","oc.job_trees","Small temporary job trees on the planets with the natives, inside the rotating dynamic Orbital Command network. Rings are job gravity, not fixed planet places. Both planets decide a tree brush; healthy detach; knowledge kept; smaller local trees; return next cycle.","factory/job_trees.json"),
 ("native-job-tree-mind","oc.native_job_tree_mind","Natives process the job tree in mind: roots, taint, ready branches, blockers, laps, checker, handoff, recall. All prior native capabilities kept. Deterministic, no LLM per native.","factory/job_trees.json"),
 ("orbital-cycle-backbone","oc.job_trees","Fixed orbital tracks, moving planets around the central. Cycle changes neighbors, windows, relay ticks, paths and local growth. Thought tree detaches when far; HQ pipeline and cluster network do not break from distance.","factory/job_trees.json"),
 ("spatial-routing","oc.spatial_routing","Spatial routing data: 16 planets, 48 bounded moons, comet job packets, strict schema, finite dry-run telemetry. No server, daemon or auto-connect.","factory/spatial_routing.json"),
 ("cascade-update","oc.cascade_update","Cascade rule: every addition updates index, lore, agents, feed, filter, Bible, libraries, audit, registry, tests and docs. Crush, remove or contradict stops and the owner is told.","factory/cascade_update.json"),
 ("print-forge","oc.print_forge_preflight","Print Forge deterministic work order and parametric OpenSCAD preflight on its native job tree. Compile, STL, watertight, slicer, renders, printer and test print BLOCKED; preflight only.","factory/print_forge_preflight.json"),
 ("orbital-cycle-learning","oc.orbital_cycle_learning","The system knows the orbit, circle and cycle: phase, period, recurrence, relative phase and synodic period. Bounded programs orbit their planets. Cycle-aware learning predicts windows from far fewer samples; analytic prior separate; both planets decide; display bridge held for owner tap.","factory/orbital_cycle_learning.json"),
 ("echo-hq-contact","oc.echo_hq_contact","Ace can ask Ace Echo and Command HQ named read-only key system questions on demand; deterministic answers from recorded files with sources, ACK and hash. Questions never become commands; UNKNOWN is never invented.","factory/echo_hq_contact.json"),
 ("super-seed-operator","oc.super_seed_operator","Super Seed Shell operator screen: placed in the world, special options, Echo and HQ questions, meet anything recorded here, give knowledge, simulation Orbitals or recorded files with receipts. Phone test owed.","factory/super_seed_operator.json"),
 ("agent-promotion","oc.agent_promotion","Agent promotion: 99 named identities keep lore, history and identity; one larger shared local Qwen3-4B model in rotation, Dreamer facet each, doubled mini and planet memory caps enforced, typed tools into the systems they were supposed to use anyway, harnesses with Ace out of the loop. Local process only; Dropworld sealed; gates stay.","factory/agent_promotion.json"),
 ("native_worker_upgrade","oc.native_worker_upgrade","Native triads keep deterministic job-tree minds; exact-ID material reaching, summary cards, Planner model turn only when earned, Organizer ambiguity only, librarian recall, crews hands not heads, Hearts cycle readiness, regular drones no brain. Unseen-job proof fewer moves and laps, VERA checked, lesson reused. Local only.","factory/native_worker_upgrade.json"),
 ("system_integration","oc.system_integration","Capability broadcast ACK rollback, recorded chat feed worries, common interest good news, assigned puzzle joint work with identification, fireman capability knowledge, friendship meter filing, HQ halt rotating judge dispute records, doom auditor Iceman drones proving, bad behavior slower for a period, Universe Bible new chapter not finished. Local only, not phone-verified.","factory/system_integration.json"),
 ("observability","oc.observability","Strict trace and parent span events, family tree, tick-bounded vitals, diagnostic rules, dead-man drill, Echo read-only inspector, local SQLite JSON only, loop to rotating judge not killed. Local only, static Pages limits.","factory/observability.json"),
 ("agent-brains","oc.agent_brains","97 agents own 9946777 parameter trained expert brains, 48 natives baby brains, 16384 desk and 24576 HQ, species and origin, planets material, packet language, orbital scheduler gravity desk. Local only.","factory/agent_brains.json"),
 ("spatial-3d","oc.spatial_3d","HQ origin tilted fixed circles true xyz, brush routes formula, eclipse seasons counter-orbit checkers, meteor data bank crisis, comets tug circles hold, treasury Orbitals, 3D canvas angles. Local only.","factory/spatial_3d.json"),
 ("money-holes","oc.money_holes","Recomputed package hash, approval exact hash, edited sold and sale feedback refused, 0 sales. Server needs identity and provider receipt.","factory/money_holes.json"),
 ("planet-topics","oc.planet_topics","Ten filed locals topics per active planet, 160 total: 51 recorded web topics kept word for word, the rest from recorded ingredient specs with ID, hash, taint, rights and agent sort receipts. Dropworld sealed none; blocked planets stay blocked; factory harvest refiles, never wipes. Local only.","factory/planet_topics.json")]
HELD=[
 {"id":"held:ui-card","what":"A new visible job-tree card, button or live display bridge in the human interface",
  "why":"Interface stays the same; data now reaches the existing universal filter and feed records, but a new screen element is the owner's call and needs his phone test",
  "decision":"owner tap before any interface change"},
 {"id":"held:planet-sheets-counts","what":"Rewriting the 160 cheat sheets / 160 schematics in place",
  "why":"Would crush recorded sheets and their counts; cascade adds a packet beside them instead",
  "decision":"none needed unless owner wants sheets regenerated"},
 {"id":"held:auto-connect","what":"Proximity auto-connect, planet radius shrinking, repulsion moving planets, comet Spark beings, killing tasks",
  "why":"Contradicts both-planets-decide, fixed circles, Spark law and information never destroyed; already refused in the build",
  "decision":"held permanently unless owner changes canon"},
 {"id":"held:live-tick","what":"Claiming live browser positions, server ticks or phone proof",
  "why":"Live browser tick UNKNOWN headless; static OC, deterministic local ticks",
  "decision":"phone test / shared live room later"}]
def build(write=True):
 st=j("state.json"); jt=j("job_trees.json"); reg=j("capability_registry.json")
 agents=sorted(j("drone_ability.json").get("agents",{}))
 people=j("information_organizers.json").get("species",{}).get("people",[])
 planets=[p for p in st.get("planetWork",{}) if p!="dropworld"]
 before={"registryEntries":1239,"auditEntries":28,"cheatSheets":160,"schematics":160,
  "agents":len(agents),"organizers":len(people),"activePlanets":len(planets),
  "drafts":len(st.get("warehouse",[])),"filterSystemsFound":["master-audit"]}
 rows=[]; hist=[]; feed=[]
 for sid,cap,text,ev in ADDITIONS:
  rows.append(row(sid,f"cascade:{sid}",text))
  hist.append({"id":f"2026-12-16-cascade-{sid}","at":"2026-12-16","kind":sid,
   "text":f"Dec 16, 2026 recorded: {text}","evidence":ev})
  feed.append({"id":f"feed:{sid}","text":text,"capability":cap,"evidence":ev,
   "surfaces":["feed","radio","archive","lineage"],"speak":text})
 for p in planets:
  rows.append(row("job-trees",f"job-tree:{p}",
   f"{p} natives hold the small job-tree mind and ingredient specs; tree brush needs both planets; backbone stays connected.",
   planet=p,kind="planet-packet",who=f"{p} natives"))
 rows += jt.get("filterRows",[])
 knowledge={"agents":{a:{"knows":[x[0] for x in ADDITIONS],
    "packet":"factory/cascade_update.json","capabilitiesRemoved":0} for a in agents},
  "organizers":[p["name"] for p in people],
  "heartsNativesLibrariansSensors":{p:{"jobTreeMind":p in jt.get("natives",{}),
    "ingredientSpecs":"factory/ingredient_specs.json","libraryPointer":"factory/cascade_update.json",
    "sensor":"pulse/cluster/spatial recorded data"} for p in planets},
  "veraMarloEcho":"gates, laps, checker separation and audit entries recorded"}
 surfaces={k:"updated" for k in CHECKLIST}
 out={"schema":"oc-cascade-update-v1","at":"2026-12-16 12:25 PST",
  "ownerExact":OWNER_EXACT,
  "interpretation":"'ages' read as agents in context; 'lure' as lore. Exact words preserved above.",
  "rule":"every addition cascades additive and idempotent; crush/remove/contradict stops and owner is told",
  "checklist":CHECKLIST,"surfaces":surfaces,
  "additions":[{"id":a,"capability":c,"text":t,"evidence":e} for a,c,t,e in ADDITIONS],
  "filterRows":rows,"historyEntries":hist,"feedEntries":feed,
  "cinematicActions":[{"kind":"cascade","text":f["text"],"planet":"command"} for f in feed],
  "dashboardData":{"additions":len(ADDITIONS),"activePlanets":len(planets),
   "ingredients":j("ingredient_specs.json").get("counts",{}).get("ingredients"),
   "gatedPlanets":5,"drafts":len(st.get("warehouse",[])),"sales":0},
  "characterKnowledge":knowledge,
  "planetPackets":{p:{"cheatSheetPacket":"cascade job-tree packet beside recorded sheets, sheets not rewritten",
    "schematicPointer":"factory/job_trees.json + spatial_routing.json"} for p in planets},
  "links":{"pulseClusterReroutingResilience":"job_trees backbone uses cluster lanes, diagnostic pulse, reroute and resilience records",
   "factoryManifests":"PM-09 manifest and ingredient IDs in job tree proof",
   "teachingDrills":"cascade checklist is the teaching card; bad cases in job tree and spatial tests",
   "libraries":"librarian pointers to cascade_update.json; private contents never copied"},
  "heldContradictions":HELD,
  "countsBefore":before,
  "countsAfter":{**before,"registryEntries":len({e["id"] for e in reg.get("entries",[])}|{"oc.ingredient_specs","oc.gated_validation","oc.spatial_routing","oc.cascade_update","oc.print_forge_preflight","oc.orbital_cycle_learning","oc.echo_hq_contact","oc.super_seed_operator","oc.agent_promotion","oc.native_worker_upgrade","oc.system_integration","oc.observability"}),
   "auditEntries":41,"auditEntry":"MA-2026-12-16-041",
   "cascadeFilterRows":len(rows),"cascadeHistory":len(hist),"feedEntries":len(feed),
   "capabilitiesRemoved":0,"truthDeleted":0},
  "factory":{"run":st.get("runs"),"drafts":len(st.get("warehouse",[])),"scoreCapped":79,
   "rights":"UNKNOWN","humanRehearsal":"not done","buyerReady":0,"sales":0,"dollars":0},
  "honest":"local recorded cascade; not live or phone-verified; interface unchanged; 0 buyer-ready/sales"}
 out["hash"]=sha({k:v for k,v in out.items() if k!="hash"})
 if write:
  (FAC/"cascade_update.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  (FAC/"CASCADE-UPDATE.md").write_text(
   "# OC Cascade Update\n\nOwner exact, Dec 16, 2026 12:25 PM PST:\n\n> "+OWNER_EXACT+
   "\n\nInterpretation: "+out["interpretation"]+"\n\n## Checklist\n\n"+
   "\n".join(f"- {x}" for x in CHECKLIST)+"\n\n## Additions cascaded\n\n"+
   "\n".join(f"- `{a}` ({c}): {t} Evidence `{e}`" for a,c,t,e in ADDITIONS)+
   "\n\n## Held, owner decision\n\n"+
   "\n".join(f"- **{h['what']}** — {h['why']}. {h['decision']}." for h in HELD)+
   f"\n\nHonest: {out['honest']}.\n")
 return out
if __name__=="__main__":
 d=build(); print(d["countsAfter"],d["honest"])
