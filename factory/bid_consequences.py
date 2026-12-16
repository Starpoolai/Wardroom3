#!/usr/bin/env python3
"""OC bid accountability, Dec 16 2026 7:08 AM PST.

How agents bid, with what, and what happens if they do not follow through.

WITH WHAT, plainly: no agent Orbital balances exist in recorded OC and
nothing is minted. A bid is capability score + estimated internal Orbital
COST (load, distance, compute, pheromone; battery UNKNOWN neutral) + a
promise: deadline, heartbeat, exact output. The bond is therefore a
reputation/lease bond, not escrowed money: trust points are reserved,
returned on checked success, reduced on proved failure. Orbitals remain
an internal cost estimate, never dollars, never spent from a balance.

No destruction, ever. Consequences are lease, route, trust, future bids,
teaching and escalation, with evidence, appeal and a recovery path.
"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B
import swarm_memory as SM

FAC, OUT = B.FAC, B.FAC / "bid_consequences.json"
TEN_PARTS = ["1 bid with capability, estimated Orbital cost, load, distance, compute, pheromone",
 "2 promise: deadline, heartbeat interval, exact output schema/hash",
 "3 reputation bond reserved; no balances, no mint, no dollars",
 "4 lease and heartbeat while working",
 "5 checker decides output, maker never self-certifies",
 "6 no output, partial, late, false claim, repeat consequence matrix",
 "7 lose lease, reroute/rebid, trust down, bid penalty and cooldown",
 "8 template flag, teacher micro-lesson, escalation",
 "9 appeal with recorded evidence, external blocker reverses penalty",
 "10 recovery by checked successes; countermeasures, no destruction"]
MATRIX = {
 "heartbeat_missed": {"trust": -2, "bond": "held", "lease": "warning, then lost at deadline",
   "next": "ping once, prepare reroute"},
 "no_output": {"trust": -10, "bond": "forfeit reputation bond", "lease": "lost",
   "next": "reroute/rebid, cooldown, teacher lesson"},
 "partial": {"trust": -5, "bond": "half returned", "lease": "lost unless checker grants one bounded repair",
   "next": "missing parts rebid, template flagged"},
 "late": {"trust": -4, "bond": "returned minus late points", "lease": "closed",
   "next": "output accepted only if checker passes and cargo still needs it"},
 "false_claim": {"trust": -20, "bond": "forfeit", "lease": "lost immediately",
   "next": "quarantine claim, SEAL-1 audit, HQ escalation, longer cooldown"},
 "repeat": {"trust": "double the proved failure, capped", "bond": "larger bond next bid",
   "lease": "probation: smaller tasks only", "next": "teacher + canary before normal bids"},
 "external_blocker": {"trust": 0, "bond": "returned", "lease": "released clean",
   "next": "reroute; blocked gate is evidence, not misconduct"}}
COUNTERMEASURES = ["recorded bid and promise before award", "one lease, no overlap",
 "heartbeat plus deadline, finite retries", "independent checker and hashes",
 "external-blocker evidence stops penalty", "appeal before probation hardens",
 "cooldown bounded, recovery path named", "audit receipt for every consequence",
 "no destruction, no invented balances, human gates stay"]

class BidAccountability:
    def __init__(self, path=None):
        self.m = SM.SwarmMemory(path); self.db = self.m.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS bid_trust(agent TEXT PRIMARY KEY, trust REAL,
          successes INT, failures INT, cooldown_until REAL, probation INT);
        CREATE TABLE IF NOT EXISTS bid_contracts(id TEXT PRIMARY KEY, bid TEXT,
          agent TEXT, task TEXT, planet TEXT, cargo_id TEXT, cost_orbitals REAL,
          bond REAL, deadline REAL, heartbeat_every REAL, last_heartbeat REAL,
          expected TEXT, status TEXT, evidence TEXT);
        CREATE TABLE IF NOT EXISTS bid_events(n INTEGER PRIMARY KEY AUTOINCREMENT,
          contract TEXT, event TEXT, detail TEXT, at REAL, hash TEXT);"""); self.db.commit()
    def close(self): self.m.close()
    def trust(self, agent):
        self.db.execute("INSERT OR IGNORE INTO bid_trust VALUES(?,100,0,0,0,0)", (agent,))
        return dict(self.db.execute("SELECT * FROM bid_trust WHERE agent=?", (agent,)).fetchone())
    def _event(self, cid, event, detail, now):
        self.db.execute("INSERT INTO bid_events(contract,event,detail,at,hash) VALUES(?,?,?,?,?)",
          (cid, event, json.dumps(detail, sort_keys=True), now,
           B.sha(cid + event + json.dumps(detail, sort_keys=True))))
    def award(self, bid, deadline_seconds=900, heartbeat_every=120, expected=None, now=None):
        now = time.time() if now is None else now
        agent = bid["bidder"]; t = self.trust(agent)
        if t["cooldown_until"] > now:
            return {"ok": False, "refused": "bid cooldown active", "until": t["cooldown_until"],
                    "recovery": "teacher lesson, then canary small task"}
        bond = 10 + (10 if t["probation"] else 0) + min(20, t["failures"] * 2)
        if t["trust"] < bond:
            return {"ok": False, "refused": "trust below reputation bond",
                    "recovery": "supervised canary tasks restore trust"}
        cid = "CONTRACT-" + B.sha(json.dumps(bid, sort_keys=True) + str(now))[:14]
        self.db.execute("INSERT OR IGNORE INTO bid_contracts VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
          (cid, json.dumps(bid, sort_keys=True), agent, bid.get("task", "cargo"),
           bid.get("planet"), bid.get("cargo_id"), bid.get("costOrbitals", 0), bond,
           now + deadline_seconds, heartbeat_every, now,
           json.dumps(expected or {"exact": "checked output with hashes and receipt"}),
           "working", "{}"))
        self._event(cid, "awarded", {"bond": bond, "withWhat":
          "capability + estimated Orbital cost + promise; reputation bond reserved, no balance/mint"}, now)
        self.db.commit()
        return {"ok": True, "contract": cid, "agent": agent, "reputationBond": bond,
                "costOrbitalsEstimate": bid.get("costOrbitals"), "deadline": now + deadline_seconds,
                "heartbeatEvery": heartbeat_every, "money": "none: no balances, nothing minted/spent"}
    def heartbeat(self, cid, agent, now=None):
        now = time.time() if now is None else now
        r = self.db.execute("SELECT * FROM bid_contracts WHERE id=?", (cid,)).fetchone()
        if not r or r["agent"] != agent or r["status"] != "working":
            return {"ok": False, "refused": "no working lease for this agent"}
        self.db.execute("UPDATE bid_contracts SET last_heartbeat=? WHERE id=?", (now, cid))
        self._event(cid, "heartbeat", {"agent": agent}, now); self.db.commit()
        return {"ok": True, "contract": cid, "heartbeat": now}
    def _consequence(self, r, kind, evidence, now):
        t = self.trust(r["agent"]); base = {"no_output": -10, "partial": -5, "late": -4,
            "false_claim": -20, "heartbeat_missed": -2, "external_blocker": 0}[kind]
        repeat = t["failures"] >= 2 and base < 0
        delta = max(-30, base * 2) if repeat else base
        cooldown = 0 if kind == "external_blocker" else 3600 if kind == "false_claim" else 900
        if repeat: cooldown *= 2
        self.db.execute("UPDATE bid_trust SET trust=MAX(0,trust+?),failures=failures+?,"
                        "cooldown_until=?,probation=? WHERE agent=?",
          (delta, 0 if kind == "external_blocker" else 1,
           now + cooldown if cooldown else t["cooldown_until"],
           1 if repeat or kind == "false_claim" else t["probation"], r["agent"]))
        out = {"contract": r["id"], "agent": r["agent"], "kind": kind, "repeat": repeat,
          "trustDelta": delta, "lease": "released clean" if kind == "external_blocker" else "lost",
          "reroute": "rebid/reroute to next eligible bidder, cargo held safe",
          "bidPenalty": "cooldown + larger reputation bond + cost penalty on next bids",
          "cooldownSeconds": cooldown, "templateFlagged": kind != "external_blocker",
          "teacherLesson": f"micro-lesson: {kind}, promise deadline/heartbeat/exact output, FLAG early",
          "escalation": "HQ/SEAL-1" if kind == "false_claim" or repeat else "planet librarian",
          "appeal": "recorded evidence of external blocker/checker error reverses penalty",
          "recovery": "lesson -> canary small task -> checked successes restore trust",
          "destruction": "none", "evidence": evidence}
        self.db.execute("UPDATE bid_contracts SET status=?,evidence=? WHERE id=?",
                        (kind, json.dumps(out, sort_keys=True), r["id"]))
        self._event(r["id"], kind, out, now); self.db.commit(); return out
    def submit(self, cid, agent, output, checker_ok, complete=True, claim_true=True, now=None):
        now = time.time() if now is None else now
        r = self.db.execute("SELECT * FROM bid_contracts WHERE id=?", (cid,)).fetchone()
        if not r or r["agent"] != agent: return {"ok": False, "refused": "not your contract"}
        if r["status"] != "working": return {"ok": False, "refused": "lease already closed"}
        if not claim_true: return {"ok": False, **self._consequence(r, "false_claim", {"output": output}, now)}
        if not output: return {"ok": False, **self._consequence(r, "no_output", {}, now)}
        if not complete or not checker_ok:
            return {"ok": False, **self._consequence(r, "partial", {"checkerOk": checker_ok}, now)}
        if now > r["deadline"]:
            return {"ok": False, **self._consequence(r, "late", {"checkerOk": True}, now)}
        t = self.trust(agent)
        self.db.execute("UPDATE bid_trust SET trust=MIN(100,trust+3),successes=successes+1,"
                        "probation=CASE WHEN successes+1>=3 THEN 0 ELSE probation END WHERE agent=?", (agent,))
        self.db.execute("UPDATE bid_contracts SET status='checked_success',evidence=? WHERE id=?",
                        (json.dumps({"output": output, "checkerOk": True}), cid))
        self._event(cid, "checked_success", {"bondReturned": r["bond"]}, now); self.db.commit()
        return {"ok": True, "contract": cid, "bondReturned": r["bond"], "trust": self.trust(agent)}
    def sweep(self, now=None):
        now = time.time() if now is None else now; out = []
        for r in self.db.execute("SELECT * FROM bid_contracts WHERE status='working'").fetchall():
            if now > r["deadline"]:
                out.append(self._consequence(r, "no_output",
                    {"deadline": r["deadline"], "lastHeartbeat": r["last_heartbeat"]}, now))
            elif now - r["last_heartbeat"] > r["heartbeat_every"] * 2:
                out.append({"contract": r["id"], "warning": "heartbeat missed; ping once, prepare reroute",
                            "matrix": MATRIX["heartbeat_missed"]})
        return out
    def appeal(self, cid, agent, evidence, checker_confirms_external=False, now=None):
        now = time.time() if now is None else now
        r = self.db.execute("SELECT * FROM bid_contracts WHERE id=?", (cid,)).fetchone()
        if not r or r["agent"] != agent: return {"ok": False, "refused": "not your contract"}
        if not checker_confirms_external or not evidence:
            return {"ok": False, "refused": "appeal needs recorded evidence + independent checker confirmation"}
        old = json.loads(r["evidence"] or "{}"); delta = old.get("trustDelta", 0)
        self.db.execute("UPDATE bid_trust SET trust=MIN(100,trust-?),cooldown_until=0,probation=0 WHERE agent=?",
                        (delta, agent))
        self.db.execute("UPDATE bid_contracts SET status='external_blocker_appeal_upheld' WHERE id=?", (cid,))
        self._event(cid, "appeal_upheld", {"evidence": evidence, "trustRestored": -delta}, now)
        self.db.commit()
        return {"ok": True, "contract": cid, "trustRestored": -delta, "trust": self.trust(agent),
                "rule": "blocked gate is evidence, not misconduct"}

def build(path=None, write=True):
    a = BidAccountability(path); now = 1797432500.0
    # Real recorded bid system first: assay native little bidding.
    real = a.m.planet_bid("assay-monitor", "assay", "classify recorded draft", "monitor", now)
    winner = {**real["winner"], "task": "classify recorded draft", "planet": "assay"}
    good = a.award(winner, now=now)
    a.heartbeat(good["contract"], winner["bidder"], now + 60)
    success = a.submit(good["contract"], winner["bidder"],
                       {"tag": "held_human_gate", "hashes": "checked"}, True, now=now + 120)
    # Failure proofs are labelled simulations on the real bid shape; no
    # recorded agent is falsely accused in the live ledger.
    sims = {}
    for i, kind in enumerate(("no_output", "partial", "late", "false_claim")):
        agent = f"SIMULATED-{kind}"
        c = a.award({"bidder": agent, "task": "simulated " + kind, "planet": "assay",
                     "costOrbitals": winner["costOrbitals"]}, 300, 60, now=now + i)
        if kind == "no_output": sims[kind] = a.sweep(now + 400)[-1]
        elif kind == "partial": sims[kind] = a.submit(c["contract"], agent, {"part": 1}, False, False, now=now + 10)
        elif kind == "late": sims[kind] = a.submit(c["contract"], agent, {"done": 1}, True, True, now=now + 400)
        else: sims[kind] = a.submit(c["contract"], agent, {"claim": "sale"}, False, True, False, now=now + 10)
        sims[kind]["contractId"] = c["contract"]
    appeal = a.appeal(sims["no_output"]["contractId"], "SIMULATED-no_output",
                      {"recorded": "simulated blocked gate"}, True, now + 500)
    d = {"schema": "oc-bid-consequences/1", "tenParts": TEN_PARTS,
      "withWhat": "capability score + estimated internal Orbital cost (load/distance/compute/pheromone, battery UNKNOWN neutral) + deadline/heartbeat/exact-output promise + reputation bond",
      "bond": "reputation/lease bond only: no agent Orbital balances exist, nothing minted, spent or escrowed as money",
      "matrix": MATRIX, "countermeasures": COUNTERMEASURES,
      "realBid": real, "realSuccess": success,
      "simulatedFailures": sims, "appealProof": appeal,
      "recovery": "lesson -> canary small task -> 3 checked successes clears probation; trust capped 100",
      "proofLadder": "integrated end to end locally; failures simulated and labelled; not live/phone",
      "honest": "no destruction; Orbitals internal estimate never dollars; 0 sales"}
    if write and path is None: OUT.write_text(json.dumps(d, indent=1, sort_keys=True))
    a.close(); return d

def load_bids(): return json.loads(OUT.read_text())
if __name__ == "__main__":
    d = build(); print(json.dumps({"winner": d["realBid"]["winner"]["bidder"],
        "success": d["realSuccess"]["ok"], "appeal": d["appealProof"]["ok"]}, indent=1))
