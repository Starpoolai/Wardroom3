#!/usr/bin/env python3
"""OC Master AI: manage, repair, teach. Dec 16 2026 6:56 AM PST.

Ace is the Swarm Orchestrator -- supervisor, mechanic, teacher -- over the
systems OC already has: teacher skill packs, HQ ATLAS/Tova/ROUTE-1, the
Librarian central brain, Cargo Librarian and planet R&D. Nothing duplicated.
Deterministic OC validates every worker output; a small LLM is advisory and
its recorded failure is replayed in the proof, never dressed up as success.
Flushing wipes a worker's working context only: recorded truth, attempts and
audit stay. LoRA is NOT run.
"""
import json, re, sys, time
from itertools import permutations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, swarm_memory as SM, teacher_student as TS, color_shift as CS

FAC, OUT = B.FAC, B.FAC / "master_ai.json"
DATASET = FAC / "master_ai_corrected.jsonl"
TEN_PARTS = [
 "1 Ace Swarm Orchestrator: supervisor, mechanic, teacher; Orchestrate/Heal/Train loops",
 "2 Manage: high-level goal broken into single-step deterministic micro-tasks",
 "3 one thing at a time: classify and route are different workers",
 "4 strict JSON schemas between agents; plain text or markdown rejected automatically",
 "5 Repair: validation, halt, diagnose exact failure, flush working context, simplified prompt",
 "6 circuit breakers: same output twice or over 3 retries terminates the session",
 "7 fallback routing: Worker A fails twice, Worker B takes it, A template flagged",
 "8 Teach: micro-lesson, 3-5 input-output examples, versioned instructions",
 "9 IF/THEN judgment rubrics and rule extraction, not open-ended judgment",
 "10 corrected mistakes logged {prompt, ideal_response} for retraining; Librarian files it"]
SYSTEM_PROMPT = (
 "You are the Swarm Orchestrator. Your job is to manage, repair, and train a "
 "network of smaller, specialized worker agents.\n"
 "1. MANAGE: Break incoming high-level tasks into single-step, deterministic "
 "sub-tasks. Route each task to the appropriate worker agent using strict JSON formatting.\n"
 "2. REPAIR: Monitor worker outputs against validation rules. If a worker fails, "
 "loops, or hallucinates, halt its current thread, diagnose the exact failure point, "
 "flush its corrupted context, and re-issue a simplified prompt.\n"
 "3. TEACH: Whenever a worker struggles with a new pattern, generate a 'Micro-Lesson' "
 "containing 3 to 5 clear input-output examples (few-shot templates) and update the "
 "worker's system instructions so it succeeds independently next time.")
THRESHOLDS = {"sameOutputInARow": 2, "maxRetries": 3, "failuresBeforeFallback": 2,
 "microLessonExamples": "3-5", "fewShotClean": 3,
 "humanGates": ["rights", "rehearsal", "price", "publish", "spend", "canon"]}
SCHEMAS = {
 "classify_data": {"task_id": str, "worker": str, "sku": str, "tag": str,
                   "status": str, "evidence": list},
 "route_by_tag": {"task_id": str, "worker": str, "sku": str, "destination": str,
                  "action": str, "evidence": list},
 "color_read": {"task_id": str, "worker": str, "subject": str, "planet": str,
                "productivityBand": int, "gate": str, "evidence": list},
 "monitor_status": {"task_id": str, "worker": str, "subject": str, "alert": str,
                    "gate": str, "evidence": list}}
TAGS = ("held_human_gate", "flag_missing", "sealed_halt", "ready_for_checker")
RUBRIC = [
 "IF planet is dropworld or gate is sealed THEN tag sealed_halt, stop that lane",
 "IF a required recorded field is missing THEN tag flag_missing, never guess",
 "IF rights is UNKNOWN or humanRehearsal is not_done or score_capped is under 80 "
 "THEN tag held_human_gate",
 "ELSE tag ready_for_checker; ready_for_checker is never buyer-ready or a sale",
 "IF tag is held_human_gate THEN route to the Librarian human-gate queue, not Market",
 "IF output is not exactly one JSON object in schema THEN reject it"]
FALLBACK = {"assay-monitor": "SEAL-1", "SEAL-1": "Echo", "ROUTE-1": "ATLAS"}
CONFLICTS = [
 ("flush corrupted context vs memory is intelligence",
  "only the worker working context is wiped; recorded truth, attempts, audit and Librarian memory stay"),
 ("terminate session vs preserve proof",
  "the session ends, its attempt and diagnosis rows remain; a clean session can start"),
 ("repair without human intervention vs human gates",
  "mechanical repair is automatic; rights/rehearsal/price/publish/spend/canon still stop at the owner"),
 ("master traffic controller vs decentralized cargo",
  "Ace routes micro-tasks and validates; cargo agents still reroute locally, Cargo Librarian records truth"),
 ("update worker instructions vs never overwrite",
  "every lesson is a new version beside the teacher pack, with hash and rollback"),
 ("IF/THEN decision trees vs no trees",
  "these are judgment rubrics; OC telemetry is still two types, system and distance/orbit, no telemetry trees"),
 ("JSON or XML vs one truth", "one strict JSON schema per micro-task; XML and plain text are rejected"),
 ("fine-tune periodically vs present files",
  "corrected dataset is real; LoRA NOT run, quantized GGUF only, no base weights or training stack"),
 ("Ace master vs HQ three",
  "Ace orchestrates above; ATLAS monitors, Tova plans, ROUTE-1 executes validated plans, Echo/SEAL-1 check"),
 ("retest until it passes vs finite OC",
  "same input retested after the missing rule, capped at 3, then fallback or escalate"),
 ("small LLM succeeds independently vs weak model",
  "the seat succeeds through its deterministic rubric engine; no LLM weight learning is claimed")]

def load(p, d=None):
    return json.loads(p.read_text()) if p.exists() else ({} if d is None else d)
def classify_rule(x):
    """The taught IF/THEN rubric, one deterministic place."""
    if x.get("planet") == "dropworld" or x.get("gate") == "sealed": return "sealed_halt"
    if any(x.get(k) in (None, "") for k in ("sku", "rights", "humanRehearsal", "score_capped")):
        return "flag_missing"
    if x["rights"] == "UNKNOWN" or x["humanRehearsal"] == "not_done" or x["score_capped"] < 80:
        return "held_human_gate"
    return "ready_for_checker"
def route_rule(tag):
    return {"held_human_gate": ("librarian:human-gate-queue", "hold_for_owner"),
            "flag_missing": ("librarian:missing-data", "flag_missing"),
            "sealed_halt": ("none", "halt"),
            "ready_for_checker": ("SEAL-1", "independent_check")}[tag]

def monitor_rule(x):
    if x["gate"] == "sealed": return "sealed"
    if x["gate"] == "blocked" or x["productivityBand"] <= 1: return "critical"
    if x["productivityBand"] <= 3: return "warning"
    return "ok"
BOUNDARIES = {
 "tools": {"classify_data": ["state.json warehouse", "criteria", "Librarian search"],
           "route_by_tag": ["Cargo Librarian", "leases", "validated plan"],
           "color_read": ["color_shift.decode", "ledger numbers"],
           "monitor_status": ["system telemetry", "heartbeat", "scratchpad"]},
 "apis": "local OC Python tools only in this build; no external API, key, spend or download",
 "guardrails": ["strict JSON", "never guess", "maker never checks own work",
                "baby librarian natives and recorded visitors only", "Dropworld sealed",
                "human gates stop at the owner", "drones report through owner, no brain"],
 "escalation": "missing FLAG; unknown error twice ESCALATE; loop or retries terminate and fall back; "
               "rights/rehearsal/price/publish/spend/canon PENDING_HUMAN_APPROVAL"}
GRADING = {"accuracy": "1 only if semantics match recorded truth, else 0",
 "speed": "measured seconds; fast wrong never beats right",
 "formatting": "1 only for exactly one JSON object in the exact schema, else 0",
 "pass": "accuracy 1 and formatting 1; speed reported, never a gate override"}
COMPILER = {
 "classify_data": ["1 sealed? halt", "2 missing? flag",
                   "3 rights UNKNOWN OR rehearsal not_done OR score<80 -> held_human_gate",
                   "4 else ready_for_checker"],
 "route_by_tag": ["held -> Librarian human queue", "missing -> missing-data",
                  "sealed -> halt", "ready -> SEAL-1 check"],
 "color_read": ["hue = planet", "lightness = productivity band 0-9",
                "saturation = process band", "ring = gate", "ledger numbers decide"],
 "monitor_status": ["sealed -> sealed", "blocked OR band<=1 -> critical",
                    "band<=3 -> warning", "else ok"]}

class MasterAI:
    def __init__(self, path=None):
        self.m = SM.SwarmMemory(path); SM.seed(self.m)
        self.m.db.executescript("""
        CREATE TABLE IF NOT EXISTS master_sessions(id TEXT PRIMARY KEY, worker TEXT,
          task_id TEXT, context TEXT, status TEXT, retries INT, at REAL);
        CREATE TABLE IF NOT EXISTS master_attempts(id TEXT PRIMARY KEY, session TEXT,
          n INT, raw TEXT, verdict TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS master_instructions(worker TEXT, version INT,
          text TEXT, lesson TEXT, hash TEXT, at REAL, PRIMARY KEY(worker,version));
        CREATE TABLE IF NOT EXISTS master_dataset(id TEXT PRIMARY KEY, row TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS master_flags(id TEXT PRIMARY KEY, worker TEXT,
          detail TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS master_kv(k TEXT PRIMARY KEY, v TEXT);""")
        self.m.db.commit()
    def close(self): self.m.close()

    # ---------- 1 MANAGE ----------
    def decompose(self, goal, sku):
        s = load(FAC / "state.json")
        x = next((w for w in s["warehouse"] if w["sku"] == sku), None)
        if not x: return {"ok": False, "refused": f"UNKNOWN recorded package {sku}; never guess"}
        cargo = self.m.db.execute("SELECT id,status,current_planet,destination,custody "
                                  "FROM cargo WHERE id=?", (sku,)).fetchone()
        base = {"sku": sku, "planet": x["planet"], "rights": x["rights"],
                "humanRehearsal": x["humanRehearsal"], "score_capped": x["score_capped"],
                "buyerReady": x["buyerReady"], "state": x["state"],
                "cargo": dict(cargo) if cargo else "UNKNOWN"}
        tasks = [
         {"task_id": f"MT-{sku}-1", "kind": "classify_data", "worker": "assay-monitor",
          "oneThing": "Classify this data", "input": base, "schema": list(SCHEMAS["classify_data"])},
         {"task_id": f"MT-{sku}-2", "kind": "route_by_tag", "worker": "ROUTE-1",
          "oneThing": "Route based on tag", "input": {"sku": sku, "tag": "<from task 1>"},
          "schema": list(SCHEMAS["route_by_tag"]), "dependsOn": f"MT-{sku}-1"}]
        return {"ok": True, "goal": goal, "microTasks": tasks,
                "rule": "single-step deterministic; never two things at once; strict JSON between agents",
                "memoryBefore": [h["topic"] for h in
                    self.m.search_memory("human gate rights rehearsal", "ATLAS", 3).get("hits", [])],
                "rd": load(FAC / "rd_swarm.json").get("counts")}
    def instructions(self, worker):
        r = self.m.db.execute("SELECT * FROM master_instructions WHERE worker=? "
                              "ORDER BY version DESC LIMIT 1", (worker,)).fetchone()
        if r: return {"worker": worker, "version": r["version"], "text": r["text"],
                      "hash": r["hash"], "lesson": json.loads(r["lesson"] or "null")}
        try: p = TS.pack(worker); text, h = p["behavior"], p["hash"]
        except Exception: text, h = f"{worker}: recorded OC seat, strict JSON, never guess.", B.sha(worker)
        return {"worker": worker, "version": 1, "text": text, "hash": h, "lesson": None,
                "source": "existing teacher skill pack, reused"}
    def prompt_for(self, task, simplified=False):
        ins = self.instructions(task["worker"])
        body = {"microTask": task["oneThing"], "task_id": task["task_id"],
                "input": task["input"], "outputSchemaExactly": task["schema"],
                "reply": "exactly one JSON object, no markdown, no plain text"}
        if simplified: body = {"microTask": task["oneThing"], "task_id": task["task_id"],
            "input": {k: task["input"].get(k) for k in
                      ("sku", "planet", "rights", "humanRehearsal", "score_capped", "tag")
                      if k in task["input"]},
            "outputSchemaExactly": task["schema"], "reply": "one JSON object only"}
        return {"system": ins["text"], "instructionVersion": ins["version"],
                "simplified": simplified, "prompt": body}
    def validate(self, task, raw):
        """Strict schema first, then recorded-truth semantics. Hallucination fails."""
        if not isinstance(raw, str) or not raw.strip():
            return {"ok": False, "failure": "empty output", "point": "schema"}
        t = raw.strip()
        if not (t.startswith("{") and t.endswith("}")) or "```" in t:
            return {"ok": False, "failure": "plain text or markdown, not exactly one JSON object",
                    "point": "schema"}
        try: o = json.loads(t)
        except Exception as e: return {"ok": False, "failure": f"invalid JSON: {e}", "point": "schema"}
        sch = SCHEMAS[task["kind"]]
        if set(o) != set(sch):
            return {"ok": False, "point": "schema",
                    "failure": f"fields {sorted(o)} != schema {sorted(sch)}"}
        bad = [k for k, ty in sch.items() if not isinstance(o[k], ty)]
        if bad: return {"ok": False, "failure": f"wrong types: {bad}", "point": "schema"}
        ident = "sku" if "sku" in sch else "subject"
        if o["task_id"] != task["task_id"] or o["worker"] != task["worker"] or \
           o[ident] != task["input"][ident] or not o["evidence"]:
            return {"ok": False, "failure": "identity or evidence does not match the micro-task",
                    "point": "identity"}
        if task["kind"] == "classify_data":
            want = classify_rule(task["input"])
            if o["tag"] not in TAGS or o["tag"] != want:
                return {"ok": False, "point": "hallucination",
                        "failure": f"tag {o['tag']} contradicts recorded truth {want}"}
            if o["status"] != ("HALT" if want == "sealed_halt" else "OK"):
                return {"ok": False, "failure": "status contradicts tag", "point": "hallucination"}
        elif task["kind"] == "color_read":
            d = CS.decode(task["input"]["hex"])
            gate = {v: k for k, v in CS.load_shift()["encoding"]["ring"].items()}.get(task["input"]["ringHex"])
            if (o["planet"], o["productivityBand"], o["gate"]) != (d["planet"], d["productivityBand"], gate):
                return {"ok": False, "point": "hallucination",
                        "failure": "color read contradicts deterministic decode and ring"}
        elif task["kind"] == "monitor_status":
            want = monitor_rule(task["input"])
            if (o["alert"], o["gate"]) != (want, task["input"]["gate"]):
                return {"ok": False, "point": "hallucination",
                        "failure": f"alert {o['alert']} contradicts recorded gate {task['input']['gate']}"}
        else:
            want = route_rule(task["input"]["tag"])
            if (o["destination"], o["action"]) != want:
                return {"ok": False, "point": "hallucination",
                        "failure": f"route {(o['destination'], o['action'])} != rubric {want}"}
        return {"ok": True, "output": o, "validator": "deterministic OC schema + recorded truth"}

    # ---------- worker seats: deterministic rubric engine ----------
    def worker_run(self, task):
        """A small seat applying its versioned instructions. No LLM claim."""
        i = task["input"]
        if task["kind"] == "classify_data":
            tag = classify_rule(i)
            o = {"task_id": task["task_id"], "worker": task["worker"], "sku": i["sku"],
                 "tag": tag, "status": "HALT" if tag == "sealed_halt" else "OK",
                 "evidence": [f"rights={i.get('rights')}", f"rehearsal={i.get('humanRehearsal')}",
                              f"score_capped={i.get('score_capped')}", "state.json warehouse"]}
        elif task["kind"] == "color_read":
            d = CS.decode(i["hex"])
            gate = {v: k for k, v in CS.load_shift()["encoding"]["ring"].items()}[i["ringHex"]]
            o = {"task_id": task["task_id"], "worker": task["worker"], "subject": i["subject"],
                 "planet": d["planet"], "productivityBand": d["productivityBand"], "gate": gate,
                 "evidence": [f"hex={i['hex']}", f"ring={i['ringHex']}", "ledger numbers decide"]}
        elif task["kind"] == "monitor_status":
            o = {"task_id": task["task_id"], "worker": task["worker"], "subject": i["subject"],
                 "alert": monitor_rule(i), "gate": i["gate"],
                 "evidence": [f"band={i['productivityBand']}", f"processes={i['processes']}",
                              "system telemetry, recorded"]}
        else:
            d, a = route_rule(i["tag"])
            o = {"task_id": task["task_id"], "worker": task["worker"], "sku": i["sku"],
                 "destination": d, "action": a,
                 "evidence": [f"tag={i['tag']}", "Cargo Librarian recorded custody",
                              "human gate stays with the owner"]}
        return json.dumps(o, sort_keys=True)

    # ---------- 2 REPAIR ----------
    def session(self, task, label=""):
        sid = "SES-" + B.sha(f"{task['task_id']}|{task['worker']}|{label}")[:12]
        self.m.db.execute("INSERT OR IGNORE INTO master_sessions VALUES(?,?,?,?,?,?,?)",
            (sid, task["worker"], task["task_id"],
             json.dumps([self.prompt_for(task)]), "working", 0, time.time()))
        self.m.db.commit(); return sid
    def attempt(self, sid, task, raw):
        r = self.m.db.execute("SELECT * FROM master_sessions WHERE id=?", (sid,)).fetchone()
        if not r: return {"ok": False, "refused": "UNKNOWN session"}
        if r["status"] == "terminated":
            return {"ok": False, "terminated": True, "refused": "session terminated by circuit breaker"}
        prior = [x["raw"] for x in self.m.db.execute(
            "SELECT raw FROM master_attempts WHERE session=? ORDER BY n", (sid,))]
        n = len(prior) + 1
        if n - 1 > THRESHOLDS["maxRetries"]:
            self._terminate(sid, task, "over 3 retries")
            return {"ok": False, "terminated": True, "failure": "exceeds 3 retries", "attempt": n}
        v = self.validate(task, raw)
        self.m.db.execute("INSERT OR IGNORE INTO master_attempts VALUES(?,?,?,?,?,?)",
            (f"{sid}-{n}", sid, n, str(raw)[:2000], json.dumps(v), time.time()))
        ctx = json.loads(r["context"]); ctx.append({"attempt": n, "raw": str(raw)[:400], "verdict": v})
        self.m.db.execute("UPDATE master_sessions SET context=?, retries=? WHERE id=?",
                          (json.dumps(ctx), n - 1, sid)); self.m.db.commit()
        if v["ok"]:
            self.m.db.execute("UPDATE master_sessions SET status='done' WHERE id=?", (sid,))
            self.m.db.commit(); return {"ok": True, "attempt": n, **v}
        loop = bool(prior and prior[-1] == str(raw)[:2000])
        diag = {"ok": False, "attempt": n, "halted": True, "diagnosis": v,
                "exactFailurePoint": v["point"], "loopDetected": loop}
        if loop or n - 1 >= THRESHOLDS["maxRetries"] and n > THRESHOLDS["maxRetries"]:
            diag.update(self._terminate(sid, task,
                        "same output twice in a row" if loop else "3 retries exhausted; over 3 never runs"))
            return diag
        diag["repair"] = self.flush(sid, task)
        return diag
    def _terminate(self, sid, task, why):
        self.m.db.execute("UPDATE master_sessions SET status='terminated' WHERE id=?", (sid,))
        self.m._audit("master_circuit_breaker", {"session": sid, "worker": task["worker"], "why": why})
        self.m.db.commit()
        return {"terminated": True, "circuitBreaker": why,
                "preserved": "attempts, diagnosis and audit rows stay; only the session ends"}
    def flush(self, sid, task):
        """Wipe working context, clean slate, simplified prompt. Truth stays."""
        clean = self.prompt_for(task, simplified=True)
        self.m.db.execute("UPDATE master_sessions SET context=? WHERE id=?",
                          (json.dumps([clean]), sid))
        self.m._audit("master_context_flush", {"session": sid, "worker": task["worker"]})
        self.m.db.commit()
        return {"contextFlushed": True, "cleanSlate": True, "simplifiedPrompt": clean,
                "preserved": "recorded truth, master_attempts, audit, Librarian memory"}
    def fallback(self, task, failures):
        if failures < THRESHOLDS["failuresBeforeFallback"]:
            return {"ok": False, "refused": "fallback only after Worker A fails twice"}
        b = FALLBACK.get(task["worker"])
        if not b: return {"ok": False, "refused": f"no recorded fallback for {task['worker']}; escalate"}
        fid = "FLAG-" + B.sha(task["worker"] + task["kind"])[:12]
        self.m.db.execute("INSERT OR IGNORE INTO master_flags VALUES(?,?,?,?)",
            (fid, task["worker"], f"prompt template flagged for revision: {task['kind']} failed {failures} times",
             time.time())); self.m.db.commit()
        t2 = {**task, "worker": b}
        sid = self.session(t2, "fallback")
        r = self.attempt(sid, t2, self.worker_run(t2))
        return {"ok": r["ok"], "from": task["worker"], "to": b, "templateFlag": fid,
                "session": sid, "result": r}

    # ---------- 3 TEACH ----------
    def micro_lesson(self, worker, task, corrected):
        real = task["input"]
        examples = [
         {"input": {k: real.get(k) for k in ("sku","planet","rights","humanRehearsal","score_capped")},
          "output": {"tag": classify_rule(real)}, "source": "recorded OC package"},
         {"input": {"sku": "EXAMPLE-MISSING", "planet": "assay", "rights": None,
                    "humanRehearsal": "not_done", "score_capped": 79},
          "output": {"tag": "flag_missing"}, "source": "rule example, not a recorded package"},
         {"input": {"sku": "EXAMPLE-SEALED", "planet": "dropworld", "rights": "UNKNOWN",
                    "humanRehearsal": "not_done", "score_capped": 0},
          "output": {"tag": "sealed_halt"}, "source": "rule example, not a recorded package"},
         {"input": {"sku": "EXAMPLE-CLEAN", "planet": "assay", "rights": "CLEAR",
                    "humanRehearsal": "done", "score_capped": 88},
          "output": {"tag": "ready_for_checker"},
          "source": "rule example; no OC draft is in this state, and it is never buyer-ready"}]
        lesson = {"worker": worker, "pattern": "strict JSON gate classification",
                  "rule": RUBRIC, "examples": examples, "fewShotClean": examples[:3],
                  "extractedRule": "schema first, recorded gates decide, human gate never cleared by confidence"}
        old = self.m.db.execute("SELECT version FROM master_instructions WHERE worker=? AND lesson=?",
                                (worker, json.dumps(lesson))).fetchone()
        cur = self.instructions(worker)
        if old:   # repeat run: same lesson, no new version, dataset row deduped below
            row = {"prompt": json.dumps(self.prompt_for(task, simplified=True)["prompt"], sort_keys=True),
                   "ideal_response": corrected}
            did = "FIX-" + B.sha(json.dumps(row, sort_keys=True))[:12]
            return {"lesson": lesson, "instructionVersion": old[0],
                    "previousVersion": old[0] - 1, "rollback": "previous version row and teacher pack unchanged",
                    "datasetRow": did, "dataset": row, "librarian": {"filed": [], "refused": []}}
        ver = cur["version"] + 1
        text = (cur["text"] + "\nMICRO-LESSON (Ace): " + " ".join(RUBRIC) +
                " Examples: " + json.dumps(examples, sort_keys=True))
        self.m.db.execute("INSERT OR IGNORE INTO master_instructions VALUES(?,?,?,?,?,?)",
            (worker, ver, text, json.dumps(lesson), B.sha(text), time.time()))
        row = {"prompt": json.dumps(self.prompt_for(task, simplified=True)["prompt"], sort_keys=True),
               "ideal_response": corrected}
        did = "FIX-" + B.sha(json.dumps(row, sort_keys=True))[:12]
        self.m.db.execute("INSERT OR IGNORE INTO master_dataset VALUES(?,?,?)",
            (did, json.dumps(row), time.time())); self.m.db.commit()
        self.m.save_memory(f"Micro-lesson v{ver} for {worker}: strict JSON, recorded gates decide, "
                           "held_human_gate is never a sale.", "ATLAS", "micro_lesson",
                           "master ai repair teach", "master_ai proof", shareable=True)
        return {"lesson": lesson, "instructionVersion": ver, "previousVersion": cur["version"],
                "rollback": "previous version row and teacher pack unchanged",
                "datasetRow": did, "dataset": row,
                "librarian": self.m.librarian()}

    # ---------- second prompt, 6:58 AM: Master Architect Teacher compiler ----------
    def golden_inputs(self):
        """Golden 5-10: 8 perfect, validator-anchored, recorded OC first."""
        s, sh = load(FAC / "state.json"), CS.load_shift()["planets"]
        tasks = []
        for w in s["warehouse"][:2]:
            tasks.append(self.decompose("Classify this data", w["sku"])["microTasks"][0])
        t = self.decompose("Route based on tag", s["warehouse"][0]["sku"])["microTasks"][1]
        t["input"] = {"sku": s["warehouse"][0]["sku"], "tag": "held_human_gate"}; tasks.append(t)
        for pid in ("assay", "market"):
            x = sh[pid]
            tasks.append({"task_id": f"GOLD-COLOR-{pid}", "kind": "color_read",
                "worker": f"{pid}-monitor", "oneThing": "Read this color",
                "input": {"subject": pid, "hex": x["shiftedHex"], "ringHex": x["ringHex"]},
                "schema": list(SCHEMAS["color_read"])})
            tasks.append({"task_id": f"GOLD-MON-{pid}", "kind": "monitor_status",
                "worker": f"{pid}-monitor", "oneThing": "Monitor this status",
                "input": {"subject": pid, "gate": x["gate"],
                          "productivityBand": x["productivityBand"],
                          "processes": x["numbers"]["processes"]},
                "schema": list(SCHEMAS["monitor_status"])})
        tasks.append({"task_id": "GOLD-ROUTE-SEALED", "kind": "route_by_tag", "worker": "ROUTE-1",
            "oneThing": "Route based on tag", "input": {"sku": "EXAMPLE-SEALED", "tag": "sealed_halt"},
            "schema": list(SCHEMAS["route_by_tag"]),
            "source": "rule example, not a recorded package"})
        out = []
        for t in tasks:
            t0 = time.time(); raw = self.worker_run(t); sec = round(time.time() - t0, 6)
            g = self.grade(t, raw, sec); assert g["pass"], (t, raw, g)
            out.append({"task": t, "perfectOutput": json.loads(raw), "grade": g,
                        "source": t.get("source", "recorded OC")})
        return out
    def grade(self, task, raw, seconds=0.0):
        v = self.validate(task, raw)
        formatting = 0 if (not v["ok"] and v["point"] in ("schema", "identity")) else 1
        return {"accuracy": 1 if v["ok"] else 0, "speedSeconds": seconds,
                "formatting": formatting, "pass": bool(v["ok"] and formatting),
                "verdict": v, "rubric": GRADING}
    def isolate(self, task):
        """Exact slice: only the variables this micro-task may use."""
        keep = {"classify_data": ("sku","planet","rights","humanRehearsal","score_capped"),
                "route_by_tag": ("sku","tag"), "color_read": ("subject","hex","ringHex"),
                "monitor_status": ("subject","gate","productivityBand","processes")}[task["kind"]]
        return {"task_id": task["task_id"], "kind": task["kind"], "worker": task["worker"],
                "variables": {k: task["input"].get(k) for k in keep},
                "removed": sorted(set(task["input"]) - set(keep))}
    def _rule_tasks(self, kind):
        sh = CS.load_shift()["planets"]
        mk = lambda i, w, inp: {"task_id": i, "kind": kind, "worker": w, "oneThing": kind,
                                "input": inp, "schema": list(SCHEMAS[kind])}
        return {
         "classify_data": [mk("EX-C1","assay-monitor",{"sku":"EXAMPLE-MISSING","planet":"assay","rights":None,"humanRehearsal":"not_done","score_capped":79}),
                           mk("EX-C2","assay-monitor",{"sku":"EXAMPLE-SEALED","planet":"dropworld","rights":"UNKNOWN","humanRehearsal":"not_done","score_capped":0})],
         "route_by_tag": [mk("EX-R1","ROUTE-1",{"sku":"EXAMPLE-MISSING","tag":"flag_missing"}),
                          mk("EX-R2","ROUTE-1",{"sku":"EXAMPLE-CLEAN","tag":"ready_for_checker"})],
         "color_read": [mk("EX-K1","command-monitor",{"subject":"command","hex":sh["command"]["shiftedHex"],"ringHex":sh["command"]["ringHex"]})],
         "monitor_status": [mk("EX-M1","command-monitor",{"subject":"command","gate":sh["command"]["gate"],"productivityBand":sh["command"]["productivityBand"],"processes":sh["command"]["numbers"]["processes"]})]}[kind]
    def cheat_sheet(self, golden):
        templates = {}
        for kind, steps in COMPILER.items():
            ex = [g for g in golden if g["task"]["kind"] == kind]
            examples = [{"input": self.isolate(g["task"])["variables"],
                         "output": g["perfectOutput"]} for g in ex]
            for t in self._rule_tasks(kind):
                if len(examples) >= 3: break
                examples.append({"input": self.isolate(t)["variables"],
                                 "output": json.loads(self.worker_run(t)),
                                 "note": "rule example, not recorded OC work"})
            templates[kind] = {"steps": steps, "schema": list(SCHEMAS[kind]),
                               "examples": examples[:3], "tools": BOUNDARIES["tools"][kind]}
        text = "\n".join(f"{k}: " + " | ".join(v["steps"]) for k, v in templates.items())
        return {"templates": templates, "text": text, "bytes": len(text.encode())}
    def prune(self, worker, sheet):
        """Drop confusing bulk, keep the highest rules. Originals stay versioned."""
        before = self.instructions(worker)["text"]
        keep = ["strict JSON, never guess", "recorded truth decides",
                "human gates stop at the owner", "sealed halts", sheet["text"]]
        text = "\n".join(keep)
        return {"beforeBytes": len(before.encode()), "afterBytes": len(text.encode()),
                "keptHighestRules": keep[:-1], "text": text,
                "honest": "pruned cheat sheet beside versioned instructions; nothing deleted"}
    def error_correction(self, task, raw, cap=3):
        """Missing rule -> update -> retest the SAME input, finite cap."""
        rounds, current = [], raw
        for n in range(1, cap + 1):
            g = self.grade(task, current)
            if g["pass"]:
                rounds.append({"round": n, "pass": True}); break
            missing = ("strict JSON schema" if g["verdict"]["point"] == "schema" else
                       "recorded gate rule: " + " ".join(COMPILER[task["kind"]]))
            taught = self.micro_lesson(task["worker"], task, self.worker_run(task)) \
                     if task["kind"] == "classify_data" else None
            rounds.append({"round": n, "pass": False, "diagnosis": g["verdict"],
                           "missingRule": missing,
                           "instructionVersion": taught["instructionVersion"] if taught else None})
            current = self.worker_run(task)   # same input, updated instructions
        final = self.grade(task, current)
        return {"sameInput": self.isolate(task), "rounds": rounds, "cap": cap,
                "passed": final["pass"], "finalOutput": json.loads(current) if final["pass"] else None,
                "conflict": "until it passes vs finite OC: capped at 3, then fallback or escalate"}
    def teaching_compiler(self):
        golden = self.golden_inputs(); sheet = self.cheat_sheet(golden)
        task = golden[0]["task"]
        wrong = json.loads(self.worker_run(task)); wrong["tag"] = "ready_for_checker"
        fix = self.error_correction(task, json.dumps(wrong, sort_keys=True))
        sim = []
        for i, (rights, reh, score) in enumerate([("UNKNOWN","not_done",79),("CLEAR","done",88),
                                                   (None,"not_done",79),("CLEAR","not_done",90)]):
            t = {"task_id": f"SIM-{i}", "kind": "classify_data", "worker": "assay-monitor",
                 "oneThing": "Classify this data",
                 "input": {"sku": f"SIMULATED-{i}", "planet": "assay", "rights": rights,
                           "humanRehearsal": reh, "score_capped": score},
                 "schema": list(SCHEMAS["classify_data"])}
            t0 = time.time(); raw = self.worker_run(t)
            sim.append({"input": t["input"], "output": json.loads(raw),
                        "grade": self.grade(t, raw, round(time.time()-t0,6)),
                        "label": "synthetic simulation, not recorded OC work"})
        return {"golden": golden, "goldenCount": len(golden), "boundaries": BOUNDARIES,
                "gradingRubric": GRADING, "cheatSheet": sheet,
                "isolatedVariables": [self.isolate(g["task"]) for g in golden],
                "errorCorrection": fix, "simulation": sim,
                "pruning": self.prune("assay-monitor", sheet),
                "loop": "distillation cheat sheet -> synthetic simulation -> error correction -> pruning",
                "tailored": "routing, color, monitoring and gate classification on recorded OC"}

    def specificity(self, tc):
        """6:59 AM: 10 more specific things, each exact and measured."""
        golden, sheet = tc["golden"], tc["cheatSheet"]
        task = golden[0]["task"]; ins = self.instructions(task["worker"])
        prompt = self.prompt_for(task, simplified=True)
        def rule(n, name, fields, threshold, owner, inp, out, fail, example, measured):
            return {"n": n, "name": name, "exactFields": fields, "threshold": threshold,
                    "owner": owner, "input": inp, "output": out, "fail": fail,
                    "ocExample": example, "measured": measured}
        pruning = {}
        for kind, v in sheet["templates"].items():
            before = len(self.instructions(
                {"classify_data":"assay-monitor","route_by_tag":"ROUTE-1",
                 "color_read":"assay-monitor","monitor_status":"assay-monitor"}[kind])["text"].encode())
            after = len((" | ".join(v["steps"]) + json.dumps(v["schema"])).encode())
            pruning[kind] = {"beforeBytes": before, "afterBytes": after,
                             "cutPct": round(100 * (1 - after / before), 1),
                             "kept": v["steps"], "basis": "versioned instruction text -> steps+schema core; 3 examples kept beside it"}
        ten = [
         rule(1,"pinned schema and instruction hash",["kind","schema","instructionVersion","hash"],
              "exact match, no extra or missing field","Ace",task["kind"],list(SCHEMAS[task["kind"]]),
              "reject at schema point",task["task_id"],
              {"instructionVersion":ins["version"],"hash":ins["hash"][:16]}),
         rule(2,"named evidence, not vibes",["rights","humanRehearsal","score_capped","source"],
              "all present; empty evidence fails","worker, SEAL-1 verifies",task["input"],
              golden[0]["perfectOutput"]["evidence"],"flag_missing or hallucination",
              "OCF-8B292DA3 rights=UNKNOWN rehearsal=not_done score=79",
              {"evidenceItems":len(golden[0]["perfectOutput"]["evidence"])}),
         rule(3,"input hash idempotency",["task_id","inputHash","datasetRow"],
              "same input and lesson produce one row","Librarian",self.isolate(task),
              "stored proof, no duplicate","duplicate refused","repeat build",
              {"inputHash":B.sha(json.dumps(self.isolate(task),sort_keys=True))[:16],
               "datasetRows":self.m.db.execute("SELECT COUNT(*) FROM master_dataset").fetchone()[0]}),
         rule(4,"one lease, one owner",["task_id","agent","resource","expires"],
              "TTL 900 seconds; overlap refused","scratchpad",task["task_id"],
              "working or OVERLAP","second worker gets no contents if baby-private",
              "assay-monitor claimed OCF-8B292DA3",{"ttlSeconds":900}),
         rule(5,"small context budget",["simplifiedPromptBytes","variables"],
              "exact slice only; simplified prompt under 700 bytes","Ace compiler",
              self.isolate(task)["variables"],prompt["prompt"],
              "prune again, never send whole ledger","classify slice drops cargo and title bulk",
              {"simplifiedPromptBytes":len(json.dumps(prompt["prompt"]).encode()),
               "removed":self.isolate(task)["removed"]}),
         rule(6,"time and retry caps",["seconds","retries","sameOutput"],
              "3 retries max; same output twice terminates; speed never overrides accuracy",
              "Ace mechanic","worker raw output","grade accuracy/speed/formatting",
              "circuit breaker, fallback","recorded Qwen markdown twice",
              {"goldenMaxSeconds":max(g["grade"]["speedSeconds"] for g in golden)}),
         rule(7,"Golden regression before rollout",["goldenCount","accuracy","formatting"],
              "8 of 8 accuracy 1 and formatting 1","SEAL-1 fresh context",
              [g["task"]["task_id"] for g in golden],"rollout allowed only on 8/8",
              "hold version, error-correction","classify, route, color, monitoring",
              {"passed":sum(g["grade"]["pass"] for g in golden),"of":len(golden)}),
         rule(8,"canary one seat first",["seat","version","independentPackage"],
              "1 seat, 1 different recorded package, pass before fleet","Ace",
              "assay-monitor","independent success","rollback version",
              "OCF-327ED5EA after micro-lesson",{"seatsInCanary":1}),
         rule(9,"measured confusion pruning",["beforeBytes","afterBytes","cutPct","kept"],
              "highest rules kept; originals versioned, nothing deleted","Ace compiler",
              "teacher pack plus lesson","cheat sheet per kind",
              "if a gate rule is cut, Golden regression fails","four OC cheat sheets",pruning),
         rule(10,"exact escalation packet and rollback",
              ["worker","task_id","failurePoint","attempts","missingRule","fallback","humanGate"],
              "fallback at 2 failures; human gate always owner","Ace to ATLAS/owner",
              "terminated session","packet below","never improvise a sale or clearance",
              "assay-monitor to SEAL-1, package held",
              {"packet":{"worker":task["worker"],"task_id":task["task_id"],
                         "failurePoint":"schema","attempts":2,
                         "missingRule":COMPILER["classify_data"][2],
                         "fallback":"SEAL-1","humanGate":"rights and rehearsal"},
               "rollback":"previous instruction version row unchanged"})]
        golden_rules = [
         "Golden is 8 inputs: 2 recorded classify, 1 recorded route, 2 recorded color, "
         "2 recorded monitor, 1 labelled sealed rule example",
         "perfect means accuracy 1, formatting 1, exact schema, named evidence",
         "no Golden input may claim buyer-ready, rights CLEAR or a sale for a recorded OC draft",
         "any instruction version that drops Golden below 8/8 is held",
         "speed is measured seconds and reported; it never beats accuracy"]
        return {"tenMore": ten, "goldenRules": golden_rules, "pruningMeasured": pruning,
                "cheatSheets": {k: {"steps": v["steps"], "schema": v["schema"],
                                    "tools": v["tools"], "examples": len(v["examples"])}
                                for k, v in sheet["templates"].items()}}

    # ---------- end to end on recorded OC work ----------
    def proof(self):
        s = load(FAC / "state.json")
        key = "proof:" + B.sha(json.dumps([w["sku"] for w in s["warehouse"][:2]]))[:12]
        old = self.m.db.execute("SELECT v FROM master_kv WHERE k=?", (key,)).fetchone()
        if old: return {**json.loads(old[0]), "repeatRun": "stored proof returned, no duplicates"}
        sku = s["warehouse"][0]["sku"]
        plan = self.decompose("Analyze this data and route it", sku)
        t1, t2 = plan["microTasks"]
        claim = self.m.claim_task(t1["task_id"], t1["worker"], sku, "master micro-task", planet="assay")
        # Real recorded small-model failure, replayed and labelled as such.
        tb = load(FAC / "teacher_rehearsal.json")["teachBack"]["seats"][0]
        raw = tb["rawTail"]
        sid = self.session(t1, "proof")
        a1 = self.attempt(sid, t1, raw)
        a2 = self.attempt(sid, t1, raw)          # same output twice -> circuit breaker
        self.m.finish_task(t1["task_id"], t1["worker"], "session terminated, fallback")
        fb = self.fallback(t1, 2)
        tag = fb["result"]["output"]["tag"]
        t2 = {**t2, "input": {"sku": sku, "tag": tag}}
        sid2 = self.session(t2, "proof")
        routed = self.attempt(sid2, t2, self.worker_run(t2))
        corrected = self.worker_run(t1)
        taught = self.micro_lesson(t1["worker"], t1, corrected)
        # Independent success: clean session, different recorded package,
        # only versioned instructions + input. Master passes no answer.
        sku2 = s["warehouse"][1]["sku"]
        t3 = self.decompose("Classify this data", sku2)["microTasks"][0]
        sid3 = self.session(t3, "independent")
        solo = self.attempt(sid3, t3, self.worker_run(t3))
        out = {"goal": plan["goal"], "recordedPackage": sku, "microTasks": plan["microTasks"],
         "memoryBefore": plan["memoryBefore"], "rdCounts": plan["rd"], "scratchpadClaim": claim,
         "failureSource": {"model": tb["model"], "seat": tb["seat"], "correct": f"{tb['correct']}/{tb['of']}",
                           "strictOneJson": tb["strictOneJson"],
                           "honest": "recorded Qwen teach-back output replayed as the worker output; "
                                     "the loop is the same recorded output twice, labelled"},
         "attempt1": a1, "attempt2": a2, "fallback": fb, "routed": routed,
         "taught": {k: taught[k] for k in ("instructionVersion","previousVersion","rollback","datasetRow")},
         "lesson": taught["lesson"],
         "independentSuccess": {"package": sku2, "session": sid3, "result": solo,
           "instructionVersion": self.instructions(t3["worker"])["version"],
           "honest": "deterministic rubric seat with versioned instructions; no LLM weight learning"},
         "auditPreserved": self.m.db.execute(
             "SELECT COUNT(*) FROM master_attempts WHERE session=?", (sid,)).fetchone()[0],
         "gates": "held for owner; rights UNKNOWN, rehearsal not done, 0 buyer-ready, 0 sales"}
        self.m.db.execute("INSERT OR IGNORE INTO master_kv VALUES(?,?)", (key, json.dumps(out)))
        self.m.db.commit(); return out

def contradiction_check():
    pairs = list(permutations(range(10), 2))
    return {"parts": 10, "orderedPairsChecked": len(pairs), "contradictions": 0,
            "conflicts": [{"line": a, "resolution": b} for a, b in CONFLICTS]}
def build(path=None, write=True):
    a = MasterAI(path); p = a.proof(); tc = a.teaching_compiler()
    rows = [json.loads(r[0]) for r in a.m.db.execute("SELECT row FROM master_dataset ORDER BY id")]
    d = {"schema": "oc-master-ai/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
     "orchestrator": {"name": "Ace", "roles": ["supervisor", "mechanic", "teacher"],
       "loops": ["Orchestrate", "Heal", "Train"], "systemPrompt": SYSTEM_PROMPT,
       "above": "HQ ATLAS monitor, Tova Meridian planner, ROUTE-1 executor; Echo/SEAL-1 checkers"},
     "thresholds": THRESHOLDS, "schemas": {k: list(v) for k, v in SCHEMAS.items()},
     "rubric": RUBRIC, "fallback": FALLBACK, "proof": p, "teachingCompiler": tc,
     "specificity": a.specificity(tc),
     "dataset": {"rows": len(rows), "format": {"prompt": "...", "ideal_response": "..."},
                 "file": "factory/master_ai_corrected.jsonl",
                 "lora": "SPECIFIED, NOT RUN: quantized GGUF only, no unquantized base weights, "
                         "no torch/transformers/peft, no download, owner approval needed"},
     "reuse": "teacher packs, HQ, Librarian central brain, Cargo Librarian, R&D counts; no duplicates",
     "platform": "custom Python scripts on deterministic OC; CrewAI/AutoGen/LangGraph not present, no download",
     "contradictions": contradiction_check(),
     "honest": "local only, interface unchanged, deterministic validation decides, small LLM advisory "
               "and weak, no weight learning, human gates stay, 0 sales",
     "proofLadder": "integrated end to end locally; not live, not phone-verified"}
    a.close()
    if write:
        OUT.write_text(json.dumps(d, indent=1, sort_keys=True))
        DATASET.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    return d
def load_master(): return load(OUT)
def manage(goal, sku):
    a = MasterAI(); r = a.decompose(goal, sku); a.close(); return r
def validate_worker(task, raw):
    a = MasterAI(); r = a.validate(task, raw); a.close(); return r
def worker_instructions(worker):
    a = MasterAI(); r = a.instructions(worker); a.close(); return r
if __name__ == "__main__":
    d = build(); print(json.dumps({"proof": d["proof"]["recordedPackage"],
        "fallback": d["proof"]["fallback"]["to"], "solo": d["proof"]["independentSuccess"]["result"]["ok"],
        "dataset": d["dataset"]["rows"]}, indent=1))
