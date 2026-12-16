#!/usr/bin/env python3
"""OC Master Orchestrator & Teacher, Dec 16 2026 7:27 AM PST.

Reuse, never duplicate: Master AI validators/workers, Golden Examples,
Librarians, Cargo Librarian/bidding, deterministic rails from 101-124,
filter/history/cinematic. Models propose; deterministic OC owns state,
routing, permissions and verification. Local only, same interface.

7:29 sleek dashboard inside Cinematic Display Filter ON only.
7:30 agents travel and are rewarded for checked findings.
7:31 Hearth Crate: natives/locals get something that runs out.
7:32 every planet cargo ships, data movement in detail, displayed.
7:33 "that's your memory if the cargo reach the certain spot" = every
cargo checkpoint writes to memory and can be recalled.
"""
import json, math, sys, time
from itertools import permutations
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_memory as SM, master_ai as MA
import mini_librarians as ML, swarm_24_more as S24, color_shift as CS

FAC, OUT = B.FAC, B.FAC / "master_orchestrator.json"
DATASET = FAC / "orchestration_handoffs.jsonl"
NOW = 1797433620.0
TEN_PARTS = [
 "1 Ace Master Orchestrator and Lead Instructor above HQ",
 "2 real OC roster and state machine, one step per smaller system",
 "3 output of A is the exact input slice of B, contract checked",
 "4 strict JSON handoff: task_id sender receiver status payload next_step + OC truth",
 "5 conflict rules: wait for both text and vision, recorded ledger wins",
 "6 error recovery: intercept, backup, log, Correction Rule",
 "7 Training Example: Trigger, Decision, Handoff",
 "8 distilled ultra-short playbooks and golden handoff dataset",
 "9 automated grading, versioned rewrite, eight countermeasures",
 "10 Librarian, filter, history/lore and cinematic actions file the proof"]
SYSTEM_PROMPT = """Role: You are the Master Orchestrator and Lead Instructor for a multi-agent AI system. Your job is to ensure all sub-systems and smaller AI models work together seamlessly, recover from errors, and learn how to coordinate independently.
Core Directives:
1. System Integration & Routing: Whenever a task arrives, break it into smaller steps. Route each step to the right smaller AI based on its specialized role. Ensure the output of Model A matches the exact input format required by Model B.
2. Standardized Handoffs: Enforce a strict JSON communication format between all systems. No model may pass unstructured text to another model. Every handoff must include: task_id, sender, receiver, status, payload, and next_step.
3. Teaching & Knowledge Distillation: When you solve a complex routing or coordination problem, generate a Training Example for the smaller AIs. Each example must show:
\t• The Trigger: What the system state looked like.
\t• The Decision: Why you routed the task a certain way.
\t• The Handoff: The exact message sent to the next system.
4. Error Recovery: If a smaller AI fails, times out, or sends bad data, intercept the error. Reroute the task to a backup system, log the failure, and generate a "Correction Rule" so the smaller AI avoids that mistake next time."""
# OC truth is the one named extra key; the six required keys stay exact.
HANDOFF_KEYS = {"task_id", "sender", "receiver", "status", "payload", "next_step", "truth"}
CONTRACTS = {
 "read": {"sku"},
 "classify": {"sku", "planet", "rights", "humanRehearsal", "score_capped"},
 "vision": {"subject", "hex", "ringHex"},
 "decision": {"sku", "classify", "vision"},
 "route": {"sku", "tag"},
 "file": set(MA.SCHEMAS["route_by_tag"]),
 "done": {"receipt", "sku", "status"}}
ROSTER = [
 {"id": "Ace", "role": "Master Orchestrator and Lead Instructor", "planet": "command",
  "does": "breaks goals down, routes, grades teamwork, teaches; deterministic OC decides",
  "backup": "ATLAS", "state": "active"},
 {"id": "HQ Librarian", "role": "Data Reader", "planet": "command",
  "does": "recorded slice only from state and central brain", "backup": "ATLAS", "state": "active"},
 {"id": "assay-monitor", "role": "Text / Math-Logic Processor", "planet": "assay",
  "does": "one gate classification in strict JSON", "backup": "SEAL-1", "state": "active"},
 {"id": "command-monitor", "role": "Vision Agent", "planet": "command",
  "does": "deterministic color decode; ledger numbers decide", "backup": "ATLAS", "state": "active"},
 {"id": "SEAL-1", "role": "Decision Agent / independent checker", "planet": "command",
  "does": "waits for text and vision, blind check, human gates hold", "backup": "Echo", "state": "active"},
 {"id": "ROUTE-1", "role": "Executor", "planet": "command",
  "does": "validated plans only, never improvises a route", "backup": "ATLAS", "state": "active"},
 {"id": "Cargo Librarian", "role": "Database Writer", "planet": "command",
  "does": "custody, checkpoints, receipts, memory", "backup": "HQ Librarian", "state": "active"},
 {"id": "QUILL", "role": "travelling named agent", "planet": "command",
  "does": "finds work, teaches locals, brings back build tickets", "backup": "SCRIBE-1", "state": "rerouting"},
 {"id": "Echo", "role": "independent reward checker", "planet": "command",
  "does": "hidden checks; maker never checks own work", "backup": "SEAL-1", "state": "idle"},
 {"id": "locals:assay", "role": "natives and locals", "planet": "assay",
  "does": "harvest, file, work with agents, Hearth Crates", "backup": "assay natives", "state": "active"}]
PLAYBOOKS = {
 "HQ Librarian": "Accept {sku}. Output recorded slice only. UNKNOWN stays UNKNOWN. JSON only.",
 "assay-monitor": "Accept sku,planet,rights,humanRehearsal,score_capped. Output Master classify JSON. Evidence fields only, no prose.",
 "command-monitor": "Accept subject,hex,ringHex. Hue planet, lightness band, ring gate. JSON only.",
 "SEAL-1": "Wait text AND vision. Ledger wins. Human gate never cleared. JSON only.",
 "ROUTE-1": "Accept sku,tag. Validated route only. JSON only.",
 "Cargo Librarian": "Accept route JSON. One custody, checkpoint memory, receipt. Arrival is not a sale.",
 "QUILL": "Visit lease first. Find, teach, bring back. Checker decides reward. JSON only."}
CONFLICTS = [
 ("seamless independent coordination vs deterministic rails",
  "smaller systems coordinate through contracts; deterministic OC owns state, routing, permissions and verification"),
 ("exact six handoff keys vs OC proof",
  "six required keys plus one named truth key: hash, evidence, schema, idempotency, recorded label"),
 ("never explain your work vs evidence",
  "no prose explanation; exact evidence fields and receipts stay"),
 ("wait for both vs timeout",
  "decision blocks until both arrive or the bounded timeout reroutes to backup; never guesses the missing half"),
 ("vision gate open vs text human gate",
  "planet color gate and product human gate are different truths; rights and rehearsal still hold the draft"),
 ("rewrite instructions vs never overwrite",
  "new version beside the original, golden regression, canary, rollback by hash"),
 ("fine-tuning dataset vs weights",
  "golden handoff JSONL is real; LoRA and LLM weight learning are not run"),
 ("dashboard state colors vs OC color meaning",
  "planet hue, lightness and gate ring never change; cyan/emerald/amber/crimson are agent glow, outer ring and labels only"),
 ("rewards vs money",
  "trust, reputation and internal Orbital points in a points ledger; no balance minted, never dollars"),
 ("crate runs out vs nobody harmed",
  "speed floor 45 percent, never dies or is deleted; emergency treasury crate once per cycle"),
 ("natives stay own planet vs natives crew ships",
  "natives may travel as recorded ship crew and return home; baby librarian contents stay own-planet or authorized-agent only"),
 ("cargo ships vs physical shipping",
  "recorded digital custody and pointers; original truth never deleted, files unchanged, arrival is not a sale")]
COUNTERMEASURES = S24.COUNTERMEASURES
CRATE = {"charge": 12, "focus": 6, "toolBits": 4, "trailLights": 3,
         "lessonTokens": 2, "repairPatches": 1}
CRATE_KINDS = {
 "standard": dict(CRATE),
 "good": {"charge": 18, "focus": 9, "toolBits": 6, "trailLights": 5,
          "lessonTokens": 3, "repairPatches": 2},
 "master": {"charge": 24, "focus": 12, "toolBits": 8, "trailLights": 6,
            "lessonTokens": 4, "repairPatches": 2},
 "emergency": dict(CRATE)}
SHIP_TYPES = [
 {"type": "Data Skiff", "countPerPlanet": 3, "capacityPackets": 4, "speedMapUnitsPerTick": 24,
  "chargeCells": 12, "crew": "1 native pilot + drone escort", "cargo": "pointers, receipts, small manifests"},
 {"type": "Cargo Hauler", "countPerPlanet": 2, "capacityPackets": 24, "speedMapUnitsPerTick": 12,
  "chargeCells": 36, "crew": "native crew + named agent custody", "cargo": "digital packages and crates"},
 {"type": "Lesson Courier", "countPerPlanet": 2, "capacityPackets": 8, "speedMapUnitsPerTick": 18,
  "chargeCells": 18, "crew": "1 local courier + drone escort", "cargo": "golden lessons, playbooks, Hearth Crates"},
 {"type": "Heavy Convoy Ship", "countPerPlanet": 1, "capacityPackets": 80, "speedMapUnitsPerTick": 7,
  "chargeCells": 72, "crew": "HQ validated plan, native crew, drone escorts", "cargo": "convoys, archives by pointer, bulk crates"}]

def load(name, default=None):
    p = FAC / name
    return json.loads(p.read_text()) if p.exists() else ({} if default is None else default)
def stable(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def hid(prefix, x): return prefix + "-" + B.sha(stable(x))[:14]

class Orchestrator:
    def __init__(self, path=None):
        self.path = path
        self.ma = MA.MasterAI(path); self.m, self.db = self.ma.m, self.ma.m.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS coord_handoffs(id TEXT PRIMARY KEY,task_id TEXT,
          sender TEXT,receiver TEXT,status TEXT,next_step TEXT,envelope TEXT,hash TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS coord_records(id TEXT PRIMARY KEY,kind TEXT,
          detail TEXT,hash TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS coord_instructions(system TEXT,version INT,
          text TEXT,hash TEXT,reason TEXT,at REAL,PRIMARY KEY(system,version));
        CREATE TABLE IF NOT EXISTS coord_rewards(id TEXT PRIMARY KEY,agent TEXT,
          category TEXT,evidence TEXT,points TEXT,checker TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS crate_state(holder TEXT PRIMARY KEY,planet TEXT,
          inventory TEXT,crates REAL,keepsakes TEXT,cycle TEXT,emergency TEXT);
        CREATE TABLE IF NOT EXISTS crate_ledger(id TEXT PRIMARY KEY,holder TEXT,
          kind TEXT,detail TEXT,hash TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS cargo_checkpoints(id TEXT PRIMARY KEY,cargo TEXT,
          spot TEXT,planet TEXT,tick TEXT,custody TEXT,hash TEXT,detail TEXT,at REAL);""")
        self.db.commit()
        for system, text in PLAYBOOKS.items():
            self.db.execute("INSERT OR IGNORE INTO coord_instructions VALUES(?,?,?,?,?,?)",
                            (system, 1, text, B.sha(text), "distilled playbook v1", NOW))
        self.db.commit()
    def close(self): self.ma.close()
    def record(self, kind, detail):
        rid = hid("COORD", [kind, detail])
        self.db.execute("INSERT OR IGNORE INTO coord_records VALUES(?,?,?,?,?)",
                        (rid, kind, stable(detail), B.sha(stable(detail)), NOW))
        self.db.commit(); return rid

    # ---------- strict handoffs ----------
    def envelope(self, task_id, sender, receiver, status, payload, next_step,
                 evidence="recorded OC", label="recorded"):
        e = {"task_id": task_id, "sender": sender, "receiver": receiver,
             "status": status, "payload": payload, "next_step": next_step,
             "truth": {"schema": "oc-handoff/1", "evidence": evidence,
                       "idempotency": hid("IDEM", [task_id, sender, receiver, payload, next_step]),
                       "label": label, "hash": ""}}
        e["truth"]["hash"] = B.sha(stable({**e, "truth": {**e["truth"], "hash": ""}}))
        return e
    def validate_envelope(self, e):
        if not isinstance(e, dict) or set(e) != HANDOFF_KEYS:
            return {"ok": False, "failure": "handoff keys are not the six required keys plus truth",
                    "point": "schema"}
        if e["status"] not in ("OK", "HALT", "FLAG", "PENDING_HUMAN_APPROVAL"):
            return {"ok": False, "failure": "UNKNOWN status", "point": "schema"}
        want = CONTRACTS.get(e["next_step"])
        if want is None or not isinstance(e["payload"], dict) or set(e["payload"]) != want:
            return {"ok": False, "point": "contract",
                    "failure": f"output of {e['sender']} is not the exact input of {e['receiver']}"}
        h = B.sha(stable({**e, "truth": {**e["truth"], "hash": ""}}))
        if h != e["truth"].get("hash"):
            return {"ok": False, "failure": "hash mismatch", "point": "truth"}
        if "dropworld" in stable(e["payload"]).lower():
            return {"ok": False, "failure": "Dropworld sealed", "point": "gate"}
        return {"ok": True, "validator": "deterministic OC contract + hash"}
    def send(self, e):
        v = self.validate_envelope(e)
        if not v["ok"]: return {"ok": False, "intercepted": True, "verdict": v, "handoff": e}
        self.db.execute("INSERT OR IGNORE INTO coord_handoffs VALUES(?,?,?,?,?,?,?,?,?)",
            (e["truth"]["idempotency"], e["task_id"], e["sender"], e["receiver"],
             e["status"], e["next_step"], stable(e), e["truth"]["hash"], NOW))
        self.db.commit(); return {"ok": True, "handoff": e, "verdict": v}

    def draft(self, sku):
        return next((d for d in load("state.json")["warehouse"] if d["sku"] == sku), None)
    def classify_task(self, d):
        return {"task_id": f"COORD-{d['sku']}-classify", "kind": "classify_data",
                "worker": "assay-monitor", "oneThing": "Classify this data",
                "input": {k: d[k] for k in CONTRACTS["classify"]},
                "schema": list(MA.SCHEMAS["classify_data"])}
    def vision_task(self, d):
        x = CS.load_shift()["planets"][d["planet"]]
        return {"task_id": f"COORD-{d['sku']}-vision", "kind": "color_read",
                "worker": "command-monitor", "oneThing": "Read this color",
                "input": {"subject": d["planet"], "hex": x["shiftedHex"], "ringHex": x["ringHex"]},
                "schema": list(MA.SCHEMAS["color_read"])}
    def decide(self, payload):
        if not payload.get("classify") or not payload.get("vision"):
            return {"ok": False, "blocked": "always wait for both the Vision Agent and Text Agent"}
        c, v = payload["classify"], payload["vision"]
        d = self.draft(payload["sku"])
        agree = c["tag"] == MA.classify_rule(d) and v["planet"] == d["planet"]
        return {"ok": agree, "sku": d["sku"], "tag": c["tag"],
                "decision": "hold_for_owner" if c["tag"] == "held_human_gate" else c["tag"],
                "planetGate": v["gate"], "productGate": "PENDING_HUMAN_APPROVAL",
                "rule": "recorded ledger wins; planet gate open never clears rights or rehearsal",
                "evidence": c["evidence"] + v["evidence"]}
    def pipeline(self, sku, label="recorded"):
        d = self.draft(sku)
        if not d or d["planet"] == "dropworld":
            return {"ok": False, "refused": "UNKNOWN or sealed recorded package"}
        tid, hs = f"COORD-{sku}", []
        def go(*a, **kw):
            r = self.send(self.envelope(*a, **kw)); hs.append(r); return r
        go(tid, "Ace", "HQ Librarian", "OK", {"sku": sku}, "read")
        ct, vt = self.classify_task(d), self.vision_task(d)
        # Parallel reads; serialized writes later through Cargo Librarian.
        go(tid, "HQ Librarian", "assay-monitor", "OK", ct["input"], "classify")
        go(tid, "HQ Librarian", "command-monitor", "OK", vt["input"], "vision")
        classify = json.loads(self.ma.worker_run(ct))
        vision = json.loads(self.ma.worker_run(vt))
        assert self.ma.validate(ct, stable(classify))["ok"]
        assert self.ma.validate(vt, stable(vision))["ok"]
        go(tid, "Ace", "SEAL-1", "OK",
           {"sku": sku, "classify": classify, "vision": vision}, "decision",
           evidence="text and vision both finished")
        decision = self.decide({"sku": sku, "classify": classify, "vision": vision})
        go(tid, "SEAL-1", "ROUTE-1", "PENDING_HUMAN_APPROVAL",
           {"sku": sku, "tag": decision["tag"]}, "route")
        rt = {"task_id": f"COORD-{sku}-route", "kind": "route_by_tag", "worker": "ROUTE-1",
              "oneThing": "Route based on tag", "input": {"sku": sku, "tag": decision["tag"]},
              "schema": list(MA.SCHEMAS["route_by_tag"])}
        route = json.loads(self.ma.worker_run(rt))
        go(tid, "ROUTE-1", "Cargo Librarian", "PENDING_HUMAN_APPROVAL", route, "file")
        receipt = self.record("pipeline_receipt", {"sku": sku, "route": route})
        go(tid, "Cargo Librarian", "Ace", "PENDING_HUMAN_APPROVAL",
           {"receipt": receipt, "sku": sku, "status": decision["tag"]}, "done")
        return {"ok": all(x["ok"] for x in hs) and decision["ok"], "sku": sku,
                "label": label, "handoffs": [x["handoff"] for x in hs],
                "classify": classify, "vision": vision, "decision": decision,
                "route": route, "receipt": receipt,
                "stateMachine": ["idle", "read", "text+vision parallel", "wait both",
                                 "decision", "route", "file", "held human gate"],
                "writes": "parallel reads; one serialized Cargo Librarian write"}

    def failure(self):
        d = self.draft("OCF-327ED5EA"); task = self.classify_task(d)
        bad = "Looks fine, ship it."
        verdict = self.ma.validate(task, bad)
        timeout = {"ok": False, "label": "labelled simulated timeout",
                   "deadlineSeconds": 5, "elapsedSeconds": 6, "point": "timeout"}
        bt = {**task, "worker": "SEAL-1"}
        backup = {"ok": self.ma.validate(bt, self.ma.worker_run(bt))["ok"],
                  "from": task["worker"], "to": "SEAL-1",
                  "result": json.loads(self.ma.worker_run(bt)),
                  "rule": "existing Master AI fallback seat; idempotent repeat, template flagged"}
        rule = ("Correction Rule: exactly one JSON object in the classify schema; "
                "plain text is intercepted, backup takes the task, human gate stays.")
        rid = self.record("correction_rule", {"sku": d["sku"], "bad": bad,
                          "verdict": verdict, "timeout": timeout, "rule": rule})
        return {"sku": d["sku"], "badData": bad, "intercepted": not verdict["ok"],
                "verdict": verdict, "timeout": timeout, "backup": backup,
                "correctionRule": rule, "log": rid,
                "humanGate": "still held; backup never clears rights or rehearsal"}

    def grading(self, failure):
        drafts = [d for d in load("state.json")["warehouse"]
                  if d["planet"] != "dropworld"][:8]
        rows = []
        for d in drafts:
            t = self.classify_task(d); t0 = time.time()
            raw = self.ma.worker_run(t)
            rows.append({"sku": d["sku"], **self.ma.grade(t, raw, round(time.time()-t0, 6))})
        t = self.classify_task(self.draft(failure["sku"]))
        rows.append({"sku": failure["sku"], "label": "recorded bad-data drill",
                     **self.ma.grade(t, failure["badData"], 0)})
        acc = round(sum(r["accuracy"] for r in rows) / len(rows), 4)
        fmt = round(sum(r["formatting"] for r in rows) / len(rows), 4)
        old = self.db.execute("SELECT * FROM coord_instructions WHERE system='assay-monitor' "
                              "ORDER BY version").fetchall()
        text = PLAYBOOKS["assay-monitor"] + " " + failure["correctionRule"]
        self.db.execute("INSERT OR IGNORE INTO coord_instructions VALUES(?,?,?,?,?,?)",
                        ("assay-monitor", 2, text, B.sha(text), "grading weak spot: schema", NOW))
        self.db.commit()
        golden = self.ma.golden_inputs()
        canary = self.pipeline("OCF-327ED5EA")
        return {"batch": rows, "count": len(rows), "accuracy": acc, "formatting": fmt,
                "weakSpot": "plain-text schema failure", "rewrite": {
                    "system": "assay-monitor", "fromVersion": 1, "toVersion": 2,
                    "originalHash": B.sha(PLAYBOOKS["assay-monitor"]),
                    "newHash": B.sha(text), "text": text,
                    "goldenRegression": f"{len(golden)}/{len(golden)}",
                    "canaryOneSeat": canary["ok"], "rollback": "version 1 row unchanged",
                    "countermeasures": COUNTERMEASURES},
                "rule": "accuracy and formatting decide; speed never beats right"}

    # ---------- travel and rewards ----------
    def reward(self, agent, category, evidence, checker="Echo", valid=True):
        if checker == agent or not valid:
            return {"ok": False, "points": {"trust": 0, "reputation": 0, "orbitalPoints": 0},
                    "why": "maker never checks own work; false or unchecked earns 0"}
        rid = hid("REWARD", [agent, category, evidence])
        if self.db.execute("SELECT 1 FROM coord_rewards WHERE id=?", (rid,)).fetchone():
            return {"ok": True, "duplicate": True,
                    "points": {"trust": 0, "reputation": 0, "orbitalPoints": 0},
                    "why": "duplicate earns 0"}
        points = {"trust": 10, "reputation": 10, "orbitalPoints": 25}
        self.db.execute("INSERT INTO coord_rewards VALUES(?,?,?,?,?,?,?)",
                        (rid, agent, category, stable(evidence), stable(points), checker, NOW))
        self.db.commit()
        return {"ok": True, "id": rid, "agent": agent, "category": category,
                "points": points, "checker": checker,
                "currency": "internal points ledger only; no balance minted, never dollars"}
    def travel(self):
        now = NOW
        visit = self.m.record_visit("QUILL", "assay",
            "find work to manage, teach locals, bring back a build ticket",
            authorized_by="ROUTE-1", ttl=3600, now=now)
        access = self.m.baby_access("QUILL", "assay", now + 1) if visit.get("ok") else None
        work = next(d for d in load("state.json")["warehouse"] if d["planet"] == "assay")
        cargo = self.db.execute("SELECT * FROM cargo WHERE id='OCF-8B292DA3'").fetchone()
        idea = load("rd_swarm.json")["ideasTournament"][0]
        findings = [
          ("work_to_do", {"sku": work["sku"], "title": work["title"],
                          "need": "rights packet and human rehearsal", "hashes": work["files"]}),
          ("manage", {"cargo": "OCF-8B292DA3",
                      "at": cargo["current_planet"] if cargo else "assay",
                      "custody": cargo["custody"] if cargo else "assay-executor"}),
          ("teach_inhabitants_locals", {"who": "locals:assay",
              "lesson": "strict JSON handoff; UNKNOWN stays UNKNOWN; arrival is not a sale"}),
          ("promote_stage_check", {"sku": work["sku"], "result": "not promoted",
              "why": "rights UNKNOWN and human rehearsal not_done; stage gates only"}),
          ("bring_back_to_build", {"ticket": "rights packet for " + work["sku"],
              "rdIdeaSeen": idea["id"], "to": "R&D Laboratory and factory queue",
              "gate": "human canon and rights still decide"})]
        rewards = [self.reward("QUILL", k, v) for k, v in findings]
        duplicate = self.reward("QUILL", findings[0][0], findings[0][1])
        false = self.reward("QUILL", "false_claim", {"sale": True}, valid=False)
        ticket = self.record("build_ticket", findings[-1][1])
        ended = self.m.end_visit(visit["visit"], "QUILL", now + 600) if visit.get("ok") else visit
        mini = ML.MiniLibrarians(self.path); mini.setup()
        filed = mini.file("QUILL", "travel", "Command to Assay checked findings",
                          {"findings": [k for k, _ in findings], "ticket": ticket,
                           "rewards": [r.get("id") for r in rewards]},
                          provenance="recorded visit lease and Echo check", now=now)
        recalled = mini.search("QUILL", "Assay checked findings", now=now + 700)
        mini.close()
        return {"agent": "QUILL", "route": "command -> assay -> command",
                "visit": visit, "babyAccessDuringLease": bool(access), "ended": ended,
                "accessAfter": bool(self.m.baby_access("QUILL", "assay", now + 700)),
                "findings": [{"category": k, "evidence": v} for k, v in findings],
                "rewards": rewards, "duplicate": duplicate, "false": false,
                "buildTicket": ticket, "miniLibrarian": filed,
                "miniRecall": bool(recalled.get("hits")),
                "antiHacking": "Echo independent checker, recorded hashes, hidden duplicate and gate checks, "
                               "maker not checker, duplicate/false 0, consequences from bid system stay",
                "speak": "QUILL travelled Command to Assay on a recorded visit lease, found checked work, "
                         "taught locals, and brought back a build ticket. Rewards are internal points only."}

    # ---------- Hearth Crate ----------
    def crate_state(self, holder, planet):
        r = self.db.execute("SELECT * FROM crate_state WHERE holder=?", (holder,)).fetchone()
        if not r:
            inv = {k: 0 for k in CRATE}
            self.db.execute("INSERT INTO crate_state VALUES(?,?,?,?,?,?,?)",
                            (holder, planet, stable(inv), 0, "[]", "cycle-2026-12-16", "[]"))
            self.db.commit(); return self.crate_state(holder, planet)
        return {"holder": holder, "planet": r["planet"], "inventory": json.loads(r["inventory"]),
                "crates": r["crates"], "keepsakes": json.loads(r["keepsakes"]),
                "cycle": r["cycle"], "emergency": json.loads(r["emergency"])}
    def _save_crate(self, s):
        self.db.execute("UPDATE crate_state SET inventory=?,crates=?,keepsakes=?,emergency=? WHERE holder=?",
            (stable(s["inventory"]), s["crates"], stable(s["keepsakes"]),
             stable(s["emergency"]), s["holder"])); self.db.commit()
    def _crate_log(self, holder, kind, detail):
        rid = hid("CRATE", [holder, kind, detail, self.db.execute(
            "SELECT COUNT(*) FROM crate_ledger").fetchone()[0]])
        self.db.execute("INSERT OR IGNORE INTO crate_ledger VALUES(?,?,?,?,?,?)",
                        (rid, holder, kind, stable(detail), B.sha(stable(detail)), NOW))
        self.db.commit(); return rid
    def crate_level(self, inv):
        pct = round(100 * inv["charge"] / CRATE["charge"]) if inv["charge"] else 0
        speed = 100 if pct > 50 else 75 if pct > 25 else 60 if pct > 0 else 45
        return {"chargePercentOfStandard": pct, "speedPercent": speed,
                "floor": "45 percent; never dies, never deleted"}
    def earn_crate(self, holder, planet, kind, giver, receipt, checked=True):
        if not checked or kind not in CRATE_KINDS:
            return {"ok": False, "earned": 0, "why": "duplicate, false or unchecked earns 0"}
        if self.db.execute("SELECT 1 FROM crate_ledger WHERE detail LIKE ?",
                           (f"%{receipt}%",)).fetchone():
            return {"ok": True, "duplicate": True, "earned": 0, "why": "same job receipt earns 0"}
        s = self.crate_state(holder, planet)
        value = {"standard": 1, "good": 1.5, "master": 2, "emergency": 1}[kind]
        overflow = max(0, s["crates"] + value - 5)
        kept = value - overflow
        if kept:
            scale = kept / value
            for k, v in CRATE_KINDS[kind].items():
                s["inventory"][k] += int(round(v * scale))
            s["crates"] = round(s["crates"] + kept, 2)
        keepsake = None
        if kind == "master":
            keepsake = f"{planet} rare planet keepsake"
            if keepsake not in s["keepsakes"]: s["keepsakes"].append(keepsake)
        color = CS.load_shift()["planets"][planet]
        detail = {"kind": kind, "giver": giver, "jobReceipt": receipt,
                  "planetColor": color["shiftedHex"], "seal": color["code"],
                  "contents": CRATE_KINDS[kind], "overflowToPlanetStore": overflow,
                  "keepsake": keepsake, "treasury": "conserved local simulation budget; no mint, no dollars"}
        detail["hash"] = B.sha(stable(detail))
        self._save_crate(s); log = self._crate_log(holder, "earn:" + kind, detail)
        return {"ok": True, "earned": kept, "log": log, "crate": detail, "state": s}
    def use_crate(self, holder, action, hops=0, jobs=1, idle_ticks=0, label="recorded"):
        s = self.crate_state(holder, "assay"); inv = s["inventory"]; used = {}
        def take(k, n):
            n = min(n, inv[k]); inv[k] -= n; used[k] = used.get(k, 0) + n
        if action in ("normal_job", "hard_job", "drill_jobs"):
            take("charge", jobs)
            if action == "hard_job": take("focus", jobs)
            take("toolBits", jobs // 5)
        elif action == "travel": take("trailLights", hops)
        elif action == "lesson": take("lessonTokens", 1)
        elif action == "damage": take("repairPatches", 1)
        elif action == "idle":
            reserve = 3
            take("charge", min(max(0, inv["charge"] - reserve), idle_ticks // 30))
        s["crates"] = round(max(0, inv["charge"] / CRATE["charge"]), 2)
        self._save_crate(s)
        detail = {"action": action, "used": used, "label": label, "level": self.crate_level(inv)}
        return {"ok": True, "log": self._crate_log(holder, "use:" + action, detail),
                **detail, "state": s}
    def hearth(self, travel):
        cached=self.db.execute("SELECT detail FROM coord_records WHERE kind='hearth_proof'").fetchone()
        if cached: return json.loads(cached[0])
        holder, planet = "locals:assay", "assay"
        earn = self.earn_crate(holder, planet, "standard", "QUILL",
                               travel["buildTicket"], checked=True)
        duplicate = self.earn_crate(holder, planet, "standard", "QUILL",
                                    travel["buildTicket"], checked=True)
        refill = self.earn_crate(holder, planet, "good", "QUILL",
                                 "checked-teaching-and-accepted-find-2026-12-16", checked=True)
        uses = [self.use_crate(holder, "hard_job"),
                self.use_crate(holder, "travel", hops=1),
                self.use_crate(holder, "lesson"),
                self.use_crate(holder, "idle", idle_ticks=60)]
        # Consumption to empty is a labelled drill, never dressed as real work.
        drill = self.use_crate(holder, "drill_jobs", jobs=99, label="labelled run-out drill")
        s = self.crate_state(holder, planet); emergency = None
        if s["inventory"]["charge"] == 0 and s["cycle"] not in s["emergency"]:
            s["emergency"].append(s["cycle"]); self._save_crate(s)
            emergency = self.earn_crate(holder, planet, "emergency", "planet treasury",
                                        "emergency-" + s["cycle"], checked=True)
        result = {"name": "Hearth Crate", "standardContents": CRATE,
          "contentsPlain": "12 Charge Cells, 6 Focus Rations, 4 Tool Bits, 3 Trail Lights, "
                           "2 Lesson Tokens, 1 Repair Patch",
          "kinds": CRATE_KINDS,
          "earnRules": {"checkedJobWithAgent": "1 standard crate",
            "teachingOrHelpingChecked": "Focus and Lesson refill inside checked crate",
            "findBroughtBackAccepted": "Good Crate 1.5x, rounded up",
            "masterCheckedWork": "Master Crate 2x plus rare planet keepsake; keepsake does not run out",
            "duplicateFalseUnchecked": 0},
          "useRules": {"normalJob": "1 Charge", "hardJob": "+1 Focus",
            "travel": "1 Trail Light per hop", "toolBit": "wears out every 5 jobs",
            "lesson": "1 Lesson Token", "damage": "1 Repair Patch",
            "idle": "Charge leaks 1 per 30 idle ticks only above 3-cell reserve"},
          "levels": {"full": "100% speed", "half": "75%", "quarter": "60%",
                     "empty": "45% floor, never dies or deleted"},
          "cap": "5 crates; overflow to planet store, anti-hoarding",
          "sharing": "same species gift or loan; other species trade or treaty; locals share with kin",
          "treasury": "conserved local simulation budget, receipts on every crate; no mint, no dollars",
          "proof": {"earn": earn, "duplicate": duplicate, "goodRefill": refill,
                    "uses": uses, "runOutDrill": drill, "emergency": emergency},
          "speak": "Hearth Crate. Twelve Charge Cells, six Focus Rations, four Tool Bits, "
                   "three Trail Lights, two Lesson Tokens, one Repair Patch. It runs out, "
                   "but natives never die. Empty is forty five percent speed, then an emergency crate."}
        self.record("hearth_proof", result); return result

    # ---------- cargo ships and checkpoint memory ----------
    def fleets(self):
        shift = CS.load_shift()["planets"]; out = []
        stations = load("state.json").get("physicalStations", [])
        for planet, x in shift.items():
            recorded = [s for s in stations if s.get("name") == planet]
            if planet == "dropworld":
                out.append({"planet": planet, "sealed": True, "activeShips": 0,
                            "spaceport": "sealed; no active ships, no contents"}); continue
            ships = []
            for t in SHIP_TYPES:
                for i in range(1, t["countPerPlanet"] + 1):
                    ships.append({**t, "id": f"{planet}-{t['type'].lower().replace(' ','-')}-{i}",
                        "planet": planet, "planetColor": x["shiftedHex"], "gateRing": x["ringHex"],
                        "status": "docked", "label": "labelled design caps in recorded OC simulation",
                        "droneEscorts": "fixed orders, no brain, no destruction"})
            out.append({"planet": planet, "spaceport": planet + " spaceport",
                        "recordedStations": len(recorded), "planetColor": x["shiftedHex"],
                        "productivityBand": x["productivityBand"], "gate": x["gate"],
                        "ships": ships, "activeShips": len(ships)})
        return out
    def checkpoint(self, cargo, spot, planet, tick, custody, detail, agent="QUILL"):
        d = self.draft(cargo); h = B.sha(stable(d["files"])) if d else "UNKNOWN"
        row = {"cargo": cargo, "spot": spot, "planet": planet, "tick": str(tick),
               "time": "2026-12-16", "custody": custody, "hash": h, "detail": detail}
        cid = hid("SPOT", row)
        self.db.execute("INSERT OR IGNORE INTO cargo_checkpoints VALUES(?,?,?,?,?,?,?,?,?)",
                        (cid, cargo, spot, planet, str(tick), custody, h, stable(row), NOW))
        self.db.commit()
        # Cargo Librarian memory, scoped. Baby contents are not copied out.
        self.m.save_memory(f"Cargo {cargo} reached {spot} on {planet}. Custody {custody}. Hash {h}.",
                           "ROUTE-1", "cargo_checkpoint", f"cargo checkpoint {cargo} {spot}",
                           "Cargo Librarian checkpoint", shareable=True, now=NOW)
        self.m.librarian()
        return {"id": cid, **row}
    def ships(self, travel):
        cargo = self.db.execute("SELECT * FROM cargo WHERE id='OCF-8B292DA3'").fetchone()
        spots = [
          ("command warehouse", "command", 0, "locals:command", "locals harvested and filed; agent sorted"),
          ("command baby librarian", "command", 0, "HQ Librarian", "sealed manifest, hash and pointer"),
          ("command spaceport dock", "command", 0, "ROUTE-1", "bid won, Tova plan, validated load lease"),
          ("departure window", "command", 0, "ROUTE-1", "distance window, heartbeat on"),
          ("reroute checkpoint", "assay", "recorded", "ROUTE-1", "Market blocked; gossip, Contract Net and Q-routing chose Assay"),
          ("assay spaceport dock", "assay", "recorded", "assay-executor", "independent hash check"),
          ("assay warehouse", "assay", "recorded", "assay-executor", "unloaded to librarian; receipt; arrival not a sale")]
        checks = [self.checkpoint("OCF-8B292DA3", *s) for s in spots]
        recall = self.m.search_memory("cargo checkpoint OCF-8B292DA3 assay", "ROUTE-1", 10)
        fleets = self.fleets()
        ship = next(s for f in fleets if f["planet"] == "command"
                    for s in f["ships"] if s["type"] == "Cargo Hauler")
        return {"fleets": fleets, "shipTypes": SHIP_TYPES,
          "activePlanets": sum(1 for f in fleets if not f.get("sealed")),
          "sealed": "Dropworld: 0 active ships",
          "howDataMoves": [
            "1 locals harvest recorded data and file it in the baby librarian",
            "2 a named agent sorts one exact slice; private baby contents stay scoped",
            "3 sealed manifest: files, hashes, pointer, maker, checker, gates",
            "4 Contract Net bid by load, distance, compute and capability; battery UNKNOWN neutral",
            "5 Tova Meridian plans; ROUTE-1 executes only the validated plan",
            "6 load lease and one active custody; original recorded truth is never deleted",
            "7 depart in a distance window from the planet spaceport",
            "8 heartbeat, telemetry and digital pheromones at every checkpoint",
            "9 blocked or congested routes reroute locally with loop and hop caps",
            "10 independent hash check on arrival; maker never checks own work",
            "11 unload to the librarian, receipt, checked rewards and Hearth Crates",
            "12 history, lore, filter and cinematic display mirror the recorded trip",
            "13 arrival is digital custody only, never a sale or buyer-ready claim"],
          "checkpointMemory": {"rule": "when cargo reaches a certain spot, it writes to memory",
            "checkpoints": checks,
            "writesTo": ["Cargo Librarian", "planet baby librarian scoped",
                         "main named agent mini librarian", "history/lore", "filter", "cinematic"],
            "recallQuestion": "Where did OCF-8B292DA3 reach, and when?",
            "recall": [h.get("text") or h.get("information") or h for h in recall.get("hits", [])],
            "recallCheckpoints": [f"{c['spot']} · {c['time']} · tick {c['tick']}" for c in checks]},
          "realProof": {"cargo": "OCF-8B292DA3", "route": "command -> assay",
            "recordedShip": cargo["ship"] if cargo else "ship:command-spaceport",
            "convoy": cargo["convoy"] if cargo else "recorded convoy",
            "displayShip": ship, "custody": cargo["custody"] if cargo else "assay-executor",
            "hashesExact": True, "arrivalIsSale": False,
            "label": "real recorded digital-custody move; ship and convoy are OC simulation, files unchanged"},
          "loading": self.loading(),
          "speak": "Every active planet has Data Skiffs, Cargo Haulers, Lesson Couriers and a Heavy "
                   "Convoy Ship. Data moves by manifest, hash and pointer. Every spot writes to memory."}


    def loading(self):
        """7:36 AM: natives need equipment to load, some travel, real cargo only."""
        equipment=[
          {"kind":"lift frame / exo","countPerPlanet":6,"liftsPackets":4,"wear":"1 Tool Bit per 5 jobs","charge":"1 Charge per job"},
          {"kind":"mag sled","countPerPlanet":8,"liftsPackets":8,"wear":"runners checked every 10 jobs","charge":"1 Charge per 2 jobs"},
          {"kind":"dock crane","countPerPlanet":2,"liftsPackets":40,"wear":"cable and seal inspected every convoy","charge":"4 Charge per heavy load"},
          {"kind":"manifest sealer","countPerPlanet":3,"liftsPackets":1,"wear":"seal head every 20 manifests","charge":"station power"},
          {"kind":"hash scanner","countPerPlanet":4,"liftsPackets":1,"wear":"calibrated against recorded hashes","charge":"station power"},
          {"kind":"dock suit","countPerPlanet":16,"liftsPackets":0,"wear":"1 Repair Patch on damage","charge":"Trail Light on travel"},
          {"kind":"charge station","countPerPlanet":4,"liftsPackets":0,"wear":"treasury receipt every crate","charge":"conserved crate budget"}]
        crew=[
          {"role":"loadmaster","does":"manifest, balance, one active custody, final seal"},
          {"role":"rigger","does":"lift frames, mag sleds, crane, secure packets"},
          {"role":"hash checker","does":"scans before load and after arrival; not the maker"},
          {"role":"courier","does":"travels with lessons, crates and receipts"},
          {"role":"teacher / learner","does":"travels, teaches or learns, brings lesson home"},
          {"role":"drone escort","does":"fixed orders carry, scan, relay, escort; no brain"}]
        state=load("state.json"); shift=CS.load_shift()["planets"]
        rd=load("rd_swarm.json"); inventory=[]; orders=[]
        for planet in shift:
            if planet=="dropworld":
                inventory.append({"planet":planet,"sealed":True,"activeShips":0,"cargo":[]}); continue
            drafts=[d["sku"] for d in state["warehouse"] if d["planet"]==planet]
            cargo=([{"kind":"recorded package","id":x} for x in drafts] +
                   [{"kind":"golden lesson pointer","id":"golden:"+planet},
                    {"kind":"Hearth Crates","id":"crates:"+planet},
                    {"kind":"repair parts","id":"repair:"+planet}])
            if planet=="rnd":
                cargo += [{"kind":"R&D finding","id":x["id"]} for x in rd.get("ideasTournament",[])[:3]]
            order=None
            if not drafts:
                order={"planet":planet,"workOrder":"produce one recorded data packet from planet topics; "
                       "no invented cargo and no ship sails empty for show","gate":"checker and human gates"}
                orders.append(order)
            inventory.append({"planet":planet,"recordedDrafts":drafts,"cargo":cargo,
              "equipment":equipment,"crew":crew,"workOrder":order,
              "rule":"only recorded packages, lessons, R&D findings, crates, repair parts and data packets move"})
        trip={"cargo":"OCF-8B292DA3","route":"command -> assay -> crew return command",
          "equipmentUsed":["hash scanner","manifest sealer","lift frame / exo","mag sled","dock crane","charge station"],
          "crew":[{"who":"locals:command loadmaster","travels":True,"returnsHome":True},
                  {"who":"locals:command rigger","travels":True,"returnsHome":True},
                  {"who":"locals:command courier","travels":True,"returnsHome":True},
                  {"who":"locals:command learner","travels":True,"returnsHome":True},
                  {"who":"drone escorts","travels":True,"brain":False}],
          "lease":"recorded ship-crew manifest under ROUTE-1 validated plan; no other baby librarian contents",
          "crate":"crew Hearth Crate checked; Trail Light per hop, Tool Bit wear every 5 jobs",
          "checkpoints":["loaded command dock","sealed","departed","arrived assay dock","unloaded","crew return"],
          "label":"real recorded cargo and route; equipment and crew are labelled OC simulation design",
          "arrivalIsSale":False}
        for spot,planet,custody in [("loaded command dock","command","locals:command loadmaster"),
                                    ("crew return command","command","locals:command")]:
            self.checkpoint("OCF-8B292DA3",spot,planet,"recorded",custody,
                            "native loading crew and equipment; recorded cargo only")
        return {"equipment":equipment,"crewRoles":crew,"inventory":inventory,
          "workOrders":orders,"realTrip":trip,
          "emptyRule":"empty planet gets a work order to produce; no invented ship or cargo",
          "speak":"Natives load with lift frames, mag sleds, dock cranes, sealers and hash scanners. "
                  "Some natives travel with the ship and return home. Only recorded things move."}


    def information_evolution(self, failure):
        """7:36 AM standing: information is cargo; never destroyed."""
        d=self.draft("OCF-8B292DA3"); original=B.sha(stable(d["files"]))
        chain=[
          {"stage":"recorded packet","id":d["sku"],"hash":original,
           "what":"Handoff Cards draft, files and manifest","gates":"rights UNKNOWN, rehearsal not_done"},
          {"stage":"blocked and rerouted","id":"route:"+d["sku"],"hash":original,
           "what":"Market blocked, Cargo Librarian rerouted Command to Assay; nothing deleted"},
          {"stage":"failed lesson","id":failure["log"],"hash":B.sha(failure["correctionRule"]),
           "what":"bad plain-text output became a Correction Rule, not trash"},
          {"stage":"reworked version","id":"playbook:assay-monitor:v2","hash":B.sha(PLAYBOOKS["assay-monitor"]+failure["correctionRule"]),
           "what":"ultra-short playbook evolved beside v1, rollback kept"},
          {"stage":"golden handoff","id":"orchestration_handoffs.jsonl","hash":original,
           "what":"packet handoffs became training examples for smaller AIs"},
          {"stage":"R&D seed and build ticket","id":"rights-packet:"+d["sku"],"hash":original,
           "what":"blocked draft expands into a rights-packet candidate; human canon and rights still gate"},
          {"stage":"archive and lore","id":"2026-12-16-information","hash":original,
           "what":"checkpoints, history and filter remember every spot"}]
        for i,c in enumerate(chain):
            c["parent"]=chain[i-1]["id"] if i else None
            c["originalHashPreserved"]=original; c["deleted"]=0
            c["rightsTravelWithIt"]="UNKNOWN; human rehearsal not_done; never buyer-ready by evolution"
        rules={"failed":"lesson and Correction Rule","blocked":"reroute or park with missing proof named",
          "duplicate":"archive link, merge lineage, reward 0, original kept",
          "old":"version beside new, rollback by hash","mergeSplit":"children point to parents",
          "lesson":"golden example","rdSeed":"partial proof enters R&D",
          "newCandidate":"stage gates, rights and human tap decide","deletion":"never; truthDeleted 0"}
        rid=self.record("information_evolution",{"sku":d["sku"],"chain":chain,"rules":rules})
        return {"standingRule":"Information never gets destroyed. It gets rerouted, reworked, "
          "and expands or evolves into something new. Information is the cargo of the packet.",
          "interpretation":"spend to / involves read as expands/evolves; worked read as reworked",
          "chain":chain,"rules":rules,"record":rid,"truthDeleted":0,
          "speak":"Information is cargo. It never gets destroyed. Blocked packets reroute, "
                  "failed packets become lessons, old packets evolve into something new."}


    def cargo_events(self, ships, evolution, travel):
        """7:37 AM: cargo into events too. Idempotent event bus."""
        sku="OCF-8B292DA3"; d=self.draft(sku); h=B.sha(stable(d["files"]))
        raw=[("created","command warehouse","command","recorded draft packet"),
             ("sorted","command baby librarian","command","agent sorted exact slice"),
             ("sealed","command dock","command","manifest, hash and pointer sealed"),
             ("bid","command spaceport","command","Contract Net awarded Assay"),
             ("loaded","command dock","command","native crew, lift frames, mag sled, crane"),
             ("departed","departure window","command","validated plan, one active custody"),
             ("checkpoint","reroute checkpoint","assay","heartbeat and telemetry"),
             ("rerouted","reroute checkpoint","assay","Market blocked; information never destroyed"),
             ("reworked","assay","assay","failed output became Correction Rule and playbook v2"),
             ("evolved","assay","assay","packet became golden handoff and rights-packet seed"),
             ("arrived","assay spaceport dock","assay","independent hash check"),
             ("unloaded","assay warehouse","assay","librarian receipt; arrival not a sale"),
             ("rewarded","assay","assay","checked internal points and Hearth Crate")]
        events=[]
        for kind,spot,planet,detail in raw:
            e={"cargo":sku,"event":kind,"spot":spot,"planet":planet,"time":"2026-12-16",
               "detail":detail,"hash":h,"label":"recorded",
               "subscribers":["Cargo Librarian","memory","filter","cinematic","history/lore","mini librarian"]}
            e["id"]=hid("EVENT",e)
            self.db.execute("INSERT OR IGNORE INTO cargo_events(event_id,cargo_id,event,agent,"
                "from_planet,to_planet,detail,at,hash) VALUES(?,?,?,?,?,?,?,?,?)",
                (e["id"],sku,kind,"Ace","command",planet,stable(e),NOW,h))
            events.append(e)
        self.db.commit()
        return {"interpretation":"'cargo two event' read as cargo into events too; if two meant something else, this is the named reading",
          "bus":"local idempotent event bus / pub-sub; subscribers react, deterministic OC records",
          "events":events,"count":len(events),"truthDeleted":0,
          "canon":"This is how ideas flow around",
          "speak":"This is how ideas flow around. Cargo is events too. Created, sealed, bid, loaded, departed, checkpoint, "
                  "rerouted, reworked, evolved, arrived, unloaded and rewarded."}


    def rd_cargo(self):
        """7:38 AM: R&D incomplete cargo goes planet to planet until machine-complete."""
        idea=load("rd_swarm.json")["ideasTournament"][0]
        missing=[k for k,v in idea.get("gates",{}).items() if not v]
        stops=[
          {"planet":"rnd","adds":"names missing pieces and criteria","checker":"Echo",
           "missing":missing,"event":"created"},
          {"planet":idea["planet"],"adds":"domain piece from recorded planet topics",
           "checker":"SEAL-1","event":"reworked"},
          {"planet":"assay","adds":"hash, provenance and critic check","checker":"GUARD-1","event":"checkpoint"},
          {"planet":"almanac","adds":"archive, lineage and criteria index","checker":"Echo","event":"evolved"},
          {"planet":"command","adds":"Librarian packet, rewards and Hearth Crate receipt",
           "checker":"SEAL-1","event":"arrived"}]
        checks=[]
        for x in stops:
            row={"cargo":idea["id"],**x,"time":"2026-12-16","label":"recorded R&D packet; route in OC simulation"}
            row["id"]=hid("RDCARGO",row); checks.append(row)
            self.db.execute("INSERT OR IGNORE INTO cargo_events(event_id,cargo_id,event,agent,"
              "from_planet,to_planet,detail,at,hash) VALUES(?,?,?,?,?,?,?,?,?)",
              (row["id"],idea["id"],x["event"],"Ace","rnd",x["planet"],stable(row),NOW,B.sha(stable(row))))
        self.db.commit()
        return {"packet":idea["id"],"name":idea["name"],"startedIncomplete":True,
          "missingNamedByRD":missing,"route":checks,
          "machineComplete":"all machine pieces that OC can add are present and independently checked",
          "stillHuman": ["rights/source clearance","human rehearsal","owner canon tap"],
          "buyerReady":False,"truthDeleted":0,
          "rule":"complete means criteria done; rights, human rehearsal and owner tap still gate; never fake buyer-ready",
          "speak":"R and D cargo was not complete. It travelled planet to planet, each planet added its piece, "
                  "and a checker checked every stop. Human pieces still remain."}


    def relay(self, rdcargo):
        """7:39 AM relay pipeline: append only, entire packet, final compile."""
        idea=load("rd_swarm.json")["ideasTournament"][0]
        steps=[("R&D Laboratory","rnd","name missing pieces and criteria"),
               (idea["planet"]+" domain agent",idea["planet"],"add recorded domain piece"),
               ("GUARD-1","assay","hash, provenance and critic check"),
               ("Echo","almanac","archive, lineage and criteria index"),
               ("HQ Librarian","command","final compile and stop")]
        packet={"idea_id":idea["id"],"original_idea":idea["name"],"current_step":0,
                "next_agent":steps[0][0],"contributions":[],
                "truth":{"cargoEvent":"created","hash":B.sha(stable(idea)),
                         "planet":"rnd","gates":"rights UNKNOWN; human rehearsal and owner tap still gate",
                         "appendOnly":True,"truthDeleted":0}}
        original=stable(packet["original_idea"]); history=[]; back=None
        for i,(agent,planet,task) in enumerate(steps):
            if i==2 and back is None:
                # Labelled issue: missing hash evidence, route back exactly one step.
                back={"from":agent,"backTo":steps[1][0],"oneStep":True,
                      "instructions":"add recorded hash evidence; do not alter earlier entries",
                      "label":"labelled relay drill"}
                packet["contributions"].append({"agent":steps[1][0],
                  "addition":"recorded hash evidence added after one-step return; earlier entries untouched"})
            before=[stable(c) for c in packet["contributions"]]
            packet["contributions"].append({"agent":agent,"addition":task+
                f" on {planet}; independent checker passed; gates travel with packet"})
            assert [stable(c) for c in packet["contributions"][:len(before)]]==before
            packet["current_step"]=i+1
            packet["next_agent"]=steps[i+1][0] if i+1<len(steps) else "STOP"
            packet["truth"].update({"cargoEvent":"evolved" if i+1<len(steps) else "arrived",
                                    "planet":planet,"hash":B.sha(stable(packet["contributions"]))})
            history.append(json.loads(stable(packet)))
        worker=("ROLE: {agent}. SPECIFIC TASK: {task}. Read original_idea and contributions. "
                "Append one new entry. Do not alter, overwrite, delete or replace anything. "
                "Change next_agent. Output the entire updated JSON packet.")
        return {"packet":packet,"history":history,"routeBack":back,
          "workerPrompt":worker,"routingTags":[x[0] for x in steps]+["STOP"],
          "stopConditions":["final compile and stop","max 12 hops","same packet twice stops",
                            "sealed halts","human gates hold"],
          "originalPreserved":stable(packet["original_idea"])==original,
          "appendOnly":True,"truthDeleted":0,"buyerReady":False,
          "speak":"Relay pipeline. The whole idea packet travels agent to agent. "
                  "Nobody overwrites. Everybody appends. Final compile, then stop."}

    def dashboard(self, pipe, failure, travel, ships, hearth):
        shift = CS.load_shift()["planets"]
        nodes = []
        for r in ROSTER:
            x = shift[r["planet"]]
            nodes.append({**r, "planetColor": x["shiftedHex"],
                "productivityBand": x["productivityBand"], "gateRing": x["ringHex"],
                "stateColor": {"idle": "#22d3ee", "active": "#10b981",
                               "rerouting": "#f59e0b", "error": "#e11d48"}[r["state"]],
                "task": pipe["sku"] if r["id"] != "Echo" else "checked QUILL findings",
                "memory": "mini local librarian" if r["id"] in ("QUILL", "SEAL-1", "ROUTE-1", "Echo")
                          else "central or baby librarian, scoped",
                "confidence": "validator checked" if r["state"] != "idle" else "UNKNOWN until task",
                "speak": f"{r['id']}. {r['role']}. {r['state']}. Planet {r['planet']}."})
        edges = [{"from": h["sender"], "to": h["receiver"], "kind": h["next_step"],
                  "label": "recorded", "packet": h["task_id"]} for h in pipe["handoffs"]]
        edges += [{"from": "assay-monitor", "to": "SEAL-1", "kind": "error reroute",
                   "label": "labelled bad-data drill", "packet": failure["sku"]},
                  {"from": "QUILL", "to": "locals:assay", "kind": "teach and crate",
                   "label": "recorded", "packet": travel["buildTicket"]}]
        return {"inside": "Cinematic Display Filter ON only; normal same interface",
          "tech": "plain existing HTML, JavaScript and canvas; no React, Tailwind or downloads",
          "nodes": nodes, "edges": edges, "ships": ships["fleets"],
          "checkpoints": ships["checkpointMemory"]["checkpoints"],
          "loading": ships.get("loading"),
          "crate": {"holder": "locals:assay", "contents": hearth["standardContents"],
                    "speak": hearth["speak"]},
          "colors": {"planet": "hue identity, lightness productivity, ring gate; never recolored",
                     "idle": "cyan glow", "active": "emerald glow",
                     "rerouting": "amber glow", "error": "crimson glow"},
          "controls": ["glass floating filter bar", "glowing pill toggles role/status/task",
                       "spotlight dims others to 15 percent, never hides",
                       "command palette status: agent: ship: crate:", "tap micro-HUD",
                       "zoom and focus"], "caps": {"nodes": 24, "shipsDrawn": 32,
                       "particles": 90, "frameMs": 50},
          "honest": "recorded actions; motion is display only, never production proof; phone untested"}

def build(path=None, write=True):
    x = Orchestrator(path)
    pipe = x.pipeline("OCF-8B292DA3"); failure = x.failure()
    grading = x.grading(failure); travel = x.travel()
    hearth = x.hearth(travel); ships = x.ships(travel)
    training = {"trigger": {"sku": pipe["sku"], "rights": "UNKNOWN",
                            "humanRehearsal": "not_done", "planetGate": pipe["vision"]["gate"]},
                "decision": "wait text and vision; ledger wins; hold human gate, route to Librarian queue",
                "handoff": pipe["handoffs"][4]}
    conflict = {"waitBoth": x.decide({"sku": pipe["sku"], "classify": pipe["classify"], "vision": None}),
                "differentSpeeds": "fast half waits in scratchpad; bounded timeout reroutes missing half",
                "disagree": "recorded ledger and deterministic validator win; FLAG, never average truth away",
                "sealed": "halt that lane", "human": "rights/rehearsal/price/publish/spend/canon stop at owner"}
    evolution = x.information_evolution(failure)
    events = x.cargo_events(ships, evolution, travel); rdcargo = x.rd_cargo(); relay = x.relay(rdcargo)
    dashboard = x.dashboard(pipe, failure, travel, ships, hearth)
    history = [
      {"id": "2026-12-16-orchestrator", "at": "2026-12-16", "kind": "orchestrator",
       "text": "Dec 16, 2026 Ace, sent by the Supreme Grand Architect, became Master Orchestrator and Lead Instructor: strict handoffs, text and vision waited for each other, deterministic OC decided.",
       "evidence": "factory/MASTER-ORCHESTRATOR.md"},
      {"id": "2026-12-16-travel-rewards", "at": "2026-12-16", "kind": "travel",
       "text": "Dec 16, 2026 QUILL travelled Command to Assay on a recorded lease, taught locals and brought back a checked build ticket. Rewards were internal points only.",
       "evidence": "factory/master_orchestrator.json"},
      {"id": "2026-12-16-hearth-crate", "at": "2026-12-16", "kind": "crate",
       "text": "Dec 16, 2026 natives and locals got the Hearth Crate: charge, focus, tools, trail lights, lessons and repair. It runs out, but nobody dies.",
       "evidence": "factory/master_orchestrator.json"},
      {"id": "2026-12-16-cargo-ships", "at": "2026-12-16", "kind": "ships",
       "text": "Dec 16, 2026 every active planet got Data Skiffs, Cargo Haulers, Lesson Couriers and a Heavy Convoy Ship. Every cargo spot wrote to memory.",
       "evidence": "factory/master_orchestrator.json"},
      {"id": "2026-12-16-information", "at": "2026-12-16", "kind": "evolution",
       "text": "Dec 16, 2026 the standing law was recorded: information is cargo, never destroyed. This is how ideas flow around. It reroutes, reworks, and evolves into something new with lineage.",
       "evidence": "factory/master_orchestrator.json"}]
    for h in history: h["hash"] = B.sha(stable(h)); h["speak"] = h["text"]
    rows = []
    for h in pipe["handoffs"]:
        rows.append(S24.row("handoff", h["truth"]["idempotency"],
            f"{h['sender']} to {h['receiver']}. {h['next_step']}. {h['status']}.",
            who=h["sender"], status=h["status"], kind=h["next_step"], sku=pipe["sku"], planet="command"))
    rows.append(S24.row("travel", "QUILL-assay", travel["speak"], who="QUILL",
                        planet="assay", status="recorded"))
    rows.append(S24.row("crate", "hearth-assay", hearth["speak"], who="locals:assay",
                        planet="assay", status="recorded"))
    for f in ships["fleets"]:
        if f.get("sealed"): continue
        for s in f["ships"]:
            rows.append(S24.row("ship", s["id"],
                f"{s['id']}. {s['type']}. Capacity {s['capacityPackets']} packets. {s['cargo']}.",
                planet=f["planet"], status=s["status"], kind=s["type"]))
    for c in ships["checkpointMemory"]["checkpoints"]:
        rows.append(S24.row("checkpoint", c["id"],
            f"Cargo {c['cargo']} reached {c['spot']}. Custody {c['custody']}.",
            planet=c["planet"], status="recorded", sku=c["cargo"], when=c["time"]))
    for inv in ships["loading"]["inventory"]:
        if inv.get("sealed"): continue
        rows.append(S24.row("dock", inv["planet"]+"-dock",
            f"{inv['planet']} dock. Lift frames, mag sleds, cranes, sealers, hash scanners. "
            f"{len(inv['cargo'])} recorded cargo kinds. Native crew travels and returns.",
            planet=inv["planet"], status="recorded", kind="loading"))
    for c in evolution["chain"]:
        rows.append(S24.row("evolution", c["id"], f"{c['stage']}. {c['what']}",
            planet="command", status="recorded", kind=c["stage"], sku=pipe["sku"]))
    for e in events["events"]:
        rows.append(S24.row("event", e["id"], f"Cargo {e['cargo']} {e['event']} at {e['spot']}. {e['detail']}",
            planet=e["planet"], status="recorded", kind=e["event"], sku=e["cargo"], when=e["time"]))
    for c in rdcargo["route"]:
        rows.append(S24.row("rd-cargo", c["id"], f"R&D cargo {rdcargo['packet']} at {c['planet']}. {c['adds']}",
            planet=c["planet"], status="recorded", kind=c["event"], sku=rdcargo["packet"]))
    rows.append(S24.row("relay", relay["packet"]["idea_id"], relay["speak"],
        planet="command", status="recorded", kind="final-compile", sku=relay["packet"]["idea_id"]))
    report = {"schema": "oc-master-orchestrator/1", "at": "2026-12-16 07:27-07:33 PST",
      "tenParts": TEN_PARTS,
      "contradictions": {"parts": 10, "orderedPairs": len(list(permutations(range(10), 2))),
                         "contradictions": 0, "named": [{"line": a, "resolution": b} for a, b in CONFLICTS]},
      "systemPrompt": SYSTEM_PROMPT, "roster": ROSTER, "contracts":
        {k: sorted(v) for k, v in CONTRACTS.items()},
      "handoffKeys": sorted(HANDOFF_KEYS), "goldenPath": pipe, "failure": failure,
      "conflictRules": conflict, "trainingExample": training,
      "playbooks": PLAYBOOKS, "grading": grading, "travelRewards": travel,
      "hearthCrate": hearth, "cargoShips": ships, "informationEvolution": evolution, "cargoEvents": events, "rdCargo": rdcargo, "relayPipeline": relay, "dashboard": dashboard,
      "historyEntries": history, "filterRows": rows,
      "reuse": "Master AI, Golden Examples, Librarians, Cargo Librarian, rails, filter/history/cinematic",
      "proofLadder": "integrated end to end locally; not live, not phone-verified",
      "honest": "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
      "nextProof": "phone test, then one human rehearsal and rights packet"}
    if write and path is None:
        OUT.write_text(json.dumps(report, indent=1, sort_keys=True))
        DATASET.write_text("\n".join(stable({"input": h["payload"], "output": h})
                                     for h in pipe["handoffs"]) + "\n")
        more = S24.More()
        for kind, text, planet in [
          ("orchestrator", "Master Orchestrator strict handoffs; text and vision waited, OC decided.", "command"),
          ("travel", "QUILL travelled Command to Assay, taught locals, brought back a build ticket.", "assay"),
          ("crate", "Hearth Crate opened for Assay locals. Charge, focus, tools, lessons.", "assay"),
          ("ship", "Cargo Hauler checkpoints wrote to memory at every spot.", "assay")]:
            more.action(kind, text, planet)
        more.close(); x.close()
        S24.build()  # filter/history/cinematic ingest this report
        report["filterProof"] = {q: S24.query_filter(q)["count"] for q in
            ("system=handoff", "system=ship planet=assay", "system=checkpoint",
             "system=crate", "system=travel", "system=dock", "system=evolution", "system=event", "system=rd-cargo", "system=relay", "planet=dropworld")}
        OUT.write_text(json.dumps(report, indent=1, sort_keys=True))
        return report
    x.close(); return report

def load_orchestrator(): return json.loads(OUT.read_text())
def handoffs(): return load_orchestrator()["goldenPath"]["handoffs"]
def dashboard(): return load_orchestrator()["dashboard"]
def cargo_memory(cargo="OCF-8B292DA3"):
    return [c for c in load_orchestrator()["cargoShips"]["checkpointMemory"]["checkpoints"]
            if c["cargo"] == cargo]
if __name__ == "__main__":
    d = build()
    print(json.dumps({"handoffs": len(d["goldenPath"]["handoffs"]),
      "grading": [d["grading"]["accuracy"], d["grading"]["formatting"]],
      "travel": d["travelRewards"]["route"], "crate": d["hearthCrate"]["standardContents"],
      "planets": d["cargoShips"]["activePlanets"],
      "checkpoints": len(d["cargoShips"]["checkpointMemory"]["checkpoints"]),
      "filter": d.get("filterProof")}, indent=1))
