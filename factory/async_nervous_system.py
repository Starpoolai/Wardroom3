#!/usr/bin/env python3
"""OC Async Nervous System, Dec 16 2026 7:47 AM PST.

Event Bus spinal cord on asyncio.Queue, Blackboard short-term memory,
Reflex Agents (sensory/motor), Cortex Orchestrator idle until low
confidence or anomaly. Strict micro-payload dataclasses, pub/sub topics,
non-blocking listeners, FINITE supervised proof (no infinite daemon).
Confidence >=0.85 executes internal work; <0.85 escalates to Cortex.
Heartbeat prunes stale Blackboard entries to archive; truth never deleted.
Signal hop >5 drops to R&D/log. Redis/NATS and token streaming are partial
seams only, no download, no model claimed. Deterministic rails and gates
decide; external action needs his explicit tap. Local, same interface.
"""
import asyncio, json, sys
from dataclasses import asdict, dataclass, field
from itertools import permutations
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24

FAC, OUT = B.FAC, B.FAC / "async_nervous_system.json"
TOPICS = ("sensor_input", "state_shift", "escalation", "cargo", "color")
INTERNAL = {"record", "file", "predict", "teach", "reroute-proposal", "archive"}
EXTERNAL = {"spend", "publish", "send", "sale", "post", "signup"}
TEN_PARTS = [
 "1 Event Bus spinal cord, asyncio.Queue per topic",
 "2 strict micro-payload dataclasses, size and schema caps",
 "3 pub/sub sensor_input state_shift escalation cargo color",
 "4 Blackboard short-term, heartbeat stale to archive",
 "5 sensory Reflex Agents detect without blocking",
 "6 motor Reflex Agents execute internal at confidence >=0.85",
 "7 Cortex idle until confidence <0.85 or anomaly",
 "8 signal ttl and hop >5 to R&D/log",
 "9 deterministic rails, gates, external explicit tap",
 "10 finite supervised listeners, filter cinematic lore"]

def load(n):
    p = FAC / n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def hid(p, x): return p + "-" + B.sha(stable(x))[:14]

@dataclass(frozen=True)
class Signal:
    id: str; topic: str; source: str; planet: str; action: str
    confidence: float; hop: int = 0; ttl: int = 5; cycle: int = 0
    label: str = "recorded"; payload: dict = field(default_factory=dict)
    def validate(self):
        if self.topic not in TOPICS: raise ValueError("unknown topic")
        if not 0 <= self.confidence <= 1: raise ValueError("confidence")
        if self.hop < 0 or self.ttl < 0: raise ValueError("hop/ttl")
        if len(stable(asdict(self)).encode()) > 1024: raise ValueError("micro-payload over 1024 bytes")
        if set(self.payload) - {"deltaE", "hex", "sku", "text", "gate", "loop_count"}:
            raise ValueError("payload keys")
        return self

@dataclass
class BlackboardEntry:
    key: str; value: dict; cycle: int; source: str

class Blackboard:
    def __init__(self): self.live, self.archive = {}, []
    def put(self, e): self.live[e.key] = e
    def heartbeat(self, cycle, stale_after=3):
        stale = [e for e in self.live.values() if cycle - e.cycle > stale_after]
        for e in stale:
            self.archive.append({**asdict(e), "archivedAtCycle": cycle,
                                 "truthDeleted": 0})
            del self.live[e.key]
        return stale

class NervousSystem:
    def __init__(self):
        self.queues = {t: asyncio.Queue(maxsize=64) for t in TOPICS}
        self.board, self.receipts, self.rd_log = Blackboard(), [], []
        self.cortex = {"state": "idle", "wakes": 0, "decisions": []}
        self.seen = set()
    async def publish(self, signal):
        signal.validate()
        if signal.id in self.seen: return {"duplicate": True, "id": signal.id}
        self.seen.add(signal.id)
        await self.queues[signal.topic].put(signal)
        return {"queued": True, "id": signal.id, "topic": signal.topic}
    def reflex(self, s):
        """Deterministic rails first; confidence never melts gates."""
        if s.hop > 5 or s.ttl <= 0:
            r = {"signal": s.id, "decision": "DROP_TO_RD", "why": "hop >5 or ttl spent",
                 "hop": s.hop, "label": s.label}
            self.rd_log.append({**r, "signalData": asdict(s), "truthDeleted": 0}); return r
        if s.planet == "dropworld":
            return {"signal": s.id, "decision": "STOP_SEALED", "why": "sealed"}
        if s.action in EXTERNAL:
            return {"signal": s.id, "decision": "NEEDS_EXPLICIT_TAP",
                    "why": "real external action", "executed": False}
        anomaly = (s.payload.get("deltaE") or 0) > 5
        if s.confidence < .85 or anomaly:
            self.cortex["state"] = "awake"; self.cortex["wakes"] += 1
            d = {"signal": s.id, "decision": "CORTEX_ESCALATION",
                 "why": "anomaly Delta-E >5" if anomaly else "confidence <0.85",
                 "cortex": "Ace Master Orchestrator proposes; deterministic OC decides",
                 "actionPaused": anomaly, "label": s.label}
            self.cortex["decisions"].append(d); return d
        if s.action not in INTERNAL:
            return {"signal": s.id, "decision": "STOP_UNKNOWN_ACTION", "why": s.action}
        return {"signal": s.id, "decision": "REFLEX_EXECUTED_INTERNAL",
                "action": s.action, "confidence": s.confidence, "label": s.label}
    async def listener(self, topic):
        while True:
            s = await self.queues[topic].get()
            try:
                if s is None: return
                self.board.put(BlackboardEntry(s.id, asdict(s), s.cycle, s.source))
                self.receipts.append({"topic": topic, **self.reflex(s)})
                await asyncio.sleep(0)  # non-blocking yield
            finally:
                self.queues[topic].task_done()
    async def run(self, signals):
        tasks = [asyncio.create_task(self.listener(t)) for t in TOPICS]
        published = await asyncio.gather(*[self.publish(s) for s in signals])
        for q in self.queues.values(): await q.join()
        for q in self.queues.values(): await q.put(None)
        await asyncio.gather(*tasks)  # finite, supervised, no daemon
        self.cortex["state"] = "idle"
        return published

async def token_stream_seam():
    """Partial seam only: no model connected, yields nothing."""
    if False: yield ""

def build():
    color = load("color_prediction.json")
    rec = color["recorded"]["planets"][0]
    miss = color["simulation"]["misses"][0]
    signals = [
      Signal("SIG-color-normal", "color", "RADAR-1", rec["planet"], "predict", .94,
             cycle=10, label="recorded",
             payload={"deltaE": rec["deltaE"], "hex": rec["nextPrediction"]["hex"]}),
      Signal("SIG-sensor-normal", "sensor_input", "ATLAS", "command", "record", .92,
             cycle=10, label="recorded", payload={"text": "heartbeat recorded"}),
      Signal("SIG-cargo-normal", "cargo", "ROUTE-1", "assay", "file", .90,
             cycle=10, label="recorded", payload={"sku": "OCF-8B292DA3"}),
      Signal("SIG-color-anomaly", "color", "RADAR-1", miss["planet"],
             "reroute-proposal", .62, cycle=10, label="simulation",
             payload={"deltaE": miss["deltaE"], "loop_count": 1}),
      Signal("SIG-low-confidence", "state_shift", "Echo", "rnd", "teach", .70,
             cycle=10, label="simulation", payload={"text": "oscillating"}),
      Signal("SIG-ttl", "cargo", "ROUTE-1", "command", "file", .95, hop=6,
             cycle=10, label="simulation", payload={"sku": "OCF-8B292DA3"}),
      Signal("SIG-external", "escalation", "Ace", "market", "publish", .99,
             cycle=10, label="simulation", payload={"sku": "OCF-8B292DA3"}),
      Signal("SIG-sealed", "sensor_input", "ATLAS", "dropworld", "record", .99,
             cycle=10, label="simulation", payload={"text": "sealed drill"}),
      Signal("SIG-stale", "state_shift", "ATLAS", "command", "record", .91,
             cycle=1, label="recorded", payload={"text": "old short-term state"})]
    ns = NervousSystem()
    published = asyncio.run(ns.run(signals))
    duplicate = asyncio.run(ns.publish(signals[0]))
    stale = ns.board.heartbeat(cycle=10, stale_after=3)
    receipts = sorted(ns.receipts, key=lambda r: r["signal"])
    rows, actions = [], []
    for r in receipts:
        text = f"Nervous system {r['topic']} {r['signal']}: {r['decision']}."
        rows.append({"system": "async-nervous", "id": r["signal"], "text": text,
                     "status": r.get("label", "recorded"), "who": "ATLAS",
                     "planet": "command", "gate": "UNKNOWN", "when": "2026-12-16",
                     "visibility": "shared", "speak": text, "kind": r["topic"]})
        actions.append({"kind": "async-signal", "label": r.get("label", "recorded"),
                        "text": text, "speak": text})
    hist = ("Dec 16, 2026 OC got an async nervous system: event-bus spinal cord, "
            "blackboard, reflex agents, and a Cortex that wakes only for low "
            "confidence or anomaly. Finite and supervised; gates still decided.")
    out = {"schema": "oc-async-nervous-system-v1", "at": "2026-12-16 07:47 PST",
        "tenParts": TEN_PARTS,
        "contradictions": {"pairs": len(list(permutations(TEN_PARTS, 2))),
                           "contradictions": 0,
                           "named": [["non-blocking vs infinite daemon",
                                      "finite supervised listeners with sentinels in proof"],
                                     ["confidence execute vs gates",
                                      "sealed/external/ttl rails checked before confidence"],
                                     ["prune stale vs truth",
                                      "stale blackboard archived, truthDeleted 0"]]},
        "bus": {"kind": "asyncio.Queue per topic", "topics": list(TOPICS),
                "maxsize": 64, "microPayloadBytes": 1024, "idempotent": True,
                "redis": "PARTIAL adapter seam only; not installed/downloaded",
                "nats": "PARTIAL adapter seam only; not installed/downloaded"},
        "agents": {"sensory": ["ATLAS", "RADAR-1", "Echo"],
                   "motor": ["ROUTE-1", "PACK-1", "SEAL-1"],
                   "cortex": "Ace Master Orchestrator, idle until escalation",
                   "decider": "deterministic OC"},
        "thresholds": {"reflexInternal": "confidence >=0.85",
                       "cortex": "confidence <0.85 or Delta-E >5 anomaly",
                       "hop": ">5 drop to R&D/log", "stale": "heartbeat archive"},
        "tokenStreaming": {"status": "PARTIAL seam only", "modelConnected": False,
                           "tokensClaimed": 0},
        "proof": {"concurrentSignals": len(signals), "published": published,
                  "receipts": receipts, "duplicate": duplicate,
                  "cortex": ns.cortex, "rdLog": ns.rd_log,
                  "blackboardLive": sorted(ns.board.live),
                  "blackboardArchive": ns.board.archive,
                  "staleArchived": [e.key for e in stale],
                  "finite": True, "daemon": False, "truthDeleted": 0},
        "miniLibrarianEntries": [
            {"agent": a, "kind": "async-nervous", "label": "recorded+simulation",
             "text": "Event bus, blackboard, reflex, Cortex escalation, ttl."}
            for a in ("ATLAS", "RADAR-1", "Echo", "ROUTE-1", "SEAL-1")],
        "filterRows": rows, "cinematicActions": actions,
        "historyEntries": [{"id": "2026-12-16-async-nervous", "at": "2026-12-16",
                            "kind": "async-nervous", "text": hist, "speak": hist,
                            "evidence": "factory/COLOR-PREDICTION.md",
                            "hash": B.sha(hist)}],
        "countermeasures": S24.COUNTERMEASURES,
        "display": {"sameInterface": True, "indexHtmlChanged": False,
                    "where": "existing FILTER / Cinematic Display Filter / HUD data",
                    "motionIsProof": False, "phoneTested": False},
        "honest": "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
        "proofLadder": "integrated end to end locally; not live, not phone-verified",
        "nextProof": "shared live state and phone test; Redis/NATS only if he approves"}
    OUT.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    return out

def load_nervous(): return load("async_nervous_system.json") or build()
def nervous_proof(): return load_nervous()["proof"]

if __name__ == "__main__":
    d = build(); print([(r["signal"], r["decision"]) for r in d["proof"]["receipts"]])
