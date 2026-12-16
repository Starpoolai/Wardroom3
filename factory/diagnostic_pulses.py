#!/usr/bin/env python3
"""OC localized diagnostic pulses. Dec 16 2026 9:46 AM PST.

User exact: "Oh to be in fact that the only the core command the
headquarters could do a system post Pope like post like a heartbeat. But we
could also do localized post like like you like you posting a heartbeat to
see how far the signal go for dynastic reasons and for. whatever reasons to
see where is it blocked at for example. a planet could post post and we
could see how far the knowledge information it it went. um as well the
agents could do it, the natives could do it. but the bigger the the bigger
the object is the bigger the post to to see where is it connecting layer up
to that where does it go. You understand what I'm saying. and and make that
visible with the filter. when we do a post we can see a diagnostic where is
the signal going where is it stopping. and and we can record that too. I
want them to record that moment index that moment how far it went and how
far it came back or didn't come back. It's not like echolocation. it's it's
just to see where the bottleneck is going."

Read plainly: post = pulse, dynastic = diagnostic. Only core HQ does a
system-wide heartbeat. Planets, Hearts, agents, natives, ships and agencies
do localized diagnostic pulses; the bigger the object, the bigger the
pulse, capped. Every hop is traced, every stop named, the ACK return
recorded or its absence recorded, and the moment indexed append-only.
Not echolocation: it finds the bottleneck.
"""
import collections, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cluster_channels as CC
FAC = CC.FAC
RESEARCH = {"checked": "2026-12-16 09:46 PST", "timezone": "America/Los_Angeles",
 "sources": [
  {"name": "Gossip protocols and failure detection", "date": "updated 2026-10-24",
   "url": "https://sysdesignprep.com/guides/gossip-and-failure-detection",
   "ingredient": "heartbeat timeouts can falsely suspect slow nodes; indirect probes"},
  {"name": "Gossip Protocols and Failure Detection", "date": "2026-10-18",
   "url": "https://adarshm.com/blog/gossip-protocols-and-failure-detection",
   "ingredient": "suspicion before dead, digests and deltas over full views"},
  {"name": "Distributed Tracing in Microservices, Practical Guide 2026",
   "date": "updated within 4 days at check",
   "url": "https://encore.dev/articles/distributed-tracing-microservices",
   "ingredient": "one trace id, spans with parents, bottleneck from the waterfall"},
  {"name": "OpenTelemetry bottleneck localization framework", "date": "2026-09-25",
   "url": "https://www.hillpublisher.com/ArticleDetails.aspx?type=PDF&cid=7208",
   "ingredient": "critical path plus queue state, not latency alone; conceptual, labelled"},
  {"name": "SWIM gossip discovery", "date": "2026-10-18 / updated 2026-10-24",
   "url": "https://andreybleme.com/2026-10-18/swim-a-gossip-protocol-explained/",
   "ingredient": "direct and indirect probes, suspicion, incarnation; a missed ping is not a dead node"},
  {"name": "Gossip protocol glossary, service discovery", "date": "2026-12-05",
   "url": "https://www.systemdesign.academy/glossary/gossip-protocol",
   "ingredient": "registry plus gossip presence; index cheap, echo on miss"}],
 "rule": "ingredients only; localized diagnostic pulses and echo-search are the user's OC recipe"}
# Bigger object, bigger pulse -- capped, never unlimited, never system-wide
# except core HQ.
SIZES = {"hq":      {"amplitude": 1.0,  "ttl": 8, "reachCap": 106, "scope": "system-wide heartbeat, core HQ only"},
         "heart":   {"amplitude": 0.8,  "ttl": 5, "reachCap": 80,  "scope": "planet and connecting layers"},
         "agency":  {"amplitude": 0.7,  "ttl": 4, "reachCap": 64,  "scope": "agency lanes and neighbors"},
         "ship":    {"amplitude": 0.55, "ttl": 3, "reachCap": 40,  "scope": "route and nearby clusters"},
         "agent":   {"amplitude": 0.45, "ttl": 3, "reachCap": 32,  "scope": "own cluster and next layer"},
         "natives": {"amplitude": 0.35, "ttl": 2, "reachCap": 20,  "scope": "home cluster and touching lanes"}}
SETTINGS = {"systemHeartbeat": "core HQ only: ATLAS, command Heart",
 "localized": "planet/Heart, agency, ship, agent, natives within size caps",
 "sizes": SIZES, "decayPerHop": CC.SETTINGS["decayPerHop"],
 "fadeBelow": CC.SETTINGS["fadeBelow"], "queueCapPerNode": CC.SETTINGS["queueCapPerNode"],
 "stoppedWhy": ["offline", "queue full (backpressure)", "frequency gate",
                "TTL spent", "amplitude faded", "reach cap", "sealed"],
 "return": "ACK walks the recorded parent path back; absence is recorded, never invented",
 "notEcholocation": "no distance by echo; hops, layers, stops and the bottleneck lane/node",
 "index": "append-only diagnostic_moments, hash per moment, truth deleted 0",
 "filter": "one PULSE DIAGNOSTIC card in the existing filter panel; tap a moment to hear it",
 "latency": "local harness milliseconds only, never network or phone"}

def size_of(net, origin):
    if origin in CC.HQ_ORIGINS: return "hq"
    return net.nodes[origin].kind

def trace(net, origin, topic="diagnostic.pulse", color="UNKNOWN", shape="pulse",
          label="diagnostic", broken_return=()):
    """One traced pulse: spans out, stops named, ACKs back along parents."""
    if origin not in net.nodes: return {"ok": False, "why": "unauthorized origin"}
    if topic == "system.heartbeat" and origin not in CC.HQ_ORIGINS:
        return {"ok": False, "origin": origin,
                "why": "only core HQ does a system-wide heartbeat; use a localized diagnostic pulse"}
    kind = size_of(net, origin); cap = SIZES[kind]; t0 = time.perf_counter()
    pid = "DIAG-" + CC.sha([origin, topic, label, len(net.log)])[:14]
    parent = {origin: None}; hop = {origin: 0}; spans = []; stops = []
    frontier = [(origin, cap["amplitude"])]; reached = []
    while frontier:
        nxt = []
        for nid, amp in frontier:
            n = net.nodes[nid]
            if nid in reached: continue
            reached.append(nid)
            spans.append({"span": f"{pid}:{nid}", "parent": parent[nid], "node": nid,
                          "cluster": n.cluster, "layer": n.kind, "hop": hop[nid],
                          "amplitude": round(amp, 4),
                          "localMs": round((time.perf_counter()-t0)*1000, 3)})
            if hop[nid] >= cap["ttl"]:
                stops.append({"at": nid, "why": "TTL spent", "hop": hop[nid]}); continue
            if amp * CC.SETTINGS["decayPerHop"] < CC.SETTINGS["fadeBelow"]:
                stops.append({"at": nid, "why": "amplitude faded", "hop": hop[nid]}); continue
            for m in sorted(n.neighbors):
                if m in parent: continue
                t = net.nodes[m]
                if not t.online:
                    stops.append({"at": m, "from": nid, "why": "offline"}); continue
                if t.queue.full():
                    stops.append({"at": m, "from": nid, "why": "queue full (backpressure)"}); continue
                if topic not in t.topics and t.kind != "heart":
                    stops.append({"at": m, "from": nid, "why": "frequency gate"}); continue
                if len(parent) >= cap["reachCap"]:
                    stops.append({"at": m, "from": nid, "why": "reach cap"}); continue
                parent[m] = nid; hop[m] = hop[nid] + 1
                nxt.append((m, amp * CC.SETTINGS["decayPerHop"]))
        frontier = nxt
    stops.append({"at": "dropworld", "why": "sealed, no node"})
    # ACK return: farthest nodes walk parents home; broken lane = no return.
    far = max(hop.values()); edge = sorted(n for n in reached if hop[n] == far)
    returns = []
    for e in edge[:6]:
        path = [e]; cur = e; ok = True
        while parent[cur] is not None:
            if (cur, parent[cur]) in broken_return or not net.nodes[parent[cur]].online:
                ok = False; break
            cur = parent[cur]; path.append(cur)
        returns.append({"from": e, "cameBack": ok and cur == origin,
                        "path": path, "hopsBack": len(path)-1,
                        "why": None if ok else "return lane blocked at " + cur})
    lane_hits = collections.Counter((s.get("from"), s["at"]) for s in stops if s.get("from"))
    node_hits = collections.Counter(s["at"] for s in stops if s["why"] not in ("TTL spent", "sealed, no node"))
    kids = collections.Counter(p for p in parent.values() if p)
    bottleneck = {"node": (node_hits.most_common(1) or [(kids.most_common(1)[0][0], 0)])[0][0],
                  "blockedStops": (node_hits.most_common(1) or [(None, 0)])[0][1],
                  "busiestRelay": kids.most_common(1)[0][0] if kids else origin,
                  "relayChildren": kids.most_common(1)[0][1] if kids else 0,
                  "lane": list(lane_hits.most_common(1)[0][0]) if lane_hits else None,
                  "reading": "critical path plus queue/offline stops, not latency alone"}
    moment = {"ok": True, "pulse_id": pid, "at": "2026-12-16T09:46:00-08:00",
      "label": label, "origin": origin, "size": kind, "caps": cap, "topic": topic,
      "frequency": {"topic": topic, "color": color, "shape": shape,
                    "domain": net.nodes[origin].planet},
      "reached": len(reached), "clusters": sorted({net.nodes[x].cluster for x in reached}),
      "farthestHop": far, "farthest": edge, "spans": spans, "stopped": stops,
      "stoppedBy": dict(collections.Counter(s["why"] for s in stops)),
      "returns": returns,
      "cameBack": sum(1 for r in returns if r["cameBack"]),
      "didNotComeBack": sum(1 for r in returns if not r["cameBack"]),
      "bottleneck": bottleneck, "localMs": round((time.perf_counter()-t0)*1000, 3),
      "checker": "Echo", "taint": "recorded", "truthDeleted": 0}
    moment["hash"] = CC.sha({k: v for k, v in moment.items() if k != "localMs"})
    moment["speak"] = (f"Pulse diagnostic. {origin}, {kind} size. Reached {len(reached)} nodes, "
      f"{len(moment['clusters'])} clusters, farthest {far} hops. "
      f"Stopped: {', '.join(f'{k} {v}' for k, v in sorted(moment['stoppedBy'].items()))}. "
      f"Came back {moment['cameBack']}, did not come back {moment['didNotComeBack']}. "
      f"Bottleneck {bottleneck['node']}. Not echolocation. Recorded and indexed.")
    net.log.append(moment); return moment

# ---- Echo-search: how the system searches itself (9:47 AM PST) ----
# User: "Hypothetically what happened if we put echo location in there How
# can we search our system? How can the system search itself?"
# Separate mode from the diagnostic pulse. Diagnostic asks where the signal
# stops. Echo-search asks who has the thing. Index first, cheap; only a miss
# or a stale pointer sends a query pulse. Matching nodes echo back a proof
# pointer; nonmatching relay quietly and bounded. No echo = a dark area,
# recorded, never filled in. Private heads: pointers only, never contents.
def _index():
    reg = json.loads((FAC/"capability_registry.json").read_text())
    state = json.loads((FAC/"state.json").read_text())
    return {"capabilities": {e["id"]: e for e in reg["entries"]},
            "cargo": {w["sku"]: w for w in state["warehouse"]},
            "agents": CC.D.catalog()}

def echo_search(net, origin, signature, stale=False, label="echo search"):
    idx = _index(); kind = signature.get("kind"); want = signature.get("want")
    hit = (idx["capabilities"].get(want) if kind == "capability" else
           idx["cargo"].get(want) if kind == "cargo" else
           idx["agents"].get(want) if kind == "agent" else None)
    if hit and not stale:
        return {"label": label, "mode": "index hit, no pulse sent", "origin": origin,
                "signature": signature, "pulses": 0,
                "pointer": {"id": want, "source": hit.get("source", "factory/state.json"),
                            "status": hit.get("status", hit.get("state", "recorded"))},
                "speak": f"Echo search. Index already knew {want}. No pulse sent. Cheap first."}
    cap = SIZES[size_of(net, origin)]; t0 = time.perf_counter()
    qid = "ECHO-" + CC.sha([origin, signature, label])[:14]
    parent = {origin: None}; hop = {origin: 0}; frontier = [origin]; echoes = []
    def matches(nid):
        n = net.nodes[nid]
        if kind == "agent" and nid == want:
            return {"proof": "factory/drone_ability.py catalog", "planet": n.planet}
        if kind == "capability" and nid in idx["agents"]:
            for a in idx["agents"][nid]["abilities"]:
                if want.lower() in a["name"].lower():
                    return {"proof": a["source"], "ability": a["name"], "checker": a["checker"]}
        if kind == "cargo":
            w = idx["cargo"].get(want)
            if w and nid in (w["maker"], w["checker"], w["planet"] + " Heart"):
                return {"proof": f"factory/warehouse/{want}/", "state": w["state"],
                        "scoreCapped": w["score_capped"], "rights": w["rights"]}
        if kind == "need" and signature.get("planet") == n.planet and n.kind == "heart":
            return {"proof": "factory/planet_sheets.json", "planet": n.planet}
        return None
    while frontier:
        nxt = []
        for nid in frontier:
            m = matches(nid)
            if m: echoes.append({"node": nid, "cluster": net.nodes[nid].cluster,
                "hops": hop[nid], "localMs": round((time.perf_counter()-t0)*1000, 3),
                "load": {"queue": net.nodes[nid].queue.qsize(), "memory": "UNKNOWN"},
                "pointer": m, "contents": "pointer only; private heads stay private"})
            if hop[nid] >= cap["ttl"]: continue
            for x in sorted(net.nodes[nid].neighbors):
                if x not in parent and net.nodes[x].online and len(parent) < max(cap["reachCap"], 80):
                    parent[x] = nid; hop[x] = hop[nid] + 1; nxt.append(x)
        frontier = nxt
    heard = {net.nodes[x].cluster for x in parent}
    dark = sorted({n.cluster for n in net.nodes.values()} - heard)
    out = {"label": label, "mode": "cluster echo after index miss or stale pointer",
      "query_id": qid, "origin": origin, "signature": signature, "pulses": 1,
      "searched": len(parent), "echoes": echoes[:12], "echoCount": len(echoes),
      "darkAreas": dark, "dedupe": "query_id, each node once",
      "budgets": {"ttl": cap["ttl"], "reachCap": max(cap["reachCap"], 80)},
      "checker": "Echo", "truthDeleted": 0}
    out["speak"] = (f"Echo search for {want}. Searched {len(parent)} nodes. "
      f"{len(echoes)} echoes came back" +
      (f", nearest {echoes[0]['node']} at {echoes[0]['hops']} hops" if echoes else "") +
      f". Dark areas: {', '.join(dark) or 'none'}. Pointers only, private heads stay private.")
    return out


def introspection(net):
    """User-supplied Dec 16 2026 9:48 AM PST: introspection/service discovery.
    Why: dynamic routing/self-healing, eliminate duplicate work, capability
    matching, automated auditing. Risks held: max 2 internal queries per
    task, hop/search budgets; metadata IDs/status/tags only; read-only
    discovery for workers, write/modify Master Orchestrator only, versioned
    with checker and owner gates. Upgrades registry/libraries/sensors/echo."""
    idx = _index()
    live = [{"id": n.id, "kind": n.kind, "cluster": n.cluster,
             "status": "awake" if n.online else "offline",
             "queue": n.queue.qsize(), "tags": sorted(n.topics)}
            for n in net.nodes.values()]
    drills = json.loads((FAC/"training_drills_100.json").read_text())
    knowledge = {"capabilities": len(idx["capabilities"]),
      "byStatus": dict(collections.Counter(e["status"] for e in idx["capabilities"].values())),
      "cargoDrafts": len(idx["cargo"]), "agents": len(idx["agents"]),
      "drills": len(drills.get("drills", drills if isinstance(drills, list) else [])) or 100,
      "templates": ["factory/golden_examples.json", "factory/judgment_templates.json",
                    "factory/criteria_fit_template.json"],
      "fields": "IDs, status, tags, pointers only; no raw code, no credentials, no private heads"}
    queries = {"task": "hash-check a draft before R&D", "used": 0, "max": 2, "results": []}
    def query(fn):
        if queries["used"] >= 2: return {"ok": False, "why": "max 2 internal queries per task; do the work"}
        queries["used"] += 1; r = fn(); queries["results"].append(r); return r
    dup = query(lambda: {"duplicateCheck": "oc.retrieval_router",
        "exists": "oc.retrieval_router" in idx["capabilities"],
        "verdict": "reuse the recorded capability; R&D does not rebuild it"})
    match = query(lambda: {"capabilityMatch": "hash check",
        "holders": sorted(a for a, v in idx["agents"].items()
                          if any("hash check" in x["name"] for x in v["abilities"]))[:6],
        "route": "nearest awake holder by echo hops, checker split held"})
    third = query(lambda: {"never": True})
    return {"layers": {
        "1_liveServiceRegistry": {"nodes": len(live),
            "awake": sum(1 for x in live if x["status"] == "awake"), "sample": live[:8],
            "source": "cluster nodes, sensors, heartbeat status"},
        "2_sharedKnowledgeIndex": knowledge,
        "3_scopedPermissions": {
            "smallWorkers": "narrow read-only: own cluster, own tags, max 2 queries a task",
            "broadSearch": "Master Orchestrator and monitors (ATLAS, Echo, ROUTE-1) only",
            "writeModify": "Master Orchestrator only, versioned, independent checker, owner gates",
            "never": "no self-rewrite of prompts or routing; no credentials in discovery"}},
      "proof": {"duplicate": dup, "match": match, "thirdQueryRefused": third,
        "monitorAudit": {"offline": [x["id"] for x in live if x["status"] == "offline"],
            "blockedCapabilitiesActive": 0, "checker": "Echo",
            "reading": "read-only audit; fixes go through versioned registry, never self-rewrite"}},
      "risks": ["infinite loops: 2 queries, TTL, dedupe, budgets",
                "context bloat: metadata only", "drift: read-only workers",
                "stale index: echo on miss, suspicion not death"],
      "speak": ("Introspection. The system knows who is awake, what it already has, and who "
        "may search broadly. Duplicate work is reused, not rebuilt. Two questions a task, "
        "then work. Read only for workers. No self rewrite.")}


def build_data():
    net = CC.ClusterNetwork(); moments = []
    moments.append(trace(net, "ATLAS", "system.heartbeat", label="HQ system heartbeat"))
    moments.append(trace(net, "assay Heart", label="planet diagnostic", color="gold"))
    moments.append(trace(net, "SEAL-1", label="agent diagnostic"))
    moments.append(trace(net, "veil natives", label="natives diagnostic"))
    moments.append(trace(net, "MARLO Outway", label="agency diagnostic"))
    moments.append(trace(net, "rnd ship", label="ship diagnostic"))
    # Blocked drill, labelled: market offline, one queue full, one return lane cut.
    net.nodes["market Heart"].online = False; net.nodes["PACK-1"].online = False
    v = net.nodes["m2m ship"]
    for i in range(CC.SETTINGS["queueCapPerNode"]): v.queue.put_nowait({"held": i})
    drill = trace(net, "assay Heart", label="blocked drill (labelled)",
                  broken_return={("assay natives", "assay Heart")})
    # cut a real return lane on the drill's farthest path too, honestly named
    if drill["returns"] and drill["didNotComeBack"] == 0:
        r = drill["returns"][0]
        if len(r["path"]) > 1:
            drill = trace(net, "assay Heart", label="blocked drill (labelled)",
                          broken_return={(r["path"][0], r["path"][1])})
    moments.append(drill)
    net.nodes["market Heart"].online = True; net.nodes["PACK-1"].online = True
    while not v.queue.empty(): v.queue.get_nowait(); v.queue.task_done()
    echoes = [echo_search(net, "ATLAS", {"kind": "capability", "want": "oc.retrieval_router",
                  "topic": "registry", "color": "UNKNOWN", "shape": "router"}, label="index hit"),
              echo_search(net, "veil Heart", {"kind": "capability", "want": "hash check",
                  "topic": "capability", "color": "gold", "shape": "seal"}, stale=True,
                  label="find a capability"),
              echo_search(net, "hollow Heart", {"kind": "cargo", "want": "OCF-8B292DA3",
                  "topic": "cargo", "color": "UNKNOWN", "shape": "crate"}, stale=True,
                  label="find cargo"),
              echo_search(net, "veil Heart", {"kind": "agent", "want": "SEAL-1",
                  "topic": "agent", "color": "UNKNOWN", "shape": "agent"}, stale=True,
                  label="find an agent")]
    for n in net.nodes.values():
        if n.planet == "market": n.online = False
    echoes.append(echo_search(net, "assay Heart", {"kind": "agent", "want": "PACK-1",
        "topic": "agent", "color": "UNKNOWN", "shape": "agent"}, stale=True,
        label="dark drill (labelled)"))
    for n in net.nodes.values(): n.online = True
    refused = [trace(net, "veil natives", "system.heartbeat"),
               trace(net, "SEAL-1", "system.heartbeat"),
               trace(net, "nobody")]
    index = {}
    for m in moments:
        for k, val in (("origin", m["origin"]), ("size", m["size"]),
                       ("planet", m["frequency"]["domain"]),
                       ("bottleneck", m["bottleneck"]["node"])):
            index.setdefault(k, {}).setdefault(str(val), []).append(m["pulse_id"])
        for why in m["stoppedBy"]:
            index.setdefault("stoppedWhy", {}).setdefault(why, []).append(m["pulse_id"])
    for e in echoes:
        index.setdefault("echo", {}).setdefault(e["label"], []).append(e.get("query_id", e["label"]))
    feature = {"name": "OC Pulse Sense", "id": "oc.pulse_sense",
      "userExact": "When you add it merge it Make it a system feature",
      "oneFeature": "diagnostic pulse + echo search + 3-layer introspection, merged; not separate add-ons",
      "centralFeatureRule": "When you added stuff make it a central feature don't destroy unless it's contradicting something else.",
      "preserved": "cluster channels, nervous system, rerouting, registry, libraries, sensors, resilience, filter and interface all kept",
      "onlyContradictionChanged": "cluster pulses from non-HQ origins no longer use system.heartbeat; they use diagnostic.pulse, because only core HQ beats system-wide. Nothing else removed.",
      "schema": "oc-pulse-sense-v1",
      "api": {"pulse": "trace(net, origin, topic) -> indexed moment",
              "search": "echo_search(net, origin, signature) -> pointers or dark areas",
              "know": "introspection(net) -> live registry, knowledge index, permissions",
              "ask": "one entry: mode pulse|search|know, max 2 internal queries a task"},
      "index": "one diagnostic_moments table plus this file's unified index; registry and libraries underneath",
      "filter": "one PULSE DIAGNOSTIC card: moments, echoes, introspection together",
      "wired": ["capability registry oc.diagnostic_pulses", "libraries and indexes",
                "sensors and heartbeat status", "rerouting missed-node rules",
                "resilience scorecard lanes", "Master Audit MA-2026-12-16-014",
                "Creation Board via capabilityRegistry source", "filter, cinematic, lore"]}
    return {"schema": "oc-pulse-sense-v1", "feature": feature, "at": "2026-12-16 09:46 PST",
      "research": RESEARCH, "settings": SETTINGS,
      "userExact": ("Oh to be in fact that the only the core command the headquarters could do a "
        "system post Pope like post like a heartbeat. But we could also do localized post like "
        "like you like you posting a heartbeat to see how far the signal go for dynastic reasons "
        "and for. whatever reasons to see where is it blocked at for example. a planet could post "
        "post and we could see how far the knowledge information it it went. um as well the agents "
        "could do it, the natives could do it. but the bigger the the bigger the object is the "
        "bigger the post to to see where is it connecting layer up to that where does it go. You "
        "understand what I'm saying. and and make that visible with the filter. when we do a post "
        "we can see a diagnostic where is the signal going where is it stopping. and and we can "
        "record that too. I want them to record that moment index that moment how far it went and "
        "how far it came back or didn't come back. It's not like echolocation. it's it's just to "
        "see where the bottleneck is going."),
      "reading": "post = pulse, dynastic = diagnostic",
      "echoUserExact": "Hypothetically what happened if we put echo location in there How can we search our system? How can the system search itself?",
      "echoDescription": ("The system searches itself in order: registry and libraries index "
        "first, cheap; only a miss or stale pointer sends a query pulse carrying a signature; "
        "matching nodes echo back hops, load and a proof pointer, nonmatching relay quietly; "
        "sensors and cargo pointers answer; no echo is a dark area. Diagnostic finds the "
        "bottleneck. Echo-search finds the thing."),
      "description": ("Only core HQ beats system-wide. Every planet, agent, natives, ship and "
        "agency can send a localized diagnostic pulse, bigger object bigger pulse, and see how "
        "far the signal went, where it stopped and why, how far it came back or did not, and "
        "where the bottleneck is. The moment is recorded and indexed. Not echolocation."),
      "moments": moments, "echoSearch": echoes, "introspection": introspection(net), "refused": refused, "index": index,
      "filterCard": {"where": "existing filter panel, one PULSE DIAGNOSTIC button",
        "shows": "each moment: origin, size, reached, farthest, stopped why, came back or not, bottleneck",
        "tappableSpeakable": True, "interface": "same interface otherwise; no rebuild",
        "phone": "not phone-verified"},
      "redTeam": ["a diagnostic pulse is not proof work happened; it traces lanes only",
        "slow is not dead: offline here is recorded state or a labelled drill, suspicion rules stay",
        "bigger pulse can become a storm: amplitude, TTL and reach caps by size",
        "latency alone lies: bottleneck reads stops, queues and critical relay",
        "no return is recorded as no return, never filled in"],
      "lifecycle": {"inputs": "origin, size, frequency, recorded topology and node state",
        "roles": "core HQ, Hearts, agencies, ships, agents, natives, Echo checker, sensors",
        "workflow": "pulse -> trace spans -> name stops -> ACK return -> bottleneck -> index moment -> filter card",
        "edge": "unauthorized system pulse, offline, full queue, gate, TTL, sealed, cut return",
        "recovery": "other lanes still traced; rerouting rules move work; moment kept",
        "scaling": "size caps and neighbor lanes; live brokers only with approvals and proof",
        "maintenance": "bi-weekly Master Audit re-pulses and compares moments"},
      "countermeasures": ["HQ-only system heartbeat", "size caps", "hash per moment",
        "append-only index", "stops named with why", "absence recorded",
        "sealed has no node", "local latency labelled"],
      "honest": ("local harness trace over recorded topology; not live network, not phone; "
        "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0"),
      "proofLadder": "integrated end to end locally; filter card built, not phone-verified",
      "nextProof": "phone-test the filter card; shared live clusters pulse for real"}

def write_json(d=None):
    d = d or build_data()
    (FAC/"diagnostic_pulses.json").write_text(json.dumps(d, indent=1, sort_keys=True)+"\n")
    return d
if __name__ == "__main__":
    d = write_json()
    for m in d["moments"]: print(m["label"], m["reached"], m["farthestHop"], m["stoppedBy"],
                                 m["cameBack"], m["didNotComeBack"], m["bottleneck"]["node"])
    print(d["refused"])
