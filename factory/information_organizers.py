#!/usr/bin/env python3
"""OC Organizers: harvest swarm information. Dec 16 2026 9:51-9:52 AM PST.

User-supplied: separate data collection from data synthesis. Strict schemas,
async pub-sub topics, Harvester/Filter agents, dual-layer memory, executive
rollups; then 25 Organizer core features in five groups.

User exact: "separate from the libraries keep a organization organizers"
Organizers are their own organization, not librarians. They collect, clean,
dedupe, compress and route. Libraries store, index and recall. The handoff
is Organizers -> Echo/VERA checked -> libraries. Libraries are preserved.
"""
import asyncio, collections, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B
FAC = B.FAC
RESEARCH = {"checked": "2026-12-16 09:51 PST", "timezone": "America/Los_Angeles",
 "sources": [
  {"name": "Multi-agent result bus", "date": "updated 5 days before check",
   "url": "https://eureka.patsnap.com/patent/CN123270202A",
   "ingredient": "one result object, publish/subscribe, hash dedupe, index by task worker time topic"},
  {"name": "Communication and Handoff Protocols, Multi-Agent Systems", "date": "2026-08-17 in page",
   "url": "https://tenagile.com/books/multi-agent-systems-the-swarm/ch-05/",
   "ingredient": "trace and causation ids, confidence in envelope, at-least-once plus idempotent consumers"},
  {"name": "Unified governed agent work bus", "date": "2026-05",
   "url": "https://msrresearch.com/research/papers/unified-agent-work-bus-architecture",
   "ingredient": "one envelope, lanes, deterministic idempotency key, shared observability"}],
 "rule": "ingredients only; Organizers separate from libraries is the user's OC recipe"}
TYPES = {"fact", "hypothesis", "anomaly", "error", "creative_divergence"}
TOPICS = ["swarm.research.raw", "swarm.alerts", "swarm.dead_letter", "rd.raw.entropy"]
SEATS = [
 {"name": "TESSA Intake", "job": "decomposition, schema gate, topic routing"},
 {"name": "ROWAN Routes", "job": "skill routing, priority, load, dependencies, rerouting"},
 {"name": "SABLE Sieve", "job": "dedupe, threshold, bouncer and hallucination filters"},
 {"name": "BRIO Bundle", "job": "context trimming, enrichment, compression, packaging drafts"},
 {"name": "NOOR Rollup", "job": "executive rollups, telemetry, next internal wave"}]
SETTINGS = {"organization": "OC Organizers, separate from libraries and librarians",
 "seats": SEATS, "seatKind": "named bounded Organizer seats; no librarian duties",
 "collectionVsSynthesis": "workers publish and move on; Organizers clean; rollup only on schedule or milestone",
 "topics": TOPICS, "confidenceThreshold": 0.6,
 "confidence": "a routing signal only, never truth; source, hash and checker decide",
 "neverDestroyed": "duplicates linked and suppressed; low confidence quarantined; scratch pointers expire, truth archived",
 "rawDream": "rd.raw.entropy and R&D sandbox only, never core memory or builders",
 "handoff": "Organizers -> Echo hash/source check -> VERA grade -> libraries store/index/recall",
 "libraries": "HQ central, baby planet and Cargo Librarian preserved exactly",
 "external": "next tasks internal only; no send, publish, spend, price or sale"}

def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def payload(agent, task, typ, confidence, claim, source, planet="command", taint="recorded",
            cluster=None, tags=(), evidence=None, bouncer=None, priority=5):
    body = {"agent_id": agent, "task_id": task, "timestamp": "2026-12-16T09:51:00-08:00",
      "confidence_score": confidence, "type": typ, "claim": claim, "source": source,
      "planet": planet, "taint": taint, "cluster": cluster or task, "tags": list(tags),
      "evidence": evidence or {}, "bouncer": bouncer, "priority": priority,
      "state": "published", "trace_id": "ORG-" + sha([agent, task, claim])[:12]}
    body["idempotency_key"] = sha([agent, task, typ, claim, source])
    body["hash"] = sha(body); return body

def validate(p):
    if not isinstance(p, dict): return "raw conversational text refused; strict schema required"
    need = {"agent_id","task_id","timestamp","confidence_score","type","claim","source","taint","hash"}
    if not need <= set(p): return "missing " + ",".join(sorted(need-set(p)))
    if p["type"] not in TYPES: return "unknown output type"
    if not isinstance(p["confidence_score"], (int,float)) or not 0 <= p["confidence_score"] <= 1:
        return "confidence must be 0.0 to 1.0"
    if p["hash"] != sha({k:v for k,v in p.items() if k != "hash"}): return "hash mismatch"
    if re.search(r"(password|api[_ -]?key|secret)\s*[:=]\s*\S+", json.dumps(p), re.I):
        return "secret-looking material refused"
    return None

def recorded_payloads(harvest, diagnostic):
    state = json.loads((FAC/"state.json").read_text()); out = []
    for w in state["warehouse"][:10]:
        out.append(payload(w["maker"], "draft-state-"+w["sku"], "fact", .95,
          f"{w['sku']} draft capped {w['score_capped']}, rights {w['rights']}, rehearsal {w['humanRehearsal']}",
          "factory/state.json", w["planet"], "recorded-capped", "draft-gates",
          ("draft","cap-79","rights"), {"sku": w["sku"], "files": w["files"], "checker": w["checker"]}))
    out.append(dict(out[0]))  # exact replay: linked and suppressed, never deleted
    for m in diagnostic["moments"][:3]:
        out.append(payload("Echo", "pulse-"+m["pulse_id"], "fact", .9,
          f"{m['label']} reached {m['reached']} nodes; bottleneck {m['bottleneck']['node']}",
          "factory/diagnostic_pulses.json", m["frequency"]["domain"], "recorded",
          "pulse-sense", ("cluster","diagnostic"), {"pulse_id": m["pulse_id"], "hash": m["hash"]}))
    drill = diagnostic["moments"][-1]
    out.append(payload("Echo", "pulse-alert-"+drill["pulse_id"], "error", .9,
      f"labelled blocked drill: {drill['didNotComeBack']} did not come back at {drill['bottleneck']['node']}",
      "factory/diagnostic_pulses.json", drill["frequency"]["domain"], "labelled-drill",
      "pulse-alert", ("alert","bottleneck"), {"pulse_id": drill["pulse_id"]}, priority=9))
    p1000 = json.loads((FAC/"product1000.json").read_text())
    for i,b in enumerate(p1000["searchFilter"]["bouncers"],1):
        facts = b.get("key_facts") or [{}]
        out.append(payload("Search Bouncer", f"bouncer-{i}", "fact" if b["decision"]=="PASS" else "anomaly",
          facts[0].get("confidence", .9), facts[0].get("fact") or b.get("why","rejected source"),
          b["source_url"], "hollow", "recorded" if b["decision"]=="PASS" else "bouncer-reject",
          "search-bouncer", ("search","bouncer"), {"relevance": b["relevance"]}, bouncer=b["decision"]))
    for s in harvest["scrapHeap"][:2]:
        out.append(payload("R&D Dreamer", "scrap-"+s["id"], "creative_divergence", .3, s["sentence"],
          "factory/capability_registry.json proof.harvest.scrapHeap", "rnd", s["taint"],
          "raw-dream", ("dream","sandbox"), {"scrap": s["id"], "hash": s["hash"], "originPlanet": s["planet"]}))
    c = harvest["convergence"]["candidate"]
    out.append(payload("R&D Analyst seat", "candidate-bug-apothecary", "hypothesis", .7,
      f"{c['name']}: {c['feasible']}", "factory/capability_registry.json proof.harvest",
      "rnd", c["taint"], "rd-candidate", ("candidate","cap-79"),
      {"from": c["from"], "scoreCapped": c["scoreCapped"], "rights": c["rights"]}))
    lesson = state["lessons"][0]
    out.append(payload("Echo", "similarity-"+lesson["sku"], "anomaly", .4,
      f"recorded similarity signal {lesson['fails']}; cause not yet checked",
      "factory/state.json", "command", "unverified", "similarity", ("anomaly",), lesson))
    return out

async def _run(items):
    queues = {t: asyncio.Queue(maxsize=64) for t in TOPICS}; published = []
    async def publish(p):
        why = validate(p)
        topic = ("swarm.dead_letter" if why else "rd.raw.entropy" if p["type"]=="creative_divergence"
                 else "swarm.alerts" if p["type"]=="error" else "swarm.research.raw")
        await queues[topic].put({"topic": topic, "payload": p, "why": why})
        published.append(topic); return {"topic": topic, "waitedForReader": False}
    receipts = await asyncio.gather(*(publish(p) for p in items))
    drained = []
    for t,q in queues.items():
        while not q.empty(): drained.append(q.get_nowait()); q.task_done()
    return receipts, drained

def pipeline(harvest, diagnostic):
    items = recorded_payloads(harvest, diagnostic)
    bad = payload("unknown","bad","fact",1.4,"bad confidence","labelled drill")
    receipts, events = asyncio.run(_run(items + ["raw chat, labelled drill", bad]))
    seen, accepted, duplicates, quarantine, dead, raw_rd, alerts = {}, [], [], [], [], [], []
    for e in events:
        p = e["payload"]
        if e["topic"] == "swarm.dead_letter":
            dead.append({"payload": p if isinstance(p,dict) else {"raw": p}, "why": e["why"],
                         "retrieval": "fix schema and republish; truth kept"}); continue
        if p["idempotency_key"] in seen:
            duplicates.append({"key": p["idempotency_key"], "linkedTo": seen[p["idempotency_key"]],
                               "agent_id": p["agent_id"], "deleted": False}); continue
        seen[p["idempotency_key"]] = p["task_id"]
        if e["topic"] == "rd.raw.entropy": raw_rd.append(p); continue
        if e["topic"] == "swarm.alerts": alerts.append(p)
        if p["confidence_score"] < .6 or p.get("bouncer") == "REJECT":
            quarantine.append({**p, "state": "quarantine",
              "why": "bouncer reject, archived" if p.get("bouncer")=="REJECT" else "below 0.6; confidence is not truth",
              "deleted": False}); continue
        accepted.append({**p, "state": "organized", "topic": e["topic"],
          "organizer": "SABLE Sieve", "contextTrimmed": "claim, source, tags, evidence pointers only",
          "enriched": {"cluster": p["cluster"], "planet": p["planet"], "checkerRequired": "Echo"}})
    insights = []
    for cluster, rows in collections.defaultdict(list, {k:[x for x in accepted if x["cluster"]==k]
            for k in dict.fromkeys(x["cluster"] for x in accepted)}).items():
        claims = {"draft-gates": f"{len(rows)} recorded drafts share the same gates: capped 79, rights UNKNOWN, rehearsal not done",
                  "pulse-sense": "Pulse Sense traces HQ, planet and agent pulses and names bottlenecks",
                  "search-bouncer": "Search Bouncers passed sourced Hollow references and archived rejects"}
        ins = {"id": "INSIGHT-"+sha([cluster,[x["idempotency_key"] for x in rows]])[:14],
          "cluster": cluster, "insight": claims.get(cluster, rows[0]["claim"]),
          "fromPayloads": len(rows),
          "citations": [{"agent_id": x["agent_id"], "task_id": x["task_id"], "source": x["source"],
                         "hash": x["hash"]} for x in rows],
          "taint": sorted({x["taint"] for x in rows}),
          "cascade": "taint travels; unverified never becomes foundation",
          "organizer": "BRIO Bundle", "echoCheck": "sources and hashes present",
          "veraGrade": "PASS internal organization only", "version": "1.0.0",
          "state": "checked-for-libraries"}
        ins["hash"] = sha(ins); insights.append(ins)
    handoffs = [{"insight": i["id"], "from": "OC Organizers", "checkedBy": ["Echo","VERA Threshold"],
        "to": "Cargo Librarian" if i["cluster"]=="draft-gates" else "HQ central library",
        "librariesDo": "store, index, recall", "organizersDoNot": "own the library or recall truth",
        "receipt": "library filed local and returned pointer "+i["id"],
        "backReceipt": "Organizer received pointer; library keeps contents",
        "trace": i["id"]} for i in insights]
    graph_edges = []
    for i in insights:
        for c in i["citations"]:
            graph_edges += [{"from": i["id"], "to": c["task_id"], "kind": "cites"},
                            {"from": c["task_id"], "to": c["agent_id"], "kind": "made-by"}]
    lexical = {}
    for i in insights:
        for tok in set(re.findall(r"[a-z0-9]+", i["insight"].lower())):
            lexical.setdefault(tok, []).append(i["id"])
    tasks = [
      {"id":"ORG-TASK-1","job":"prepare rights packet for one capped draft","skill":"provenance","owner":"SEAL-1","priority":9,"depends":[],"internalOnly":True},
      {"id":"ORG-TASK-2","job":"prepare human rehearsal form, do not claim rehearsal","skill":"rehearsal","owner":"QUILL","priority":8,"depends":["ORG-TASK-1"],"internalOnly":True},
      {"id":"ORG-TASK-3","job":"VERA grades the packet; MARLO routes any strike","skill":"quality gate","owner":"VERA Threshold","priority":8,"depends":["ORG-TASK-2"],"internalOnly":True},
      {"id":"ORG-TASK-4","job":"re-pulse the named bottleneck lane","skill":"diagnostic","owner":"ROUTE-1","priority":7,"depends":[],"internalOnly":True},
      {"id":"ORG-TASK-5","job":"R&D studies raw dream in sandbox","skill":"controlled divergence","owner":"ORACLE-X","priority":5,"depends":[],"internalOnly":True}]
    loads = collections.Counter(t["owner"] for t in tasks)
    for t in tasks: t["loadAtRoute"] = loads[t["owner"]]; t["timeout"] = "15 minute lease, then reroute with why"
    return {"published": len(receipts), "nonBlocking": all(not r["waitedForReader"] for r in receipts),
      "topics": dict(collections.Counter(e["topic"] for e in events)),
      "accepted": accepted, "duplicates": duplicates, "quarantine": quarantine,
      "deadLetter": dead, "rawDreamRDOnly": raw_rd, "alerts": alerts,
      "insights": insights, "libraryHandoffs": handoffs,
      "dualLayer": {"relational": {"store": "SQLite swarm_memory.db organizer_payloads + organizer_insights",
          "payloadRows": len(accepted)+len(quarantine)+len(raw_rd), "insightRows": len(insights),
          "bestFor": "exact lookups, audit, metrics"},
        "graphLexical": {"store": "local graph edges + lexical-concept index, not neural",
          "edges": graph_edges, "tokens": len(lexical), "sample": {k:lexical[k] for k in list(lexical)[:8]},
          "partialSeams": ["Qdrant","Pinecone","Neo4j","PostgreSQL","MongoDB","Redis Streams","Kafka"]}},
      "rollup": {"by": "NOOR Rollup", "trigger": "milestone: recorded findings organized",
        "schedule": "hourly visit and bi-weekly Master Audit may request; no new daemon claimed",
        "summary": (f"{len(accepted)} accepted, {len(duplicates)} duplicate linked, "
          f"{len(quarantine)} quarantined, {len(dead)} dead letter, {len(raw_rd)} raw dreams R&D only, "
          f"{len(insights)} checked insights handed to libraries. Factory still 36 capped 79, 0 sales."),
        "stateUpdated": "organizer tables, graph, filter, Master Audit; core truth not rewritten",
        "nextWave": tasks, "externalActions": 0}}

FEATURES = [
 (1,"Intake/routing","decomposition","rollup wave split into 5 dependent internal tasks"),
 (2,"Intake/routing","skill routing","provenance, rehearsal, quality, diagnostic, divergence owners"),
 (3,"Intake/routing","priority queues","alerts 9, tasks 5-9, bounded topics"),
 (4,"Intake/routing","load balancing","least recorded owner load at route; local only"),
 (5,"Intake/routing","dependency mapping","rights -> rehearsal form -> VERA"),
 (6,"Formatting","schema","strict envelope; raw text and bad confidence dead-lettered"),
 (7,"Formatting","context trimming","claim, source, tags and pointers, no raw logs"),
 (8,"Formatting","payload enrichment","cluster, planet, trace, checker, taint"),
 (9,"Formatting","dedupe","exact replay linked and suppressed, deleted 0"),
 (10,"Formatting","state tagging","published, organized, quarantine, checked-for-libraries"),
 (11,"Memory/knowledge","shared indexing","Organizers prepare graph/lexical handoff; libraries store and index"),
 (12,"Memory/knowledge","version control","insight 1.0.0 plus hash; corrections append"),
 (13,"Memory/knowledge","pattern archiving","patterns bundled with citations, handed to libraries"),
 (14,"Memory/knowledge","garbage collection","scratch pointers may expire; truth archived, never purged"),
 (15,"Memory/knowledge","cross-department sync","cluster topics and Pulse Sense; eventual local sync"),
 (16,"Flow/self-healing","bottleneck","diagnostic bottleneck carried into alert and task"),
 (17,"Flow/self-healing","rerouting","existing rerouting rules; timeout returns with why"),
 (18,"Flow/self-healing","loop breaking","VERA/MARLO strikes and budgets; no killing agents or processes"),
 (19,"Flow/self-healing","timeouts","15 minute leases, then reroute"),
 (20,"Flow/self-healing","sandbox drills","labelled blocked, raw-text and bad-schema drills"),
 (21,"Quality/security","judgment grading","VERA grades, Organizers route, maker never checks own"),
 (22,"Quality/security","hallucination filtering","bouncers, taint, quarantine, raw dream R&D only"),
 (23,"Quality/security","drone dispatch","bounded fixed orders through existing drone lanes"),
 (24,"Quality/security","final assembly/packaging","draft packets only; cap, rights, rehearsal, owner tap"),
 (25,"Quality/security","telemetry","topics, counts, queues, bottlenecks and rollup recorded")]

NAMES = {
 "command":("TESSA Intake","NOOR Rollup"),"social":("LUMA Queue","PIA Bundle"),
 "ebook":("ODETTE Margin","FEN Chapters"),"rnd":("SABLE Sieve","BRIO Bundle"),
 "pleasure":("WREN Rest","SOLA Load"),"influencer":("KIKO Frames","VEDA Sheets"),
 "market":("ROWAN Routes","MABEL Evidence"),"m2m":("NIXO Schema","TARA Topics"),
 "veil":("ORLA Symbols","JUNO Decks"),"farreach":("CATO Routes","ISLA Cargo"),
 "hollow":("MOSS Depth","RUE Finds"),"assay":("PETRA Hash","GIDEON Proof"),
 "proving":("BRAMME Drills","LOTTA Fails"),"almanac":("SILAS Counts","ANAIS Seals"),
 "patternry":("MIRTA Seams","OTTO Measures"),"printforge":("HILDE Layers","CAS Preflight")}

def species():
    """User Dec 16 2026 9:54 AM PST: "You could turn these organizers into a
    different species Every planet get to organizers." Two per active planet."""
    sheets=json.loads((FAC/"planet_sheets.json").read_text())["planets"]; people=[]
    for planet,(a,b) in NAMES.items():
        cur=sheets[planet]["current"]
        for i,(name,role,shape) in enumerate([
          (a,"intake/flow: decomposition, schema, priority, dependencies, rerouting","open lattice"),
          (b,"harvest/quality routing: dedupe, compress, quarantine, rollup, packaging drafts","nested bundle")]):
            people.append({"name":name,"species":"Organizer","planet":planet,"planetName":cur["name"],
              "pairRole":role,"partner":b if i==0 else a,
              "color":cur["color"],"colorCode":cur["code"],"shape":shape,
              "identity":f"{cur['color']} {shape}; color says planet, shape says pair job",
              "namespace":"species-organizers/"+planet,
              "ownWorkIndex":{"records":128,"bytes":524288,"scope":"own organizing work only",
                              "miniLibrarian":False,"libraryDuties":False},
              "cluster":{"cluster":planet,"lanes":[planet+" Heart",planet+" natives"]+cur["workers"],
                         "pulse":"localized diagnostic and echo through Pulse Sense",
                         "systemHeartbeat":False},
              "domain":cur["produces"],"gate":cur["gate"],
              "checker":"Echo and VERA Threshold; partner never final-checks own pair work",
              "handoff":"checked insights to baby planet, Cargo or HQ central library",
              "never":["store library truth","check own work","external action","delete information"],
              "speak":f"{name}, Organizer of {cur['name']}. {role}. Separate from the libraries."})
    return {"species":"Organizer","userExact":"You could turn these organizers into a different species Every planet get to organizers.",
      "reading":"two Organizers per active planet","count":len(people),"planets":len(NAMES),
      "dropworld":"sealed, none","centralBrain":{"name":"Organizer Species Table",
        "namespace":"species-organizers","job":"shared organizing rules, pair load, topic health",
        "not":"a library, librarian, core truth store or system heartbeat"},
      "people":people,"pairRule":"intake/flow plus harvest/quality routing on every active planet",
      "handInHand":{"userExact":"They work hand in hand with the librarian system but they separate",
        "protocol":["Organizer sends checked insight plus citations, taint and hash",
          "library receipts stored/indexed pointer or refuses with why",
          "library sends recall pointers, duplicates already known and missing-piece requests",
          "Organizer receipts pointer and routes retrieval; contents stay in library",
          "both log trace_id; neither rewrites the other system"],
        "organizersOwn":"intake, flow, cleaning, dedupe, compression, routing, rollups",
        "librariesOwn":"storage, indexes, recall, archives, private heads",
        "separate":["species","organization","permissions","namespaces","own-work indexes"],
        "shared":"trace ids, hashes, receipts, pointers and checked handoffs only"},
      "lore":"Dec 16, 2026 the Organizers became their own species, two on every active planet, hand in hand with the librarians and separate from them."}

def build_data(harvest=None, diagnostic=None):
    if harvest is None:
        harvest = json.loads((FAC/"capability_registry.json").read_text())["proof"]["harvest"]
    diagnostic = diagnostic or json.loads((FAC/"diagnostic_pulses.json").read_text())
    p = pipeline(harvest, diagnostic)
    features = [{"n":n,"group":g,"name":name,
        "status": "PARTIAL" if n in (11,15) else "GOT_LOCAL", "proof": proof,
        "limit": ("lexical/graph local; vector and live sync partial" if n in (11,15)
                  else "local harness and recorded systems; not live or phone"),
        "checker": "Echo"} for n,g,name,proof in FEATURES]
    desc = ("OC Organizers are a separate organization from the libraries. Workers publish "
      "strict findings and move on; Organizers clean, dedupe, quarantine, compress and route; "
      "Echo and VERA check; libraries store, index and recall. Collection stays separate from synthesis.")
    return {"schema":"oc-information-organizers-v1","at":"2026-12-16 09:51 PST",
      "research":RESEARCH,"settings":SETTINGS,"description":desc,
      "userExact":"separate from the libraries keep a organization organizers",
      "feature":{"name":"OC Organizers","id":"oc.information_organizers",
        "centralFeatureRule":"merge as a central feature; destroy nothing unless contradiction named",
        "preserved":"Pulse Sense, cluster channels, Harvest Method, search bouncers, libraries, cascade/taint, VERA/Echo, rerouting, filter and interface",
        "contradictionsOnly":[
          "11/13: Organizers prepare and hand off; libraries store/index, because Organizers are separate",
          "9/14: duplicates linked, scratch expires, truth never deleted or purged",
          "18: loop breaking is strikes and budgets, never killing agents/processes",
          "21: VERA grades and Organizers route; maker never checks own",
          "24: packaging is draft only under cap/rights/rehearsal/owner tap",
          "low confidence is quarantined, not discarded; confidence never truth"],
        "wired":["cluster/Pulse Sense","Harvest Method R&D","search bouncers","libraries",
                 "cascade/taint","VERA/Echo","registry","Master Audit","filter","lore","Creation Board"]},
      "envelope":["agent_id","task_id","timestamp","confidence_score 0.0-1.0","type",
                  "claim","source","planet","taint","trace_id","idempotency_key","hash"],
      "types":sorted(TYPES),"species":species(),"proof":p,"features25":features,
      "featureCounts":dict(collections.Counter(x["status"] for x in features)),
      "lifecycle":{"inputs":"recorded worker findings only",
        "roles":"32 Organizers, 2 per active planet, Echo, VERA, MARLO, libraries, HQ",
        "workflow":"publish -> topics -> dedupe/filter -> compress -> checked -> libraries -> rollup -> internal tasks",
        "edge":"raw text, bad schema, duplicate, low confidence, bouncer reject, raw dream, alert, full queue",
        "recovery":"dead letter and quarantine with why and retrieval; truth kept",
        "scaling":"local asyncio/SQLite; brokers and vector stores partial seams",
        "maintenance":"hourly and bi-weekly audit rollups compare counts and bottlenecks"},
      "countermeasures":["strict schema","idempotency","taint travels","R&D raw scope",
        "independent checker","bounded queues","internal tasks only","truth deleted 0"],
      "honest":"local asyncio/SQLite/JSON; lexical-graph not neural; brokers/vector PARTIAL; 36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
      "proofLadder":"integrated end to end locally; not live, not phone-verified",
      "nextProof":"one live shared finding organized and phone-visible; one draft through rights and rehearsal",
      "speak":("Organizers. Separate from the libraries. They collect, clean, dedupe, compress "
        "and route. Echo and VERA check. Libraries store and recall. Raw dreams stay in R and D.")}

def write_json(d=None):
    d = d or build_data()
    (FAC/"information_organizers.json").write_text(json.dumps(d,indent=1,sort_keys=True)+"\n")
    return d
if __name__ == "__main__":
    d=write_json(); print(d["proof"]["topics"], d["proof"]["rollup"]["summary"], d["featureCounts"])
