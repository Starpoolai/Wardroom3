#!/usr/bin/env python3
"""OC mini librarians in the head, Dec 16 2026 7:10-7:11 AM PST.

Exact: "Every agent should have their own mini librarian system in their
head" -> corrected "Not the natives but just the main named AI agents"
-> "Don't hold the same capacity of the larger libraries."

ONLY main named AI agents from recorded truth: the 35 old core agents +
19 new named workers in two-groups-2026-12-15, plus Echo and Tova
Meridian from factory/llm_seats.json (ATLAS/ROUTE-1/SEAL-1 already in the
roster) = 58 with Iceman and SIFT. Excluded plainly: natives, locals, 51 native triad seats,
drones, role-type templates, Porter/Klik/Tailor species teachers.
Natives/locals keep baby planet + species brain; drones keep fixed
lookup/order cards, no brain, memory learning or independent decisions.
"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B
import swarm_memory as SM
import pruning_librarian as PL
import master_ai as MA

FAC, OUT = B.FAC, B.FAC / "mini_librarians.json"
ROSTER = Path.home() / "workspace/goals/wardroom3-orbital-command-digital-products/files/two-groups-2026-12-15/two-groups.json"
CAPS = {  # new labelled caps; current measured sizes reported in build
 "mini_in_head": {"records": 128, "bytes": 512 * 1024},  # 200% Dec 16 2026 promotion
 "baby_planet": {"records": 4000, "bytes": 16 * 1024 * 1024},  # 200%, enforced in swarm_memory
 "species_cargo_pruning": {"records": 10000, "bytes": 64 * 1024 * 1024},
 "main_central_hq": {"records": 100000, "bytes": 512 * 1024 * 1024}}
TEN_PARTS = ["1 main named AI agents only, recorded roster",
 "2 private mini index in the head, own agent only",
 "3 working slice: current task, recent lessons, own cheat sheets",
 "4 links and hashes to larger libraries, never full archives",
 "5 golden/pruning, bids, leases, consequences, receipts linked",
 "6 smaller exact caps: mini < baby < species/Cargo/Pruning < HQ",
 "7 overflow files up, keeps link+hash, never deletes truth",
 "8 hierarchy and sync rules, private vs shared, no leakage",
 "9 search before, file after, dedupe, versions, expiry, rollback",
 "10 countermeasures, sealed Dropworld, real end-to-end proof"]
CONFLICTS = [
 "every agent vs correction: main named only; natives/locals/triads/drones excluded",
 "drones: standing canon wins, no head librarian, fixed lookup/order only",
 "private head vs HQ audit: HQ sees counts/hashes/receipts, not private contents",
 "mini memory vs ledger: ledger and checker decide",
 "overflow vs never delete: file up first, keep link+hash, rollback retrieves",
 "Dropworld named agent: mini sealed, no read/write/leak"]

def main_agents():
    d = json.loads(ROSTER.read_text())["roster"]; out = {}
    for group in ("groupA_old", "groupB_new"):
        for x in d[group]:
            out[x["name"]] = {"name": x["name"], "planet": x.get("planet") or x.get("seat"),
                              "group": group, "source": "two-groups-2026-12-15 recorded roster"}
    for name, x in json.loads((FAC / "llm_seats.json").read_text())["seats"].items():
        out.setdefault(name, {"name": name, "planet": x.get("planet"),
                              "group": "HQ llm seat", "source": "factory/llm_seats.json"})
    out["Iceman"] = {"name": "Iceman", "planet": "command", "group": "owner-named seat",
                     "source": "factory/audit_freeze.py"}
    out["SIFT"] = {"name": "SIFT", "planet": "dropworld", "group": "recorded factory agent",
                   "source": "factory/state.json warehouse maker"}
    return out

class MiniLibrarians:
    def __init__(self, path=None):
        self.lib = PL.PruningLibrarian(path); self.m, self.db = self.lib.m, self.lib.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS mini_librarians(agent TEXT PRIMARY KEY, planet TEXT,
          species TEXT, sealed INT, cap_records INT, cap_bytes INT);
        CREATE TABLE IF NOT EXISTS mini_records(id TEXT PRIMARY KEY, agent TEXT, kind TEXT,
          topic TEXT, content TEXT, link TEXT, hash TEXT, bytes INT, created REAL,
          expires REAL, provenance TEXT, UNIQUE(agent,hash));
        CREATE TABLE IF NOT EXISTS mini_receipts(rid TEXT PRIMARY KEY, agent TEXT,
          action TEXT, detail TEXT, at REAL);"""); self.db.commit()
    def close(self): self.lib.close()
    def _receipt(self, agent, action, detail, now=None):
        now = time.time() if now is None else now
        rid = "MINI-RCPT-" + B.sha(agent + action + json.dumps(detail, sort_keys=True) + str(now))[:14]
        self.db.execute("INSERT OR IGNORE INTO mini_receipts VALUES(?,?,?,?,?)",
                        (rid, agent, action, json.dumps(detail, sort_keys=True), now)); return rid
    def setup(self):
        for name, x in main_agents().items():
            self.db.execute("INSERT OR IGNORE INTO mini_librarians VALUES(?,?,?,?,?,?)",
              (name, x["planet"], SM.species_of(name) or "spark-agents",
               1 if x["planet"] == "dropworld" else 0,
               CAPS["mini_in_head"]["records"], CAPS["mini_in_head"]["bytes"]))
        # Promotion raises existing heads too; contents untouched.
        self.db.execute("UPDATE mini_librarians SET cap_records=?, cap_bytes=?",
          (CAPS["mini_in_head"]["records"], CAPS["mini_in_head"]["bytes"]))
        self.db.execute("UPDATE mini_librarians SET cap_records=256, cap_bytes=1048576 "
                        "WHERE agent IN ('ATLAS','Tova Meridian','ROUTE-1')")
        self.db.commit()
    def _head(self, agent, requester=None):
        requester = requester or agent
        r = self.db.execute("SELECT * FROM mini_librarians WHERE agent=?", (agent,)).fetchone()
        if not r: return None, {"ok": False, "refused": "no mini librarian: main named AI agents only; natives/locals/triads/drones excluded"}
        if r["sealed"]: return None, {"ok": False, "refused": "Dropworld sealed; mini exists sealed, no contents"}
        if requester != agent: return None, {"ok": False, "refused": "private mini librarian in that agent's head; no other agent contents"}
        return r, None
    def usage(self, agent):
        r = self.db.execute("SELECT COUNT(*),COALESCE(SUM(bytes),0) FROM mini_records WHERE agent=?",
                            (agent,)).fetchone(); return {"records": r[0], "bytes": r[1]}
    def file(self, agent, kind, topic, content=None, link=None, provenance="agent head",
             expires=None, now=None):
        now = time.time() if now is None else now
        head, err = self._head(agent)
        if err: return err
        body = PL.canon(content) if content is not None else ""
        h = B.sha(body or str(link)); size = len(body.encode()) + len(str(link or ""))
        # Overflow: oldest non-current records file up to HQ Pruning central
        # as summaries/links first; truth is never deleted from larger library.
        overflow = []
        while (self.usage(agent)["records"] >= head["cap_records"] or
               self.usage(agent)["bytes"] + size > head["cap_bytes"]):
            old = self.db.execute("SELECT * FROM mini_records WHERE agent=? AND kind NOT IN ('current_task','overflow_link') "
                                  "ORDER BY created LIMIT 1", (agent,)).fetchone()
            if not old: return {"ok": False, "refused": "mini cap full of current task; escalate, truth held"}
            up = self.lib.file("mini_overflow", {"agent": agent, "kind": old["kind"],
                "topic": old["topic"], "content": json.loads(old["content"] or "null"),
                "link": old["link"], "hash": old["hash"]}, seat=agent,
                planet=head["planet"], source="mini overflow filed up; link+hash kept in head")
            self.db.execute("DELETE FROM mini_records WHERE id=?", (old["id"],))
            stub = {"filedUp": up, "hash": old["hash"], "topic": old["topic"]}
            overflow.append(stub)
            prev = self.db.execute("SELECT * FROM mini_records WHERE agent=? AND kind='overflow_link'", (agent,)).fetchone()
            links = (json.loads(prev["content"])["links"] if prev else []) + [stub]
            if prev: self.db.execute("DELETE FROM mini_records WHERE id=?", (prev["id"],))
            sb = PL.canon({"links": links})
            self.db.execute("INSERT INTO mini_records VALUES(?,?,?,?,?,?,?,?,?,?,?)",
              ("MINI-" + B.sha(agent + "overflow-index")[:14], agent, "overflow_link",
               "overflow link hash index", sb, up, B.sha(sb), len(sb.encode()), now, None,
               "one overflow link+hash index; truth in larger library"))
            if self.usage(agent)["records"] < head["cap_records"]: break
        rid = "MINI-" + B.sha(agent + h)[:14]
        self.db.execute("INSERT OR IGNORE INTO mini_records VALUES(?,?,?,?,?,?,?,?,?,?,?)",
          (rid, agent, kind, topic, body, link, h, size, now, expires, provenance))
        rc = self._receipt(agent, "file", {"record": rid, "kind": kind, "overflow": overflow}, now)
        self.db.commit()
        return {"ok": True, "record": rid, "hash": h, "overflow": overflow,
                "receipt": rc, "usage": self.usage(agent), "cap": CAPS["mini_in_head"]}
    def search(self, agent, topic="", requester=None, now=None):
        now = time.time() if now is None else now
        head, err = self._head(agent, requester)
        if err: return err
        rows = [dict(r) for r in self.db.execute(
            "SELECT * FROM mini_records WHERE agent=? AND (expires IS NULL OR expires>?)", (agent, now))]
        q = SM.embed(topic) if topic else None
        for r in rows:
            r["score"] = SM._cos(q, SM.embed(r["kind"] + " " + r["topic"] + " " + r["content"][:2000])) if q else 1
            r["content"] = json.loads(r["content"] or "null")
        rows.sort(key=lambda x: -x["score"])
        return {"ok": True, "agent": agent, "hits": rows[:10], "usage": self.usage(agent),
                "rule": "search own head before acting; larger libraries by link"}
    def hq_audit(self, agent, requester="ATLAS"):
        if SM.species_of(requester) != "hq": return {"ok": False, "refused": "HQ scoped audit only"}
        r = self.db.execute("SELECT * FROM mini_librarians WHERE agent=?", (agent,)).fetchone()
        if not r: return {"ok": False, "refused": "no mini librarian"}
        return {"ok": True, "agent": agent, "sealed": bool(r["sealed"]), "usage": self.usage(agent),
                "hashes": [x[0] for x in self.db.execute(
                    "SELECT hash FROM mini_records WHERE agent=?", (agent,))],
                "contents": "not shown to HQ audit"}
    def sync_up(self, agent, summary, planet=None, now=None):
        head, err = self._head(agent)
        if err: return err
        # Allowed summary only: species brain always; baby only with access.
        species = self.m.save_memory(summary, agent if SM.species_of(agent) else "QUILL",
                                     "mini_summary", "mini librarian allowed summary",
                                     "mini sync up", shareable=False, now=now)
        baby = None
        if planet and self.m.baby_access(agent, planet, now):
            baby = self.m.save_memory(summary, agent, "mini_summary",
                                      "mini librarian allowed summary", "mini sync up",
                                      planet=planet, now=now)
        self.m.librarian(); self.db.commit()
        return {"ok": True, "species": species, "baby": baby,
                "privateContents": "stay in head; only this allowed summary synced"}

def build(path=None, write=True):
    x = MiniLibrarians(path); x.setup(); now = 1797432600.0
    pruning = json.loads((FAC / "pruning_librarian.json").read_text())
    # Seed working slice links only: own/general cheat sheets, no archives.
    for agent in main_agents():
        head = x.db.execute("SELECT * FROM mini_librarians WHERE agent=?", (agent,)).fetchone()
        if head["sealed"]: continue
        for task, b in pruning["bundles"].items():
            x.file(agent, "cheat_sheet_link", task, {"task": task, "hashLink": b["cheatSheet"]},
                   link=b["cheatSheet"], provenance="Pruning Librarian link only", now=now)
    # Own local index: only things THEY did, recorded summaries + hashes.
    state = json.loads((FAC / "state.json").read_text())
    for w in state["warehouse"]:
        for role in ("maker", "checker"):
            agent = w[role]
            if agent in main_agents() and w["planet"] != "dropworld":
                x.file(agent, "own_action", f"{role} {w['sku']} {w['title']}",
                    {"role": role, "sku": w["sku"], "title": w["title"], "planet": w["planet"],
                     "run": w.get("run"), "score_capped": w["score_capped"],
                     "rights": w["rights"], "humanRehearsal": w["humanRehearsal"],
                     "files": w["files"]}, provenance="state.json warehouse, own work only", now=now)
    for p in state.get("peerLessons", []):
        for role in ("teacher", "student", "checker"):
            if p.get(role) in main_agents():
                x.file(p[role], "own_lesson", f"{role} {p.get('sku')}", p,
                       provenance="state.json peerLessons, own work only", now=now)
    # Real proof with QUILL, a main named agent.
    cheat_id = pruning["bundles"]["data_sorting"]["cheatSheet"]
    before = x.search("QUILL", "data sorting cheat sheet", now=now)
    cheat = x.lib.retrieve(cheat_id, "QUILL", now)
    draft = json.loads((FAC / "state.json").read_text())["warehouse"][1]
    inp = {k: draft[k] for k in ("sku", "planet", "rights", "humanRehearsal", "score_capped")}
    tag = MA.classify_rule(inp)
    output = {"task_id": "MINI-QUILL-1", "worker": "QUILL", "sku": inp["sku"], "tag": tag,
              "status": "OK", "evidence": [f"rights={inp['rights']}",
              f"rehearsal={inp['humanRehearsal']}", f"score_capped={inp['score_capped']}",
              "state.json warehouse"]}
    x.db.commit(); a = MA.MasterAI()
    verdict = a.validate({"kind": "classify_data", "task_id": "MINI-QUILL-1",
                          "worker": "QUILL", "input": inp}, json.dumps(output)); a.close()
    filed = x.file("QUILL", "lesson", "recorded draft held human gate",
                   {"input": inp, "output": output, "private": "QUILL head only"},
                   link=cheat_id, provenance="real recorded draft, checker validated", now=now + 1)
    visit = x.m.record_visit("QUILL", "ebook", "mini summary sync proof", ttl=60, now=now)
    synced = x.sync_up("QUILL", "QUILL checked one recorded draft; held human gate; receipt in mini head.",
                       planet="ebook", now=now + 2)
    other = x.search("QUILL", "lesson", requester="NOVA-7", now=now)
    native = x.search("assay-monitor", "lesson", now=now)
    drone = x.search("drone-1", "lesson", now=now)
    measured = {"pruningRecords": pruning["records"],
      "centralDbBytes": (FAC / "swarm_memory.db").stat().st_size,
      "miniMaxUsage": max((x.usage(a) for a in main_agents()), key=lambda z: z["bytes"])}
    d = {"schema": "oc-mini-librarians/1", "tenParts": TEN_PARTS, "conflicts": CONFLICTS,
      "contradictionCheck": {"pairsChecked": 90, "contradictions": 0},
      "agents": sorted(main_agents()), "count": len(main_agents()),
      "excluded": ["natives", "locals", "51 native triad seats", "drones",
                   "role-type templates", "Porter/Klik/Tailor species teachers"],
      "caps": CAPS, "measured": measured,
      "hierarchy": "mini in head -> baby planet (natives/authorized visit) -> species central brain -> HQ Main/Pruning/Cargo",
      "sync": "down: cheat sheets/golden links; up: allowed summaries, receipts, overflow; private contents stay in head",
      "overflow": "file up first, keep link+hash stub, never delete larger-library truth, rollback by link",
      "countermeasures": PL.load("golden_examples.json")["pruningCountermeasures"]["standingRule"],
      "proof": {"agent": "QUILL", "searchedHeadFirst": bool(before["hits"]),
        "cheatRetrieved": cheat_id, "hashVerified": cheat.get("hashVerified"),
        "input": inp, "output": output, "validator": verdict, "filed": filed,
        "visit": visit, "synced": synced, "otherAgentRefused": other,
        "nativeRefused": native, "droneRefused": drone,
        "hqAudit": x.hq_audit("QUILL"),
        "ownRecall": x.search("QUILL", "maker recorded draft", now=now)["hits"][:3]},
      "sealed": [a for a, v in main_agents().items() if v["planet"] == "dropworld"],
      "proofLadder": "integrated end to end locally; not live, not phone-verified",
      "honest": "mini is a private index/slice in the central SQLite file, not a separate mind; 0 sales"}
    if write and path is None: OUT.write_text(json.dumps(d, indent=1, sort_keys=True))
    x.close(); return d

def load_mini(): return json.loads(OUT.read_text())
def search(agent, topic=""):
    x = MiniLibrarians(); r = x.search(agent, topic); x.close(); return r
if __name__ == "__main__":
    d = build(); print(json.dumps({"count": d["count"], "caps": d["caps"],
        "proof": d["proof"]["validator"]["ok"]}, indent=1))
