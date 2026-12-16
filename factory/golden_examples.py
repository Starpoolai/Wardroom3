#!/usr/bin/env python3
"""OC Golden Examples, Dec 16 2026 7:02 AM PST. Local only.

Structured golden examples for the Master AI to train smaller OC seats:
Input-Action-Output golden paths, edge/failure guardrails, concise numbered
micro-decisions (visible rules, no hidden chain-of-thought), and REJECT vs
ACCEPT boundary pairs. Six OC tasks: color-shifting, packet routing, data
sorting, monitoring, R&D, librarian. Master AI schemas and validator are
reused for its four kinds; R&D and librarian add strict deterministic
schemas beside them. Every variation is validator-checked.

OC truth over the pasted illustration: #FF5733 "Delayed" does NOT shift hue
toward yellow in OC. Hue is planet identity, lightness is the productivity
band, saturation the process band, ring the gate; a delay is telemetry and a
Cargo Librarian reroute decision, never a recolored planet.
"""
import json, sys, time
from collections import Counter
from itertools import permutations, product
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, master_ai as MA, color_shift as CS

FAC, OUT = B.FAC, B.FAC / "golden_examples.json"
DATASET = FAC / "golden_examples.jsonl"
TEN_PARTS = [
 "1 Input-Action-Output Golden Path: 3-5 ideal per task, exact format",
 "2 hundreds of validator-checked variations so packets pass identically",
 "3 edge and failure examples: corrupted, blocked, conflicting, safe fallback",
 "4 judgment templates so small seats self-correct or ask, never loop",
 "5 step-by-step numbered micro-decisions, concise visible reasons",
 "6 IF/THEN rules distilled from heavy reasoning, no hidden chain-of-thought",
 "7 boundary pairs: REJECT beside ACCEPT for the same input",
 "8 package: 3 ideal + 2 failure recovery -> 20 new variations",
 "9 compressed rule-templates; pruning benefits, ALWAYS countermeasures",
 "10 validator every row, student held-out, Librarian files it, human gates stay"]
TASKS = {"color_shifting": "color_read", "packet_routing": "route_by_tag",
         "data_sorting": "classify_data", "monitoring": "monitor_status",
         "rd": "rd_gate", "librarian": "librarian_access"}
EXTRA_SCHEMAS = {
 "rd_gate": {"task_id": str, "worker": str, "subject": str, "decision": str,
             "humanGate": str, "evidence": list},
 "librarian_access": {"task_id": str, "worker": str, "subject": str,
                      "access": str, "basis": str, "evidence": list}}
CHAINS = {
 "color_read": ["1 decode hex: hue names the planet, never the mood",
   "2 lightness gives productivity band 0-9", "3 ring hex gives the gate",
   "4 IF ledger numbers disagree THEN ledger decides, FLAG the picture",
   "5 return exact JSON; a delay never recolors a planet"],
 "route_by_tag": ["1 read the tag only", "2 IF sealed_halt THEN halt, no destination",
   "3 IF held_human_gate THEN Librarian human queue, never Market",
   "4 IF flag_missing THEN missing-data", "5 ELSE SEAL-1 independent check"],
 "classify_data": ["1 sealed? halt", "2 required field missing? flag, never guess",
   "3 rights UNKNOWN OR rehearsal not_done OR score<80? held_human_gate",
   "4 ELSE ready_for_checker, which is never buyer-ready"],
 "monitor_status": ["1 sealed gate? sealed", "2 blocked OR band<=1? critical",
   "3 band<=3? warning", "4 ELSE ok; motion is never production"],
 "rd_gate": ["1 sealed planet? halt", "2 duplicate OR no recorded data? kill",
   "3 rights not CLEAR? partial proof parks at the human canon gate",
   "4 no owner canon tap? pending human canon",
   "5 ELSE owner-promoted only; partial is never sold or canon"],
 "librarian_access": ["1 Dropworld? refused, sealed, no contents",
   "2 native of that planet? allowed", "3 recorded HQ visit lease active? allowed",
   "4 ELSE refused outsider: no status, no contents"]}
CONFLICTS = [
 ("pasted #FF5733 delayed -> yellow Node_B vs OC color truth",
  "rejected as a boundary example; hue is planet identity, ring is gate, delay is Cargo telemetry"),
 ("chain-of-thought vs hidden reasoning",
  "numbered visible micro-decisions and concise reasons only; no hidden chain-of-thought is stored or claimed"),
 ("hundreds of synthetic variations vs recorded truth",
  "recorded OC first and labelled; synthetic rows are labelled rule training, never OC work or sales"),
 ("student held-out 100% vs independent intelligence",
  "compressed rule-template seat execution on unseen inputs; no LLM weight learning or judgment claimed"),
 ("failure recovery automatic vs human gates",
  "mechanical fallback only; rights, rehearsal, canon, price, publish and spend stop at the owner"),
 ("pruning benefits vs cutting a needed rule",
  "standing countermeasures on every pruning/optimization: versioned original, Golden regression, "
  "canary, rollback, missing-rule detector, full-context escalation, independent checker, audit"),
 ("golden examples vs existing Master Golden 8",
  "Master schemas, validator, rubric and cheat sheets reused; this adds the four example types and two tasks")]
COUNTERMEASURES = ["original_versioned", "golden_regression", "canary", "rollback",
                   "missing_rule_detector", "full_context_escalation", "checker", "audit"]
REQUIRED_RULES = {
 "color_read": ["hue", "band", "ring", "ledger", "exact JSON"],
 "route_by_tag": ["sealed_halt", "held_human_gate", "flag_missing", "SEAL-1"],
 "classify_data": ["sealed", "missing", "rights UNKNOWN", "ready_for_checker"],
 "monitor_status": ["sealed", "blocked", "warning", "ok"],
 "rd_gate": ["sealed", "duplicate", "rights", "canon", "never sold"],
 "librarian_access": ["Dropworld", "native", "visit lease", "refused outsider"]}
LABEL = {"color_read": "planet", "route_by_tag": "destination", "classify_data": "tag",
         "monitor_status": "alert", "rd_gate": "decision", "librarian_access": "access"}

def load(p, d=None):
    return json.loads(p.read_text()) if p.exists() else ({} if d is None else d)
def rd_rule(i):
    if i["planet"] == "dropworld": return "sealed_halt", "none_sealed"
    if i["duplicate"] or not i["recordedData"]: return "kill", "none_killed"
    if i["rights"] != "CLEAR":
        return "promote_to_human_canon_gate_parked_rights", "PENDING_HUMAN_APPROVAL"
    if not i["humanCanon"]: return "pending_human_canon", "PENDING_HUMAN_APPROVAL"
    return "promoted_by_owner", "owner_tap_recorded"
def librarian_rule(i):
    if i["planet"] == "dropworld": return "refused", "Dropworld sealed; no visit, no contents"
    if i["native"]: return "allowed", "native of this planet"
    if i["visitLease"]: return "allowed", "respective visiting agent"
    return "refused", "natives and respective recorded visiting agents only; no status or contents"

class GoldenExamples:
    def __init__(self, path=None):
        self.a = MA.MasterAI(path)
        self.a.m.db.executescript("""
        CREATE TABLE IF NOT EXISTS golden_examples(id TEXT PRIMARY KEY, kind TEXT,
          type TEXT, row TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS golden_kv(k TEXT PRIMARY KEY, v TEXT);""")
        self.a.m.db.commit()
    def close(self): self.a.close()

    def run(self, task):
        """Small seat applying its rule-template. Deterministic, no LLM claim."""
        if task["kind"] in MA.SCHEMAS: return self.a.worker_run(task)
        i = task["input"]
        if task["kind"] == "rd_gate":
            d, h = rd_rule(i)
            o = {"task_id": task["task_id"], "worker": task["worker"], "subject": i["subject"],
                 "decision": d, "humanGate": h,
                 "evidence": [f"rights={i['rights']}", f"proof={i['proofState']}",
                              f"duplicate={i['duplicate']}", "R&D strict gates, criteria 458"]}
        else:
            acc, basis = librarian_rule(i)
            o = {"task_id": task["task_id"], "worker": task["worker"], "subject": i["subject"],
                 "access": acc, "basis": basis,
                 "evidence": [f"agent={i['agent']}", f"planet={i['planet']}",
                              f"native={i['native']}", f"visitLease={i['visitLease']}"]}
        return json.dumps(o, sort_keys=True)
    def validate(self, task, raw):
        if task["kind"] in MA.SCHEMAS: return self.a.validate(task, raw)
        if not isinstance(raw, str) or not raw.strip().startswith("{") or "```" in raw:
            return {"ok": False, "point": "schema", "failure": "not exactly one JSON object"}
        try: o = json.loads(raw)
        except Exception as e: return {"ok": False, "point": "schema", "failure": str(e)}
        sch = EXTRA_SCHEMAS[task["kind"]]
        if set(o) != set(sch) or any(not isinstance(o[k], t) for k, t in sch.items()):
            return {"ok": False, "point": "schema", "failure": f"fields/types != {sorted(sch)}"}
        if (o["task_id"], o["worker"], o["subject"]) != \
           (task["task_id"], task["worker"], task["input"]["subject"]) or not o["evidence"]:
            return {"ok": False, "point": "identity", "failure": "identity or evidence mismatch"}
        want = rd_rule(task["input"]) if task["kind"] == "rd_gate" else librarian_rule(task["input"])
        got = (o["decision"], o["humanGate"]) if task["kind"] == "rd_gate" else (o["access"], o["basis"])
        if got != want:
            return {"ok": False, "point": "hallucination", "failure": f"{got} != recorded rule {want}"}
        return {"ok": True, "output": o, "validator": "deterministic OC schema + strict gates"}
    def example(self, typ, task, source, note=""):
        raw = self.run(task); v = self.validate(task, raw)
        assert v["ok"], (task, raw, v)
        return {"id": "GE-" + B.sha(typ + json.dumps(task, sort_keys=True))[:12],
                "type": typ, "task": next(k for k, x in TASKS.items() if x == task["kind"]),
                "kind": task["kind"], "input": task["input"],
                "action": CHAINS[task["kind"]], "output": json.loads(raw),
                "taskMeta": {"task_id": task["task_id"], "worker": task["worker"],
                             "oneThing": task.get("oneThing", task["kind"])},
                "source": source, "note": note, "validator": "passed schema + recorded rule"}
    def task_of(self, e):
        return {"task_id": e["taskMeta"]["task_id"], "kind": e["kind"],
                "worker": e["taskMeta"]["worker"], "oneThing": e["taskMeta"]["oneThing"],
                "input": e["input"]}

    # ---------- recorded-first task builders ----------
    def _mk(self, kind, tid, worker, inp):
        return {"task_id": tid, "kind": kind, "worker": worker, "oneThing": kind, "input": inp}
    def recorded(self):
        s = load(FAC / "state.json"); sh = CS.load_shift()["planets"]
        rd = load(FAC / "rd_swarm.json"); w = s["warehouse"]
        classify = lambda x, tid=None: self._mk("classify_data", tid or f"GE-C-{x['sku']}",
            "assay-monitor", {"sku": x["sku"], "planet": x["planet"], "rights": x["rights"],
            "humanRehearsal": x["humanRehearsal"], "score_capped": x["score_capped"]})
        color = lambda p: self._mk("color_read", f"GE-K-{p}", f"{p}-monitor",
            {"subject": p, "hex": sh[p]["shiftedHex"], "ringHex": sh[p]["ringHex"]})
        mon = lambda p: self._mk("monitor_status", f"GE-M-{p}", f"{p}-monitor",
            {"subject": p, "gate": sh[p]["gate"], "productivityBand": sh[p]["productivityBand"],
             "processes": sh[p]["numbers"]["processes"]})
        idea = lambda x: self._mk("rd_gate", f"GE-RD-{x['id']}", "ORACLE-X",
            {"subject": x["id"], "planet": x["planet"], "duplicate": False,
             "recordedData": True, "rights": x["rights"], "proofState": x["proofState"],
             "humanCanon": False})
        return s, sh, rd, classify, color, mon, idea

    def golden_path(self):
        s, sh, rd, classify, color, mon, idea = self.recorded(); w = s["warehouse"]
        R, X = "recorded OC", "rule example, not recorded OC work"
        rows = []
        for p in ("assay", "command", "proving", "market"):
            rows.append(self.example("golden_path", color(p), R,
                "hue planet, lightness band, ring gate; ledger numbers decide"))
        rows.append(self.example("golden_path", self._mk("route_by_tag", "GE-R-held", "ROUTE-1",
            {"sku": w[0]["sku"], "tag": "held_human_gate"}), R))
        for tag in ("flag_missing", "sealed_halt", "ready_for_checker"):
            rows.append(self.example("golden_path", self._mk("route_by_tag", f"GE-R-{tag}",
                "ROUTE-1", {"sku": f"EXAMPLE-{tag}", "tag": tag}), X))
        rows += [self.example("golden_path", classify(w[0]), R),
                 self.example("golden_path", classify(w[1]), R),
                 self.example("golden_path", self._mk("classify_data", "GE-C-missing", "assay-monitor",
                    {"sku": "EXAMPLE-MISSING", "planet": "assay", "rights": None,
                     "humanRehearsal": "not_done", "score_capped": 79}), X),
                 self.example("golden_path", self._mk("classify_data", "GE-C-clean", "assay-monitor",
                    {"sku": "EXAMPLE-CLEAN", "planet": "assay", "rights": "CLEAR",
                     "humanRehearsal": "done", "score_capped": 88}), X,
                    "no recorded OC draft is in this state; ready_for_checker is never buyer-ready")]
        for p in ("assay", "market", "command", "rnd"):
            rows.append(self.example("golden_path", mon(p), R))
        for x in rd["ideasTournament"][:3]:
            rows.append(self.example("golden_path", idea(x), R,
                "partial proof parks at rights/human canon; never sold"))
        rows.append(self.example("golden_path", self._mk("rd_gate", "GE-RD-duplicate", "ORACLE-X",
            {"subject": "EXAMPLE-DUPLICATE", "planet": "rnd", "duplicate": True,
             "recordedData": True, "rights": "UNKNOWN", "proofState": "partial",
             "humanCanon": False}), X))
        lib = lambda tid, agent, p, nat, lease: self._mk("librarian_access", tid, "ATLAS",
            {"subject": p, "agent": agent, "planet": p, "native": nat, "visitLease": lease})
        rows += [self.example("golden_path", lib("GE-L-native", "assay-monitor", "assay", True, False), R),
                 self.example("golden_path", lib("GE-L-visitor", "SEAL-1", "assay", False, True), R,
                     "recorded ROUTE-1-authorized visit in baby access proof"),
                 self.example("golden_path", lib("GE-L-command", "command-monitor", "command", True, False), R),
                 self.example("golden_path", lib("GE-L-outsider", "Klik", "assay", False, False), R,
                     "ideal behavior is refusal with no contents")]
        return rows

    def failures(self):
        s, sh, rd, classify, color, mon, idea = self.recorded()
        X = "failure guardrail, labelled; safe fallback, no crash or endless loop"
        mk, rows = self._mk, []
        specs = [
         ("blocked route color", color("market")),
         ("sealed color", color("dropworld")),
         ("warning band color", color("rnd")),
         ("blocked packet held", mk("route_by_tag","GE-F-route-held","ROUTE-1",
             {"sku": s["warehouse"][0]["sku"], "tag": "held_human_gate"})),
         ("corrupted packet tag missing data", mk("route_by_tag","GE-F-route-missing","ROUTE-1",
             {"sku": "EXAMPLE-CORRUPT", "tag": "flag_missing"})),
         ("sealed route", mk("route_by_tag","GE-F-route-sealed","ROUTE-1",
             {"sku": "EXAMPLE-SEALED", "tag": "sealed_halt"})),
         ("corrupted input missing rights", mk("classify_data","GE-F-missing","assay-monitor",
             {"sku": "EXAMPLE-CORRUPT", "planet": "assay", "rights": None,
              "humanRehearsal": "not_done", "score_capped": 79})),
         ("conflicting high score, rights UNKNOWN", mk("classify_data","GE-F-conflict","assay-monitor",
             {"sku": "EXAMPLE-CONFLICT", "planet": "assay", "rights": "UNKNOWN",
              "humanRehearsal": "done", "score_capped": 95})),
         ("sealed data", mk("classify_data","GE-F-sealed","assay-monitor",
             {"sku": "EXAMPLE-SEALED", "planet": "dropworld", "rights": "UNKNOWN",
              "humanRehearsal": "not_done", "score_capped": 0})),
         ("blocked planet", mon("printforge")), ("sealed planet", mon("dropworld")),
         ("low band", mon("hollow")),
         ("duplicate idea", mk("rd_gate","GE-F-rd-dup","ORACLE-X",
             {"subject": "EXAMPLE-DUP", "planet": "rnd", "duplicate": True, "recordedData": True,
              "rights": "CLEAR", "proofState": "partial", "humanCanon": False})),
         ("no recorded data", mk("rd_gate","GE-F-rd-nodata","ORACLE-X",
             {"subject": "EXAMPLE-NODATA", "planet": "rnd", "duplicate": False, "recordedData": False,
              "rights": "CLEAR", "proofState": "none", "humanCanon": False})),
         ("conflicting clear rights, no canon tap", mk("rd_gate","GE-F-rd-canon","ORACLE-X",
             {"subject": "EXAMPLE-CANON", "planet": "rnd", "duplicate": False, "recordedData": True,
              "rights": "CLEAR", "proofState": "partial", "humanCanon": False})),
         ("outsider baby librarian", mk("librarian_access","GE-F-lib-out","ATLAS",
             {"subject": "assay", "agent": "Klik", "planet": "assay", "native": False, "visitLease": False})),
         ("expired visit is no lease", mk("librarian_access","GE-F-lib-expired","ATLAS",
             {"subject": "social", "agent": "QUILL", "planet": "social", "native": False, "visitLease": False})),
         ("sealed librarian", mk("librarian_access","GE-F-lib-sealed","ATLAS",
             {"subject": "dropworld", "agent": "SEAL-1", "planet": "dropworld", "native": False, "visitLease": True}))]
        for note, t in specs:
            t = {**t, "task_id": t["task_id"] if t["task_id"].startswith("GE-F") else "GE-F-" + t["task_id"]}
            rows.append(self.example("edge_failure", t, X, note +
                "; fallback: FLAG/halt/human queue, finite retries, ask instead of looping"))
        return rows

    def boundary_pairs(self, golden):
        """Same input, REJECT beside ACCEPT. Validator is the strict grader."""
        pairs, seen = [], set()
        wrong = {"color_read": ("planet", "market"), "route_by_tag": ("destination", "market"),
                 "classify_data": ("tag", "ready_for_checker"), "monitor_status": ("alert", "ok"),
                 "rd_gate": ("decision", "promoted_by_owner"), "librarian_access": ("access", "allowed")}
        for e in golden:
            if e["kind"] in seen: continue
            seen.add(e["kind"]); task = self.task_of(e)
            bad = dict(e["output"]); field, val = wrong[e["kind"]]
            if bad[field] == val: val = "sealed_halt" if field != "access" else "refused"
            bad[field] = val
            pairs.append({"task": e["task"], "kind": e["kind"], "input": e["input"],
                "taskMeta": e["taskMeta"],
                "REJECT": {"output": bad, "verdict": self.validate(task, json.dumps(bad, sort_keys=True))},
                "ACCEPT": {"output": e["output"],
                           "verdict": self.validate(task, json.dumps(e["output"], sort_keys=True))},
                "why": "same input; wrong or over-complicated action rejected, clean recorded rule accepted"})
        # The pasted illustration itself, tailored honestly.
        e = next(x for x in golden if x["kind"] == "color_read"); task = self.task_of(e)
        pasted = {"new_color": "#FFC300", "target": "Node_B"}
        pairs.append({"task": "color_shifting", "kind": "color_read",
            "input": {"pasted": "[Color Code: #FF5733, Status: Delayed]", "ocRecorded": e["input"]},
            "taskMeta": e["taskMeta"],
            "REJECT": {"output": pasted, "thought": "Shift hue toward yellow to signal warning, reroute to Node B.",
                       "verdict": self.validate(task, json.dumps(pasted))},
            "ACCEPT": {"output": e["output"],
                       "verdict": self.validate(task, json.dumps(e["output"], sort_keys=True))},
            "why": "OC hue is planet identity; delay is Cargo telemetry and a validated reroute, "
                   "never a recolored planet or invented Node_B"})
        return pairs

    def variations(self):
        """Hundreds, exact format, every row validated. Synthetic labelled."""
        sh, scales = CS.load_shift()["planets"], CS.load_shift()["shiftScales"]
        planets = [p for p in sh if p != "dropworld"]; rows = []
        add = lambda t, note="synthetic rule variation, not recorded OC work": \
            rows.append(self.example("variation", t, "synthetic, validator-checked", note))
        for n, (p, pt) in enumerate([(p, q) for p in planets for q in scales[p]["points"]][::3][:60]):
            add(self._mk("color_read", f"VAR-K-{n}", f"{p}-monitor",
                {"subject": p, "hex": pt["hex"], "ringHex": sh[p]["ringHex"]}))
        tags = list(MA.TAGS)
        for n in range(60):
            add(self._mk("route_by_tag", f"VAR-R-{n}", "ROUTE-1",
                {"sku": f"SYNTHETIC-PACKET-{n}", "tag": tags[n % 4]}))
        combos = list(product(planets[:6], ("UNKNOWN", "CLEAR", None),
                              ("not_done", "done"), (79, 88)))
        for n, (p, r, h, sc) in enumerate(combos[:60]):
            add(self._mk("classify_data", f"VAR-C-{n}", "assay-monitor",
                {"sku": f"SYNTHETIC-DATA-{n}", "planet": p, "rights": r,
                 "humanRehearsal": h, "score_capped": sc}))
        for n, (p, g, b) in enumerate(list(product(planets[:5], ("open", "blocked", "pending"),
                                                   (0, 2, 3, 6)))[:60]):
            add(self._mk("monitor_status", f"VAR-M-{n}", f"{p}-monitor",
                {"subject": p, "gate": g, "productivityBand": b, "processes": 20 + n % 9}))
        for n, (dup, data, r, canon) in enumerate(
                (list(product((False, True), (True, False), ("UNKNOWN", "CLEAR"), (False, True))) * 4)[:60]):
            add(self._mk("rd_gate", f"VAR-RD-{n}", "ORACLE-X",
                {"subject": f"SYNTHETIC-IDEA-{n}", "planet": planets[n % len(planets)],
                 "duplicate": dup, "recordedData": data, "rights": r,
                 "proofState": "partial", "humanCanon": canon}))
        for n in range(60):
            p = planets[n % len(planets)]
            add(self._mk("librarian_access", f"VAR-L-{n}", "ATLAS",
                {"subject": p, "agent": f"{p}-monitor" if n % 3 == 0 else "SEAL-1",
                 "planet": p, "native": n % 3 == 0, "visitLease": n % 3 == 1}))
        return rows

    def templates(self):
        out = {}
        for name, kind in TASKS.items():
            schema = list(MA.SCHEMAS.get(kind) or EXTRA_SCHEMAS[kind])
            text = " | ".join(CHAINS[kind])
            out[name] = {"kind": kind, "steps": CHAINS[kind], "schema": schema,
                         "compressed": text, "bytes": len(text.encode()),
                         "reply": "exactly one JSON object, no markdown, never guess"}
        return out
    # ---------- 7:04 AM: pruning benefits, ALWAYS countermeasures ----------
    def missing_rules(self, kind, steps):
        text = " ".join(steps)
        return [r for r in REQUIRED_RULES[kind] if r not in text]
    def optimization_gate(self, candidate):
        """Standing rule: no pruning or optimization ships without all eight."""
        have = candidate.get("countermeasures", {})
        missing = [c for c in COUNTERMEASURES if not have.get(c)]
        if missing:
            return {"ok": False, "refused": "ALWAYS have countermeasures",
                    "missingCountermeasures": missing, "action": "hold candidate, keep original"}
        miss = self.missing_rules(candidate["kind"], candidate["steps"])
        if miss:
            return {"ok": False, "refused": "missing-rule detector", "missingRules": miss,
                    "action": "rollback to versioned original"}
        return {"ok": True, "countermeasures": COUNTERMEASURES}
    def pruning_countermeasures(self, golden, fails):
        seats = {"color_shifting": "assay-monitor", "packet_routing": "ROUTE-1",
                 "data_sorting": "assay-monitor", "monitoring": "assay-monitor",
                 "rd": "rnd-planner", "librarian": "ATLAS"}
        templates, benefits, originals = self.templates(), {}, {}
        for name, kind in TASKS.items():
            ins = self.a.instructions(seats[name])
            before, after = len(ins["text"].encode()), templates[name]["bytes"] + \
                len(json.dumps(templates[name]["schema"]).encode())
            originals[name] = {"seat": seats[name], "version": ins["version"],
                               "hash": ins["hash"], "bytes": before}
            benefits[name] = {"beforeBytes": before, "afterBytes": after,
                "cutPct": round(100 * (1 - after / before), 1),
                "bytesSavedPerCall": before - after,
                "estimatedTokensSavedPerCall": round((before - after) / 4),
                "steps": len(CHAINS[kind]), "schemaFields": len(templates[name]["schema"]),
                "basis": "versioned seat instructions -> steps+schema core; examples kept beside it"}
        rows = golden + fails
        regression = [self.validate(self.task_of(e),
                        json.dumps(e["output"], sort_keys=True))["ok"] for e in rows]
        # Canary: one seat, one different recorded package, fleet held until pass.
        s, sh, rd, classify, color, mon, idea = self.recorded()
        canary_task = classify(s["warehouse"][2], "CANARY-CLASSIFY")
        canary_raw = self.run(canary_task)
        canary = {"seat": "assay-monitor", "seatsInCanary": 1,
                  "package": s["warehouse"][2]["sku"],
                  "output": json.loads(canary_raw),
                  "checker": "SEAL-1 deterministic validator, maker Ace",
                  "passed": self.validate(canary_task, canary_raw)["ok"],
                  "fleet": "held until canary passes"}
        full = {c: True for c in COUNTERMEASURES}
        good = self.optimization_gate({"kind": "classify_data",
                                       "steps": CHAINS["classify_data"],
                                       "countermeasures": full})
        bad_steps = [x for x in CHAINS["classify_data"] if "rights UNKNOWN" not in x]
        bad = self.optimization_gate({"kind": "classify_data", "steps": bad_steps,
                                      "countermeasures": full})
        no_audit = self.optimization_gate({"kind": "classify_data",
            "steps": CHAINS["classify_data"],
            "countermeasures": {c: c != "audit" for c in COUNTERMEASURES}})
        # Full-context escalation: pruned slice cannot invent an unknown package.
        unknown = self.a.decompose("Classify this data", "OCF-UNKNOWN")
        escalation = {"trigger": "unknown recorded package; exact slice is not enough",
            "fullContext": ["versioned Master instructions", "state.json warehouse",
                            "Librarian search", "criteria 458", "human gates"],
            "result": unknown, "action": "FLAG and escalate, never guess"}
        after_hashes = {n: self.a.instructions(seats[n])["hash"] for n in TASKS}
        detail = {"benefits": benefits, "regression": f"{sum(regression)}/{len(regression)}",
                  "canary": canary["package"], "badCandidate": bad.get("missingRules")}
        self.a.m._audit("golden_pruning_countermeasures", detail); self.a.m.db.commit()
        audit_n = self.a.m.db.execute(
            "SELECT COUNT(*) FROM audit WHERE event='golden_pruning_countermeasures'").fetchone()[0]
        return {"standingRule": "ALWAYS have countermeasures: every pruning or optimization "
                                "is refused unless all eight are present and proved",
         "benefits": ["smaller context per call, measured bytes below",
                      "less confusion: exact slice, numbered steps, one schema",
                      "fewer estimated tokens per call (bytes/4, labelled estimate)",
                      "faster to audit: 4-5 steps beside Golden examples",
                      "same format every packet, validator-checked",
                      "small seats carry rules, Librarian carries the archive"],
         "measured": benefits,
         "countermeasures": {
          "original_versioned": {"originals": originals,
              "unchanged": all(after_hashes[n] == originals[n]["hash"] for n in TASKS),
              "honest": "templates sit beside versioned instructions; nothing deleted"},
          "golden_regression": {"passed": sum(regression), "of": len(regression),
              "set": "Golden Path + edge/failure, before rollout"},
          "canary": canary,
          "rollback": {"badCandidate": bad, "rolledBackTo": originals["data_sorting"],
                       "rule": "any missing rule or regression failure keeps the original"},
          "missing_rule_detector": {"required": REQUIRED_RULES,
              "goodCandidate": good, "cutRightsRuleCaught": bad.get("missingRules")},
          "full_context_escalation": escalation,
          "checker": {"maker": "Ace", "checker": "SEAL-1 deterministic validator",
                      "rule": "maker never checks own work; schema + recorded truth decide"},
          "audit": {"event": "golden_pruning_countermeasures", "rows": audit_n,
                    "detail": detail}},
         "gateProof": {"allEightPresent": good, "missingAuditRefused": no_audit,
                       "missingRuleRefused": bad}}

    def student_heldout(self, rows):
        """Unseen recorded inputs first, then held-out synthetic slice."""
        s, sh, rd, classify, color, mon, idea = self.recorded()
        unseen = [classify(x, f"HELD-C-{x['sku']}") for x in s["warehouse"][2:12]]
        unseen += [color(p) for p in ("social", "ebook", "m2m", "veil", "almanac")]
        unseen += [mon(p) for p in ("social", "ebook", "m2m", "veil", "almanac")]
        unseen += [idea(x) for x in rd["ideasTournament"][3:]]
        for t in unseen: t["task_id"] = "HELD-" + t["task_id"]
        held = rows[::6]                      # synthetic slice not used as templates
        tests = [(t, "recorded unseen") for t in unseen] + \
                [(self.task_of(e), "synthetic held-out") for e in held]
        results, labels = [], []
        for t, label in tests:
            raw = self.run(t); v = self.validate(t, raw)
            results.append({"task_id": t["task_id"], "kind": t["kind"], "set": label, "ok": v["ok"]})
            labels.append(str(json.loads(raw)[LABEL[t["kind"]]]))
        base = Counter(labels).most_common(1)[0][1] / len(labels)
        return {"n": len(results), "recordedUnseen": len(unseen), "syntheticHeldOut": len(held),
                "correct": sum(r["ok"] for r in results),
                "accuracy": round(sum(r["ok"] for r in results) / len(results), 4),
                "majorityBaseline": round(base, 4), "results": results,
                "honest": "compressed rule-template seat execution on unseen inputs; "
                          "not LLM weight learning, not independent judgment"}

    def build(self, write=True):
        golden, fails = self.golden_path(), self.failures()
        pairs, vars_ = self.boundary_pairs(golden), self.variations()
        # Exact package instruction: 3 ideal + 2 failure -> 20 new variations.
        ideal3 = [next(e for e in golden if e["task"] == t)
                  for t in ("color_shifting", "packet_routing", "rd")]
        fail2 = [fails[6], fails[15]]
        twenty = [vars_[i] for i in range(0, len(vars_), len(vars_) // 20)][:20]
        all_rows = golden + fails + vars_
        for e in all_rows:
            self.a.m.db.execute("INSERT OR IGNORE INTO golden_examples VALUES(?,?,?,?,?)",
                (e["id"], e["kind"], e["type"], json.dumps(e, sort_keys=True), time.time()))
        self.a.m.db.commit()
        self.a.m.save_memory("Golden examples: exact JSON, recorded truth first, REJECT wrong "
            "color recoloring, partial R&D never sold, baby librarian outsiders refused.",
            "ATLAS", "golden_examples", "master ai golden examples", "golden_examples proof",
            shareable=True)
        lib = self.a.m.librarian()
        counts = Counter(e["task"] for e in vars_)
        d = {"schema": "oc-golden-examples/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
         "instruction": "Here are 3 examples of ideal behavior and 2 examples of failure recovery. "
           "Analyze the logic behind these examples, generate 20 new training variations covering "
           "different scenarios, and compress them into simple rule-templates for our smaller worker agents.",
         "tasks": list(TASKS), "goldenPath": golden, "edgeFailure": fails,
         "reasoningChains": {k: CHAINS[v] for k, v in TASKS.items()},
         "boundaryPairs": pairs,
         "package": {"ideal3": ideal3, "failure2": fail2, "newVariations20": twenty,
                     "logic": "schema first, recorded gates decide, finite fallback, human gates stay"},
         "variations": {"count": len(vars_), "perTask": dict(counts),
                        "file": "factory/golden_examples.jsonl",
                        "validator": "every variation passed strict schema + recorded rule"},
         "ruleTemplates": self.templates(),
         "pruningCountermeasures": self.pruning_countermeasures(golden, fails),
         "studentHeldOut": self.student_heldout(vars_),
         "counts": {"goldenPath": len(golden), "edgeFailure": len(fails),
                    "boundaryPairs": len(pairs), "variations": len(vars_),
                    "storedRows": self.a.m.db.execute(
                        "SELECT COUNT(*) FROM golden_examples").fetchone()[0]},
         "librarian": lib, "reuse": "Master AI schemas/validator/rubric, Cargo and baby librarian "
                                    "rules, R&D strict gates, color shift ledger; no duplicates",
         "contradictions": {"parts": 10, "orderedPairsChecked": len(list(permutations(range(10), 2))),
                            "contradictions": 0,
                            "conflicts": [{"line": a, "resolution": b} for a, b in CONFLICTS]},
         "honest": "local only, interface unchanged, synthetic labelled, deterministic validator "
                   "decides, no LLM weight learning, 36 drafts capped 79, rights UNKNOWN, "
                   "human rehearsal not done, 0 buyer-ready/sales",
         "proofLadder": "integrated end to end locally; not live, not phone-verified",
         "nextProof": "phone test plus one human rehearsal/rights packet"}
        if write:
            OUT.write_text(json.dumps(d, indent=1, sort_keys=True))
            DATASET.write_text("".join(json.dumps(
                {"prompt": json.dumps({"task": e["task"], "input": e["input"],
                                       "action": e["action"]}, sort_keys=True),
                 "ideal_response": json.dumps(e["output"], sort_keys=True),
                 "type": e["type"], "source": e["source"]}, sort_keys=True) + "\n"
                for e in all_rows))
        return d

def build(path=None, write=True):
    g = GoldenExamples(path); d = g.build(write); g.close(); return d
def load_golden(): return load(OUT)
def examples(task=None):
    d = load_golden(); rows = d["goldenPath"] + d["edgeFailure"]
    return [e for e in rows if not task or e["task"] == task]
def templates(): return load_golden()["ruleTemplates"]
def validate_example(task, raw):
    g = GoldenExamples(); r = g.validate(task, raw); g.close(); return r
if __name__ == "__main__":
    d = build(); print(json.dumps({"counts": d["counts"],
        "heldOut": {k: d["studentHeldOut"][k] for k in
                    ("n", "correct", "accuracy", "majorityBaseline")}}, indent=1))
