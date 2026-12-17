#!/usr/bin/env python3
"""OC program practice, Dec 15 2026. Supreme Grand Architect: run a program
through the programs; practice, finite rounds, varied labelled cases.

Deterministic, stdlib only, no network/secrets/private data. Reuses recorded
factory state, ace_orders conductor cycle, run_factory checker, design
schemas/content. This is PROGRAM practice only: it never marks
humanRehearsal done, never lifts the 79 cap, rights stay UNKNOWN, nothing
becomes buyer-ready, no sale/publish. Test fills happen in a temp copy with
clearly labelled fictional data; the original draft is never altered.
"""
import csv, hashlib, io, json, re, shutil, sys, tempfile, time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ace_orders import CYCLE, cycle
import location as LOC
from design_content import C as DESIGN_CONTENT

ROOT = Path(__file__).resolve().parents[1]; FAC = ROOT / "factory"
SKU = "OCF-D664499A"   # recorded capped draft, verified at runtime
PACKET_KEYS = ("who", "where", "need", "proof", "next")  # Quiet Bridge
BLOCKED_EXPECTED = ("market", "patternry", "printforge")

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
def step(name, passed, detail): return {"step": name, "passed": bool(passed), "detail": detail}

# ---- locals / natives routing program -------------------------------------
def make_packet(state, planet, topic):
    """Locals file only recorded topics. Empty shelf files nothing."""
    locals_ = state.get("locals") or {}
    if planet not in (state.get("planetWork") or {}):
        return None, "unknown_planet"
    topics = (locals_.get(planet) or {}).get("topics") or []
    if not topics: return None, "empty_shelf"
    if topic not in topics: return None, "topic_not_recorded"
    worker = ((state["planetWork"][planet].get("workers") or ["ATLAS"])[0])
    return {"id": "QB-" + sha(planet + "|" + topic)[:10],
            "who": f"locals:{planet} -> {worker}", "where": f"{planet} station",
            "need": "sort recorded native filing", "proof": topic,
            "next": "agent sort, receipt back to locals", "planet": planet,
            "location": LOC.place(planet, planet + " locals desk"), "when": LOC.stamp(),
            "agent": worker}, None

def sort_packet(state, packet):
    """Agent sort + receipt back. Malformed packets are refused, blocked
    lanes stay blocked (no fake motion, no invented evidence)."""
    if not isinstance(packet, dict) or any(not packet.get(k) for k in PACKET_KEYS):
        return {"sorted": "refused", "why": "quiet packet shape incomplete", "receipt": None}
    work = (state.get("planetWork") or {}).get(packet.get("planet")) or {}
    if work.get("blocked"):
        cat, why = "blocked", work["blocked"]
    elif packet["proof"] in ((state.get("locals") or {}).get(packet["planet"]) or {}).get("topics", []):
        cat, why = "useful", "topic is in recorded locals filing"
    else:
        cat, why = "need", "proof not in recorded filing"
    return {"sorted": cat, "why": why,
            "receipt": {"to": f"locals:{packet['planet']}", "from": packet["agent"],
                        "packet": packet["id"], "sorted": cat, "why": why,
                        "next": "locals keep filing recorded data only"}}

def route_batch(state, pairs):
    seen, out, dupes = set(), [], 0
    for planet, topic in pairs:
        p, err = make_packet(state, planet, topic)
        if err: out.append({"planet": planet, "error": err}); continue
        if p["id"] in seen: dupes += 1; continue
        seen.add(p["id"]); out.append({"packet": p, "sort": sort_packet(state, p)})
    return out, dupes

# ---- draft buyer-program validator ----------------------------------------
def validate_row(row, fields):
    """Checker for a filled Provenance Passport row (fictional test data)."""
    fails = []
    for f in fields:
        if not str(row.get(f, "")).strip(): fails.append("missing:" + f)
    for f in ("input_hash", "output_hash"):
        v = str(row.get(f, ""))
        if v and v != "UNKNOWN" and not re.fullmatch(r"[0-9a-f]{64}", v):
            fails.append("hash_not_sha256:" + f)
    try:
        a = datetime.fromisoformat(row["started_at"]); b = datetime.fromisoformat(row["ended_at"])
        if b < a: fails.append("ended_before_started")
    except Exception:
        if row.get("started_at") and row.get("ended_at"): fails.append("bad_times")
    if str(row.get("rights_status", "")).lower() in ("clear", "cleared", "owned"):
        fails.append("rights_assumed_clear_without_evidence")
    if str(row.get("rehearsal_status", "")).lower() in ("done", "passed", "complete"):
        fails.append("program_practice_is_not_human_rehearsal")
    return fails

FICTIONAL = {"entity_id": "FICTIONAL-TEST-001", "entity_name": "Fictional test label",
 "activity": "fictional program practice fill", "agent": "FICTIONAL-TESTER",
 "started_at": "2026-12-15T23:05:00-08:00", "ended_at": "2026-12-15T23:07:00-08:00",
 "source_url": "https://example.invalid/fictional", "source_checked_at": "2026-12-15",
 "input_hash": sha("fictional input"), "output_hash": sha("fictional output"),
 "rights_status": "UNKNOWN", "rehearsal_status": "not_done"}

def draft(state):
    return next(w for w in state["warehouse"] if w["sku"] == SKU)

def round1(state, schemas):
    """Normal work: every planet with filing routes; draft opened and used."""
    s, d = [], draft(state); locals_ = state["locals"]
    total = sum(v["filed"] for v in locals_.values())
    s.append(step("locals filing counted", total == 160 and len(locals_) == 16 and all(v["filed"] == 10 for v in locals_.values()),
                  f"{total} topics / {len(locals_)} planets: " + ",".join(sorted(locals_))))
    pairs = [(p, v["topics"][0]) for p, v in sorted(locals_.items())]
    out, dupes = route_batch(state, pairs)
    routed = [o for o in out if "packet" in o]
    s.append(step("locals -> agent sort, all 16 planets", len(routed) == 16 and dupes == 0,
                  "; ".join(f"{o['packet']['planet']}->{o['packet']['agent']}:{o['sort']['sorted']}" for o in routed)))
    s.append(step("receipt back to locals, every packet",
                  all(o["sort"]["receipt"] and o["sort"]["receipt"]["to"] == "locals:" + o["packet"]["planet"] for o in routed),
                  f"{sum(1 for o in routed if o['sort']['receipt'])} receipts"))
    s.append(step("quiet packet shape WHO WHERE NEED PROOF NEXT",
                  all(all(o["packet"].get(k) for k in PACKET_KEYS) for o in routed), "16/16 complete"))
    s.append(step("blocked lanes stay blocked",
                  all(o["sort"]["sorted"] == "blocked" for o in routed if o["packet"]["planet"] in BLOCKED_EXPECTED)
                  and all(state["planetWork"][p].get("blocked") for p in BLOCKED_EXPECTED),
                  "; ".join(f"{p}: {state['planetWork'][p]['blocked']}" for p in BLOCKED_EXPECTED)))
    out_dir = FAC / "warehouse" / SKU
    for name, h in sorted(d["files"].items()):
        p = out_dir / name
        s.append(step(f"draft file exists, non-empty, hash matches: {name}",
                      p.exists() and p.stat().st_size > 0 and sha(p.read_bytes()) == h,
                      f"{p.stat().st_size if p.exists() else 0} bytes"))
    md = (out_dir / "goods.md").read_text()
    ai = json.loads((out_dir / "goods.ai.json").read_text())
    fields = schemas[d["design"]]
    s.append(step("instructions, labelled example, traps, limits present",
                  all(x in md for x in ("## How to use it", "fictional, labelled",
                                        "## Traps this page prevents", "## Limits", "Not buyer-ready")),
                  f"{len(ai.get('steps', []))} steps in goods.ai.json"))
    s.append(step("CSV + AI JSON fields match design schema",
                  ai["fields"] == fields and (out_dir / "blank.csv").read_text().splitlines()[0] == ",".join(fields),
                  ",".join(fields)))
    with tempfile.TemporaryDirectory() as td:
        copy = Path(td) / SKU; shutil.copytree(out_dir, copy)
        buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=fields); w.writeheader(); w.writerow(FICTIONAL)
        (copy / "practice-filled.csv").write_text(buf.getvalue())
        back = list(csv.DictReader(io.StringIO((copy / "practice-filled.csv").read_text())))[0]
        fails = validate_row(back, fields)
        s.append(step("fictional fill in temp copy, checker passes it", not fails,
                      "labelled FICTIONAL-TEST-001; fails=" + str(fails)))
        s.append(step("original draft untouched by fill",
                      all(sha((out_dir / n).read_bytes()) == h for n, h in d["files"].items()),
                      "all recorded hashes still match"))
    # honest usability probes on the immutable recorded draft
    s.append(step("draft tells buyer HOW to make the hash (sha256)",
                  "sha256" in md.lower(), "probe of goods.md"))
    s.append(step("draft tells buyer where to file the finished page",
                  bool(re.search(r"file (it|the|this)|keep (it|the)", md, re.I)), "probe of goods.md"))
    return s

def round2(state, schemas):
    """Ugly cases: refusals must refuse, nothing invented."""
    s, d, fields = [], draft(state), schemas[draft(state)["design"]]
    cases = [("dropworld", "anything", "empty_shelf"),
             ("no_such_planet", "x", "unknown_planet"),
             ("assay", "a topic nobody recorded", "topic_not_recorded")]
    for planet, topic, want in cases:
        p, err = make_packet(state, planet, topic)
        s.append(step(f"refused: {planet} / {want}", p is None and err == want, f"error={err}"))
    good, _ = make_packet(state, "assay", state["locals"]["assay"]["topics"][0])
    for missing in PACKET_KEYS:
        bad = {k: v for k, v in good.items() if k != missing}
        s.append(step(f"malformed packet refused (no {missing})",
                      sort_packet(state, bad)["sorted"] == "refused", "no receipt issued"))
    rows = {"missing output_hash": {**FICTIONAL, "output_hash": ""},
            "hash not sha256": {**FICTIONAL, "input_hash": "abc123"},
            "ended before started": {**FICTIONAL, "ended_at": "2026-12-15T22:00:00-08:00"},
            "rights assumed clear": {**FICTIONAL, "rights_status": "clear"},
            "program practice claimed as human rehearsal": {**FICTIONAL, "rehearsal_status": "done"},
            "blank row": {f: "" for f in fields}}
    for name, row in rows.items():
        fails = validate_row(row, fields)
        s.append(step(f"checker rejects fictional row: {name}", bool(fails), ",".join(fails)))
    s.append(step("UNKNOWN stays UNKNOWN and passes",
                  validate_row({**FICTIONAL, "source_url": "UNKNOWN"}, fields) == [],
                  "no guessing required"))
    return s

def round3(state, schemas):
    """Cross-planet, tamper, finite cycle, duplicates, gates."""
    import run_factory
    s, d = [], draft(state)
    cyc = cycle(state, [d])
    s.append(step("one finite conductor cycle, then stop",
                  cyc["finite"] and cyc["steps"] == CYCLE and cyc["steps"][-1] == "stop",
                  " -> ".join(CYCLE) + "; repeat: " + cyc["repeat"]))
    s.append(step("trade handoff to another planet",
                  len(cyc["trades"]) == 1 and cyc["trades"][0]["to"] != d["planet"],
                  json.dumps(cyc["trades"][0])))
    pairs = [("assay", state["locals"]["assay"]["topics"][0])] * 3 + \
            [("command", state["locals"]["command"]["topics"][0])]
    out, dupes = route_batch(state, pairs)
    s.append(step("duplicate packets deduped", dupes == 2 and len(out) == 2, f"dupes={dupes}"))
    all_pairs = [(p, t) for p, v in sorted(state["locals"].items()) for t in v["topics"]]
    out, dupes = route_batch(state, all_pairs)
    s.append(step("ALL recorded topics route, none lost",
                  len([o for o in out if "packet" in o]) == 160 and dupes == 0,
                  "160 packets, " + str({c: sum(1 for o in out if o.get('sort', {}).get('sorted') == c)
                                        for c in ("useful", "blocked", "need", "refused")})))
    out_dir = FAC / "warehouse" / SKU
    fails, score = run_factory.check(out_dir, d["files"], d["maker"], d["checker"])
    s.append(step("existing factory checker on recorded draft", fails == [] and score == 79,
                  f"fails={fails} capped={score}"))
    with tempfile.TemporaryDirectory() as td:
        copy = Path(td) / SKU; shutil.copytree(out_dir, copy)
        (copy / "goods.md").write_text((copy / "goods.md").read_text() + "\nTAMPERED TEST LINE\n")
        tf, _ = run_factory.check(copy, d["files"], d["maker"], d["checker"])
        s.append(step("tampered temp copy caught by hash", "hash:goods.md" in tf, str(tf)))
        mf, _ = run_factory.check(copy, d["files"], d["maker"], d["maker"])
        s.append(step("maker checking own work refused", "maker_is_checker" in mf, str(mf)))
    s.append(step("gates unmoved: 79, not_done, UNKNOWN, not buyer-ready, 0 sales",
                  d["score_capped"] == 79 and d["humanRehearsal"] == "not_done"
                  and d["rights"] == "UNKNOWN" and d["buyerReady"] is False
                  and (state.get("corporate") or {}).get("realSales") == 0
                  and not any(w["buyerReady"] for w in state["warehouse"]),
                  f"{len(state['warehouse'])} drafts, 0 buyer-ready"))
    return s

def round4(state, schemas):
    """Regression: rerun ugly + cross cases; check the generator fix for the
    gaps round 1 found in the immutable draft (future drafts only)."""
    s = []
    again = round2(state, schemas) + round3(state, schemas)
    s.append(step("regression rerun of rounds 2+3 cases", all(x["passed"] for x in again),
                  f"{sum(x['passed'] for x in again)}/{len(again)}"))
    job, steps, example, traps = DESIGN_CONTENT[draft(state)["design"]]
    text = " ".join(steps)
    s.append(step("generator now tells future buyers HOW to hash (sha256)",
                  "sha256" in text.lower(), text))
    s.append(step("generator now tells future buyers where to file it",
                  bool(re.search(r"file (it|the|this)", text, re.I)), "design_content steps"))
    s.append(step("recorded draft itself NOT rewritten",
                  all(sha((FAC / 'warehouse' / SKU / n).read_bytes()) == h
                      for n, h in draft(state)["files"].items()),
                  "fix lands in future drafts; this draft keeps its hashes and cap"))
    return s

ROUNDS = [("1 normal work", round1), ("2 ugly cases", round2),
          ("3 cross-planet, tamper, gates", round3), ("4 regression + fix", round4)]

def run(write=True):
    state = json.loads((FAC / "state.json").read_text())
    schemas = json.loads((FAC / "design_schemas.json").read_text())["designSchemas"]
    rounds = []
    for name, fn in ROUNDS:
        t0 = time.perf_counter(); steps = fn(state, schemas)
        rounds.append({"round": name, "ms": round((time.perf_counter() - t0) * 1000, 1),
                       "passed": sum(x["passed"] for x in steps), "total": len(steps),
                       "score": f"{sum(x['passed'] for x in steps)}/{len(steps)}",
                       "steps": steps,
                       "failures": [x["step"] for x in steps if not x["passed"]]})
    d = draft(state)
    rec = {"schema": "oc-program-practice/1",
      "at": datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d %I:%M %p %Z"),
      "timezone": "America/Los_Angeles", "factoryRuns": state["runs"],
      "order": "Supreme Grand Architect: run a program through the programs; practice makes perfect",
      "finite": True, "roundsPlanned": len(ROUNDS), "infiniteLoop": False,
      "locals": {"topics": sum(v["filed"] for v in state["locals"].values()),
                 "planets": sorted(state["locals"]), "emptyShelf": ["dropworld"],
                 "blocked": list(BLOCKED_EXPECTED)},
      "draft": {k: d[k] for k in ("sku", "title", "planet", "design", "maker", "checker",
                                   "score_capped", "humanRehearsal", "rights", "buyerReady")},
      "rounds": rounds,
      "totals": {"passed": sum(r["passed"] for r in rounds), "total": sum(r["total"] for r in rounds)},
      "fixes": ["design_content.py provenance_passport steps: sha256 how-to + where to file, future drafts only"],
      "remaining": sorted({f for r in rounds for f in r["failures"]}),
      "honest": ("PROGRAM practice only. Deterministic programs, labelled fictional test data, "
                 "temp copies. No human rehearsal done, 79 cap unmoved, rights UNKNOWN, "
                 "0 buyer-ready, 0 sales, $0. No inhabitants, replies or learning invented.")}
    if write:
        (FAC / "practice.json").write_text(json.dumps(rec, indent=2) + "\n")
        lines = ["# OC program practice", "",
          f"{rec['at']} (America/Los_Angeles) · factory run {rec['factoryRuns']} · "
          f"{rec['totals']['passed']}/{rec['totals']['total']} steps passed, 4 finite rounds, then stop.",
          "", f"Locals: {rec['locals']['topics']} recorded topics, {len(rec['locals']['planets'])} planets "
          f"({', '.join(rec['locals']['planets'])}). Empty shelf: dropworld. Blocked: market, patternry, printforge.",
          f"Draft: {d['sku']} {d['title']} ({d['maker']} -> {d['checker']}, 79 capped).", ""]
        for r in rounds:
            lines += [f"## Round {r['round']} — {r['score']} in {r['ms']} ms", ""]
            lines += [f"- {'PASS' if x['passed'] else 'FAIL'} {x['step']} — {x['detail']}" for x in r["steps"]] + [""]
        lines += ["## Fixes", ""] + [f"- {f}" for f in rec["fixes"]] + ["",
                  "## Remaining failures", ""] + ([f"- {f}" for f in rec["remaining"]] or ["- none"]) + ["",
                  "## Honest", "", rec["honest"], ""]
        (FAC / "PRACTICE.md").write_text("\n".join(lines))
    return rec

if __name__ == "__main__":
    r = run()
    for x in r["rounds"]: print(x["round"], x["score"], f"{x['ms']}ms", "failures:", x["failures"])
    print("total", r["totals"], "| remaining:", r["remaining"])
