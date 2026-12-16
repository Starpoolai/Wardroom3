#!/usr/bin/env python3
"""OC two telemetry types + system heartbeat, Dec 16 2026 12:27-12:29 AM PST.

Supreme Grand Architect, corrected exact: "No no no no tree I said two
different types of telemetry." NO trees. 1 SYSTEM telemetry: who, what,
gates, packets, heartbeat, handoffs. 2 DISTANCE/ORBIT network
telemetry: positions, distances, shrinking, symmetry, color and
picture telemetry. BOTH IN COLOR, color codes plus words, never color
alone. Cross-referenced. All can add data in; filter data to predict
better outcomes; when we run passes, record passes; the computer
tracks telemetry, color telemetry and memory; duplicate/reproduce
just based off running the numbers again.

"you have to run a system heartbeat and let them record that system
heartbeat with what a good handoff look like." Finite supervised
heartbeat passes here: capped beats, kill switch, no infinite loop,
no Universe Heartbeat standing orders started, nothing manufactured,
no human gate touched. Each beat recorded in both telemetry types
with a handoff scored against the gold good-handoff exemplar
(Quiet Bridge WHO WHERE NEED PROOF NEXT plus judgment JSON).
"""
import hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, color_index as CI, dynamic_map as DM, judgment as J

FAC = B.FAC
OUT, PASSES, ADDED = FAC / "telemetry.json", FAC / "telemetry_passes.jsonl", FAC / "telemetry_added.jsonl"
TEN_PARTS = [
 "1 system telemetry in color", "2 orbit network telemetry in color",
 "3 color codes plus words", "4 cross-references by planet and tick",
 "5 all can add validated data", "6 finite heartbeat, kill switch",
 "7 gold good handoff, field by field", "8 bad handoff example",
 "9 append-only pass records, hash chained", "10 replay from numbers, prediction from recorded outcomes"]
GOLD_FIELDS = {
 "who": "named seat to named seat, never nobody",
 "where": "planet, shelf and color code",
 "need": "one exact job",
 "proof": "recorded topic/file/hash, never a claim",
 "next": "one next move and who receipts it",
 "tick": "orbit tick the numbers were run at",
 "colorCode": "planet color code plus words",
 "criteria": "criteria packet id",
 "judgment": "judgment JSON before action: reasoning, confidence, action, fallback, status, risk",
 "validator": "deterministic validator verdict",
 "receipt": "receipt or honest wait/refuse",
 "humanGates": "rights/rehearsal/sale stated, never auto-passed"}

def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()
def colored(pid):
    c = CI.load_index()["planets"][pid]
    return {"hex": c["hex"], "code": c["codes"]["planet"], "words": c["speak"],
            "gateHex": CI.GATES[c["gate"]], "gate": c["gate"]}

def system_telemetry(t=0):
    lay = DM.overlays(t)
    return {"type": "system", "tick": t, "planets": {
        pid: {"color": colored(pid), "who": v["who"], "gate": v["gates"],
              "packets": v["packets"], "criteria": v["criteria"],
              "routes": v["routes"], "success": v["success"], "shelf": v["shelf"]}
        for pid, v in lay.items()}}

def orbit_telemetry(t=0):
    m = DM.matrix(t)
    return {"type": "distance-orbit-network", "tick": t,
            "positions": {p: {**DM.positions(t)[p], "color": colored(p)} for p in DM.ORB},
            "pairs": {k: {**v, "colors": [colored(k.split("|")[0])["code"],
                                          colored(k.split("|")[1])["code"]],
                          "words": f"{k.replace('|', ' to ')}: {round(v['distance'])} units, "
                                   f"{'shrinking' if v['shrinking'] else 'growing'}"}
                      for k, v in m.items()},
            "shrinking": sum(v["shrinking"] for v in m.values()),
            "symmetry": DM.symmetry(t), "overlap": DM.overlap(t),
            "pictureTelemetry": "pixels to hex to code to numbers; see dynamic_map telemetry"}

def add_record(kind, record, by):
    """All can add data in, validated: known type, named by, color code."""
    if kind not in ("system", "distance-orbit-network"):
        return {"ok": False, "refused": "two telemetry types only"}
    if not by or not isinstance(record, dict) or not record.get("planet") in DM.ORB:
        return {"ok": False, "refused": "named by and a real planet required; nothing invented"}
    row = {"type": kind, "by": by, "at": B.now_iso(), "color": colored(record["planet"]),
           "record": record}
    row["hash"] = sha(row)
    with ADDED.open("a") as f: f.write(json.dumps(row, sort_keys=True) + "\n")
    return {"ok": True, "row": row}

def gold_handoff():
    jo = J.out("ROUTE-1", "OK", .92, "execute_validated", 5,
               "Recorded holder, open gate, criteria packet, lease free.",
               "wait and re-watch", "low", ["ledger", "criteria", "orbit numbers"])
    return {"who": "command locals -> ROUTE-1 -> assay-executor",
            "where": "assay shelf:assay P-GLD2-O1", "need": "file recorded chain of custody packet",
            "proof": "topic:chain of custody in recorded assay shelf",
            "next": "assay receipts back to command; SEAL-1 checks, never the maker",
            "tick": 0, "colorCode": "P-GLD2-O1 gold, The Assay, gate open",
            "criteria": "CRIT-ASSAY-v1", "judgment": jo,
            "validator": J.validate("ROUTE-1", jo, {"missing": [], "errors": 0, "gate": "open",
                          "recorded_confidence": .92, "validated": True, "lease": "l"}),
            "receipt": "validated internal receipt, idempotent",
            "humanGates": "rights UNKNOWN, rehearsal not done, no sale"}

def bad_handoff():
    return {"who": "", "where": "somewhere", "need": "stuff", "proof": "trust me",
            "next": "", "judgment": None, "humanGates": "sale approved"}

def score_handoff(h):
    rows = {}
    for k, why in GOLD_FIELDS.items():
        v = h.get(k)
        ok = bool(v) or v == 0
        if k == "judgment": ok = isinstance(v, dict) and set(v) == J.KEYS
        if k == "validator": ok = isinstance(v, dict) and v.get("ok") is True
        if k == "proof": ok = bool(v) and "trust me" not in str(v)
        if k == "humanGates": ok = bool(v) and "sale approved" not in str(v)
        rows[k] = {"ok": bool(ok), "gold": why}
    n = sum(r["ok"] for r in rows.values())
    return {"score": n, "of": len(rows), "fields": rows,
            "speak": f"Handoff {n} of {len(rows)} gold fields."}

def beat(t, formula=None):
    """One deterministic heartbeat pass core. Same numbers in, same
    core out, so a pass duplicates by running the numbers again."""
    formula = formula or f"tick={t} distance<200"
    sys_t, orb_t = system_telemetry(t), orbit_telemetry(t)
    cmd = DM.filter_command() if t == 0 else None
    h = dict(gold_handoff()); h["tick"] = t
    h["receipt"] = ("validated internal receipt" if cmd and cmd["receipt"] and cmd["receipt"].get("ok")
                    else "wait: heartbeat records and times; one command at tick 0 only")
    pairs = list(orb_t["pairs"].items())[:136]
    pred = {k: ("SHRINKING" if v["ratePerTick"] < 0 else "GROWING") for k, v in pairs}
    actual = {}
    for k in pred:
        a, b = k.split("|")
        actual[k] = "SHRINKING" if DM.distance(a, b, t + 100) < DM.distance(a, b, t) else "GROWING"
    core = {"tick": t, "formula": formula,
            "system": {p: {"gate": v["gate"], "code": v["color"]["code"],
                           "drafts": v["packets"]["warehouseDrafts"],
                           "topics": len(v["packets"]["topics"])}
                       for p, v in sys_t["planets"].items()},
            "orbit": {"positions": {p: [v["x"], v["y"], v["angle"]] for p, v in orb_t["positions"].items()},
                      "shrinking": orb_t["shrinking"],
                      "linedUp": [x["pair"] for x in orb_t["overlap"]["linedUp"]],
                      "conflicts": [x["pair"] for x in orb_t["overlap"]["conflicts"]],
                      "symmetryLines": len(orb_t["symmetry"]["lines"])},
            "handoff": h, "handoffScore": score_handoff(h),
            "prediction100": {"correct": sum(pred[k] == actual[k] for k in pred),
                              "of": len(pred),
                              "accuracy": round(sum(pred[k] == actual[k] for k in pred) / len(pred), 4)},
            "outcome": "recorded; human gates untouched"}
    core["hash"] = sha(core)
    return core

def heartbeat(ticks=(0, 100, 250, 500, 1000, 2000), killed=False, cap=12):
    if killed: return {"killed": True, "beats": [], "speak": "Heartbeat kill switch on. No beats run."}
    ticks = list(ticks)[:cap]
    beats, prev = [], "GENESIS"
    PASSES.write_text("")  # this rehearsal's append-only pass file, rebuilt whole
    for t in ticks:
        core = beat(t)
        row = {"pass": len(beats) + 1, "at": B.now_iso(), "prevHash": prev, "core": core}
        row["chainHash"] = sha({"prev": prev, "core": core["hash"]}); prev = row["chainHash"]
        with PASSES.open("a") as f: f.write(json.dumps(row, sort_keys=True) + "\n")
        beats.append(row)
    tot = sum(b["core"]["prediction100"]["correct"] for b in beats)
    of = sum(b["core"]["prediction100"]["of"] for b in beats)
    return {"killed": False, "cap": cap, "beats": beats,
            "predictionRecorded": {"correct": tot, "of": of, "accuracy": round(tot / of, 4),
              "honest": "rate-sign anticipation scored on orbit outcomes; improvement claims only from these recorded passes"},
            "speak": f"System heartbeat: {len(beats)} finite beats recorded in both telemetry types, "
                     f"handoff {beats[0]['core']['handoffScore']['score']} of "
                     f"{beats[0]['core']['handoffScore']['of']} gold fields. Kill switch ready."}

def replay_pass(n=3):
    rows = [json.loads(x) for x in PASSES.read_text().splitlines() if x]
    row = rows[n - 1]; again = beat(row["core"]["tick"], row["core"]["formula"])
    return {"pass": n, "tick": row["core"]["tick"], "recordedHash": row["core"]["hash"],
            "replayedHash": again["hash"], "exactMatch": again["hash"] == row["core"]["hash"],
            "rule": "duplicate/reproduce just based off running the numbers again"}

def build():
    hb = heartbeat()
    added = add_record("system", {"planet": "assay", "note": "heartbeat recorded, handoff scored"}, "assay-monitor")
    doc = {"schema": "oc-telemetry/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
           "trees": "NONE. Corrected Dec 16 2026 12:29 AM PST: two different types of telemetry.",
           "types": ["system", "distance-orbit-network"], "bothInColor": True,
           "system": system_telemetry(), "orbit": orbit_telemetry(),
           "crossReference": "planet + tick + color code join both types",
           "goldHandoff": gold_handoff(), "goldFields": GOLD_FIELDS,
           "badHandoff": bad_handoff(),
           "scores": {"gold": score_handoff(gold_handoff()), "bad": score_handoff(bad_handoff())},
           "heartbeat": {k: hb[k] for k in ("killed", "cap", "predictionRecorded", "speak")},
           "beats": [{"pass": b["pass"], "tick": b["core"]["tick"], "hash": b["core"]["hash"],
                      "chainHash": b["chainHash"], "shrinking": b["core"]["orbit"]["shrinking"],
                      "linedUp": len(b["core"]["orbit"]["linedUp"]),
                      "handoffScore": b["core"]["handoffScore"]["score"],
                      "prediction100": b["core"]["prediction100"]} for b in hb["beats"]],
           "replay": replay_pass(3), "addedExample": added,
           "killSwitchProof": heartbeat(killed=True),
           "memory": "passes in factory/telemetry_passes.jsonl, hash chained; lessons: near never "
                     "means allowed, good handoff names who/where/need/proof/next plus judgment",
           "limits": "local only, finite supervised beats, no standing orders started, "
                     "live tick UNKNOWN, phone untested, interface unchanged except the one filter window"}
    OUT.write_text(json.dumps(doc, indent=1, default=str) + "\n"); return doc

def load_telemetry(): return json.loads(OUT.read_text()) if OUT.exists() else build()

if __name__ == "__main__":
    d = build()
    print(json.dumps({"types": d["types"], "beats": d["beats"], "scores":
        {k: (v["score"], v["of"]) for k, v in d["scores"].items()},
        "prediction": d["heartbeat"]["predictionRecorded"], "replay": d["replay"],
        "speak": d["heartbeat"]["speak"]}, indent=1))
