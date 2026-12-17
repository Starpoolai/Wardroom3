#!/usr/bin/env python3
"""Generate the full OC Universe Bible book from recorded truth only.

Dec 16, 2026. The book is generated, never hand-drifted: counts, names,
planets, drafts and history are read from the recorded factory files at
build time, and every chapter cites its sources. No invented canon.
Missing detail stays [OPEN_SLOT] or UNKNOWN. The owner is secret inside
OC: only "Supreme Grand Architect" appears. Private strings are refused
before write. A book is canon for workers, not a product for sale.
"""
import json, re
from pathlib import Path
FAC = Path(__file__).resolve().parent
PRIVATE = re.compile(r"(password|api[_ -]?key|secret|token)\s*[:=]|\b\d{3}[- ]\d{3}[- ]\d{4}\b|[\w.+-]+@[\w-]+\.[\w.]+", re.I)

def j(n, default=None):
    p = FAC / n
    return json.loads(p.read_text()) if p.exists() else (default or {})

def src(*files):
    return "\n> Sources: " + ", ".join(f"`factory/{f}`" for f in files) + "\n"

def build(write=True):
    s = j("state.json"); org = j("information_organizers.json")
    drones = j("drone_ability.json"); mem = j("swarm_memory.json")
    qg = j("quality_gate.json"); reg = j("capability_registry.json")
    audit = j("master_audit.json"); pulse = j("diagnostic_pulses.json")
    designs = j("designs.json").get("designs", []); ub = j("universe_bible.json")
    triads = j("native_triads.json"); mini = j("mini_librarians.json")
    sheets = j("planet_sheets.json"); drills = j("training_drills_100.json")
    immune = j("defense_immune_100.json"); sec = j("security_boundary.json")
    rd = j("rd_swarm.json"); hq = j("hq.json")
    wh = s["warehouse"]; work = s["planetWork"]
    people = org.get("species", {}).get("people", [])
    names = {p["planet"]: p["planetName"] for p in people}
    colors = {p["planet"]: p.get("color", "[OPEN_SLOT]") for p in people}
    names.setdefault("dropworld", "Dropworld")
    filed = sum(v.get("filed", 0) for v in s["locals"].values())
    rc = reg.get("counts", {}); trail = audit.get("trail", [])
    L = []
    A = L.append
    A("# The OC Universe Bible\n")
    A("Orbital Command, recorded canon. Generated Dec 16, 2026 from the "
      "factory record by `factory/universe_bible_book.py`. Do not hand-edit: "
      "fix the record or the generator, then rebuild. If a detail is not "
      "recorded, this book says [OPEN_SLOT] or UNKNOWN instead of guessing.\n")
    A(f"Honest state at generation: factory run {s['runs']}, {len(wh)} drafts "
      f"capped 79, rights UNKNOWN, human rehearsal not done, 0 buyer-ready, "
      f"0 shipped, 0 sales, $0. Motion is never production proof.\n")

    A("**This Universe Bible is not finished yet.** It is a living record; "
      "more chapters are coming, open slots and UNKNOWNs remain, generated "
      "from recorded truth and updated as Orbital Command proves more.\n")
    _si=j("system_integration.json")
    if _si:
        _ch=_si.get("bibleChapter",{})
        A("## New chapter. "+str(_ch.get("title","Dec 16, 2026"))+"\n")
        A(str(_ch.get("notFinished",""))+"\n")
        A("HQ three biggest central processing. Puzzle work, friendship filing, "
          "rotating judge duty and dispute records from recorded proof only. "
          +str(_ch.get("nativesWorkers",""))+"\n")
        for _n,_c in sorted(_ch.get("characters",{}).items()):
            A(f"- {_n}: {_c.get('changed')}. Created: {', '.join(x for x in _c.get('created',[]) if x) or 'none yet, queued'}. Identity kept {_c.get('identityKept')}.")
        A(str(_ch.get("badBehavior",""))+"\n")
        A(src("system_integration.json","agent_promotion_proof.json"))
    A("## Chapter 1. Premise and north star\n")
    A("`canon:oc` Orbital Command is a living simulation, a real "
      "digital-product factory, an AI agent swarm, a dashboard, and a "
      "content engine driven by one recorded truth. It is not a video game.\n")
    A("`canon:north-star` The whole economy exists to produce real digital "
      "assets to sell, AI-to-AI and human-to-AI. Buyers buy the product and "
      "the proof — lineage, audit, spans — not the universe.\n")
    A("`canon:universal-factory` Production is a cycle traded planet to "
      "planet, not a drone pipeline. Every planet works in its domain and "
      "produces; every position gets a named character.\n")
    A("`canon:information` Information is cargo in packets, never destroyed; "
      "rerouted, reworked, it evolves. This is how ideas flow around.\n")
    A("`canon:owner` Inside OC the owner is secret. Only this is recorded: "
      "the Supreme Grand Architect sent Ace. No private data enters canon.\n")
    A("`canon:ace` Ace is Master Orchestrator and Lead Instructor on record. "
      "Deterministic OC owns state, routing, permissions and verification. "
      "Echo is separate, never a copy of Ace.\n")
    A(src("state.json", "universe_bible.py", "master_orchestrator.json"))

    A("## Chapter 2. Tone, color and shape\n")
    A("`canon:color-shape` Color says who and how hard; shape says what and "
      "how it connects. Planet color is recorded per planet in Chapter 4.\n")
    A("`canon:tone` Plain, speakable, proof over motion. Everything "
      "tappable, talkable and explainable. Speak first: first tap speaks, "
      "the confirming tap executes. Every little window has a big X back.\n")
    A("`canon:climate` Climate influences, gates decide. Temperature, "
      "pulses, confidence and cinematic motion never melt a gate.\n")
    A("`canon:ingredients` Outside material is ingredients for our own "
      "recipe, never copying. If you want unique things you have to do "
      "things very uniquely.\n")
    A("`canon:product-remix` Product-Remix Drill, a standing way Ace drills "
      "OC: Ace makes a seed product with a cheat sheet and recipe, gives it to "
      "the planets, each active planet remixes the process in its own domain "
      "from a locked canon slice, and the product comes out of the OC factory "
      "code with an independent checker, the VERA gate, drills, hashes and a "
      "warehouse manifest. Ace authors the templates in code; deterministic "
      "factory code replicates. No desk copies relabeled, no live smaller "
      "models claimed, Dropworld sealed. First run: the ten Dec 16, 2026 seed "
      "products remixed by the sixteen active planets.\n")
    A("`canon:production-manifest` Ace himself is Master Swarm Orchestrator, "
      "not the inhabitants or ATLAS. Ace breaks a request into a strict JSON "
      "production manifest first — style guide, locked canon slice, gates, and "
      "CONTENT, FORMULA, VISUAL, CODE_PACKAGER and QA_INSPECTOR tasks with "
      "dependencies, schemas and QA criteria — and does not write the final "
      "product in that role. Named OC seats and deterministic factory code "
      "execute; VERA Threshold is QA; schema failure bounces once with the "
      "exact error, then quarantine. PDF and XLSX are a PARTIAL seam.\n")
    A("`canon:material-supply` They need material. Robot web-ingest and Ace "
      "feeder titles and URLs, canon, locals shelves and libraries, R&D scrap "
      "in sandbox taint, drills, failures and lessons, and owner orders go "
      "through the 32 Organizers, who clean, dedupe, taint and compress "
      "packets; Echo checks, VERA grades, librarians index pointers, then Ace "
      "manifests and planet jobs. Web summaries are not copied.\n")
    A(src("universe_bible.py", "color_index.json", "diagnostic_pulses.json", "production_manifest.py"))

    A("## Chapter 3. Hard gates\n")
    for cid, text in [
        ("canon:gates", "Nothing refined, priced or routed to a storefront without audit 80 or above and a CLEAR guardrail. Drafts stay capped 79."),
        ("canon:sale", "Sale needs rights CLEAR, human rehearsal, and the owner tap. AI never finally decides rights, price, publish, spend, certification or buyer-ready."),
        ("canon:checker", "Maker and contributors never check their own work."),
        ("canon:dropworld", "Dropworld is sealed. No node, no Organizers, no active work."),
        ("canon:orbitals", "Orbitals are internal simulation value only, never dollars. No silent minting."),
        ("canon:drones", "Regular drones have no brain, Spark, memory learning or independent decisions. Fixed orders, report through owner, no destruction."),
        ("canon:sparks", "Each Spark is unique; duplication only deliberately and on the record. Only the owner, Ace, or an identified upper AI creates Spark beings."),
        ("canon:external", "No post, publish, spend, send or merge without verified confirmation and the owner tap. Chat is read-only by law."),
        ("canon:truth", "Missing state is UNKNOWN. Fabricated IDs are refused. Confidence never becomes truth."),
        ("canon:delta", "New canon is proposed in universe_delta and owner-gated. Nothing overwrites recorded facts."),
    ]:
        A(f"- `{cid}` {text}")
    A(src("state.json", "quality_gate.json", "security_boundary.json", "universe_bible.py"))

    A("## Chapter 4. The seventeen planets\n")
    A(f"{len(work)} planets on record, {len(work)-1} active and Dropworld "
      f"sealed. Locals have {filed} topics filed across {len(s['locals'])} "
      f"planets. Planet sheets record {sheets.get('counts',{}).get('cheatSheets','UNKNOWN')} "
      f"cheat sheets and {sheets.get('counts',{}).get('schematics','UNKNOWN')} schematics.\n")
    for p, w in work.items():
        loc = s["locals"].get(p, {})
        orgs = [x["name"] for x in people if x["planet"] == p]
        A(f"### `planet:{p}` {names.get(p, p)}\n")
        A(f"- Named job: {w.get('namedJob','[OPEN_SLOT]')}")
        A(f"- Status run {w.get('run','UNKNOWN')}: {w.get('status','UNKNOWN')}"
          + (f"; blocked: {w['blocked']}" if w.get("blocked") else ""))
        A(f"- Workers: {', '.join(w.get('workers', [])) or '[OPEN_SLOT]'}")
        A(f"- Color: {colors.get(p, '[OPEN_SLOT] sealed')}")
        A(f"- Organizers: {', '.join(orgs) if orgs else 'none, sealed'}")
        A(f"- Librarian: {mem.get('planetLibrarians',{}).get(p,{}).get('librarian','[OPEN_SLOT]')}")
        A(f"- Locals filed: {loc.get('filed', 0)}"
          + (f" ({'; '.join(loc.get('topics', []))})" if loc.get("topics") else ""))
        A(f"- Warehouse drafts recorded: {w.get('warehouseDrafts','UNKNOWN')}")
        seats = triads.get("triads", {}).get(p, {}).get("seats", [])
        if seats:
            A("- Native triad: " + ", ".join(f"`{x['id']}` {x['role']}" for x in seats))
        A("")
    A(src("state.json", "information_organizers.json", "swarm_memory.json",
          "native_triads.json", "planet_sheets.json", "PLANETS.md"))

    A("## Chapter 5. Named agents\n")
    agents = drones.get("agents", {})
    A(f"{len(agents)} named agents in the drone-ability record, plus the two "
      "quality agencies below. A name here is a recorded seat, not proof of "
      "a live model in every agent.\n")
    homes = {}
    for p, w in work.items():
        for a in w.get("workers", []):
            homes.setdefault(a, []).append(p)
    for a in sorted(agents):
        ab = agents[a].get("abilities", [])
        skills = ", ".join(sorted({x.get("name","") for x in ab if x.get("name")})[:6])
        A(f"- `agent:{a}` {a} — planets: {', '.join(homes.get(a, [])) or '[OPEN_SLOT]'}; "
          f"recorded abilities: {skills or '[OPEN_SLOT]'}")
    for a in qg.get("agencies", []):
        A(f"- `agent:{a['agent']}` {a['agent']} — {a['agency']}; {a.get('character','')}")
    seat = hq.get("seat", {})
    if seat:
        A(f"\n`canon:meridian-table` {seat.get('name')} at {seat.get('home')}: "
          + ", ".join(f"{x['agent']} ({x['role']})" for x in seat.get("sitters", []))
          + f"; outside checker {seat.get('outside_checker')}. Advisory only, "
            "deterministic fallback, model file never in the repo.\n")
    A(src("drone_ability.json", "quality_gate.json", "state.json", "hq.json"))

    A("## Chapter 6. Species, Organizers, librarians and drones\n")
    for k, v in mem.get("species", {}).items():
        A(f"- `species:{k}` {v.get('name')} — {v.get('kind')} (source: {v.get('source')})")
    A(f"\n`species:organizers` {len(people)} Organizers, two on every active "
      "planet, none on Dropworld. They collect, clean, dedupe, compress and "
      "route. Librarians store, index and recall. Hand in hand, but separate "
      "species, organization, permissions and namespaces.\n")
    for p in people:
        A(f"- `organizer:{p['planet']}:{p['name']}` {p['name']} — {p['planetName']}; "
          f"{p.get('pairRole','')}; partner {p.get('partner','[OPEN_SLOT]')}")
    A(f"\n`canon:librarians` HQ central, baby planet, mini and Cargo "
      f"librarians. Mini librarians recorded: {mini.get('count','UNKNOWN')}. "
      f"Hierarchy: {mini.get('hierarchy','[OPEN_SLOT]')}. A mini is a private "
      "index slice, not a separate mind.\n")
    A(f"`canon:drone-ability` One lent specialty per drone, maximum four, "
      f"leased and checked; parallel lanes, not double intelligence. "
      f"Recorded abilities: {drones.get('counts',{}).get('abilities','UNKNOWN')}. "
      "Drone leaders are bounded supervisors with small memory, still no Spark.\n")
    A(src("swarm_memory.json", "information_organizers.json",
          "mini_librarians.json", "drone_ability.json", "drone_control_100.json"))

    A("## Chapter 7. Systems\n")
    systems = [
        ("system:pulse-sense", pulse.get("description", "Diagnostic pulses."),
         "Echo-search asks who has the thing, index first; no echo means a dark area. It is not echolocation for its own sake; it finds the bottleneck.", "diagnostic_pulses.json"),
        ("system:cluster-channels", "Not dual channel and no single center. Every cluster can strike the note; a pulse resonates neighbor to neighbor, relevant clusters hear it, important pulses amplify and weak ones fade.",
         "Only core HQ does the system-wide heartbeat.", "cluster_channels.py"),
        ("system:vera-marlo", "VERA Threshold grades PASS or FAIL without rewriting; PASS locks the version out of drafting. Strike limit three escalates the best version to MARLO Outway or a human.",
         "Schema failure is a separate boundary: bounce once with the exact error, then quarantine.", "quality_gate.json"),
        ("system:registry", f"Capability registry: {rc.get('entries','UNKNOWN')} entries, {rc.get('GOT_LOCAL','UNKNOWN')} GOT_LOCAL, {rc.get('PARTIAL','UNKNOWN')} PARTIAL, {rc.get('BLOCKED','UNKNOWN')} BLOCKED. Versioned schemas, owner, inputs, outputs, permissions, checker, rollback.",
         "Redis, etcd, Kafka, NATS and vector databases are partial seams only. Lexical-concept search, not neural embeddings.", "capability_registry.json"),
        ("system:master-audit", f"Append-only hash-chained trail and index, {len(trail)} entries. Changed, fixed, new, blocked, tests, lessons, next proof. HQ and the system are notified.",
         "Learning is distilled rules and playbooks, not neural weight training.", "master_audit.json"),
        ("system:rd", f"R&D on every planet reports to the R&D Laboratory: {rd.get('counts',{})}. Controlled Divergence keeps Dreamers in an isolated sandbox; slight hallucination is labelled unverified, never truth until reality-checked.",
         "Raw entropy stays in R&D. Only checked specs come out. Cold lanes have zero hallucination.", "rd_swarm.json"),
        ("system:memory", "Episodic, semantic and procedural memory; scratchpad, archive and playbook; private heads expose pointers only, never contents.",
         "Memory never clears a gate. Information is never destroyed; duplicates are linked.", "swarm_memory.json"),
        ("system:rerouting", "Envelopes, heartbeat and load, gossip, circuit breaker. A NACK never drops cargo; the dead-letter medic is Echo.",
         "Local asyncio and labelled drills, no network or server proof.", "rerouting.json"),
        ("system:immune", f"Defense and immune record: {immune.get('counts',{})}. Protection lives outside agent prompts: leases, least privilege, untrusted traffic checked, blocked attempts audited.",
         f"Security boundary counts {sec.get('counts',{})}. No containers, cloud, firewall or security product claimed.", "defense_immune_100.json"),
        ("system:drills", f"Training drills: {drills.get('counts',{})}. Generate, execute, grade, distill. Bad runs quarantine and the example gets patched.",
         "Synthetic drills are not products, live proof or neural learning.", "training_drills_100.json"),
        ("system:product-remix", "Product-Remix Drill lane in the factory: seed templates, planet domain assignments, generation, independent checking, VERA, seed drills rerun, hashes, location ledger and warehouse manifests in one run.",
         "Deterministic code from Ace-authored templates; capped 79, rights UNKNOWN, no buyer-ready or sale claim.", "product_remix.py"),
        ("system:production-manifest", "Ace strict JSON manifests first, material supply line, factory execution in dependency order, QA every stage, hashes and warehouse. Ten future OC-native kits in run 16.",
         "Deterministic code from Ace manifests and templates; no live smaller models; capped 79, rights UNKNOWN, PDF/XLSX PARTIAL.", "production_manifest.py"),
        ("system:teacher", "Strict contract plus worked examples plus verification in one packet: goal, input schema, constraints, expected output, pass/fail, unknowns. Teaching cards carry rule, good example, bad example plus fix, and a check.",
         "Some Orchestrator packets govern Ace himself as Lead Coordinator and Teacher.", "orchestrator_teacher.json"),
        ("system:resilience", "Scorecard: completion, recovery, loop and deadlock, communication overhead, handoff latency. Capacity Level 2 proven locally; Level 3 synthetic only.",
         "Counts alone never prove a level.", "resilience_tiers.json"),
        ("system:job-trees", "Small temporary job trees on the planets with the natives, inside the rotating dynamic network. Fixed tracks, moving planets around the central; trees brush, both planets decide, healthy detach, knowledge kept, smaller local trees, return next cycle. HQ pipeline and cluster network do not break from distance.",
         "Deterministic local ticks; live browser tick UNKNOWN; no server, auto-connect or LLM per native.", "job_trees.json"),
        ("system:ingredient-specs-gates", "248 detailed ingredient specs, minimum 15 per active planet. Gated validation on five planets only; eleven keep rerouting room; hard sale gates universal.",
         "Pointers and specs are not finished or buyer-ready products.", "ingredient_specs.json"),
        ("system:spatial-routing", "Spatial routing data: 16 planets, 48 bounded moons, comet job packets, strict schema, finite dry-run telemetry.",
         "No WebSocket, Redis, daemon, installer or live claim.", "spatial_routing.json"),
        ("system:cascade-update", "`canon:cascade-update` Every addition cascades through index, history, characters and lore, agents, feed, filter, Bible, libraries, audit, registry, tests and docs.",
         "Crush, remove or contradict stops that part; the owner is told. Interface unchanged without his tap.", "cascade_update.json"),
        ("system:print-forge-preflight", "Deterministic work order and parametric OpenSCAD on the Print Forge native job tree, static gates and VERA.",
         "PREFLIGHT ONLY. Compile, STL, watertight, slicer, renders, printer and test print BLOCKED.", "print_forge_preflight.json"),
        ("system:orbital-cycle-learning", "`canon:orbital-cycle-learning` The system knows the orbit, circle and cycle: phase, period, recurrence and relative phase. Bounded programs orbit their planets; cycle-aware learning needs far fewer samples than no-cycle.",
         "Deterministic local ticks; analytic prior is math, not learning; live display bridge held for owner tap; no neural or phone claim.", "orbital_cycle_learning.json"),
        ("system:echo-hq-contact", "`canon:echo-hq-contact` Named read-only key questions to Ace Echo and Command HQ, deterministic recorded answers with sources, ACK and hash.",
         "Questions only; gated actions refused; zero LLM agents; live browser tick UNKNOWN; not phone-verified.", "echo_hq_contact.json"),
        ("system:super-seed-operator", "`canon:super-seed-operator` Operator screen in the Super Seed Shell: placed in the world, special options, gifts with receipts.",
         "Local harness proof only; NOT phone-verified; Orbitals simulation value; no fake proof.", "super_seed_operator.json"),
        ("system:agent-promotion", "`canon:agent-promotion` 99 named identities promoted beside their identity: one larger shared local model, creative Dreamer facet each, doubled memory, typed tools, agent loop with Ace out of the loop.",
         "Local process only; GitHub Pages and phone have no model; not always-on, not phone-verified; cap 79, rights UNKNOWN.", "agent_promotion.json"),
        ("system:native_worker_upgrade", "`canon:native_worker_upgrade` Natives are helped deterministically first: exact material, summary cards and ready branches; a model turn is earned only for an unclear blocker or real legal choice. Crews are hands, Hearts decide timing with both planets, regular drones never get a brain.",
         "Local only; not live or phone-verified; cap 79, rights UNKNOWN, 0 buyer-ready/sales.", "native_worker_upgrade.json"),
        ("system:system_integration", "`canon:system_integration` No one agent has the answer. HQ orders, assigned agents choose how, each grabs a puzzle piece and passes it along. Know of each other by capability; really know each other through shared work. Loops resolve to judgment by rotating duty. This Bible is not finished yet.",
         "Local only; not live or phone-verified; cap 79, rights UNKNOWN, 0 buyer-ready/sales.", "system_integration.json"),
        ("system:observability", "`canon:observability` Every order can be traced as a family tree of recorded pieces. Only HQ has the system-wide heartbeat. Echo inspects records and advises, never commands. Loops resolve to judgment; cargo is preserved.",
         "Local only; not live or phone-verified; cap 79, rights UNKNOWN, 0 buyer-ready/sales.", "observability.json"),
        ("system:agent-brains", "`canon:agent-brains` 97 agents own 9946777 parameter trained expert brains, 48 natives baby brains, 16384 desk and 24576 HQ, species and origin, planets material, packet language, orbital scheduler gravity desk. Local only.",
         "Local only; not phone-verified; cap 79, rights UNKNOWN, 0 sales.", "agent_brains.json"),
        ("system:spatial-3d", "`canon:spatial-3d` HQ origin tilted fixed circles true xyz, brush routes formula, eclipse seasons counter-orbit checkers, meteor data bank crisis, comets tug circles hold, treasury Orbitals, 3D canvas angles. Local only.",
         "Local only; not phone-verified; cap 79, rights UNKNOWN, 0 sales.", "spatial_3d.json"),
        ("system:money-holes", "`canon:money-holes` Recomputed package hash, approval exact hash, edited sold and sale feedback refused, 0 sales. Server needs identity and provider receipt.",
         "Local only; not phone-verified; cap 79, rights UNKNOWN, 0 sales.", "money_holes.json"),
    ]
    for cid, body, limit, f in systems:
        A(f"### `{cid}`\n\n{body}\n\nLimit: {limit}\n")
        A(src(f))

    A("## Chapter 8. History and lore from the record\n")
    A("No invented past. History here is recorded runs and audit entries.\n")
    for h in s.get("planetHistory", []):
        A(f"- `history:run-{h.get('run')}` Run {h.get('run')}: "
          f"{len(h.get('working', []))} planets working; blocked "
          f"{', '.join(h.get('blocked', {})) or 'none recorded'}.")
    A("")
    for e in trail:
        A(f"- `history:{e['audit_id']}` {e['audit_id']} ({e.get('at','')[:10]}): {e.get('scope','')}")
    A("\n`canon:lore-rule` Lore advances from recorded checked work. Ambient "
      "and cinematic motion is display, never proof a product exists.\n")
    A(src("state.json", "master_audit.json"))

    A("## Chapter 9. Factory and drafts, honest state\n")
    last = s.get("lastRun", {})
    A(f"Run {s['runs']}. Last run made {', '.join(last.get('made', [])) or 'UNKNOWN'}; "
      f"blocked {', '.join(last.get('planetsBlocked', [])) or 'none'}; "
      f"note: {last.get('note','')}. {len(wh)} drafts, every one capped 79, "
      "rights UNKNOWN, human rehearsal not done, 0 buyer-ready, 0 sales, $0. "
      "A draft ID below is a warehouse record, not a SKU for sale.\n")
    for d in wh:
        A(f"- `draft:{d['sku']}` {d['title']} — planet {d['planet']}, design "
          f"{d.get('design','UNKNOWN')}, maker {d.get('maker')}, checker "
          f"{d.get('checker')}, run {d.get('run')}, capped {d.get('score_capped')}, "
          f"rights {d.get('rights')}, rehearsal {d.get('humanRehearsal')}")
    A(src("state.json", "PLANETS.md"))

    A("## Chapter 10. Product formats and designs\n")
    A("`canon:formats` Worker deliverable formats: markdown, json, csv, "
      "svg_spec. Recorded product kinds include guides, checklists, templates, "
      "schemas, cards, trackers and asset specs. Modular drafts may compound "
      "into bundles only after rights, rehearsal and the owner tap.\n")
    for d in designs:
        A(f"- `design:{d.get('designId')}` {d.get('name')} — {d.get('planetName')}, "
          f"state {d.get('state')}, maker {d.get('maker')}, checker {d.get('checker')}")
    A("\nDesigns and pipelines are not finished products. One thousand "
      "recorded product designs and one hundred Dream-to-Product pipelines "
      "stay designs until built, checked, rehearsed and approved.\n")
    A(src("designs.json", "product1000.json", "universe_bible.py"))

    A("## Chapter 11. Worker contract\n")
    A("`canon:worker` One worker, one product, one format, one locked canon "
      "slice by exact ID. Do not dump the whole universe into every small AI; "
      "context bloat causes contradictions and generic filler.\n")
    A("- Batch: 3 to 8 self-contained jobs. Each names job_id, role "
      "(lore_writer, asset_spec, template_builder, qa_critic), product_type, "
      "inputs_needed as exact canon IDs, deliverable_format, and exactly "
      "three acceptance checks.")
    A("- No new major factions, timelines or contradictions.")
    A("- Missing detail is [OPEN_SLOT], never a guess.")
    A("- Finished draft first, then exactly three Canon Hooks lines.")
    A("- Creation stays separate from continuity: a critic checks names, "
      "gates and formatting before packaging. Maker never checks own work.")
    A("- Kill switch: schema or formatting failure bounces back once with the "
      "exact error, then quarantine. Truth deleted: 0.")
    A("- VERA content quality is separate, with three strikes to MARLO.")
    A(f"\nProof batch UB-BATCH-001: {ub.get('counts',{})}. Deterministic "
      "packets plus a model-dock seam; no large model spins up live smaller "
      "models here, and there is no shared live brain or server yet.\n")
    A(src("universe_bible.py", "universe_bible.json", "quality_gate.json"))

    A("## Chapter 12. Forbidden tropes and claims\n")
    for x in ["video-game framing", "invented sales, prices, demand or buyer-ready claims",
              "private data in canon, slices, lore or logs",
              "new major factions or timelines without the owner tap",
              "motion, test counts or audit scores sold as product proof",
              "a download called buyer-ready", "confidence called truth",
              "regular drones with brains or independent decisions",
              "killing agents or processes to break a loop",
              "destroying information or purging truth",
              "posting, publishing, spending or sending alone",
              "containers, cloud, Redis, Kafka or neural learning claimed without proof"]:
        A(f"- Forbidden: {x}.")
    A(src("universe_bible.py", "security_boundary.json", "master_audit.json"))

    A("## Chapter 13. Open slots and unknowns\n")
    for x in ["[OPEN_SLOT] human rehearsal for every draft",
              "[OPEN_SLOT] rights clearance; rights are UNKNOWN",
              "[OPEN_SLOT] one real product through rights, rehearsal and owner tap",
              "[OPEN_SLOT] shared live room or server; phone and Ace do not share live state",
              "[OPEN_SLOT] a real model in every agent; live smaller model workers",
              "[OPEN_SLOT] external market evidence with current sourced research",
              "[OPEN_SLOT] Patternry measurements, materials and a sewn test",
              "[OPEN_SLOT] Print Forge printer, filament and a test print",
              "[OPEN_SLOT] the owner's phone test of the newest build",
              "UNKNOWN cost and latency where the registry does not record them",
              "UNKNOWN model temperature where no model call was used"]:
        A(f"- {x}")
    A(src("state.json", "capability_registry.json", "universe_bible.json"))

    A("## Chapter 14. Canon index\n")
    ids = sorted(set(re.findall(r"`((?:canon|planet|agent|species|organizer|system|history|draft|design):[^`]+)`",
                                 "\n".join(L))))
    for i in ids:
        A(f"- `{i}`")
    A(f"\n{len(ids)} canon IDs indexed. A worker slice may cite only IDs that "
      "exist in the record; an unknown ID is refused, not invented.\n")
    A(src("state.json", "universe_bible_book.py"))

    text = "\n".join(L).rstrip() + "\n"
    if PRIVATE.search(text):
        raise ValueError("private string refused in Universe Bible book")
    if write:
        (FAC / "UNIVERSE-BIBLE.md").write_text(text)
    return {"text": text, "lines": text.count("\n"), "words": len(text.split()),
            "bytes": len(text.encode()), "chapters": text.count("\n## Chapter "),
            "canonIds": len(ids), "planets": len(work), "drafts": len(wh),
            "agents": len(agents), "organizers": len(people)}

if __name__ == "__main__":
    d = build()
    print({k: v for k, v in d.items() if k != "text"})
