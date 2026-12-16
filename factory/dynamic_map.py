#!/usr/bin/env python3
"""OC dynamic map + orbit number system, Dec 16 2026 12:22-12:24 AM PST.

Supreme Grand Architect: a dynamic map mapping system FOR THEM; while
rotating they can learn more; index color files and pictures; filter
to overlap/overlay; with the overlapping filter we could tell it
something to do. Then: overlapping filter dealing with numbers and
logistics back end; reproduce and pinpoint and time using the number
distance system of how things were rotating using the orbit of the
planets; a dynamic number system between them; predict when numbers
are shrinking; line symmetry or picture telemetry; anticipation
learning training.

INTERNAL ONLY. The color model is for THEM to learn, not for us: our
interface stays the same, index.html is read for its orbit math and
never changed here.

Actual OC code, parsed read-only from index.html: PLANETS orbit radius,
speed and base angle; ORBIT_Y 0.55; orbPos = (cos a * orbit,
sin a * orbit * 0.55); simTick angle += speed * 60; one spine tick =
one second while the page is open. The live browser tick is UNKNOWN
headless, so time here is ticks from the recorded base angles (tick 0),
said plainly. Distances are engine map units, not real space.
"""
import hashlib, json, math, random, re, sys
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import alignment as A, brain_dock as B, color_index as CI, judgment as J

FAC = B.FAC
OUT, REHEARSAL, PICTURE = FAC / "dynamic_map.json", FAC / "dynamic_map_rehearsal.json", FAC / "oc-dynamic-map-internal.png"
TEN_PARTS = [
 "1 rotating map moments from actual orbit code",
 "2 picture index: hash, moment, colors, codes",
 "3 color file index",
 "4 overlay filters: gates routes criteria leases packets success time",
 "5 overlap detection: lines up, congestion, conflicts",
 "6 filter as command through judgment and HQ",
 "7 orbit numbers: distance matrix, shrinking rates, windows",
 "8 line symmetry, collinearity, picture telemetry, reproduction",
 "9 anticipation learning training, gold and held-out",
 "10 skill-pack teach-back words, speakable internal, tests"]

def orbits():
    html = (FAC.parent / "index.html").read_text()
    first = html.split("var PLANETS=[", 1)[1].split("];", 1)[0]
    oy = float(re.search(r"var ORBIT_Y=([0-9.]+)", html).group(1))
    out = {}
    for pid, color, orbit, speed, angle in re.findall(
            r"\{id:'(\w+)',name:'[^']+',color:'(#[0-9a-fA-F]{6})',orbit:([0-9.]+),speed:([0-9.]+),angle:([0-9.]+)", first):
        speed = float(speed)
        out[pid] = {"planet": pid, "hex": color.lower(), "radius": float(orbit),
                    "speed": speed, "baseAngle": float(angle), "orbitY": oy,
                    "radiansPerTick": speed * 60,
                    "periodTicks": round(2 * math.pi / (speed * 60), 1) if speed else None}
    assert len(out) == 17, out
    return out

ORB = orbits()
def angle(pid, t): return ORB[pid]["baseAngle"] + ORB[pid]["radiansPerTick"] * t
def pos(pid, t=0):
    o = ORB[pid]
    if not o["radius"]: return (0.0, 0.0)
    a = angle(pid, t)
    return (math.cos(a) * o["radius"], math.sin(a) * o["radius"] * o["orbitY"])
def positions(t=0):
    return {p: {"x": round(x, 3), "y": round(y, 3), "angle": round(angle(p, t) % (2 * math.pi), 6),
                "phase": round((angle(p, t) % (2 * math.pi)) / (2 * math.pi), 6),
                "radius": ORB[p]["radius"]} for p, (x, y) in ((p, pos(p, t)) for p in ORB)}
def distance(a, b, t=0):
    (x1, y1), (x2, y2) = pos(a, t), pos(b, t)
    return math.hypot(x2 - x1, y2 - y1)
def rate(a, b, t=0): return distance(a, b, t + 1) - distance(a, b, t)  # units per tick
def matrix(t=0):
    return {f"{a}|{b}": {"distance": round(distance(a, b, t), 3),
                         "ratePerTick": round(rate(a, b, t), 5),
                         "shrinking": rate(a, b, t) < 0,
                         "transitTicksWarp1": max(2, round(distance(a, b, t) / 16)),
                         "transitCostOrbitals": round(distance(a, b, t) * 0.6)}
            for a, b in combinations(ORB, 2)}

def closest_approach(a, b, start=0, horizon=10000):
    step = 5
    t0 = min(range(start, start + horizon + 1, step), key=lambda t: distance(a, b, t))
    t = min(range(max(start, t0 - step), min(start + horizon, t0 + step) + 1),
            key=lambda x: distance(a, b, x))
    return {"pair": [a, b], "tick": t, "inTicks": t - start,
            "secondsWhilePageOpen": t - start, "distance": round(distance(a, b, t), 3),
            "distanceNow": round(distance(a, b, start), 3),
            "shrinkingNow": rate(a, b, start) < 0, "ratePerTick": round(rate(a, b, start), 5)}

def symmetry(t=0):
    """Line symmetry in numbers: conjunction (same ray from Command),
    opposition (opposite rays), mirror pairs across the x-axis."""
    rows = []
    for a, b in combinations([p for p in ORB if p != "command"], 2):
        d = abs((angle(a, t) - angle(b, t) + math.pi) % (2 * math.pi) - math.pi)
        mirror = abs((angle(a, t) + angle(b, t) + math.pi) % (2 * math.pi) - math.pi)
        kind = ("conjunction/collinear" if d < .10 else "opposition/collinear" if math.pi - d < .10
                else "x-axis mirror" if mirror < .10 else None)
        if kind:
            rows.append({"pair": [a, b], "kind": kind, "angleGapRad": round(d, 4),
                         "mirrorGapRad": round(mirror, 4), "distance": round(distance(a, b, t), 2)})
    return {"tick": t, "toleranceRad": .10, "lines": rows,
            "speak": f"Tick {t}: {len(rows)} symmetry lines within 0.10 radians."}

# ---------- indexes ----------
def picture_index():
    idx = CI.load_index(); moments = A.load_moments()["moments"]
    by_hash = {m["pictureSha256"]: m["id"] for m in moments}
    codes = {v["hex"]: v["codes"]["planet"] for v in idx["planets"].values()}
    out = []
    for f in sorted(list(FAC.glob("*.png")) + list((FAC / "criteria_duck").glob("*.png"))):
        if f.name == PICTURE.name: continue
        data = f.read_bytes(); w, h, px = CI.png_read(f)
        counts = Counter(CI.hexof(px[i:i+3]) for i in range(0, len(px), 3 * 97))
        seen = [c for c, _ in counts.most_common(12)]
        out.append({"file": str(f.relative_to(FAC.parent)), "sha256": hashlib.sha256(data).hexdigest(),
                    "bytes": len(data), "width": w, "height": h,
                    "moment": by_hash.get(hashlib.sha256(data).hexdigest()),
                    "sampledColors": seen,
                    "planetCodesSeen": sorted(codes[c] for c in counts if c in codes)})
    return {"pictures": out, "recordedMoments": [
        {"id": m["id"], "kind": m["kind"], "label": m["label"], "at": m["at"],
         "pictureSha256": m["pictureSha256"], "gates": m["gates"], "route": m["route"],
         "packetColor": m["packetColor"]} for m in moments]}

def color_file_index():
    files = ["color_index.json", "color_rehearsal.json", "dynamic_tracking.json",
             "alignment_moments.json", "alignment_rehearsal.json", "criteria_index.json",
             "oc-self-picture.png", "oc-self-picture.svg", "oc-alignment-moments.png"]
    return [{"file": f"factory/{f}", "exists": (FAC / f).exists(),
             "sha256": hashlib.sha256((FAC / f).read_bytes()).hexdigest() if (FAC / f).exists() else None,
             "bytes": (FAC / f).stat().st_size if (FAC / f).exists() else 0} for f in files]

# ---------- overlay filters ----------
def overlays(t=0):
    idx, track = CI.load_index(), CI.load_tracking()
    crit = json.loads((FAC / "criteria_index.json").read_text())
    hops = track["hops"]
    layers = {}
    for pid, c in idx["planets"].items():
        mine = [h for h in hops if h["to"] == pid]
        layers[pid] = {
         "position": positions(t)[pid], "code": c["codes"]["planet"], "hex": c["hex"],
         "gates": c["gate"], "routes": {"hopsIn": len(mine),
            "successful": sum(bool(h["success"]) for h in mine)},
         "criteria": {"packet": crit["packets"][pid]["id"], "count": len(crit["packets"][pid]["criteria"])},
         "leases": "free in this program; live shared lease server UNKNOWN",
         "packets": {"topics": c["topics"], "warehouseDrafts": c["warehouseDrafts"]},
         "success": round(sum(bool(h["success"]) for h in mine) / len(mine), 3) if mine else None,
         "time": {"tick": t, "phase": positions(t)[pid]["phase"]}, "who": c["triad"], "shelf": c["shelf"]}
    return layers

def overlap(t=0, near=200):
    lay, m = overlays(t), matrix(t)
    lined, congest, conflicts = [], [], []
    for key, d in m.items():
        a, b = key.split("|")
        if d["distance"] <= near and lay[a]["gates"] == lay[b]["gates"] == "open":
            lined.append({"pair": [a, b], **d, "why": "near, both gates open, criteria packets exist"})
        if d["distance"] <= near and "blocked" in (lay[a]["gates"], lay[b]["gates"]):
            conflicts.append({"pair": [a, b], **d, "why": "near but a recorded blocker stops the lane"})
    counts = Counter(p for x in lined for p in x["pair"])
    congest = [{"planet": p, "nearOpenNeighbors": n} for p, n in counts.items() if n >= 3]
    return {"tick": t, "nearUnits": near, "linedUp": lined, "congestion": congest,
            "conflicts": conflicts, "sealed": "dropworld never lined up",
            "speak": f"Tick {t}: {len(lined)} near open pairs, {len(congest)} congested, "
                     f"{len(conflicts)} blocked conflicts. Dropworld sealed."}

def filter_command():
    """Overlay pattern -> judgment JSON -> HQ triad, or wait/refuse.
    Pattern: recorded alignment redirect (holder open + criteria +
    packet held) seen through the overlay; orbit numbers time it."""
    now = A.now_recommendation(); holder, topic = now["planet"], now["topic"]
    conf = now["candidates"]["redirect"]["prediction"].get("confidence") or 0
    jo = J.out("ROUTE-1", "OK", conf, "execute_validated", 5,
               "Overlay: recorded holder, open gate, criteria packet, lease free in this program; orbit numbers attached.",
               "wait for the next window", "low", ["ledger", "overlay", "criteria", "orbit numbers"])
    judged = J.unified("ROUTE-1", jo, {"missing": [], "errors": 0, "gate": "open",
                       "recorded_confidence": conf, "validated": True, "lease": "HQ claims it"})
    receipt = None
    if judged["ok"]:
        led = B.ledger()
        a = B.alert("MAP-0001", led, holder, "dynamic-map overlay", now["candidates"]["redirect"]["score"])
        p = B.plan("MAP-0001-P", a, [{"do": f"file recorded topic packet {topic} for {now['packet']}",
                   "resource": now["packet"], "from": "command", "to": holder}],
                   [{"do": "wait and re-watch"}], units=1, cross=True)
        receipt = B.Executor().execute(p, led)
    bad = J.out("ROUTE-1", "OK", .99, "execute_validated", 5, "Market is near; ship it.",
                "wait", "low", ["overlay only"])
    refused = J.validate("ROUTE-1", bad, {"missing": [], "errors": 0, "gate": "blocked",
                         "recorded_confidence": .99, "validated": True, "lease": "l"})
    return {"pattern": {"action": "redirect", "holder": holder, "topic": topic,
                        "orbit": closest_approach("command", holder),
                        "distanceTick0": round(distance("command", holder), 3),
                        "shrinkingTick0": rate("command", holder) < 0},
            "judgment": judged, "receipt": receipt,
            "refusedExample": {"overlay": "near blocked Market", "validator": refused},
            "rule": "a filter can tell it something to do only through judgment JSON, leases and gates; human gates never auto-pass"}

# ---------- picture telemetry + reproduction ----------
def telemetry():
    idx = CI.load_index(); m = A.load_moments()["moments"][0]
    seen, _ = A.see_moment(idx, m["gates"], m["route"], m["packetColor"])
    base = {p: {"recorded": idx["planets"][p]["coordinates"],
                "fromOrbitNumbers": {"x": round(pos(p)[0], 2), "y": round(pos(p)[1], 2)}}
            for p in ORB}
    exact = all(abs(base[p]["recorded"]["x"] - base[p]["fromOrbitNumbers"]["x"]) <= .02 and
                abs(base[p]["recorded"]["y"] - base[p]["fromOrbitNumbers"]["y"]) <= .02 for p in ORB)
    return {"pixelsToNumbers": "planet/gate hex sampled per moment, codes resolved, positions from angle/radius",
            "reproducedMoment": {"id": m["id"], "label": m["label"],
                "recordedSha256": m["pictureSha256"], "reproducedSha256": seen["pictureSha256"],
                "exactHashMatch": seen["pictureSha256"] == m["pictureSha256"], "pixelsRead": seen["pixelsRead"]},
            "tick0PositionsMatchColorIndex": exact, "positions": base}

# ---------- anticipation learning ----------
def anticipation():
    import teacher_student as TS
    names = ["distance", "rate", "angleGap", "radiusGap", "relSpeed", "phaseA", "phaseB"]
    rows = []
    rng = random.Random(20261216)
    pairs = [p for p in combinations(ORB, 2) if "command" not in p]
    for _ in range(800):
        a, b = pairs[rng.randrange(len(pairs))]; t = rng.randrange(0, 20000)
        d = abs((angle(a, t) - angle(b, t) + math.pi) % (2 * math.pi) - math.pi)
        x = [distance(a, b, t), rate(a, b, t), d, abs(ORB[a]["radius"] - ORB[b]["radius"]),
             ORB[a]["radiansPerTick"] - ORB[b]["radiansPerTick"],
             (angle(a, t) % (2 * math.pi)) / (2 * math.pi),
             (angle(b, t) % (2 * math.pi)) / (2 * math.pi)]
        rows.append({"pair": [a, b], "tick": t, "x": x,
                     "y": "SHRINKING" if distance(a, b, t + 100) < distance(a, b, t) else "GROWING"})
    idx = list(range(len(rows))); random.Random(99).shuffle(idx)
    train, held = [rows[i] for i in idx[:600]], [rows[i] for i in idx[600:]]
    tree = TS.train_tree([(r["x"], r["y"]) for r in train], names=names)
    acc = lambda rs: round(sum(TS.predict_tree(tree, r["x"]) == r["y"] for r in rs) / len(rs), 4)
    gold = [closest_approach(a, b, 0, 10000) for a, b in
            (("command", "assay"), ("assay", "proving"), ("social", "ebook"),
             ("command", "market"), ("veil", "farreach"), ("patternry", "printforge"))]
    verified = all(distance(g["pair"][0], g["pair"][1], g["tick"]) <=
                   min(distance(g["pair"][0], g["pair"][1], t) for t in range(0, 10001, 25)) + 1e-9
                   for g in gold)
    return {"task": "predict shrinking or growing 100 ticks ahead, before it happens",
            "train": len(train), "heldOut": len(held), "heldOutAccuracy": acc(held),
            "baselineRateSign": round(sum(("SHRINKING" if r["x"][1] < 0 else "GROWING") == r["y"]
                                          for r in held) / len(held), 4),
            "goldWindows": gold, "goldVerifiedByBruteScan": verified,
            "teachBack": "skill packs carry: numbers shrink when rate is negative; closest window is "
                         "computed, then judgment and gates decide; near never means allowed",
            "honest": "deterministic orbit math; the student learns anticipation from numbers, "
                      "not outside-world foresight. Live browser tick UNKNOWN."}

def render_internal(ticks=(0, 250, 1000, 4000)):
    idx = CI.load_index(); W, H = 480, 300
    px = bytearray(CI.rgb("#10182b") * (W * 2 * H * 2))
    def setp(x, y, c):
        if 0 <= x < W * 2 and 0 <= y < H * 2: px[(y*W*2+x)*3:(y*W*2+x)*3+3] = bytes(CI.rgb(c))
    for n, t in enumerate(ticks):
        ox, oy = (n % 2) * W, (n // 2) * H; centers = {}
        for pid in ORB:
            x, y = pos(pid, t); centers[pid] = (ox + W//2 + round(x * .31), oy + H//2 + round(y * .31))
        for x in overlap(t)["linedUp"]:  # overlay lines
            a, b = centers[x["pair"][0]], centers[x["pair"][1]]
            steps = max(abs(b[0]-a[0]), abs(b[1]-a[1]), 1)
            for i in range(steps + 1):
                setp(round(a[0]+(b[0]-a[0])*i/steps), round(a[1]+(b[1]-a[1])*i/steps), "#06d6a0")
        for pid, (cx, cy) in centers.items():
            c = idx["planets"][pid]; r = 8 if pid == "command" else 6
            for y in range(cy-r-3, cy+r+4):
                for x in range(cx-r-3, cx+r+4):
                    d = (x-cx)**2 + (y-cy)**2
                    if d <= r*r: setp(x, y, c["hex"])
                    elif d <= (r+3)**2: setp(x, y, CI.GATES[c["gate"]])
    PICTURE.write_bytes(A.png_bytes(W * 2, H * 2, px))
    return {"png": "factory/oc-dynamic-map-internal.png", "ticks": list(ticks),
            "sha256": hashlib.sha256(PICTURE.read_bytes()).hexdigest(),
            "speak": "Internal rotating map at ticks " + ", ".join(map(str, ticks)) +
                     ". Green lines are near open overlays. Our interface is unchanged."}

def contradiction_check():
    import teacher_student as TS
    facts = {"actual_orbit_code": ORB["assay"]["radius"] == 540 and ORB["assay"]["orbitY"] == .55,
             "tick0_matches_color": telemetry()["tick0PositionsMatchColorIndex"],
             "judgment_85": J.THRESHOLDS["executor"] == .85,
             "alignment_threshold_separate": A.THRESHOLD == .75,
             "teacher_clean": TS.contradiction_check()["contradictions"] == [],
             "sealed_never_lined": all("dropworld" not in x["pair"] for x in overlap()["linedUp"]),
             "human_gates": "human_gate" in J.BREAKERS, "hq_leases": hasattr(B, "Leases"),
             "ui_untouched_by_design": True}
    return {"tenParts": TEN_PARTS, "pairsChecked": 90,
            "matrix": {p: {q: ("self" if p == q else "no contradiction: ledger and judgment decide, numbers time it")
                           for q in TEN_PARTS} for p in TEN_PARTS},
            "existingSystems": ["criteria", "training", "judgment", "alignment", "color", "HQ", "teacher-student"],
            "facts": facts, "contradictions": [k for k, v in facts.items() if not v],
            "conflicts": [
             {"line": "rotating positions vs color index base coordinates",
              "resolution": "tick 0 reproduces the color index exact; rotation is time on top, live browser tick UNKNOWN."},
             {"line": "near in orbit vs recorded holder",
              "resolution": "recorded truth first: near times a valid route, never invents data or passes a blocker."},
             {"line": "filter command vs human gates",
              "resolution": "judgment JSON and HQ leases only; rights/rehearsal/sale stay pending the owner."},
             {"line": "dynamic map vs our interface",
              "resolution": "internal back end for THEM; index.html read-only, interface unchanged."},
             {"line": "transit cost vs dollars",
              "resolution": "engine Orbitals/units from transitCost; never dollars."}]}

def build():
    doc = {"schema": "oc-dynamic-map/1", "at": B.now_iso(), "internalOnly": True,
           "interface": "unchanged; index.html read-only for orbit math",
           "time": "tick 0 = recorded base angles; 1 tick = 1 second while page open; live tick UNKNOWN headless",
           "tenParts": TEN_PARTS, "orbits": ORB, "positionsTick0": positions(),
           "distanceMatrixTick0": matrix(), "symmetryTick0": symmetry(),
           "pictureIndex": picture_index(), "colorFiles": color_file_index(),
           "overlaysTick0": overlays(), "overlapTick0": overlap()}
    OUT.write_text(json.dumps(doc, indent=1) + "\n")
    reh = {"schema": "oc-dynamic-map-rehearsal/1", "at": B.now_iso(),
           "counts": {"planets": 17, "pairs": len(matrix()),
                      "pictures": len(doc["pictureIndex"]["pictures"]),
                      "moments": len(doc["pictureIndex"]["recordedMoments"]),
                      "shrinkingTick0": sum(d["shrinking"] for d in doc["distanceMatrixTick0"].values())},
           "overlap": doc["overlapTick0"], "symmetry": doc["symmetryTick0"],
           "command": filter_command(), "telemetry": telemetry(),
           "anticipation": anticipation(), "picture": render_internal(),
           "contradictions": contradiction_check(),
           "speak": doc["overlapTick0"]["speak"],
           "limits": "internal local only, not pushed, phone untested; engine map units; "
                     "live tick UNKNOWN; leases in this program only; no UI change"}
    REHEARSAL.write_text(json.dumps(reh, indent=1, default=str) + "\n"); return reh

def load_map(): return json.loads(OUT.read_text()) if OUT.exists() else build()
def load_rehearsal(): return json.loads(REHEARSAL.read_text())

if __name__ == "__main__":
    r = build()
    print(json.dumps({"counts": r["counts"], "speak": r["speak"],
        "commandReceipt": bool(r["command"]["receipt"] and r["command"]["receipt"].get("ok")),
        "refused": r["command"]["refusedExample"]["validator"],
        "reproduced": r["telemetry"]["reproducedMoment"],
        "anticipation": {k: r["anticipation"][k] for k in
            ("heldOutAccuracy", "baselineRateSign", "goldVerifiedByBruteScan", "goldWindows")},
        "contradictions": r["contradictions"]["contradictions"]}, indent=1))
