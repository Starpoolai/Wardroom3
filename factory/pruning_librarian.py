#!/usr/bin/env python3
"""OC Pruning Librarian, Dec 16 2026 7:07-7:08 AM PST.

User: "Create a librarian system for that too index and filing system",
confirmed: the librarian is for PRUNING. Center: originals, pruned cheat
sheets, what was cut and why, the eight always-countermeasures, golden
proof, rollback retrieval. Golden examples and the rest of teaching are
linked around that center, never a second loose archive.

Only long instruction words were pruned. No planet, agent, memory,
product or recorded truth is cut; every original stays versioned here.
Central HQ internal + shared general teaching + species brains + baby
planet copies under the 6:45 AM rule (natives and respective recorded
visiting agents only). Same SQLite central brain, same interface.
"""
import json, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B
import swarm_memory as SM
import master_ai as MA

FAC, OUT = B.FAC, B.FAC / "pruning_librarian.json"
CENTRAL, SHARED = "hq-pruning-central", "oc-teaching-shared"
TEN_PARTS = ["1 Pruning Librarian center: originals before any cheat sheet",
 "2 pruned cheat sheets with schema, steps, measured bytes",
 "3 exact cut ledger: what segments left the per-call slice and why",
 "4 eight always-countermeasures filed with every pruning bundle",
 "5 golden proof linked: path, failures, reasoning, boundary, variations",
 "6 rollback retrieval by id or hash, hash re-verified",
 "7 teaching linked: micro-lessons, templates, skill packs, datasets",
 "8 index: task, species, planet, seat, color, version, hash, provenance",
 "9 HQ central, shared general, species brains, baby planet access rule",
 "10 dedupe, receipts, meaning/color/task search, real retrieve-and-use proof"]
SEATS = {"color_shifting": "assay-monitor", "packet_routing": "ROUTE-1",
 "data_sorting": "assay-monitor", "monitoring": "assay-monitor",
 "rd": "rnd-planner", "librarian": "ATLAS"}
DATASETS = ["golden_examples.jsonl", "master_ai_corrected.jsonl",
 "teacher_synthetic.jsonl", "teacher_preference_pairs.jsonl",
 "training_synthetic.jsonl", "color_math_lessons.jsonl"]

def load(n): return json.loads((FAC / n).read_text())
def canon(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def planet_in(x, seat=None):
    if seat and SM.planet_of(seat): return SM.planet_of(seat)
    if isinstance(x, dict):
        for k in ("planet", "subject"):
            if x.get(k) in B.loc.PLANETS: return x[k]
        for k in ("input", "output"):
            y = x.get(k)
            if isinstance(y, dict):
                for j in ("planet", "subject"):
                    if y.get(j) in B.loc.PLANETS: return y[j]
    return None
def colors_in(x): return sorted(set(re.findall(r"#[0-9a-fA-F]{6}", canon(x))))
def cut_segments(text):
    """Exact segments removed from the per-call slice, categorized honestly.
    The cheat sheet is a rewritten micro-rule, so no original segment is
    claimed retained verbatim; required task rules are checked separately."""
    parts = [p.strip() for p in re.split(r"(?<=[.;])\s+", text) if p.strip()]
    def why(p):
        l = p.lower()
        if "rubric" in l or "confidence" in l: return "grading/confidence carried by Master validator and rubric, not the micro-task slice"
        if "tie-break" in l: return "system tie-break carried by judgment template; full-context escalation retrieves it"
        if "never:" in l or "human gate" in l: return "guardrails enforced by validator/gates and golden failures; original kept for escalation"
        if "json" in l or "output" in l: return "replaced by the exact task schema beside the cheat sheet"
        if "facts" in l or "retrieval" in l or "memory" in l: return "archive/Librarian carries facts; seat carries only exact slice"
        if "lesson" in l or "rule:" in l: return "micro-lesson filed and linked separately"
        return "identity/context not needed to execute this one deterministic micro-task"
    return [{"segment": p, "bytes": len(p.encode()), "why": why(p)} for p in parts]

class PruningLibrarian:
    def __init__(self, path=None):
        self.m = SM.SwarmMemory(path); self.db = self.m.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS pruning_records(id TEXT PRIMARY KEY, kind TEXT,
          tasks TEXT, seat TEXT, species TEXT, planet TEXT, colors TEXT,
          version TEXT, source TEXT, provenance TEXT, content TEXT,
          hash TEXT UNIQUE, embedding TEXT);
        CREATE TABLE IF NOT EXISTS pruning_filings(namespace TEXT, record TEXT,
          planet TEXT, PRIMARY KEY(namespace,record));
        CREATE TABLE IF NOT EXISTS pruning_receipts(rid TEXT PRIMARY KEY,
          record TEXT, hash TEXT, namespace TEXT, action TEXT, provenance TEXT);
        CREATE TABLE IF NOT EXISTS pruning_links(a TEXT, rel TEXT, b TEXT,
          PRIMARY KEY(a,rel,b));"""); self.db.commit()
    def close(self): self.m.close()
    def file(self, kind, content, task=None, seat=None, planet=None, version=None,
             source="", general=False, species=None):
        body = canon(content); h = B.sha(body); rid = "PRUNE-" + h[:14]
        planet = None if general else (planet or planet_in(content, seat))
        species = species or (SM.species_of(seat) if seat else None)
        old = self.db.execute("SELECT * FROM pruning_records WHERE hash=?", (h,)).fetchone()
        if old:
            tasks = sorted(set(json.loads(old["tasks"]) + ([task] if task else [])))
            prov = json.loads(old["provenance"])
            if source and source not in prov: prov.append(source)
            self.db.execute("UPDATE pruning_records SET tasks=?,provenance=? WHERE id=?",
                            (json.dumps(tasks), json.dumps(prov), old["id"])); rid = old["id"]
            planet, species = old["planet"], old["species"]
        else:
            self.db.execute("INSERT INTO pruning_records VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",
              (rid, kind, json.dumps([task] if task else []), seat, species, planet,
               json.dumps(colors_in(content)), str(version or ""), source,
               json.dumps([source] if source else []), body, h,
               json.dumps(SM.embed(kind + " " + str(task) + " " + body[:4000]))))
        spaces = [CENTRAL] + ([SHARED] if not planet else [])
        if species: spaces.append("species:" + species)
        if planet and planet != "dropworld": spaces.append("planet:" + planet)
        for ns in spaces:
            self.db.execute("INSERT OR IGNORE INTO pruning_filings VALUES(?,?,?)", (ns, rid, planet))
            self.db.execute("INSERT OR IGNORE INTO pruning_receipts VALUES(?,?,?,?,?,?)",
              ("PRCPT-" + B.sha(rid + ns)[:14], rid, h, ns,
               "deduped" if old else "filed", source))
        return rid
    def link(self, a, rel, b):
        self.db.execute("INSERT OR IGNORE INTO pruning_links VALUES(?,?,?)", (a, rel, b))
    def _allowed(self, agent, now=None):
        sid = SM.species_of(agent)
        if sid is None: return None, [], []
        planets = self.m.accessible_planets(agent, now)
        spaces = [SHARED, "species:" + sid] + ["planet:" + p for p in planets]
        if sid == "hq": spaces.append(CENTRAL)
        return sid, spaces, planets
    def _visible_rows(self, agent, now=None):
        sid, spaces, planets = self._allowed(agent, now)
        if sid is None: return sid, [], planets
        rows = {}
        for r in self.db.execute(
          f"SELECT r.*,f.namespace FROM pruning_records r JOIN pruning_filings f ON f.record=r.id "
          f"WHERE f.namespace IN ({','.join('?'*len(spaces))})", spaces):
            # Planet-tagged species/shared copies never bypass baby access.
            if r["planet"] and r["namespace"] != CENTRAL and r["planet"] not in planets: continue
            rows.setdefault(r["id"], r)
        return sid, list(rows.values()), planets
    def _row(self, r, score=None, content=True):
        d = {"id": r["id"], "kind": r["kind"], "tasks": json.loads(r["tasks"]),
             "seat": r["seat"], "species": r["species"], "planet": r["planet"],
             "colors": json.loads(r["colors"]), "version": r["version"],
             "source": r["source"], "provenance": json.loads(r["provenance"]),
             "hash": r["hash"], "namespace": r["namespace"]}
        if score is not None: d["score"] = score
        if content: d["content"] = json.loads(r["content"])
        d["links"] = [dict(x) for x in self.db.execute(
            "SELECT a,rel,b FROM pruning_links WHERE a=? OR b=?", (r["id"], r["id"]))]
        return d
    def search(self, topic="", agent="ATLAS", task=None, kind=None, color=None,
               planet=None, limit=8, now=None):
        sid, rows, planets = self._visible_rows(agent, now)
        if sid is None: return {"ok": False, "refused": "UNKNOWN agent; drones/strangers have no brain here"}
        if planet == "dropworld": return {"ok": False, "refused": "Dropworld sealed; no contents"}
        if planet and sid != "hq" and planet not in planets:
            return {"ok": False, "refused": "baby librarian: natives and respective recorded visiting agents only; no status or contents"}
        q = SM.embed(topic) if topic else None; hits = []
        for r in rows:
            if task and task not in json.loads(r["tasks"]): continue
            if kind and r["kind"] != kind: continue
            if planet and r["planet"] != planet: continue
            if color and color.lower() not in [c.lower() for c in json.loads(r["colors"])]: continue
            sc = SM._cos(q, json.loads(r["embedding"])) if q else 1.0
            if sc > 0 or color or task or kind: hits.append((sc, r))
        hits.sort(key=lambda x: (-x[0], x[1]["id"]))
        return {"ok": True, "agent": agent, "species": sid, "babyPlanetsAllowed": planets,
                "hits": [self._row(r, sc, content=False) for sc, r in hits[:limit]],
                "meaning": "deterministic concept vectors, not neural embeddings"}
    def retrieve(self, ident, agent="ATLAS", now=None):
        sid, rows, _ = self._visible_rows(agent, now)
        if sid is None: return {"ok": False, "refused": "UNKNOWN agent"}
        r = next((x for x in rows if ident in (x["id"], x["hash"])), None)
        if not r: return {"ok": False, "refused": "not found in your allowed librarian scope; no contents shown"}
        d = self._row(r); d["ok"] = B.sha(canon(d["content"])) == r["hash"]
        d["hashVerified"] = d["ok"]; return d
    def rollback(self, pruned_id, agent="ATLAS", now=None):
        p = self.retrieve(pruned_id, agent, now)
        if not p.get("ok"): return p
        link = next((x for x in p["links"] if x["rel"] == "pruned_from" and x["a"] == p["id"]), None)
        if not link: return {"ok": False, "refused": "no versioned original linked"}
        o = self.retrieve(link["b"], agent, now)
        return {"ok": bool(o.get("ok")), "action": "rollback to versioned original",
                "pruned": p["id"], "original": o,
                "rule": "candidate held; original hash re-verified; nothing deleted"}

def collect(lib):
    g, m = load("golden_examples.json"), load("master_ai.json")
    master = MA.MasterAI(); bundles = {}
    counter = lib.file("countermeasures", g["pruningCountermeasures"],
        source="golden_examples pruningCountermeasures, 7:04 AM standing rule", general=True)
    lib.db.commit()
    for task, seat in SEATS.items():
        ins = master.instructions(seat)
        original = lib.file("pruning_original", {"seat": seat, "version": ins["version"],
            "instructionHash": ins["hash"], "text": ins["text"], "lesson": ins.get("lesson")},
            task, seat, version=ins["version"], source="versioned seat instructions before pruning")
        cheat = lib.file("pruned_cheat_sheet", {**g["ruleTemplates"][task],
            "measured": g["pruningCountermeasures"]["measured"][task],
            "examplesBesideIt": True}, task, seat, version=ins["version"],
            source="golden rule template", general=True)
        cuts = lib.file("cut_ledger", {"task": task, "seat": seat,
            "originalHash": ins["hash"], "segments": cut_segments(ins["text"]),
            "honest": "cheat sheet is a rewritten micro-rule; segments left the per-call slice, original remains whole",
            "requiredRulesProof": g["pruningCountermeasures"]["gateProof"]},
            task, seat, version=ins["version"], source="exact original text compared with pruned slice")
        lib.link(cheat, "pruned_from", original); lib.link(cuts, "cuts_from", original)
        lib.link(cheat, "countermeasures", counter)
        bundles[task] = {"original": original, "cheatSheet": cheat, "cutLedger": cuts,
                         "countermeasures": counter, "seat": seat}
    master.close()
    # Golden proof linked to its task cheat sheet.
    for kind, rows in (("golden_path", g["goldenPath"]), ("edge_failure", g["edgeFailure"]),
                       ("boundary_pair", g["boundaryPairs"])):
        for x in rows:
            seat = (x.get("taskMeta") or {}).get("worker")
            rid = lib.file(kind, x, x.get("task"), seat, source="golden_examples.json")
            if x.get("task") in bundles: lib.link(rid, "golden_proof_for", bundles[x["task"]]["cheatSheet"])
    for task, chain in g["reasoningChains"].items():
        rid = lib.file("reasoning_chain", {"task": task, "steps": chain,
            "note": "visible numbered IF/THEN; no hidden chain-of-thought"}, task,
            source="golden_examples reasoningChains", general=True)
        lib.link(rid, "reasoning_for", bundles[task]["cheatSheet"])
    lib.file("golden_package", g["package"], source="3 ideal + 2 failure + 20 variations", general=True)
    lib.file("cheat_sheet_master", m["teachingCompiler"]["cheatSheet"],
             source="master_ai teachingCompiler", general=True)
    lesson = lib.file("micro_lesson", m["proof"]["lesson"], "data_sorting",
        m["proof"]["lesson"].get("worker"), planet="assay", version=m["proof"]["taught"]["instructionVersion"],
        source="Master AI real failure micro-lesson")
    lib.link(lesson, "teaches", bundles["data_sorting"]["cheatSheet"])
    for x in m["teachingCompiler"]["golden"]:
        lib.file("master_golden", x, x.get("task") or x.get("kind"),
                 (x.get("taskMeta") or {}).get("worker") or x.get("worker"),
                 source="master_ai Golden 8")
    # Templates and skill packs.
    for fname, kind in (("training_templates.json", "training_template"),
                        ("judgment_templates.json", "judgment_template")):
        for seat, x in load(fname)["templates"].items():
            lib.file(kind, x, seat=seat, planet=planet_in(x, seat),
                     version=x.get("version") if isinstance(x, dict) else None, source=fname)
    packs = load("teacher_skill_packs.json")
    for version, seats in packs["versions"].items():
        for seat, x in seats.items():
            lib.file("skill_pack", x, seat=seat, planet=x.get("planet"),
                     version=version, source="teacher_skill_packs.json")
    # Every teaching dataset: manifest plus every row, deduped by content.
    for fname in DATASETS:
        rows = [json.loads(x) for x in (FAC / fname).read_text().splitlines() if x.strip()]
        man = lib.file("dataset_manifest", {"file": "factory/" + fname, "rows": len(rows),
            "fileHash": B.sha((FAC / fname).read_text()),
            "honest": "synthetic/recorded as labelled in rows; LoRA not run"},
            source=fname, general=True)
        for i, x in enumerate(rows):
            seat = x.get("seat") or x.get("worker") if isinstance(x, dict) else None
            rid = lib.file("dataset_row", x, x.get("task") if isinstance(x, dict) else None,
                           seat, source=f"{fname}:{i+1}")
            lib.link(rid, "row_of", man)
    lib.db.commit(); return bundles, lesson

def build(path=None, write=True):
    lib = PruningLibrarian(path)
    for t in ("pruning_links", "pruning_receipts", "pruning_filings", "pruning_records"):
        lib.db.execute(f"DELETE FROM {t}")
    lib.db.commit()
    bundles, lesson_id = collect(lib)
    # Real proof: native retrieves exact lesson and uses its rule on a
    # different recorded draft; Master validator decides.
    lesson = lib.retrieve(lesson_id, "assay-monitor")
    state = load("state.json")["warehouse"]
    draft = next(x for x in state if x["sku"] != "OCF-8B292DA3")
    x = {k: draft[k] for k in ("sku", "planet", "rights", "humanRehearsal", "score_capped")}
    tag = MA.classify_rule(x)
    task = {"kind": "classify_data", "task_id": "PRUNE-USE-1", "worker": "assay-monitor", "input": x}
    output = {"task_id": "PRUNE-USE-1", "worker": "assay-monitor", "sku": x["sku"],
              "tag": tag, "status": "OK", "evidence": [f"rights={x['rights']}",
              f"rehearsal={x['humanRehearsal']}", f"score_capped={x['score_capped']}",
              "state.json warehouse", "retrieved " + lesson_id]}
    a = MA.MasterAI(); verdict = a.validate(task, json.dumps(output)); a.close()
    outsider = lib.search("assay pruning original", "Klik", planet="assay")
    rollback = lib.rollback(bundles["data_sorting"]["cheatSheet"], "assay-monitor")
    counts = {r[0]: r[1] for r in lib.db.execute(
        "SELECT kind,COUNT(*) FROM pruning_records GROUP BY kind ORDER BY kind")}
    d = {"schema": "oc-pruning-librarian/1",
      "at": {"pst": "2026-12-16 07:07 PST", "utc": "2026-12-16T15:07:00Z"},
      "center": "PRUNING: originals, pruned cheat sheets, exact cuts and why, eight countermeasures, golden proof, rollback",
      "tenParts": TEN_PARTS, "bundles": bundles, "counts": counts,
      "records": sum(counts.values()),
      "filings": lib.db.execute("SELECT COUNT(*) FROM pruning_filings").fetchone()[0],
      "receipts": lib.db.execute("SELECT COUNT(*) FROM pruning_receipts").fetchone()[0],
      "links": lib.db.execute("SELECT COUNT(*) FROM pruning_links").fetchone()[0],
      "access": "HQ central internal; shared general; species brains; baby planet natives/recorded visitors only; Dropworld sealed",
      "proof": {"lessonRetrieved": lesson_id, "hashVerified": lesson.get("hashVerified"),
        "differentRecordedDraft": x, "output": output, "validator": verdict,
        "outsiderRefused": outsider, "rollbackOk": rollback.get("ok"),
        "rollbackOriginal": (rollback.get("original") or {}).get("id")},
      "proofLadder": "integrated end to end locally; not live, not phone-verified",
      "honest": "36 drafts capped 79, rights UNKNOWN, rehearsal not done, 0 sales; pruning cut instruction words only, originals whole"}
    if write and path is None: OUT.write_text(json.dumps(d, indent=1, sort_keys=True))
    lib.close(); return d

def load_pruning(): return load("pruning_librarian.json")
def search(topic="", agent="ATLAS", **kw):
    l = PruningLibrarian(); r = l.search(topic, agent, **kw); l.close(); return r
def retrieve(ident, agent="ATLAS"):
    l = PruningLibrarian(); r = l.retrieve(ident, agent); l.close(); return r
def rollback(ident, agent="ATLAS"):
    l = PruningLibrarian(); r = l.rollback(ident, agent); l.close(); return r
if __name__ == "__main__":
    d = build(); print(json.dumps({"records": d["records"], "counts": d["counts"],
        "proof": d["proof"]["validator"]}, indent=1))
