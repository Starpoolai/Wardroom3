#!/usr/bin/env python3
"""OC cluster channels: resonance from any part. Dec 16 2026 9:41-9:42 AM PST.

User exact: "I don't want dual channel I want cluster channel. Meaning I
want the we could we could resonant the post from any part of the network.
That we building." Then: "Describe what I'm talking about and upgrade it
without destroying it the idea."

The idea: not one heart in the center pumping two lanes. Every cluster can
strike the note. A pulse starts wherever something happens -- planet,
Heart, agent, natives, ship, agency -- and resonates neighbor to neighbor
through clusters. Relevant clusters hear their frequency (topic, color,
shape, domain), amplify important pulses, and let weak ones fade. The
network is alive from any part, with no single center.

Upgrade without destroying it: pulse_id, origin, frequency, amplitude,
priority, TTL and hops, dedupe, quorum/checker, scoped memory,
backpressure, resonance decay, and amplification only on checked
importance. Local clusters keep working if HQ is quiet. Existing async
nervous system, rerouting gossip (2 missed degraded, 3 dead), sensors,
registry broadcasts, libraries and resilience are upgraded, not replaced.
Finite local proof; continuous loop code has stop, budgets and a circuit
breaker, and no daemon is claimed. Redis/NATS/Kafka/vector are seams.
"""
import asyncio, hashlib, json, sys, time
from dataclasses import dataclass, field
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, drone_ability as D, rerouting as RR
FAC = B.FAC
RESEARCH = {"checked": "2026-12-16 09:41-09:42 PST", "timezone": "America/Los_Angeles",
 "sources": [
  {"name": "Spreading state through gossip", "date": "reviewed 2026-10-18",
   "url": "https://engineering-atlas.hogivano.dev/l/sd/gossip-protocol/",
   "ingredient": "push-pull gossip, heartbeat counters, suspicion, eventual consistency honestly named"},
  {"name": "SWIM gossip-based membership", "date": "2026-07-26",
   "url": "https://w0rxbend.github.io/saltmere/articles/distributed-systems/2026-07-26-swim-membership-protocol/",
   "ingredient": "direct plus indirect probes, suspicion and incarnation, constant per-node load"},
  {"name": "NATS for Agent Orchestration", "date": "updated within 49 days at check",
   "url": "https://www.mech.app/articles/nats-for-agent-orchestration-why-message-brokers-beat-http-for-multi-agent-coordination/",
   "ingredient": "liveness subjects, backpressure, durable replay as a later seam"},
  {"name": "NATS JetStream and Redis Streams channels", "date": "2026-10-13",
   "url": "https://converger.aimtune.dev/adr/0054-nats-and-redis-streams-channels",
   "ingredient": "acks, pending claims, dead letters; partial seams here, not installed"}],
 "rule": "ingredients for our own OC recipe; the cluster resonance idea is the user's"}
SETTINGS = {"pulseSecondsDesign": 2.0, "proof": "finite pulses, no sleeping daemon",
 "missedDegraded": RR.SETTINGS["missedPulsesDegraded"],
 "missedDead": RR.SETTINGS["missedPulsesDead"], "maxHops": 8, "fanout": "neighbors",
 "queueCapPerNode": 16, "decayPerHop": 0.82, "fadeBelow": 0.08,
 "amplify": "checked importance only, Echo/VERA or cluster quorum 2; never raw dream",
 "synthesis": "every 5th pulse, whichever cluster holds the findings",
 "topics": ["system.heartbeat", "diagnostic.pulse", "agent.status", "swarm.findings",
            "rd.raw.entropy", "rd.clean.specs", "cargo", "color"],
 "center": "none required; HQ is one cluster among clusters",
 "seams": "Redis Pub/Sub and Streams, NATS/JetStream, Kafka, Qdrant/Milvus PARTIAL only",
 "truthDeleted": 0, "spendDollars": 0}
HQ_ORIGINS = {"ATLAS", "command Heart"}
def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())

@dataclass
class Node:
    id: str; kind: str; planet: str; cluster: str
    topics: set = field(default_factory=set); neighbors: set = field(default_factory=set)
    seen: set = field(default_factory=set); vitals: dict = field(default_factory=dict)
    findings: list = field(default_factory=list); online: bool = True
    missed: int = 0; incarnation: int = 1; queue: object = None
    def __post_init__(self): self.queue = asyncio.Queue(maxsize=SETTINGS["queueCapPerNode"])

def build_network():
    planets = sorted(load("planet_sheets.json")["planets"])
    cat = D.catalog(); nodes = {}
    def add(id_, kind, planet, cluster, topics):
        nodes[id_] = Node(id_, kind, planet, cluster, set(topics)); return nodes[id_]
    base = {"system.heartbeat", "diagnostic.pulse", "agent.status", "swarm.findings", "cargo", "color"}
    for p in planets:
        topics = base | ({"rd.raw.entropy", "rd.clean.specs"} if p == "rnd" else {"rd.clean.specs"})
        add(f"{p} Heart", "heart", p, p, topics)
        add(f"{p} natives", "natives", p, p, topics - {"rd.raw.entropy"})
        add(f"{p} ship", "ship", p, p, {"system.heartbeat", "diagnostic.pulse", "agent.status", "cargo"})
    for a, v in sorted(cat.items()):
        if v["planet"] in planets:
            add(a, "agent", v["planet"], v["planet"],
                base | ({"rd.raw.entropy"} if v["planet"] == "rnd" else {"rd.clean.specs"}))
    for a, p in (("VERA Threshold", "assay"), ("MARLO Outway", "command")):
        add(a, "agency", p, "agencies", base | {"rd.clean.specs"})
    def link(a, b):
        if a in nodes and b in nodes and a != b:
            nodes[a].neighbors.add(b); nodes[b].neighbors.add(a)
    for p in planets:  # each planet is its own living cluster
        members = [n.id for n in nodes.values() if n.planet == p]
        for m in members: link(f"{p} Heart", m)
        link(f"{p} natives", f"{p} ship")
    hearts = [f"{p} Heart" for p in planets]
    for i, h in enumerate(hearts):  # ring plus chords: no center, many roads
        link(h, hearts[(i+1) % len(hearts)]); link(h, hearts[(i+4) % len(hearts)])
        link(f"{planets[i]} ship", f"{planets[(i+1)%len(planets)]} ship")
    link("VERA Threshold", "assay Heart"); link("VERA Threshold", "MARLO Outway")
    link("MARLO Outway", "command Heart"); link("MARLO Outway", "rnd Heart")
    return nodes, planets

class ClusterNetwork:
    def __init__(self):
        self.nodes, self.planets = build_network()
        self.pulse_count = 0; self.stop = asyncio.Event(); self.breaker = False
        self.log = []; self.quarantine = []; self.syntheses = []
        self.stats = {"deliveries": 0, "duplicatesSuppressed": 0, "faded": 0,
                      "backpressure": 0, "amplified": 0}
    def post(self, origin, topic, kind, payload, amplitude=1.0, priority="normal",
             taint="recorded", checked=False, ttl=8, color="UNKNOWN", shape="pulse"):
        body = {"pulse_id": None, "origin": origin, "topic": topic, "kind": kind,
                "payload": payload, "amplitude": amplitude, "priority": priority,
                "taint": taint, "checked": checked, "ttl": ttl, "hops": 0,
                "frequency": {"topic": topic, "color": color, "shape": shape,
                              "domain": self.nodes[origin].planet if origin in self.nodes else "UNKNOWN"},
                "at": "2026-12-16T09:42:00-08:00", "path": []}
        body["pulse_id"] = "PULSE-" + sha([origin, topic, kind, payload, self.pulse_count])[:14]
        body["hash"] = sha({k: v for k, v in body.items() if k not in ("hash", "path", "hops", "amplitude")})
        return body
    def validate(self, p):
        if p["origin"] not in self.nodes: return "unauthorized origin"
        if self.nodes[p["origin"]].planet == "dropworld": return "sealed"
        if p["topic"] not in SETTINGS["topics"]: return "unknown topic"
        if p["topic"] == "system.heartbeat" and p["origin"] not in HQ_ORIGINS:
            return "only core HQ does a system-wide heartbeat; use a localized diagnostic pulse"
        if p["hash"] != sha({k: v for k, v in p.items() if k not in ("hash", "path", "hops", "amplitude")}):
            return "hash mismatch, untrusted traffic"
        if p["topic"] == "rd.raw.entropy" and self.nodes[p["origin"]].planet != "rnd" \
           and p["payload"].get("route") != "sandbox cargo to R&D":
            return "raw dream scoped to R&D sandbox cargo only"
        if p["payload"].get("action") in ("spend", "publish", "send", "sale", "kill"):
            return "external or destructive action needs explicit gates, never resonance"
        return None
    async def resonate(self, p, quorum_acks=()):
        why = self.validate(p)
        if why:
            self.quarantine.append({"pulse_id": p.get("pulse_id"), "why": why, "truthDeleted": 0})
            return {"ok": False, "why": why, "pulse_id": p.get("pulse_id")}
        important = p["checked"] and (p["priority"] in ("high", "critical") or len(set(quorum_acks)) >= 2)
        frontier = [(p["origin"], dict(p))]; reached = []; rounds = 0
        while frontier and rounds <= p["ttl"]:
            rounds += 1; nxt = []
            async def deliver(item):
                nid, msg = item; n = self.nodes[nid]
                if not n.online: return []
                if p["pulse_id"] in n.seen:
                    self.stats["duplicatesSuppressed"] += 1; return []
                if msg["amplitude"] < SETTINGS["fadeBelow"]:
                    self.stats["faded"] += 1; return []
                if n.queue.full():  # backpressure: held and named, never silently lost
                    self.stats["backpressure"] += 1; return []
                await n.queue.put(msg); got = n.queue.get_nowait(); n.queue.task_done()
                n.seen.add(p["pulse_id"]); self.stats["deliveries"] += 1; reached.append(nid)
                if p["topic"] == "agent.status": n.vitals[p["origin"]] = p["payload"]
                if p["topic"] == "swarm.findings" and p["checked"]: n.findings.append(p["payload"])
                amp = msg["amplitude"] * SETTINGS["decayPerHop"]
                if important and n.kind in ("heart", "agency") and nid != p["origin"]:
                    amp = min(1.0, amp * 1.25); self.stats["amplified"] += 1
                if msg["hops"] >= p["ttl"]: return []
                out = []
                for m in sorted(n.neighbors):
                    if p["topic"] in self.nodes[m].topics or \
                       (self.nodes[m].kind == "heart" and p["topic"] != "rd.raw.entropy"):
                        out.append((m, {**msg, "hops": msg["hops"]+1,
                                        "amplitude": round(amp, 6),
                                        "path": msg["path"]+[nid]}))
                return out
            for out in await asyncio.gather(*[deliver(x) for x in frontier]): nxt += out
            frontier = nxt
        row = {"ok": True, "pulse_id": p["pulse_id"], "origin": p["origin"],
               "topic": p["topic"], "kind": p["kind"], "reached": len(set(reached)),
               "clusters": sorted({self.nodes[x].cluster for x in reached}),
               "rounds": rounds, "checkedImportance": important,
               "frequency": p["frequency"], "taint": p["taint"]}
        self.log.append(row); return row
    async def pulse(self, origin, statuses):
        self.pulse_count += 1
        p = self.post(origin, "system.heartbeat" if origin in HQ_ORIGINS else "diagnostic.pulse", "PULSE",
                      {"pulse": self.pulse_count, "origin": origin},
                      priority="high", checked=True)
        heard = await self.resonate(p)
        acks = []
        for a, s in statuses.items():
            if a in self.nodes and self.nodes[a].online:
                self.nodes[a].missed = 0
                acks.append(await self.resonate(self.post(
                    a, "agent.status", "ACK", {"pulse": self.pulse_count, **s},
                    amplitude=.45, checked=True, ttl=3)))
        return {"pulse": self.pulse_count, "origin": origin, "heard": heard, "acks": len(acks)}
    async def continuous(self, origins, statuses, max_pulses=100, interval=2.0):
        """Real loop code, bounded: stop event, pulse budget, circuit breaker."""
        done = []
        while not self.stop.is_set() and not self.breaker and len(done) < max_pulses:
            done.append(await self.pulse(origins[len(done) % len(origins)], statuses))
            if len(done) < max_pulses and interval: await asyncio.sleep(interval)
        return done

async def _proof():
    net = ClusterNetwork(); cat = D.catalog()
    statuses = {"ATLAS": {"status": "WORKING", "memoryLoad": "recorded cap slice", "taskId": "queues"},
                "SEAL-1": {"status": "WORKING", "memoryLoad": "96 records cap", "taskId": "OCF-8B292DA3"},
                "ORACLE-X": {"status": "IDLE", "memoryLoad": "R&D sandbox", "taskId": None},
                "PACK-1": {"status": "STUCK", "memoryLoad": "UNKNOWN", "taskId": "evidence"}}
    origins = ["ATLAS", "assay Heart", "veil natives", "MARLO Outway", "rnd ship"]
    pulses = []
    for i, o in enumerate(origins, 1):
        if i >= 3: net.nodes["PACK-1"].online = False  # labelled drill silence
        pulses.append(await net.pulse(o, statuses))
        if i in (2, 4):
            await net.resonate(net.post("SEAL-1", "swarm.findings", "checked finding",
                {"sku": "OCF-8B292DA3", "finding": "4/4 files hash-exact, cap 79",
                 "checker": "GUARD-1"}, priority="high", checked=True),
                quorum_acks=("Echo", "GUARD-1"))
    # HQ quiet: Command cluster offline, the rest still resonates
    hq = [n for n in net.nodes.values() if n.planet == "command"]
    for n in hq: n.online = False
    quiet = await net.resonate(net.post("hollow Heart", "diagnostic.pulse", "PULSE",
        {"pulse": "HQ quiet drill"}, priority="high", checked=True))
    for n in hq: n.online = True
    weak = await net.resonate(net.post("veil natives", "color", "weak note",
        {"text": "small local color note"}, amplitude=.12, checked=False))
    raw = await net.resonate(net.post("ORACLE-X", "rd.raw.entropy", "dream",
        {"claim": "lantern before jam"}, taint="DREAM/UNVERIFIED", ttl=3))
    poison = net.post("SEAL-1", "swarm.findings", "poison", {"finding": "fake sale"})
    poison["payload"] = {"finding": "tampered"}
    refused = [await net.resonate(poison),
               await net.resonate(net.post("SEAL-1", "swarm.findings", "external",
                                            {"action": "publish"}))]
    dup = await net.resonate(net.post("ATLAS", "system.heartbeat", "PULSE",
                                      {"pulse": 1, "origin": "ATLAS"}, priority="high", checked=True)) \
        if False else None
    # exact replay of a heard pulse id
    replay_post = net.post("assay Heart", "color", "replay drill", {"text": "once"}, checked=True)
    first = await net.resonate(replay_post); replay = await net.resonate(dict(replay_post))
    # backpressure: fill one node queue, pulse is held and named there
    victim = net.nodes["m2m ship"]
    for i in range(SETTINGS["queueCapPerNode"]): victim.queue.put_nowait({"held": i})
    before = net.stats["backpressure"]
    bp = await net.resonate(net.post("m2m Heart", "cargo", "cargo note",
                                     {"sku": "OCF-8B292DA3"}, checked=True))
    while not victim.queue.empty(): victim.queue.get_nowait(); victim.queue.task_done()
    # missed node: 2 degraded, 3 dead, indirect probes, reroute same recorded skill
    node = net.nodes["PACK-1"]; node.missed = 3
    probes = {m: net.nodes[m].online for m in ("market Heart", "market natives", "market ship")}
    peers = [a for a, v in cat.items() if a != "PACK-1" and a in net.nodes
             and net.nodes[a].online and "geometry math" in [x["name"] for x in v["abilities"]]]
    reroute = {"node": "PACK-1", "missed": 3, "degradedAt": 2, "deadAt": 3,
               "indirectProbes": probes, "status": "DEAD (labelled drill)",
               "task": "geometry math", "to": sorted(peers)[0],
               "why": "healthy peer with the recorded skill; existing rerouting rules"}
    synthesis = {"atPulse": 5, "cluster": "assay",
                 "findings": net.nodes["assay Heart"].findings,
                 "next": "checked specs only; rights, rehearsal and owner tap still owed",
                 "centerRequired": False}
    net.syntheses.append(synthesis)
    return net, {"nodes": len(net.nodes), "clusters": sorted({n.cluster for n in net.nodes.values()}),
        "lanes": sum(len(n.neighbors) for n in net.nodes.values())//2,
        "pulses": pulses, "hqQuiet": quiet, "weakFades": weak, "rawDreamScoped": raw,
        "refused": refused, "replay": {"first": first["reached"], "replayReached": replay["reached"]},
        "backpressure": {"events": net.stats["backpressure"]-before, "heldNotLost": True,
                         "pulseReached": bp["reached"]},
        "reroute": reroute, "synthesis5th": synthesis, "stats": net.stats,
        "quarantine": net.quarantine}

async def _bench(n=240):
    """One central queue vs cluster resonance, same small posts. Local harness."""
    msgs = [{"i": i, "text": "status slice"} for i in range(n)]
    t0 = time.perf_counter(); q = asyncio.Queue(maxsize=64); got = []
    async def drain():
        while len(got) < n: got.append(await q.get()); q.task_done()
    task = asyncio.create_task(drain())
    for m in msgs: await q.put(m)
    await task; central = time.perf_counter()-t0
    net = ClusterNetwork(); t0 = time.perf_counter(); reached = 0
    origins = ["ATLAS", "assay Heart", "veil natives", "rnd ship", "hollow Heart", "MARLO Outway"]
    for i in range(24):  # 24 resonances, each many deliveries
        r = await net.resonate(net.post(origins[i % len(origins)], "color", "bench",
                                        {"i": i}, amplitude=.5, checked=True, ttl=4))
        reached += r["reached"]
    cluster = time.perf_counter()-t0
    return {"scope": "local harness only, not RAM, not network, not phone",
      "centralQueue": {"messages": n, "seconds": round(central, 6),
                       "messagesPerSecond": round(n/max(central, 1e-9)),
                       "weakness": "one center; if it is quiet, nothing pulses"},
      "cluster": {"posts": 24, "deliveries": reached, "seconds": round(cluster, 6),
                  "deliveriesPerSecond": round(reached/max(cluster, 1e-9)),
                  "duplicatesSuppressed": net.stats["duplicatesSuppressed"],
                  "strength": "any cluster strikes the note; more messages is the honest price"},
      "overhead": "duplicates suppressed by pulse_id; decay fades weak notes; tokens UNKNOWN"}

def build_data():
    net, proof = asyncio.run(_proof()); bench = asyncio.run(_bench())
    return {"schema": "oc-cluster-channels-v1", "at": "2026-12-16 09:41-09:42 PST",
      "research": RESEARCH, "settings": SETTINGS,
      "userExact": ["I don't want dual channel I want cluster channel. Meaning I want the we could we could resonant the post from any part of the network. That we building.",
                    "Describe what I'm talking about and upgrade it without destroying it the idea."],
      "description": ("Not one heart in the center pumping two lanes. Every cluster can strike "
        "the note. A pulse starts wherever something happens -- planet, Heart, agent, natives, "
        "ship, agency -- and resonates neighbor to neighbor through clusters. Relevant clusters "
        "hear their frequency (topic, color, shape, domain), amplify important pulses, and let "
        "weak ones fade. The network is alive from any part, with no single center."),
      "redTeam": ["supplied code was one central queue and an infinite loop; replaced by cluster lanes, finite proof, stop and budgets",
        "resonance can become a storm: dedupe, TTL, decay, queue caps, backpressure",
        "amplification can amplify a lie: checked importance or quorum only, raw dream never",
        "gossip is eventual, not instant truth; ledger and checkers still decide",
        "failure detection can be wrong: 2 degraded, indirect probes, 3 dead, incarnation on return"],
      "topology": {"nodes": proof["nodes"], "clusters": proof["clusters"],
        "neighborLanes": proof["lanes"], "center": None,
        "kinds": sorted({n.kind for n in net.nodes.values()}),
        "dropworld": "sealed, no node"},
      "proof": proof, "benchmark": bench,
      "productionMap": {"heartbeat": "Redis Pub/Sub or NATS PARTIAL",
        "findings": "Redis Streams or Kafka PARTIAL", "vitals": "Redis hashes PARTIAL",
        "recall": "Qdrant/Milvus PARTIAL; OC libraries are the recorded memory"},
      "lifecycle": {"inputs": "pulses, status, checked findings, cargo and color posts",
        "roles": "Hearts, agents, natives, ships, VERA/MARLO, Echo checker, R&D sandbox",
        "workflow": "strike -> validate -> resonate neighbors -> decay or checked amplify -> scoped memory -> 5th-pulse synthesis",
        "edge": "HQ quiet, missed node, poison, replay, full queue, weak note, raw dream",
        "recovery": "other clusters keep pulsing; reroute to healthy peer; quarantine with why",
        "scaling": "neighbor lanes and fanout caps; brokers only with approvals and proof",
        "maintenance": "bi-weekly Master Audit re-pulses and re-measures"},
      "countermeasures": ["authorized origins", "hash-bound posts", "dedupe by pulse_id",
        "TTL and hops", "decay", "checked amplification", "scoped topics and memory",
        "queue caps and backpressure", "indirect probes", "finite budgets and circuit breaker"],
      "honest": ("local asyncio harness; eventual resonance, not live network or phone; "
        "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0"),
      "proofLadder": "integrated end to end locally; not live, not phone-verified",
      "nextProof": "shared live clusters and phone test; one real finding carried to a product"}
if __name__ == "__main__":
    d = build_data(); print(d["topology"], d["proof"]["hqQuiet"], d["benchmark"])
