#!/usr/bin/env python3
"""OC color shifting, Dec 16 2026 12:30-12:31 AM PST.

Supreme Grand Architect: planets in colors, distance in numbers,
amount of processes in numbers. Teach the machine COLOR SHIFTING: not
one solid color one thing; the color shifts based on productivity, so
more information is inside the picture, the system sees what is going
on, and can predict better.

Exact reversible encoding, internal only:
- HUE stays the planet's recorded base hue, so P-code identity survives.
- LIGHTNESS encodes the recorded productivity band 0-9.
- SATURATION encodes the recorded process band 0-4.
- RING is the gate color (open green, blocked red, sealed purple).
Decode actual pixels back to planet + bands; the ledger numbers
verify. Color is a carrier, never the truth: recorded numbers decide,
human gates never move because a planet got brighter. No UI change
except the one existing overlap filter window reading these words.
"""
import colorsys, hashlib, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import alignment as A, brain_dock as B, color_index as CI, dynamic_map as DM

FAC = B.FAC
OUT, PICTURE = FAC / "color_shift.json", FAC / "oc-color-shift-internal.png"
LIGHTNESS = [round(.22 + i * .05, 2) for i in range(10)]       # band 0-9
SATURATION = [round(.50 + i * .12, 2) for i in range(5)]       # process band 0-4
TEN_PARTS = ["1 base hue identity", "2 recorded productivity numbers",
 "3 process amounts in numbers", "4 lightness band", "5 saturation band",
 "6 gate ring", "7 internal picture", "8 decode actual pixels",
 "9 ledger verification", "10 prediction feature, honest score"]

def process_counts():
    s = json.loads((FAC / "state.json").read_text()); out = {}
    for pid in DM.ORB:
        rows = [x for x in s["physicalStations"]
                if x["name"] == pid or x["name"].startswith(pid + "-") or x["name"].startswith(pid + " ")]
        out[pid] = {"stations": len(rows),
                    "active": sum(x["status"] == "active" for x in rows),
                    "standby": sum(x["status"] != "active" for x in rows),
                    "workers": len(s["planetWork"][pid].get("workers") or []),
                    "triadSeats": 3}
        out[pid]["processes"] = out[pid]["active"] + out[pid]["workers"] + 3
    return out

def metrics(t=0):
    lay, proc = DM.overlays(t), process_counts()
    beats = 0
    f = FAC / "telemetry_passes.jsonl"
    if f.exists(): beats = len([x for x in f.read_text().splitlines() if x])
    out = {}
    for pid, v in lay.items():
        topics, drafts = len(v["packets"]["topics"]), v["packets"]["warehouseDrafts"]
        success = v["success"] or 0.0
        score = (min(topics, 7) / 7 * 3 + min(drafts, 4) / 4 * 2 + success * 3
                 + min(v["routes"]["successful"], 2) / 2 * 1
                 + (proc[pid]["active"] / max(1, proc[pid]["stations"])))
        if v["gates"] == "blocked": score -= 2
        if v["gates"] == "sealed": score = 0
        score = max(0.0, min(9.99, score))
        out[pid] = {"planet": pid, "topics": topics, "drafts": drafts,
                    "hopsIn": v["routes"]["hopsIn"], "successfulHops": v["routes"]["successful"],
                    "successRate": v["success"], "gate": v["gates"],
                    "heartbeatBeatsRecorded": beats, **proc[pid],
                    "productivityScore": round(score, 3), "productivityBand": int(score),
                    "processBand": min(4, proc[pid]["processes"] // 8),
                    "formula": "topics/7*3 + drafts/4*2 + success*3 + successfulHops/2 + activeRatio; blocked -2, sealed 0"}
    return out

def encode(pid, m=None):
    c = CI.load_index()["planets"][pid]; m = m or metrics()[pid]
    h = c["hsl"]["h"] / 360
    r, g, b = colorsys.hls_to_rgb(h, LIGHTNESS[m["productivityBand"]], SATURATION[m["processBand"]])
    hexv = "#%02x%02x%02x" % tuple(round(x * 255) for x in (r, g, b))
    return {"planet": pid, "code": c["codes"]["planet"], "baseHex": c["hex"],
            "baseHue": c["hsl"]["h"], "shiftedHex": hexv,
            "lightness": LIGHTNESS[m["productivityBand"]],
            "saturation": SATURATION[m["processBand"]],
            "ringHex": CI.GATES[m["gate"]], "gate": m["gate"],
            "productivityBand": m["productivityBand"], "processBand": m["processBand"],
            "words": f"{c['codes']['planet']} {c['colorName']}, {c['name']}: productivity band "
                     f"{m['productivityBand']} of 9, {m['processes']} recorded processes, "
                     f"{m['topics']} topics, {m['drafts']} drafts, gate {m['gate']}."}

def decode(hexv):
    r, g, b = [x / 255 for x in CI.rgb(hexv)]
    h, l, s = colorsys.rgb_to_hls(r, g, b); hue = h * 360
    def gap(a): return abs((hue - a + 180) % 360 - 180)
    pid = min(CI.load_index()["planets"],
              key=lambda p: gap(CI.load_index()["planets"][p]["hsl"]["h"]))
    return {"planet": pid, "code": CI.load_index()["planets"][pid]["codes"]["planet"],
            "hueSeen": round(hue, 2),
            "productivityBand": min(range(10), key=lambda i: abs(LIGHTNESS[i] - l)),
            "processBand": min(range(5), key=lambda i: abs(SATURATION[i] - s)),
            "lightnessSeen": round(l, 4), "saturationSeen": round(s, 4)}

def picture_and_blind_test(t=0):
    m = metrics(t); enc = {p: encode(p, m[p]) for p in DM.ORB}
    W, H = 960, 600; px = bytearray(CI.rgb("#10182b") * (W * H)); centers = {}
    def setp(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[(y*W+x)*3:(y*W+x)*3+3] = bytes(CI.rgb(c))
    for pid in DM.ORB:
        x, y = DM.pos(pid, t); centers[pid] = (W//2 + round(x * .62), H//2 + round(y * .62))
    for x in DM.overlap(t)["linedUp"]:
        a, b = centers[x["pair"][0]], centers[x["pair"][1]]
        n = max(abs(b[0]-a[0]), abs(b[1]-a[1]), 1)
        for i in range(n + 1):
            setp(round(a[0]+(b[0]-a[0])*i/n), round(a[1]+(b[1]-a[1])*i/n), "#46536b")
    for pid, (cx, cy) in centers.items():
        r = 15 if pid == "command" else 11
        for y in range(cy-r-5, cy+r+6):
            for x in range(cx-r-5, cx+r+6):
                d = (x-cx)**2 + (y-cy)**2
                if d <= r*r: setp(x, y, enc[pid]["shiftedHex"])
                elif d <= (r+5)**2: setp(x, y, enc[pid]["ringHex"])
    PICTURE.write_bytes(A.png_bytes(W, H, px))
    img = CI.png_read(PICTURE); rows = []
    for pid, (cx, cy) in centers.items():
        seen = CI.pixel(img, cx, cy); ring = CI.pixel(img, cx + (15 if pid == "command" else 11) + 3, cy)
        d = decode(seen)
        rows.append({"planet": pid, "pixel": seen, "ringSeen": ring, "decoded": d,
                     "ledger": m[pid],
                     "ok": d["planet"] == pid and d["productivityBand"] == m[pid]["productivityBand"]
                           and d["processBand"] == m[pid]["processBand"] and ring == enc[pid]["ringHex"]})
    return {"png": "factory/oc-color-shift-internal.png",
            "sha256": hashlib.sha256(PICTURE.read_bytes()).hexdigest(),
            "blindRows": rows, "correct": sum(r["ok"] for r in rows), "of": len(rows)}

def prediction_feature():
    """Honest: does destination productivity band alone call recorded
    hop success? Ledger data-in-place already decides hops; color
    shift adds a visible feature, not magic."""
    m = metrics(); hops = CI.load_tracking()["hops"]
    rows = [{"to": h["to"], "band": m[h["to"]]["productivityBand"], "success": bool(h["success"])}
            for h in hops]
    for th in range(10):
        acc = sum((r["band"] >= th) == r["success"] for r in rows) / len(rows)
        if th == 0 or acc > best[1]: best = (th, acc)
    base = max(sum(r["success"] for r in rows), len(rows) - sum(r["success"] for r in rows)) / len(rows)
    return {"recordedHops": len(rows), "bestBandThreshold": best[0],
            "bandOnlyAccuracy": round(best[1], 4), "majorityBaseline": round(base, 4),
            "honest": "threshold chosen in-sample on 33 hops, not held-out; color shift carries productivity into the picture for alignment and "
                      "teach-back; recorded holder and gates still decide, no better-outcome "
                      "claim past this score"}

# ---------- 10-point shift scale, Dec 16 2026 12:32 AM PST ----------
# "measure color shift, 10 points between when color going to shift or
# 3 points; know when it shifts, what color/intensity before it got to
# that level; predict it's going to turn standard flat/solid red."
SOLID_RED = CI.GATES["blocked"]  # standard flat red #d90429
def shift_scale(pid):
    """All 10 points for this planet, 3 warning points marked."""
    c = CI.load_index()["planets"][pid]; m = metrics()[pid]; rows = []
    for band in range(10):
        mm = dict(m, productivityBand=band)
        e = encode(pid, mm)
        rows.append({"point": band, "scoreFrom": band, "scoreTo": band + 1,
                     "hex": e["shiftedHex"], "lightness": e["lightness"],
                     "intensity": round(e["lightness"] * 100),
                     "warning": band in (1, 2, 3),
                     "words": ("SOLID RED territory: band 0, blocked or sealed ring is flat red/purple"
                               if band == 0 else f"warning point {band}" if band in (1, 2, 3)
                               else f"level {band}")})
    return {"planet": pid, "code": c["codes"]["planet"], "solidRed": SOLID_RED,
            "warningPoints": [3, 2, 1], "points": rows}

def trajectory(pid):
    """Rate from recorded heartbeat passes only. Same recorded state
    across beats = rate 0 = time to shift UNKNOWN, never invented."""
    f = FAC / "telemetry_passes.jsonl"
    passes = [json.loads(x) for x in f.read_text().splitlines() if x] if f.exists() else []
    m = metrics()[pid]
    seen = [{"tick": p["core"]["tick"], "topics": p["core"]["system"][pid]["topics"],
             "drafts": p["core"]["system"][pid]["drafts"],
             "gate": p["core"]["system"][pid]["gate"],
             "score": m["productivityScore"], "band": m["productivityBand"],
             "hex": encode(pid, m)["shiftedHex"]} for p in passes]
    changed = len({(x["topics"], x["drafts"], x["gate"]) for x in seen}) > 1
    s = json.loads((FAC / "state.json").read_text())
    drafts_by_run = [{"run": r, "draftsCumulative": sum(1 for w in s["warehouse"]
                      if w["planet"] == pid and w.get("run", 0) <= r)} for r in range(1, 13)]
    return {"planet": pid, "heartbeat": seen, "stateChangedAcrossBeats": changed,
            "scoreRatePerTick": 0.0 if not changed else None,
            "draftHistoryRecorded": drafts_by_run}

def predict_shift(pid, rate_per_tick=None):
    m = metrics()[pid]; scale = shift_scale(pid); band = m["productivityBand"]
    rate = trajectory(pid)["scoreRatePerTick"] if rate_per_tick is None else rate_per_tick
    down = round(m["productivityScore"] - band, 3)          # score to lose to drop a level
    up = round(band + 1 - m["productivityScore"], 3)
    before = scale["points"][max(0, band - 1)] if band else None
    out = {"planet": pid, "now": {"score": m["productivityScore"], "band": band,
             "hex": encode(pid, m)["shiftedHex"], "intensity": scale["points"][band]["intensity"],
             "gate": m["gate"]},
           "beforeThisLevel": before, "nextLevelUp": scale["points"][min(9, band + 1)],
           "scoreToDropLevel": down, "scoreToGainLevel": up,
           "scoreToSolidRed": m["productivityScore"], "solidRed": SOLID_RED,
           "warning": band in (1, 2, 3), "alreadyRedTerritory": band == 0,
           "ratePerTick": rate}
    if band == 0:
        out.update({"prediction": "ALREADY band 0; ring shows blocked red or sealed purple",
                    "ticksToRed": 0, "confidence": 1.0})
    elif not rate:
        out.update({"prediction": "UNKNOWN time: recorded heartbeat rate is 0, no shift invented",
                    "ticksToRed": None, "ticksToNextLevel": None, "confidence": None,
                    "watch": f"loses {down} score = drops to level {band-1}; loses "
                             f"{m['productivityScore']} or gate blocks = solid red {SOLID_RED}"})
    else:
        out.update({"prediction": "falling" if rate < 0 else "rising",
                    "ticksToRed": round(m["productivityScore"] / abs(rate)) if rate < 0 else None,
                    "ticksToNextLevel": round((down if rate < 0 else up) / abs(rate)),
                    "confidence": .6, "note": "linear rate only; ledger rechecks every beat"})
    return out


def build():
    m = metrics(); pic = picture_and_blind_test()
    doc = {"schema": "oc-color-shift/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
           "encoding": {"hue": "recorded base planet hue", "lightnessBands": LIGHTNESS,
                        "saturationBands": SATURATION, "ring": CI.GATES},
           "planets": {p: {**encode(p, m[p]), "numbers": m[p],
                           "distancesNumbers": {k: v for k, v in DM.matrix().items()
                                                if p in k.split("|")}}
                       for p in DM.ORB},
           "picture": {k: pic[k] for k in ("png", "sha256", "correct", "of")},
           "blindRows": pic["blindRows"], "prediction": prediction_feature(),
           "shiftScales": {p: shift_scale(p) for p in DM.ORB},
           "trajectories": {p: trajectory(p) for p in DM.ORB},
           "shiftPredictions": {p: predict_shift(p) for p in DM.ORB},
           "speak": "Color shifting: hue is the planet, brightness is productivity, "
                    "saturation is processes, ring is the gate. Numbers verify.",
           "limits": "internal local only, not pushed, phone untested; bands are recorded "
                     "productivity, not sales; interface unchanged except the one filter window"}
    OUT.write_text(json.dumps(doc, indent=1) + "\n"); return doc

def load_shift(): return json.loads(OUT.read_text()) if OUT.exists() else build()

if __name__ == "__main__":
    d = build()
    print(json.dumps({"blind": f"{d['picture']['correct']}/{d['picture']['of']}",
        "planets": {p: [v["code"], v["baseHex"], v["shiftedHex"], v["productivityBand"],
                        v["numbers"]["processes"], v["gate"]] for p, v in d["planets"].items()},
        "prediction": d["prediction"]}, indent=1))
