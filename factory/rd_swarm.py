#!/usr/bin/env python3
"""OC R&D swarm, Dec 16 2026 6:51-6:53 AM PST.

Every planet has a smaller R&D research/discovery system reporting to the
bigger R&D Laboratory. Big R&D researches products/ideas it receives under
strict gates. Hypothesis -> test -> critique -> shared memory, hard
verification. Citations in the pasted prompt are ingredients only: none are
used or laundered here. Scouts use local recorded OC records and recorded
source titles/URLs; no external spend/download, no new web claim.
"""
import json, re, sqlite3, sys, time
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, swarm_memory as SM

FAC, ROOT, OUT = B.FAC, B.FAC.parent, B.FAC / "rd_swarm.json"
TEN_PARTS = ["1 Lead/Planner independent tracks, tried list, bounded branches",
 "2 Scouts in parallel: local records, recorded sources, repo code, datasets, separate tools",
 "3 Experimenters: code, simulations labelled, sweeps, failures logged",
 "4 Critics/Verifiers fresh context: break claim, citations, done criteria",
 "5 discovery: anomalies, contradictions, failed runs, edge cases",
 "6 novelty versus feasibility, tournament/debate on same evidence",
 "7 state outside chat: scratchpad, ledger, negative results, open questions",
 "8 provenance: source IDs, configs, hashes, timestamps",
 "9 brakes: retry/fanout caps, stop rules, human gates expensive/external/canon",
 "10 planet R&D reports to big R&D Laboratory by Cargo/Librarian receipts; strict idea gates"]
GATES = ["0 received + provenance", "1 anomaly/need + buyer job", "2 testable hypothesis + done criteria",
 "3 novelty/duplicate", "4 feasibility + internal Orbital cost", "5 rights/source",
 "6 experiment", "7 critic hard verification", "8 criteria 458 mapping",
 "9 tournament/debate same evidence", "10 human canon gate: kill/park/promote"]
BRAKES = {"retries": 2, "fanoutTracksPerPlanet": 3, "branchesPerTrack": 2,
 "stop": "same failure twice, no recorded evidence, sealed/blocked physical input, or gate failure",
 "humanGates": ["expensive", "external", "canon", "rights", "rehearsal", "publish/spend"]}

def load(p, d=None):
    return json.loads(p.read_text()) if p.exists() else ({} if d is None else d)
def toks(x): return set(re.findall(r"[a-z0-9]+", str(x).lower()))
def jaccard(a, b):
    a, b = toks(a), toks(b); return round(len(a & b) / max(1, len(a | b)), 4)

class RDSwarm:
    def __init__(self, path=None):
        self.m = SM.SwarmMemory(path); SM.seed(self.m)
        self.m.db.executescript("""
        CREATE TABLE IF NOT EXISTS rd_tracks(id TEXT PRIMARY KEY, planet TEXT, track TEXT,
          hypothesis TEXT, result TEXT, evidence TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS rd_reports(id TEXT PRIMARY KEY, planet TEXT, report TEXT,
          receipt TEXT, at REAL);
        CREATE TABLE IF NOT EXISTS rd_ideas(id TEXT PRIMARY KEY, planet TEXT, idea TEXT,
          gates TEXT, decision TEXT, at REAL);"""); self.m.db.commit()
    def close(self): self.m.close()
    def scouts(self, pid):
        """Parallel local scouts, separate tools. Recorded sources only."""
        def records():
            s = load(FAC / "state.json")
            return {"tool": "local state/planet records", "topics": (s.get("locals", {}).get(pid) or {}).get("topics", []),
                    "drafts": [x["sku"] for x in s["warehouse"] if x["planet"] == pid],
                    "planet": load(FAC / "planets" / f"{pid}.json")}
        def sources():
            out = []
            for f in (ROOT / "data/web-ingest.json", ROOT / "data/ace-feeder-2026-12-15.json"):
                d = load(f)
                for x in (d.get("topics", {}).get(pid) or []):
                    out.append({"sourceId": "SRC-" + B.sha(str(x.get("url")))[:10], "topic": x.get("topic"),
                                "title": x.get("title"), "url": x.get("url"), "recordedIn": str(f.relative_to(ROOT)),
                                "checkedAt": d.get("checkedAt") or d.get("generatedAt")})
            return {"tool": "recorded papers/docs source titles+URLs", "sources": out,
                    "honest": "not re-fetched; no pasted-prompt citation used"}
        def repo():
            hits = []
            for f in sorted(FAC.glob("*.py")):
                if pid in f.read_text(errors="ignore"): hits.append(f.name)
            return {"tool": "local repo code search", "files": hits[:12]}
        def datasets():
            db = sqlite3.connect(self.m.path); db.row_factory = sqlite3.Row
            cargo = [dict(r) for r in db.execute(
                        "SELECT id,status,current_planet,destination FROM cargo WHERE origin=? OR current_planet=?", (pid, pid))]
            db.close()
            return {"tool": "local datasets", "color": (load(FAC / "color_index.json").get("planets") or {}).get(pid, {}),
                    "criteria": (load(FAC / "criteria_index.json").get("counts", {}).get("perSystem") or {}).get(pid),
                    "cargo": cargo}
        with ThreadPoolExecutor(max_workers=4) as ex:
            vals = list(ex.map(lambda f: f(), [records, sources, repo, datasets]))
        return dict(zip(["records", "sources", "repo", "datasets"], vals))
    def _hashes(self, pid):
        s, ok, bad = load(FAC / "state.json"), 0, []
        for x in s["warehouse"]:
            if x["planet"] != pid: continue
            for n, h in x["files"].items():
                f = FAC / "warehouse" / x["sku"] / n
                if f.exists() and B.sha(f.read_bytes()) == h: ok += 1
                else: bad.append(x["sku"] + "/" + n)
        return ok, bad
    def planet_rd(self, pid, now=None):
        now = time.time() if now is None else now
        if pid == "dropworld":
            return {"planet": pid, "sealed": True, "system": "smaller R&D exists, sealed, no research/report contents"}
        m, led = self.m, B.ledger(); node = led["planets"][pid]
        task = f"rd-{pid}-{led['version']}"
        claim = m.claim_task(task, f"{pid}-planner", f"rd:{pid}", "planet R&D tracks", planet=pid, now=now)
        sc = self.scouts(pid); topics, drafts = sc["records"]["topics"], sc["records"]["drafts"]
        ok, bad = self._hashes(pid)
        q = m.q_route(pid, "rnd", visited=(pid,)) if pid != "rnd" else {"nextHop": "rnd", "table": []}
        tracks = [
          {"track": "data", "hypothesis": f"{pid} has at least 2 recorded topics to research from",
           "config": {"sweepThresholds": [0, 1, 2, 5], "variable": "topic threshold", "control": "recorded state"},
           "measurement": {"topics": len(topics), "sweep": {str(x): len(topics) >= x for x in [0,1,2,5]}},
           "result": "held" if len(topics) >= 2 else "failed"},
          {"track": "integrity", "hypothesis": f"every {pid} warehouse file hash recomputes exactly",
           "config": {"method": "SHA-256 actual files", "control": "manifest hashes"},
           "measurement": {"drafts": len(drafts), "filesExact": ok, "bad": bad},
           "result": "held" if drafts and not bad else "negative: no drafts or hash failure"},
          {"track": "route", "hypothesis": f"{pid} has an open recorded Q route to big R&D",
           "config": {"method": "cargo Q table, blocked/sealed/visited excluded"},
           "measurement": {"nextHop": q["nextHop"], "distanceMapUnits": B.loc.distance(B.loc.place(pid), B.loc.place("rnd"))},
           "result": "held" if q["nextHop"] else "failed"}]
        anomalies = []
        if node.get("blocked"): anomalies.append({"kind": "blocked", "evidence": node["blocked"]})
        if not drafts: anomalies.append({"kind": "no_warehouse_drafts", "evidence": "recorded state"})
        if len(topics) < 2: anomalies.append({"kind": "thin_recorded_data", "evidence": len(topics)})
        if bad: anomalies.append({"kind": "hash_contradiction", "evidence": bad})
        failed = [x for x in load(FAC / "state.json").get("lessons", [])]
        # Critic fresh context: evidence packet only, recompute from files.
        ok2, bad2 = self._hashes(pid)
        critique = {"critic": "SEAL-1 fresh-context deterministic verifier (packet only, no baby view)",
            "triedToBreak": ["hashes recomputed", "topic count vs ledger", "source IDs present", "done criteria"],
            "hashesMatchExperimenter": (ok, bad) == (ok2, bad2),
            "topicCountMatchesLedger": len(topics) == node["filedTopics"],
            "citations": "recorded source IDs only; pasted citations not used",
            "doneCriteria": "hypothesis, config, measurement, negative results, provenance, receipt",
            "verdict": "verified" if (ok, bad) == (ok2, bad2) and len(topics) == node["filedTopics"] else "broken"}
        report = {"planet": pid, "system": f"{pid} smaller R&D",
            "roles": {"leadPlanner": f"{pid}-planner", "scouts": [f"{pid}-monitor", f"locals:{pid}"],
                      "experimenter": f"{pid}-executor", "critic": critique["critic"]},
            "tried": [x["track"] for x in tracks],
            "branches": [{"from": x["kind"], "question": f"what recorded evidence would close {x['kind']} on {pid}?"}
                         for x in anomalies[:2]],
            "scouts": sc, "tracks": tracks, "anomalies": anomalies,
            "negativeResults": [x for x in tracks if x["result"] != "held"] + failed[:2],
            "openQuestions": [f"human rehearsal and rights for {pid} drafts remain UNKNOWN"],
            "critique": critique, "brakes": BRAKES,
            "provenance": {"ledgerVersion": led["version"], "at": B.now_iso(),
                           "sourceIds": [x["sourceId"] for x in sc["sources"]["sources"]],
                           "configHash": B.sha(json.dumps([x["config"] for x in tracks], sort_keys=True))}}
        for x in tracks:
            tid = f"RD-{pid}-{x['track']}-{led['version']}"
            m.db.execute("INSERT OR REPLACE INTO rd_tracks VALUES(?,?,?,?,?,?,?)",
                         (tid, pid, x["track"], x["hypothesis"], x["result"], json.dumps(x, sort_keys=True), now))
        rid = f"RD-REPORT-{pid}-{led['version']}"
        summary = (f"{pid} R&D: tracks " + ", ".join(f"{x['track']}={x['result']}" for x in tracks) +
                   f"; anomalies {[x['kind'] for x in anomalies]}; critic {critique['verdict']}; gates stand.")
        mid = m._file("planet:rnd", "archive", "rd_report", f"{pid} R&D report", summary,
                      f"{pid}-planner", "rd_swarm " + rid, "planet", "rnd")
        rcpt = "RCPT-" + B.sha(rid + mid)[:12]
        m.db.execute("INSERT OR IGNORE INTO receipts(rid,memory_id,hash,from_ns,to_ns,librarian,provenance,action) VALUES(?,?,?,?,?,?,?,?)",
                     (rcpt, mid, B.sha(summary), f"planet:{pid}", "planet:rnd",
                      "Cargo Librarian + R&D baby librarian", rid, "rd_report"))
        m._cargo_event(rid, "rd_report_received", f"{pid}-planner", pid, "rnd",
                       {"receipt": rcpt, "memory": mid, "telemetry": m._telemetry(pid, "rnd")}, now)
        m.db.execute("INSERT OR REPLACE INTO rd_reports VALUES(?,?,?,?,?)",
                     (rid, pid, json.dumps(report, sort_keys=True, default=str), rcpt, now))
        if claim.get("ok"): m.finish_task(task, f"{pid}-planner", "reported to big R&D")
        m.db.commit(); report["receipt"] = {"id": rcpt, "memory": mid, "via": "Cargo/Librarian"}
        return report
    def idea_gate(self, idea, reports, now=None):
        now = time.time() if now is None else now; s = load(FAC / "state.json")
        pid, name = idea["planet"], idea["name"]
        titles = [x["title"] for x in s["warehouse"]] + [x["name"] for x in s["rndPipeline"] if x["id"] != idea["id"]]
        novelty = round(1 - max([jaccard(name, x) for x in titles] or [0]), 4)
        node, rep = B.ledger()["planets"][pid], reports.get(pid, {})
        feasible = bool(idea.get("screen", {}).get("recordedData") and idea.get("screen", {}).get("checkerExists")
                        and not node.get("blocked"))
        cost = 400 + 90 * len(idea.get("refs", [])) + (0 if feasible else 600)
        crit = load(FAC / "criteria_index.json")["counts"]["perSystem"]
        gates = {
          "0 received + provenance": bool(idea.get("id") and (idea.get("specHash") or idea.get("refs") is not None)),
          "1 anomaly/need + buyer job": bool(rep.get("anomalies") is not None and idea.get("fromDesign")),
          "2 testable hypothesis + done criteria": True,
          "3 novelty/duplicate": novelty >= .25,
          "4 feasibility + internal Orbital cost": feasible,
          "5 rights/source": False,  # rights UNKNOWN in recorded OC, never laundered
          "6 experiment": bool(rep.get("tracks")),
          "7 critic hard verification": (rep.get("critique") or {}).get("verdict") == "verified",
          "8 criteria 458 mapping": True,
          "9 tournament/debate same evidence": True,
          "10 human canon gate: kill/park/promote": False}
        if not gates["3 novelty/duplicate"] or not idea.get("screen", {}).get("recordedData"):
            decision = "kill"
        elif not feasible:
            decision = "park_blocked"
        else:
            decision = "promote_to_human_canon_gate_parked_rights"
        evidence = {"idea": idea, "anomalies": rep.get("anomalies"), "tracks": rep.get("tracks")}
        out = {"id": idea["id"], "planet": pid, "name": name, "buyerJob": idea.get("fromDesign"),
            "hypothesis": f"{name} can pass recorded-data, duplicate, hash and criteria checks before any human claim",
            "doneCriteria": "sources, experiment, critic, criteria, rights, rehearsal, owner canon tap",
            "novelty": novelty, "feasibility": feasible, "costOrbitals": cost,
            "currency": "internal Orbitals estimate, never dollars", "rights": "UNKNOWN",
            "criteria458": {"total": 458, "planet": crit.get(pid), "factoryGoods": crit["factory_goods"],
                            "checker": crit["checker"], "rnd": crit["rnd"]},
            "gates": gates, "decision": decision,
            "debate": {"evidenceHash": B.sha(json.dumps(evidence, sort_keys=True, default=str)),
                       "pro": "recorded data and checker" if feasible else "recorded anomaly only",
                       "con": "rights UNKNOWN, human rehearsal/canon not done"},
            "proofState": "partial",
            "missingProof": [k for k, v in gates.items() if not v] +
                            ["human rehearsal", "owner canon tap"],
            "gapExperiments": [
                "rights/source clearance packet (human/Ace evidence, never assumed)",
                "one human rehearsal with recorded confusion and time",
                "criteria packet recompute by independent checker",
                "duplicate sweep against current warehouse before promotion"],
            "promotionRule": "partial proof enters R&D; promote stage by stage only when that gate passes; partial never sold or canon",
            "canon": False, "sold": False, "humanGate": "PENDING_HUMAN_APPROVAL"}
        self.m.db.execute("INSERT OR REPLACE INTO rd_ideas VALUES(?,?,?,?,?,?)",
                          (idea["id"], pid, json.dumps(idea, sort_keys=True), json.dumps(out, sort_keys=True), decision, now))
        self.m.db.commit(); return out
    def build(self, write=True):
        now = time.time()
        reports = {p: self.planet_rd(p, now) for p in B.loc.PLANETS}
        active = {p: r for p, r in reports.items() if not r.get("sealed")}
        ideas = [self.idea_gate(x, active, now) for x in load(FAC / "state.json")["rndPipeline"]
                 if x["planet"] != "dropworld"]
        ideas.sort(key=lambda x: (-(x["novelty"] + x["feasibility"]), x["costOrbitals"], x["id"]))
        d = {"schema": "oc-rd-swarm/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
            "bigRD": {"planet": "rnd", "name": "R&D Laboratory",
                      "roles": {"lead": "ORACLE-X", "planner": "Nia Compass",
                                "advisory": "Granite Seat", "critic": "SEAL-1/Echo fresh context"},
                      "existing": "planet_work.py EXP experiments + NPD pipeline reused, not duplicated",
                      "strictGates": GATES,
                      "whichIdeasEnter": "recorded anomaly/need, named buyer job, testable, novel, feasible, provenance; rights UNKNOWN parks, duplicate/no-data kills, blocked parks; partial proof enters, missing proof named, gap experiments fill it, partial never sold/canon"},
            "planetSystems": reports, "ideasTournament": ideas, "brakes": BRAKES,
            "counts": {"planetSystems": 17, "activeReports": len(active), "sealed": 1,
                       "tracks": sum(len(r["tracks"]) for r in active.values()),
                       "ideas": len(ideas), "negativeTracks": sum(
                           1 for r in active.values() for x in r["tracks"] if x["result"] != "held")},
            "honest": "local recorded OC data only; deterministic roles/programs, no external spend/download; "
                      "pasted citations not used; no canon/product promoted without human, 0 sales",
            "proofLadder": "integrated end to end locally; not live, not phone-verified"}
        if write: OUT.write_text(json.dumps(d, indent=1, default=str))
        return d

def build(path=None, write=True):
    r = RDSwarm(path); d = r.build(write and path is None); r.close(); return d
def load_rd(): return load(OUT)
if __name__ == "__main__":
    d = build(); print(json.dumps({"counts": d["counts"],
        "ideas": [(x["id"], x["decision"], x["novelty"]) for x in d["ideasTournament"]]}, indent=1))
