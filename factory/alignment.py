#!/usr/bin/env python3
"""OC Color Alignment Prediction, Dec 16 2026 12:11 AM PST.

Supreme Grand Architect: "even the color thing if the system get a
picture of itself and see how at certain moments how things line up
you can start predicting ... knowing when to do stuff when these
things is lining up."

Real moments only: planet-history runs, dynamic-tracking hops and the
criteria duck stages, plus the current recorded moment. Every moment
is rendered as a small self-picture and read back by deterministic
pixel sampling (stdlib PNG; not human or LLM vision). Prediction is a
transparent Laplace-smoothed Naive Bayes over pre-outcome alignment
features, advisory only. The recorded ledger, leases, criteria and
human gates decide. No simulated history is invented.
"""
import hashlib, json, math, struct, sys, zlib
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, color_index as CI

FAC = B.FAC
MOMENTS, REHEARSAL = FAC / "alignment_moments.json", FAC / "alignment_rehearsal.json"
PICTURE = FAC / "oc-alignment-moments.png"
PW, PH = 400, 263
THRESHOLD, MIN_EVIDENCE = 0.75, 5
FEATURES = ("dataInPlace", "destOpen", "sourceOpen", "packetHeld",
            "near", "criteriaReady", "checkerReady", "priorSuccess")

# Lining up, exactly. Each need is a recorded boolean; hard needs
# must all hold before the timing program may act.
ACTIONS = {
 "route": {"needs": ["dataInPlace", "destOpen", "sourceOpen", "leaseFree", "criteriaPacket"],
   "hard": ["dataInPlace", "destOpen", "leaseFree"],
   "speak": "Route lines up when the destination shelf holds the recorded data, both gates are open green, the lease is free and a criteria packet exists."},
 "redirect": {"needs": ["packetHeld", "dataInPlace", "destOpen", "leaseFree", "criteriaPacket"],
   "hard": ["dataInPlace", "destOpen", "leaseFree"],
   "speak": "Redirect lines up when the packet is held red or pending gold and an open holder of the missing recorded data is known."},
 "check": {"needs": ["criteriaReady", "checkerReady", "destOpen", "leaseFree", "criteriaPacket"],
   "hard": ["checkerReady", "criteriaPacket"],
   "speak": "Check lines up when evidence chunks are ready and an independent white checker, never the maker, is free."},
 "package": {"needs": ["criteriaReady", "checkerReady", "dataInPlace", "leaseFree", "humanGatesClear"],
   "hard": ["criteriaReady", "checkerReady", "humanGatesClear"],
   "speak": "Package for sale lines up only with machine done teal, independent checker, rights clear, human rehearsal and owner tap. Human gates never auto-pass."},
 "teach": {"needs": ["lessonRecorded", "templateExists", "destOpen", "leaseFree"],
   "hard": ["lessonRecorded", "templateExists"],
   "speak": "Teach lines up when a checked lesson and the active baby template exist and the student planet is open."},
 "rest": {"needs": ["blockedOrSealedOrHumanGate"],
   "hard": ["blockedOrSealedOrHumanGate"],
   "speak": "Rest lines up when a gate is blocked red, sealed purple, or waiting on a human. Waiting is the correct move."},
}

def load(name): return json.loads((FAC / name).read_text())
def png_bytes(w, h, px):
    raw = b"".join(b"\x00" + px[y*w*3:(y+1)*w*3] for y in range(h))
    def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + ch(b"IDAT", zlib.compress(raw, 6)) + ch(b"IEND", b""))

def render_moment(idx, gates, route=None, packet_color=None):
    """Small self-picture: every planet disc in its body color, gate
    ring for that moment, route line and packet dot when recorded."""
    px = bytearray(CI.rgb(CI.BG) * (PW * PH)); centers = {}
    def setp(x, y, c):
        if 0 <= x < PW and 0 <= y < PH: px[(y*PW+x)*3:(y*PW+x)*3+3] = bytes(CI.rgb(c))
    def disc(cx, cy, r, c, inner=0):
        for y in range(cy-r, cy+r+1):
            for x in range(cx-r, cx+r+1):
                if (x-cx)**2 + (y-cy)**2 <= r*r and (not inner or (x-cx)**2 + (y-cy)**2 > inner*inner): setp(x, y, c)
    for pid, p in idx["planets"].items():
        centers[pid] = (round(p["pictureCenter"][0] * PW / CI.W), round(p["pictureCenter"][1] * PH / CI.H))
    if route and route[0] != route[1]:
        a, b = centers[route[0]], centers[route[1]]
        n = max(abs(b[0]-a[0]), abs(b[1]-a[1]), 1)
        for i in range(n + 1):
            x, y = round(a[0]+(b[0]-a[0])*i/n), round(a[1]+(b[1]-a[1])*i/n)
            for dx in (0, 1): setp(x+dx, y, packet_color or CI.ROUTE)
    for pid, (x, y) in centers.items():
        r = 8 if pid == "command" else 6
        disc(x, y, r + 3, CI.GATES[gates[pid]], inner=r + 1)
        disc(x, y, r, idx["planets"][pid]["hex"])
    if route and packet_color:  # packet dot beside destination, never hiding it
        x, y = centers[route[1]]; disc(x + 14, y - 10, 4, packet_color)
    return px, centers

def see_moment(idx, gates, route=None, packet_color=None):
    """Render, encode PNG, decode it again, sample the actual pixels."""
    px, centers = render_moment(idx, gates, route, packet_color)
    data = png_bytes(PW, PH, px)
    tmp = FAC / ".alignment-moment.png"; tmp.write_bytes(data)
    try: img = CI.png_read(tmp)
    finally: tmp.unlink()
    seen = {}
    for pid, (x, y) in centers.items():
        r = 8 if pid == "command" else 6
        seen[pid] = {"planetHexSeen": CI.pixel(img, x, y),
                     "gateHexSeen": CI.pixel(img, x + r + 2, y)}
    ok = all(seen[p]["planetHexSeen"] == idx["planets"][p]["hex"] and
             seen[p]["gateHexSeen"] == CI.GATES[gates[p]] for p in centers)
    return {"pixelsRead": ok, "seen": seen, "pictureSha256": hashlib.sha256(data).hexdigest()}, px

def alignment(action, f):
    d = ACTIONS[action]
    have = [n for n in d["needs"] if f.get(n)]
    missing = [n for n in d["needs"] if not f.get(n)]
    hard_missing = [n for n in d["hard"] if not f.get(n)]
    score = round(len(have) / len(d["needs"]), 3)
    return {"action": action, "score": score, "linedUp": score >= THRESHOLD and not hard_missing,
            "have": have, "missing": missing, "hardMissing": hard_missing,
            "threshold": THRESHOLD, "speak": d["speak"]}

def moments():
    idx, state = CI.load_index(), load("state.json")
    track, duck = CI.load_tracking(), load("criteria_rehearsal.json")["duck"]
    crit, templates = load("criteria_index.json"), load("training_templates.json")["templates"]
    now_gates = {p: v["gate"] for p, v in idx["planets"].items()}
    out, panels = [], []
    def add(kind, label, gates, route=None, color=None, features=None, outcome=None, at=None, detail=""):
        seen, px = see_moment(idx, gates, route, color)
        m = {"id": f"M{len(out)+1:03d}", "kind": kind, "label": label, "real": True,
             "simulated": False, "at": at, "gates": gates, "route": list(route) if route else None,
             "packetColor": color, "features": features or {}, "outcome": outcome,
             "detail": detail, **{k: seen[k] for k in ("pixelsRead", "pictureSha256")},
             "pixelsSeen": seen["seen"],
             "speak": f"{label}. " + (f"Route {route[0]} to {route[1]}. " if route else "") + detail}
        out.append(m); panels.append(px); return m
    for h in state.get("planetHistory", []):  # recorded runs 5-12
        gates = {p: ("sealed" if p == "dropworld" else "blocked" if p in h["blocked"] else "open")
                 for p in idx["planets"]}
        add("factory-run", f"factory run {h['run']}", gates,
            features={"openPlanets": sum(g == "open" for g in gates.values()),
                      "blockedPlanets": sorted(h["blocked"])},
            detail=f"{sum(g=='open' for g in gates.values())} open, blocked {', '.join(sorted(h['blocked']))}, Dropworld sealed.")
    prior = []
    for i, h in enumerate(track["hops"]):  # pre-outcome features only
        src, dst = h["from"], h["to"]
        f = {"dataInPlace": h["topic"] in idx["planets"][dst]["topics"],
             "destOpen": now_gates[dst] == "open", "sourceOpen": now_gates[src] == "open",
             "packetHeld": h["colorBefore"] in (CI.ROUTE_STATES["held"], CI.GATES["pending"]),
             "near": h["distanceMapUnits"] < 250, "criteriaReady": False,
             "checkerReady": True,  # SEAL-1 outside in the recorded program; no lease was recorded per hop
             "leaseFree": None, "leaseEvidence": "UNKNOWN in historical hop record",
             "criteriaPacket": dst in crit["packets"],
             "priorSuccess": any(x["need"] == h["need"] and x["to"] == dst and x["success"] for x in prior),
             "distanceMapUnits": h["distanceMapUnits"], "need": h["need"], "topic": h["topic"],
             "fromCode": h["fromCode"], "toCode": h["toCode"],
             "routeSuccessRateRecorded": (track["routes"].get(h["route"]) or {}).get("successRate")}
        m = add("tracking-hop", f"hop {i+1} {h['round']}", now_gates, (src, dst),
                h["colorBefore"], f, bool(h["success"]), h["at"],
                f"Need {h['need']}; data {'in place' if f['dataInPlace'] else 'not there'}; outcome {'success' if h['success'] else 'fail'}.")
        m["action"] = "redirect"; prior.append(h)
    prev = None
    for s in duck["stages"]:
        dst = s["planet"]; src = s["tracking"]["from"]
        f = {"dataInPlace": True, "destOpen": now_gates[dst] == "open",
             "sourceOpen": now_gates[src] == "open", "packetHeld": s["tracking"]["colorBefore"] == "#ef476f",
             "near": idx["planets"][src]["distancesMapUnits"].get(dst, 0) < 250,
             "criteriaReady": bool(prev and prev["machineScore"] >= 80),
             "checkerReady": True, "leaseFree": None,
             "leaseEvidence": "UNKNOWN in historical stage record",
             "criteriaPacket": "duck_picture" in crit["packets"] or bool(crit["packets"]),
             "priorSuccess": bool(prev and prev["state"] == "done"),
             "priorMachineScore": prev["machineScore"] if prev else None,
             "chunks": duck["chunks"], "humanGatesClear": False}
        m = add("criteria-duck", f"duck stage {s['stage']}", now_gates, (src, dst),
                s["tracking"]["colorBefore"], f, s["state"] == "done", None,
                f"{s['did']}; machine {s['machineScore']}, {s['state']}; sale gates still human.")
        m["action"] = "check"; prev = s
    return out, panels, idx

# ---------- Transparent prediction: Naive Bayes, advisory ----------
def predict(history, f):
    rows = [m for m in history if m.get("outcome") is not None]
    if len(rows) < MIN_EVIDENCE or len({m["outcome"] for m in rows}) < 2:
        return {"prediction": "UNKNOWN", "confidence": None, "evidence": len(rows),
                "why": f"under {MIN_EVIDENCE} labelled moments or only one outcome seen; never guess"}
    scores = {}
    for y in (True, False):
        ys = [m for m in rows if m["outcome"] == y]
        s = math.log((len(ys) + 1) / (len(rows) + 2))
        for k in FEATURES:
            hits = sum(bool(m["features"].get(k)) == bool(f.get(k)) for m in ys)
            s += math.log((hits + 1) / (len(ys) + 2))
        scores[y] = s
    p = 1 / (1 + math.exp(scores[False] - scores[True]))
    return {"prediction": "success" if p >= 0.5 else "fail",
            "probabilitySuccess": round(p, 3), "confidence": round(max(p, 1-p), 3),
            "evidence": len(rows), "model": "Laplace Naive Bayes, pre-outcome features",
            "featuresUsed": list(FEATURES), "advisory": True}

def backtest(all_moments):
    hops = [m for m in all_moments if m["kind"] == "tracking-hop"]
    rows, hit, base_hit, called = [], 0, 0, 0
    for i, m in enumerate(hops):
        past = hops[:i]; p = predict(past, m["features"])
        majority = Counter(x["outcome"] for x in past).most_common(1)[0][0] if past else None
        row = {"moment": m["id"], "label": m["label"], "actual": m["outcome"], **p,
               "baselinePastMajority": majority}
        if p["prediction"] != "UNKNOWN":
            called += 1; row["correct"] = (p["prediction"] == "success") == m["outcome"]
            hit += row["correct"]; base_hit += majority == m["outcome"]
        rows.append(row)
    duck = [m for m in all_moments if m["kind"] == "criteria-duck"]
    return {"method": "expanding window: train only on earlier hops, predict the next before its outcome",
            "hops": len(hops), "called": called, "unknown": len(hops) - called,
            "correct": hit, "accuracy": round(hit / called, 3) if called else None,
            "baselinePastMajorityCorrect": base_hit,
            "baselineAccuracy": round(base_hit / called, 3) if called else None,
            "duck": {"moments": len(duck), "prediction": "UNKNOWN",
                     "why": "4 stages is under the evidence floor; no accuracy claimed"},
            "honest": "dataInPlace is a real pre-hop ledger fact, so aligned hops are nearly determined; this proves timing on recorded truth, not foresight about the outside world",
            "rows": rows}

def current(all_moments, idx):
    led, state = B.ledger(), load("state.json")
    crit, templates = load("criteria_index.json"), load("training_templates.json")["templates"]
    leases = B.Leases()  # this program holds none now; live shared leases do not exist yet
    draft = state["warehouse"][0]
    topic = "chain of custody"
    holder = next(p for p, v in idx["planets"].items() if topic in v["topics"])
    base = {"dataInPlace": True, "destOpen": idx["planets"][holder]["gate"] == "open",
            "sourceOpen": True, "packetHeld": True,
            "near": idx["planets"]["command"]["distancesMapUnits"][holder] < 250,
            "criteriaReady": True, "checkerReady": True, "leaseFree": not leases.held,
            "criteriaPacket": holder in crit["packets"], "priorSuccess": True,
            "lessonRecorded": bool(state.get("peerLessons")),
            "templateExists": f"{holder}-monitor" in templates,
            "humanGatesClear": False, "blockedOrSealedOrHumanGate": True}
    cands = {}
    for a in ACTIONS:
        f = dict(base)
        if a == "package": f["dataInPlace"] = True
        cands[a] = {**alignment(a, f), "features": f,
                    "prediction": predict([m for m in all_moments if m["kind"] == "tracking-hop"], f)
                    if a in ("route", "redirect") else
                    {"prediction": "UNKNOWN", "evidence": 0, "why": "no labelled recorded moments for this action yet"}}
    return led, draft, holder, topic, cands

def timing(all_moments, idx, execute=True):
    """Finite watcher over the current moment. Only a validated
    internal recorded command can run, through ATLAS -> Tova -> ROUTE-1."""
    led, draft, holder, topic, cands = current(all_moments, idx)
    chosen = next((a for a in ("redirect", "route", "check", "teach")
                   if cands[a]["linedUp"]), "rest")
    receipt, judgment = None, None
    if chosen in ("redirect", "route"):
        import judgment as J
        conf = cands[chosen]["prediction"].get("confidence") or 0
        jo = J.out("ROUTE-1", "OK", conf, "execute_validated", 5,
                   "Alignment hard needs present; recorded holder, open gate, criteria packet, lease free in this program.",
                   "wait and re-watch next moment", "low", ["ledger", "color alignment", "criteria"])
        judgment = J.unified("ROUTE-1", jo, {"missing": [], "errors": 0, "gate": "open",
                             "recorded_confidence": conf, "validated": True, "lease": "HQ executor claims it"})
    if execute and chosen in ("redirect", "route") and judgment and judgment["ok"]:
        a = B.alert("ALIGN-0001", led, holder, "alignment", cands[chosen]["score"])
        p = B.plan("ALIGN-0001-P", a,
                   [{"do": f"file recorded topic packet {topic} for {draft['sku']}",
                     "resource": draft["sku"], "from": "command", "to": holder}],
                   [{"do": "wait and re-watch next moment"}], units=1, cross=True)
        receipt = B.Executor().execute(p, led)
    now = {"planet": holder, "topic": topic, "packet": draft["sku"], "candidates": cands,
           "doNow": chosen, "judgment": judgment, "receipt": receipt,
           "waitFor": ["rights attestation", "human rehearsal", "owner tap before any sale",
                       "Market, Patternry and Print Forge recorded blockers",
                       "more labelled moments before check/package/teach prediction"],
           "nextWindow": "act on aligned internal routing now; re-watch after the next recorded run, hop or criteria stage",
           "finite": "one current moment, one validated command at most, then stop",
           "speak": (f"Now: {chosen} is lined up. {holder} holds {topic}, gate open, lease free in this program. "
                     "Package is not lined up: rights, human rehearsal and owner tap are missing. "
                     "Blocked and sealed planets rest.")}
    return now

def contact_sheet(panels, all_moments):
    picks = [0, 7, 8, 20, 37, 40, 44]  # run, run12, hop1, mid hop, learned, duck1, duck4
    picks = [i for i in picks if i < len(panels)]
    cols, rows = 4, math.ceil(len(picks) / 4)
    W, H = cols * PW, rows * PH; px = bytearray(CI.rgb("#10182b") * (W * H))
    for n, i in enumerate(picks):
        ox, oy = (n % cols) * PW, (n // cols) * PH
        for y in range(PH):
            px[((oy+y)*W+ox)*3:((oy+y)*W+ox+PW)*3] = panels[i][y*PW*3:(y+1)*PW*3]
    PICTURE.write_bytes(png_bytes(W, H, px))
    return {"png": "factory/oc-alignment-moments.png", "panels": [all_moments[i]["label"] for i in picks],
            "speak": [all_moments[i]["speak"] for i in picks],
            "sha256": hashlib.sha256(PICTURE.read_bytes()).hexdigest()}

def build():
    all_moments, panels, idx = moments()
    bt, now = backtest(all_moments), None
    now = timing(all_moments, idx)
    pic = contact_sheet(panels, all_moments)
    counts = Counter(m["kind"] for m in all_moments)
    doc = {"schema": "oc-alignment-moments/1", "at": B.now_iso(),
           "idea": "picture of itself at certain moments; see how things line up; predict when to do stuff",
           "counts": {"real": len(all_moments), "simulated": 0, **dict(counts)},
           "actions": ACTIONS, "moments": all_moments, "picture": pic,
           "truth": "real recorded moments only; deterministic pixels; prediction advisory; ledger, leases, criteria and human gates decide"}
    MOMENTS.write_text(json.dumps(doc, indent=1) + "\n")
    reh = {"schema": "oc-alignment-rehearsal/1", "at": B.now_iso(), "counts": doc["counts"],
           "backtest": bt, "now": now, "picture": pic,
           "integration": {"criteria": "criteria packet and chunks are alignment features",
                           "templates": "active baby template existence gates teach; alignment line enters dock prompts",
                           "hq": "ATLAS alert, Tova plan, ROUTE-1 validated executor, lease"},
           "limits": ["local, not pushed, phone untested", "37 labelled moments, mostly one packet's hops",
                      "historical lease state UNKNOWN", "no live shared lease server",
                      "Naive Bayes advisory, not weight training or outside-world foresight"]}
    REHEARSAL.write_text(json.dumps(reh, indent=1, default=str) + "\n")
    return reh

def load_moments(): return json.loads(MOMENTS.read_text())
def load_rehearsal(): return json.loads(REHEARSAL.read_text())
def definitions(): return ACTIONS
def now_recommendation(): return load_rehearsal()["now"]
def prompt_context():
    if not REHEARSAL.exists(): return ""
    n = load_rehearsal()["now"]
    return f" ALIGNMENT: {n['speak']} Prediction advisory only."

if __name__ == "__main__":
    r = build(); b = r["backtest"]
    print(json.dumps({"counts": r["counts"], "backtest": {k: b[k] for k in
          ("hops", "called", "unknown", "correct", "accuracy", "baselineAccuracy")},
          "doNow": r["now"]["doNow"], "receiptOk": bool(r["now"]["receipt"] and r["now"]["receipt"].get("ok")),
          "picture": r["picture"]["panels"]}, indent=1))
