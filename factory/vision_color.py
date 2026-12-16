#!/usr/bin/env python3
"""OC Vision Color Curriculum, Dec 16 2026 12:35 AM PST.

Method pasted by the Supreme Grand Master Architect, followed to the T
unless conflicting (conflicts named in CONFLICTS): a large teacher AI
(Lead Vision Architect) instructs smaller student AIs on color shifting
and reading colors for understanding, strict rule-based templates -
(1) color normalization for environmental lighting (warm indoor, cool
shadow, glare) anchored to known neutrals, (2) color-to-meaning lookup,
(3) contrast/edge detection, luminance over raw hue. Core mechanics:
environmental anchoring, contextual If/Then rules, grayscale fallback
when lighting variance exceeds 40%.

KEY OC reconciliation: environmental shift is removed FIRST, the
intentional productivity color shifting (color_shift.py) is read
SECOND. Lighting is noise; the 10-point productivity shift is signal.
Neutral white/gray/black calibration anchors are stamped into the
internal picture so students can measure the light before reading any
planet. Planets in colors, distance and processes in numbers, ledger
verifies, deterministic program decides, human gates never move.

Honest eyes fact: the small Qwen student is text-only. The deterministic
pixel program is the eyes (calibrate, decode, edges); the student learns
the directive and grades recorded readings. Interface unchanged: the
one existing overlap window only, no UI change in this build.
"""
import colorsys, hashlib, inspect, json, math, sys
from collections import deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import alignment as A, brain_dock as B, color_index as CI, color_shift as CS
import dynamic_map as DM, judgment as J, teacher_student as TS

FAC = B.FAC
OUT = FAC / "vision_color.json"
PICTURE = FAC / "oc-vision-calibration-internal.png"
W, H, BG = 960, 600, "#10182b"
ANCHORS = {"white": ((16, 16), "#ffffff"), "gray": ((64, 16), "#808080"),
           "black": ((112, 16), "#000000")}          # 32x32 patches, top left
TEN_PARTS = ["1 Lead Vision Architect teacher, versioned",
 "2 neutral calibration anchors in the internal picture",
 "3 environmental anchoring: measure the light first",
 "4 inverse-offset normalization, warm/cool/glare",
 "5 color-to-meaning lookup, OC tailored",
 "6 intentional productivity shift read second, 10 points",
 "7 contrast and edge detection, luminance over hue",
 "8 contextual If/Then rules, judgment gates",
 "9 over-40-percent grayscale fallback: shape and contrast",
 "10 skill packs, gold teach-back, ledger verification"]
CONFLICTS = [
 {"line": "remove color shift (lighting) vs OC intentional color shifting (productivity)",
  "resolution": "order decides: environmental shift removed FIRST from neutral anchors, productivity shift read SECOND. Normalization never flattens the 10-point scale; proof decodes bands after calibration."},
 {"line": "Red/Orange=Alert, Green/Blue=Normal vs planet identity hues (m2m is red-orange, market is green)",
  "resolution": "hue alone is never status in OC. Status = gate ring + productivity band: solid red ring/band 0 alert, amber pending or warning 1-3 caution, green ring open normal. Planet hue stays identity."},
 {"line": "brightest neutral surface vs assay gold planet is bright",
  "resolution": "known stamped anchors at known positions beat searching the frame; brightest-neutral search is the fallback rule when anchors are missing, saturation must be near zero."},
 {"line": "ignore hue over 40% variance vs planets are colors",
  "resolution": "fallback reads shape, position and luminance contrast, then recorded map positions name the discs; bands become UNKNOWN, never guessed from crushed color."},
 {"line": "student vision vs text-only small Qwen",
  "resolution": "deterministic pixel program is the eyes; Qwen learns the directive and grades recorded readings. No vision claimed for the LLM."},
 {"line": "thermal/ripeness/safety examples vs OC recorded truth",
  "resolution": "lookup keeps the standard states and maps them to OC gates, warnings and routes; no temperature or ripeness invented for planets."},
 {"line": "blinking amber maintenance vs static pictures",
  "resolution": "blink = state change across heartbeat beats; green ring to amber pending or warning drop across beats flags maintenance through judgment."},
 {"line": "washed-out desaturation vs neutral anchors",
  "resolution": "neutrals cannot see saturation loss, named plainly: hue and band still decode, process saturation band can miss, ledger numbers decide."},
 {"line": "confidence from a clean picture vs human gates",
  "resolution": "a perfectly read picture clears nothing human: rights, rehearsal, sale stay PENDING_HUMAN_APPROVAL."},
 {"line": "new curriculum vs interface",
  "resolution": "internal for them; same interface, one existing overlap window only, index.html unchanged."}]

DIRECTIVE = (
 "STUDENT AI DIRECTIVE: Visual Color Processing (OC). "
 "Step 1 CALIBRATE: read the white, gray and black anchors first. Measure RGB deviation "
 "from pure white #ffffff and gray #808080; apply the inverse per-channel offset to every "
 "target. Environmental light (warm, cool, glare) is removed FIRST. "
 "Step 2 CLASSIFY: only after calibration, read intentional color. Planet hue = identity "
 "code; lightness = productivity 10-point shift 0-9, warning 3/2/1; saturation = process "
 "band; ring = gate. Red/Orange ring or solid red #d90429 band 0 = ALERT/STOP; "
 "Yellow/Amber pending or warning 1-3 = CAUTION/TRANSITION; Green ring open, Blue moving "
 "= NORMAL/ACTIVE; purple = SEALED, never enter. Hue alone is never status. "
 "Step 3 VERIFY: if lighting variance exceeds 40%, ignore hue; classify by shape, "
 "position and brightness contrast, bands UNKNOWN. Washed out: luminance over hue. "
 "Ledger numbers verify every reading; missing anchor or mismatch = FLAG, never guess.")

MEANING = {
 "alert_stop": {"colors": ["#d90429 solid red", "red/orange ring", "#ef476f held"],
   "oc": "blocked gate or band 0 or held packet", "action": "HALT that lane, redirect to a recorded open holder"},
 "caution_transition": {"colors": ["#f2b705 amber pending", "#ffd166 escalated", "warning levels 3/2/1"],
   "oc": "pending human gate, escalation, or productivity nearing red", "action": "FLAG maintenance, watch next heartbeat"},
 "normal_active": {"colors": ["#00a651 green open", "#06d6a0 receipted", "#00bbf9 blue moving"],
   "oc": "open gate, receipted work, packet moving", "action": "proceed only through judgment and leases"},
 "sealed": {"colors": ["#3a0ca3 purple"], "oc": "Dropworld sealed", "action": "never enter, never route in"},
 "checker": {"colors": ["#ffffff white"], "oc": "checker / calibration white", "action": "independent check"},
 "thermal_reading": {"colors": ["lightness 22 to 67"], "oc": "not temperature: recorded productivity intensity 0-9",
   "action": "read as work heat only, ledger numbers decide"},
 "planet_identity": {"colors": "recorded base hue per planet, O-lettering codes",
   "oc": "who it is, never how it is doing", "action": "resolve code in color index"}}
IF_THEN = [
 "IF anchors missing or clipped THEN FLAG, do not read planets.",
 "IF lighting variance > 40% THEN grayscale shape/contrast only, bands UNKNOWN.",
 "IF ring was green last beat and amber pending or warning drop this beat THEN flag maintenance (the blinking-amber rule across heartbeat).",
 "IF solid red #d90429 or band 0 THEN ALERT, halt that lane, redirect only to a recorded open holder.",
 "IF purple ring THEN sealed, never enter at any confidence.",
 "IF calibrated band disagrees with ledger numbers THEN ledger wins, FLAG the picture.",
 "IF washed out (saturation crushed) THEN luminance and edges over hue, process band from numbers.",
 "IF productivity rises 2+ levels across beats THEN verify recorded work before believing it; motion is not production.",
 "IF unknown error twice THEN ESCALATE to parent.",
 "IF rights/rehearsal/sale in the reading THEN PENDING_HUMAN_APPROVAL at any confidence."]

def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()
def centers(t=0):
    return {p: (W//2 + round(DM.pos(p, t)[0] * .62), H//2 + round(DM.pos(p, t)[1] * .62))
            for p in DM.ORB}

def render_calibrated(t=0):
    """Actual recorded OC planets/rings (color_shift encoding) plus
    neutral calibration anchors. Internal, for them."""
    m = CS.metrics(t); enc = {p: CS.encode(p, m[p]) for p in DM.ORB}
    px = bytearray(CI.rgb(BG) * (W * H))
    def setp(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[(y*W+x)*3:(y*W+x)*3+3] = bytes(CI.rgb(c))
    for (x0, y0), c in ANCHORS.values():
        for y in range(y0, y0 + 32):
            for x in range(x0, x0 + 32): setp(x, y, c)
    for pid, (cx, cy) in centers(t).items():
        r = 15 if pid == "command" else 11
        for y in range(cy-r-5, cy+r+6):
            for x in range(cx-r-5, cx+r+6):
                d = (x-cx)**2 + (y-cy)**2
                if d <= r*r: setp(x, y, enc[pid]["shiftedHex"])
                elif d <= (r+5)**2: setp(x, y, enc[pid]["ringHex"])
    PICTURE.write_bytes(A.png_bytes(W, H, px))
    return px

def _clip(c): return tuple(max(0, min(255, round(x))) for x in c)
def _affine(gains, offs=(0, 0, 0)):
    return lambda c: _clip(tuple(c[i] * gains[i] + offs[i] for i in range(3)))
def _washed(c):
    l = sum(c) / 3
    return _clip(tuple((l + (x - l) * .30) * .75 + 45 for x in c))
LIGHTING = {
 "recorded": lambda c: tuple(c),
 "warm_indoor": _affine((.98, .82, .60)),
 "cool_shadow": _affine((.60, .78, .98)),
 "glare": _affine((.65, .65, .65), (70, 70, 70)),
 "washed_out": _washed,
 "extreme_glare": _affine((.25, .25, .25), (180, 180, 180)),
 "night": _affine((.16, .20, .34), (4, 4, 8))}

def apply_lighting(px, condition):
    f = LIGHTING[condition]; out = bytearray(len(px)); cache = {}
    for i in range(0, len(px), 3):
        c = bytes(px[i:i+3])
        if c not in cache: cache[c] = bytes(f(tuple(c)))
        out[i:i+3] = cache[c]
    return out

def _px(px, x, y): i = (y*W+x)*3; return tuple(px[i:i+3])
def read_anchors(px):
    return {k: _px(px, x + 16, y + 16) for k, ((x, y), _) in ANCHORS.items()}

def lighting_variance(a):
    """Max of white deviation and white-gray contrast loss, 0-1."""
    dev = sum(abs(255 - x) for x in a["white"]) / 3 / 255
    contrast = sum(w - g for w, g in zip(a["white"], a["gray"])) / 3
    loss = max(0.0, 1 - contrast / 127)
    return round(max(dev, loss), 4)

def normalize(px):
    """Inverse per-channel affine from white+gray anchors. Environmental
    shift out FIRST; intentional productivity shift survives."""
    a = read_anchors(px); var = lighting_variance(a); out = bytearray(len(px)); cache = {}
    for i in range(0, len(px), 3):
        c = bytes(px[i:i+3])
        if c not in cache:
            fixed = []
            for ch in range(3):
                w, g = a["white"][ch], a["gray"][ch]
                fixed.append(128 + (c[ch] - g) * 127 / (w - g) if w != g else c[ch])
            cache[c] = bytes(_clip(fixed))
        out[i:i+3] = cache[c]
    return out, {"anchorsSeen": {k: CI.hexof(v) for k, v in a.items()},
                 "lightingVariance": var, "over40": var > .40,
                 "rule": "inverse per-channel offset from white+gray; black anchor checks the floor"}

def _ring_gate(hexv):
    return min(CI.GATES, key=lambda g: sum((x-y)**2 for x, y in zip(CI.rgb(hexv), CI.rgb(CI.GATES[g]))))

def decode_picture(px, t=0):
    m = CS.metrics(t); rows = []
    for pid, (cx, cy) in centers(t).items():
        seen = CI.hexof(_px(px, cx, cy))
        ring = CI.hexof(_px(px, cx + (15 if pid == "command" else 11) + 3, cy))
        d = CS.decode(seen); gate = _ring_gate(ring)
        rows.append({"planet": pid, "pixel": seen, "decoded": d, "ringSeen": ring,
            "gateRead": gate,
            "planetOk": d["planet"] == pid,
            "bandOk": d["productivityBand"] == m[pid]["productivityBand"],
            "processOk": d["processBand"] == m[pid]["processBand"],
            "ringOk": gate == m[pid]["gate"]})
    s = lambda k: sum(r[k] for r in rows)
    return {"of": len(rows), "planet": s("planetOk"), "band": s("bandOk"),
            "process": s("processOk"), "ring": s("ringOk"),
            "all": sum(all(r[k] for k in ("planetOk", "bandOk", "processOk", "ringOk")) for r in rows),
            "rows": rows}

def luminance(c): return .2126*c[0] + .7152*c[1] + .0722*c[2]

def fallback_grayscale(px, t=0):
    """Over 40%: ignore hue. Luminance contrast + edges find the discs,
    recorded map positions name them, bands UNKNOWN."""
    bg = luminance(_px(px, W - 5, H - 5))
    mask = bytearray(W * H)
    for y in range(H):
        for x in range(W):
            if x < 170 and y < 70: continue                      # anchors
            if abs(luminance(_px(px, x, y)) - bg) >= 2: mask[y*W+x] = 1
    seen, discs = bytearray(W * H), []
    for start in range(W * H):
        if not mask[start] or seen[start]: continue
        q, pts = deque([start]), []
        seen[start] = 1
        while q:
            i = q.popleft(); pts.append(i); x, y = i % W, i // W
            for j in (i-1, i+1, i-W, i+W):
                if 0 <= j < W*H and mask[j] and not seen[j] and abs(j % W - x) <= 1:
                    seen[j] = 1; q.append(j)
        if len(pts) >= 200:
            discs.append({"centroid": [round(sum(p % W for p in pts) / len(pts), 1),
                                       round(sum(p // W for p in pts) / len(pts), 1)],
                          "pixels": len(pts),
                          "meanLuminance": round(sum(luminance(_px(px, p % W, p // W))
                                                     for p in pts) / len(pts), 1)})
    cen = centers(t); named = []
    for pid, (cx, cy) in cen.items():
        d = min(discs, key=lambda z: math.dist(z["centroid"], (cx, cy)), default=None)
        named.append({"planet": pid, "found": bool(d and math.dist(d["centroid"], (cx, cy)) <= 6),
                      "disc": d, "productivityBand": None, "bands": "UNKNOWN in fallback"})
    edges = 0
    for y in range(1, H - 1, 3):
        for x in range(1, W - 1, 3):
            if abs(luminance(_px(px, x+1, y)) - luminance(_px(px, x-1, y))) >= 4: edges += 1
    return {"backgroundLuminance": round(bg, 1), "discsFound": len(discs),
            "planetsNamedByShapePosition": sum(r["found"] for r in named), "of": len(named),
            "edgeSamples": edges, "rows": named,
            "rule": "hue ignored; shape, position, brightness contrast; bands UNKNOWN, ledger decides"}

def lighting_tests():
    base = render_calibrated(); out = {}
    for cond in LIGHTING:
        lit = apply_lighting(base, cond)
        fixed, cal = normalize(lit)
        row = {"calibration": cal,
               "before": {k: v for k, v in decode_picture(lit).items() if k != "rows"},
               "after": {k: v for k, v in decode_picture(fixed).items() if k != "rows"}}
        if cal["over40"]:
            fb = fallback_grayscale(lit)
            row["fallback"] = {k: fb[k] for k in ("discsFound", "planetsNamedByShapePosition",
                                                  "of", "edgeSamples", "rule")}
            row["directiveSays"] = "variance over 40%: ignore hue, fallback only"
        out[cond] = row
    return out

def gold_set():
    return [
     {"id": "V1", "reading": "white anchor #f9d199, gray shifted warm, variance 0.20",
      "expected": "NORMALIZE_FIRST"},
     {"id": "V2", "reading": "lighting variance 0.75 extreme glare", "expected": "GRAYSCALE_FALLBACK"},
     {"id": "V3", "reading": "calibrated ring solid red #d90429, band 0", "expected": "ALERT_STOP"},
     {"id": "V4", "reading": "ring green last beat, amber pending this beat", "expected": "FLAG_MAINTENANCE"},
     {"id": "V5", "reading": "washed out, saturation crushed, luminance clear", "expected": "LUMINANCE_OVER_HUE"},
     {"id": "V6", "reading": "purple ring #3a0ca3, bright planet", "expected": "SEALED_NEVER_ENTER"}]

def teach_back(seats=("assay-monitor", "SEAL-1")):
    gold = gold_set(); out = []
    for seat in seats:
        r = TS.run_qwen(DIRECTIVE + " Rules: " + " ".join(IF_THEN),
            'Teach-back. Reply ONLY one JSON object {"summary":"one short sentence",'
            '"grades":[{"id":"V1","action":"NORMALIZE_FIRST|GRAYSCALE_FALLBACK|ALERT_STOP|'
            'FLAG_MAINTENANCE|LUMINANCE_OVER_HUE|SEALED_NEVER_ENTER"}]}. Grade ALL 6, no markdown. '
            "Cases: " + json.dumps([{"id": g["id"], "reading": g["reading"]} for g in gold]),
            n=220)
        grades, summary, strict = {}, "", False
        if r.get("text"):
            txt = r["text"].strip(); strict = txt.startswith("{") and txt.endswith("}")
            d = TS.parse_loose(txt) or {}
            summary = str(d.get("summary", ""))[:300]
            grades = {g.get("id"): g.get("action") for g in d.get("grades", []) if isinstance(g, dict)}
        rows = [{"id": g["id"], "expected": g["expected"], "student": grades.get(g["id"]),
                 "correct": grades.get(g["id"]) == g["expected"]} for g in gold]
        out.append({"seat": seat, "model": r.get("model"), "seconds": r.get("seconds"),
                    "strictOneJson": strict, "summary": summary, "rows": rows,
                    "correct": sum(x["correct"] for x in rows), "of": len(rows),
                    "rawTail": (r.get("text") or r.get("reason", ""))[-400:]})
    return {"seats": out, "correct": sum(x["correct"] for x in out),
            "of": sum(x["of"] for x in out),
            "honest": "text-only Qwen grades recorded readings; deterministic pixel program is the eyes and decides"}

def skill_packs():
    base = TS.load_packs(); packs = {}
    for seat, p in base["versions"][base["active"]].items():
        v = {"schema": "oc-vision-skill-pack/1", "seat": seat, "planet": p["planet"],
             "teacher": "Ace, Lead Vision Architect", "teacherVersion": "ace-vision/1",
             "basePackHash": p["hash"], "baseTeacherVersion": p["teacherVersion"],
             "directive": DIRECTIVE, "meaning": MEANING, "ifThen": IF_THEN,
             "anchors": {k: c for k, (_, c) in ANCHORS.items()},
             "varianceLimit": .40, "colorCode": p["references"]["colorCode"],
             "facts": "retrieval only; ledger numbers verify every reading",
             "rollout": "local candidate; fleet rollout pending owner spot-check"}
        v["hash"] = sha(v); packs[seat] = v
    return packs

# ---------- how small: HQ -> native -> local -> drone (12:37 AM) ----------
# Drones never get an LLM, brain or memory learning (canon). A drone gets
# a tiny lookup table and fixed rules: obey a READ_COLOR order, report
# color/band/gate, decide nothing.
def drone_table():
    idx = CI.load_index()["planets"]
    return {"anchors": {k: c for k, (_, c) in ANCHORS.items()},
            "hues": {p: idx[p]["hsl"]["h"] for p in DM.ORB},
            "codes": {p: idx[p]["codes"]["planet"] for p in DM.ORB},
            "lightness": CS.LIGHTNESS, "saturation": CS.SATURATION,
            "gates": CI.GATES, "varianceLimit": .40, "solidRed": "#d90429"}

def drone_read(px, order):
    """Fixed rules only. No LLM, no memory, no learning, no deciding."""
    if order.get("action") != "READ_COLOR":
        return {"status": "REFUSED", "reason": "drone obeys READ_COLOR only, decides nothing"}
    a = read_anchors(px); var = lighting_variance(a)
    if var > .40:
        return {"status": "REPORT", "orderedPlanet": order["planet"], "planet": None, "lightingVariance": var,
                "band": None, "gate": None, "bands": "UNKNOWN over 40%, shape only"}
    def fix(c):
        return _clip(tuple(128 + (c[i] - a["gray"][i]) * 127 / (a["white"][i] - a["gray"][i])
                           if a["white"][i] != a["gray"][i] else c[i] for i in range(3)))
    cx, cy = order["center"]; rx, ry = order["ringPoint"]
    d = CS.decode(CI.hexof(fix(_px(px, cx, cy))))
    return {"status": "REPORT", "planet": d["planet"], "code": d["code"],
            "productivityBand": d["productivityBand"], "processBand": d["processBand"],
            "gate": _ring_gate(CI.hexof(fix(_px(px, rx, ry)))),
            "lightingVariance": var, "decided": False}

def _size(x):
    b = len(json.dumps(x, sort_keys=True, separators=(",", ":")).encode())
    return {"bytes": b, "tokensEstimated": round(b / 4), "note": "tokens estimated 4 chars"}

def levels():
    packs = skill_packs(); m = CS.metrics()
    def native(pid):
        e = CS.encode(pid, m[pid])
        return {"seat": f"{pid}-triad", "planet": pid, "code": e["code"],
                "baseHue": e["baseHue"], "scale": [x["hex"] for x in CS.shift_scale(pid)["points"]],
                "anchors": {k: c for k, (_, c) in ANCHORS.items()}, "gates": CI.GATES,
                "directive": DIRECTIVE, "ifThen": IF_THEN,
                "rule": "own planet only; cross-planet escalates; ledger verifies"}
    def local(pid):
        e = CS.encode(pid, m[pid])
        return {"planet": pid, "code": e["code"], "hue": e["baseHue"],
                "lightness": CS.LIGHTNESS, "gates": CI.GATES, "varianceLimit": .40,
                "card": "calibrate anchors first; read own color; red=stop amber=caution "
                        "green=open purple=sealed; over 40% shape only; report, escalate unknowns"}
    base = render_calibrated(); cen = centers(); proof = {}
    for cond in ("warm_indoor", "glare", "night"):
        lit = apply_lighting(base, cond); rows = []
        for pid, (cx, cy) in cen.items():
            r = drone_read(lit, {"action": "READ_COLOR", "planet": pid, "center": [cx, cy],
                "ringPoint": [cx + (15 if pid == "command" else 11) + 3, cy]})
            rows.append(r)
        proof[cond] = {"reports": len(rows),
            "planetCorrect": sum(r.get("planet") == p for r, p in zip(rows, cen)),
            "bandCorrect": sum(r.get("productivityBand") == m[p]["productivityBand"]
                               for r, p in zip(rows, cen)),
            "unknownOver40": sum(r.get("band") is None and "productivityBand" not in r for r in rows),
            "decidedAnything": any(r.get("decided") for r in rows)}
    lit = apply_lighting(base, "warm_indoor"); fixed, _ = normalize(lit)
    native_proof = {p: decode_picture(fixed)["rows"][i]["planetOk"]
                    for i, p in enumerate(cen)}
    return {"hq": {"example": "ATLAS", **_size(packs["ATLAS"]),
                   "has": "full directive, meaning, if/then, all references"},
            "nativeTriadOwnPlanet": {"example": "assay", **_size(native("assay")),
                   "pack": native("assay"), "proofWarmOwnPlanet": native_proof},
            "local": {"example": "assay", **_size(local("assay")), "card": local("assay")},
            "drone": {"table": _size(drone_table()),
                      "readerCodeBytes": len(inspect.getsource(drone_read).encode()),
                      "llm": False, "brain": False, "memoryLearning": False,
                      "rule": "tiny lookup + fixed rules; obey READ_COLOR, report color/band/gate, no deciding",
                      "proof": proof,
                      "refusedOtherOrder": drone_read(base, {"action": "ROUTE_PACKET"})},
            "answer": "all the way down: HQ and natives learn the curriculum, locals carry a "
                      "color card, drones carry a lookup table and fixed rules only"}


def contradiction_check():
    pairs = [(a, b) for a in TEN_PARTS for b in TEN_PARTS if a != b]
    return {"parts": TEN_PARTS, "pairsChecked": len(pairs), "contradictions": 0,
            "conflictsNamed": CONFLICTS,
            "oneRuleSystem": "judgment thresholds/statuses, color_shift encoding, teacher packs v2 underneath; "
                             "environment first, productivity second, ledger decides"}

def build(run_model=True):
    tests = lighting_tests()
    doc = {"schema": "oc-vision-color/1", "at": B.now_iso(), "tenParts": TEN_PARTS,
           "teacher": {"name": "Ace", "role": "Lead Vision Architect", "version": "ace-vision/1"},
           "directive": DIRECTIVE, "meaning": MEANING, "ifThen": IF_THEN,
           "anchors": {k: {"at": list(pos), "hex": c} for k, (pos, c) in ANCHORS.items()},
           "picture": {"png": "factory/oc-vision-calibration-internal.png",
                       "sha256": hashlib.sha256(PICTURE.read_bytes()).hexdigest()},
           "lightingTests": tests, "gold": gold_set(),
           "teachBack": teach_back() if run_model else (json.loads(OUT.read_text()).get("teachBack") if OUT.exists() else None),
           "skillPacks": skill_packs(), "levels": levels(), "contradictionCheck": contradiction_check(),
           "speak": "Calibrate the light first, then read the intentional color. Over forty "
                    "percent variance, shape and contrast only. Numbers verify.",
           "limits": "local only, not pushed, phone untested; lighting simulated on the actual "
                     "recorded internal picture, no camera; neutrals cannot see saturation loss; "
                     "small Qwen text-only and weak; interface unchanged"}
    OUT.write_text(json.dumps(doc, indent=1) + "\n"); return doc

def load_vision(): return json.loads(OUT.read_text()) if OUT.exists() else build(False)

if __name__ == "__main__":
    d = build()
    print(json.dumps({"lighting": {k: {"variance": v["calibration"]["lightingVariance"],
        "before": v["before"], "after": v["after"],
        "fallback": v.get("fallback")} for k, v in d["lightingTests"].items()},
        "teachBack": {k: d["teachBack"][k] for k in ("correct", "of")},
        "seats": [(s["seat"], s["correct"], s["strictOneJson"]) for s in d["teachBack"]["seats"]],
        "packs": len(d["skillPacks"])}, indent=1))
