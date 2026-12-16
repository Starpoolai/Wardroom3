#!/usr/bin/env python3
"""OC Color Index, body model and color-taught logistics, Dec 15 2026.

Supreme Grand Architect, 11:54 PM PST: "what if we put we color we could
color gate stuff and the logistics um we could build an index system a
filing system where they see the color because we showing them the order
the orbit control. Picture to the system itself. And then by the color
index we could teach the system to learn off the color index of the
picture in itself. HQ." 11:55: that is how "we teach the motto of the
machine how to do logistics" (model/machine). 11:56: same color reused
gets "O2, O3, O4. Just keep adding zero on it. and a lettering system."
11:57: "if we teach the machine to know his own body ... the machine will
have enough data on itself to move something."

So: render OC a picture of itself from recorded state (base-map
coordinates and planet colors parsed from index.html, sectors, recorded
routes, gate rings, logistics swatches; the PNG carries NO names), then
the system SEES it by deterministic pixel sampling (stdlib PNG decode -
not human vision, not LLM vision), builds the color index / body model,
and HQ + native triads are taught logistics in that color language.
Color routes first; the recorded ledger and gates always decide.
Learning = checked lessons in memory plus practice, not weight training.
"""
import colorsys, hashlib, json, math, re, struct, sys, zlib
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, location as loc

FAC = B.FAC
PNG, SVG = FAC / "oc-self-picture.png", FAC / "oc-self-picture.svg"
INDEX, REHEARSAL, MEMORY = FAC / "color_index.json", FAC / "color_rehearsal.json", FAC / "color_memory.json"
TRACKING = FAC / "dynamic_tracking.json"
W, H, CX, CY = 1600, 1050, 800, 450
BG, ROUTE = "#05070f", "#46536b"
SECTOR_COLORS = {"core": "#12355b", "inner": "#175676", "middle": "#1b7f79",
                 "remote": "#5f4b8b", "outer": "#7a3b2e"}
SECTOR_ORBIT = {"core": 55, "inner": 257, "middle": 395, "remote": 520, "outer": 755}
GATES = {"open": "#00a651", "blocked": "#d90429", "pending": "#f2b705",
         "sealed": "#3a0ca3", "checker": "#ffffff"}
ROLES = {"monitor": "#4361ee", "planner": "#7209b7", "executor": "#fb5607"}
ROUTE_STATES = {"queued": "#8d99ae", "moving": "#00bbf9", "held": "#ef476f",
                "receipted": "#06d6a0", "escalated": "#ffd166"}
COLOR_NAMES = {"command": "bright cyan", "social": "hot pink", "ebook": "blue",
 "rnd": "amber", "pleasure": "deep purple", "influencer": "violet",
 "market": "green", "m2m": "red orange", "veil": "indigo", "farreach": "teal",
 "hollow": "rose pink", "assay": "gold", "proving": "orange", "almanac": "lime",
 "patternry": "pale gold", "printforge": "sky blue", "dropworld": "lavender"}
DOMAINS = {"P": "planet", "S": "filing shelf", "T": "native triad", "H": "headquarters",
           "Z": "sector zone", "G": "gate", "L": "logistics role", "R": "route state"}

def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def hexof(c): return "#%02x%02x%02x" % tuple(c)
def hsl(h):
    r, g, b = [x / 255 for x in rgb(h)]; a, l, s = colorsys.rgb_to_hls(r, g, b)
    return {"h": round(a * 360, 1), "s": round(s, 3), "l": round(l, 3)}
def family(h):
    """Lettering family from hue/saturation/lightness, never from a name."""
    x = hsl(h); hue = x["h"]
    if x["l"] > .93: return "WHT", "white"
    if x["s"] < .14: return "GRY", "gray"
    for lo, hi, code, name in [(345, 361, "RED", "red"), (0, 14, "RED", "red"),
        (14, 38, "ORG", "orange"), (38, 62, "GLD", "gold amber"),
        (62, 95, "LIM", "lime"), (95, 160, "GRN", "green"),
        (160, 182, "TEA", "teal"), (182, 205, "CYN", "cyan"),
        (205, 252, "BLU", "blue"), (252, 292, "PUR", "purple"),
        (292, 345, "PNK", "pink")]:
        if lo <= hue < hi: return code, name
    return "GRY", "gray"

class Lettering:
    """<DOMAIN>-<FAMILY><shade>-O<n>. A new exact color takes the next
    shade in its family; the SAME exact color used for another thing
    keeps counting O1, O2, O3, O4... so a code can never collide."""
    def __init__(self): self.shades, self.uses, self.codes = {}, Counter(), {}
    def register(self, color, domain, meaning):
        color = color.lower()
        if color not in self.shades:
            fam, fam_name = family(color)
            n = 1 + sum(1 for v in self.shades.values() if v[0] == fam)
            self.shades[color] = (fam, fam_name, n)
        fam, fam_name, shade = self.shades[color]
        self.uses[color] += 1
        code = f"{domain}-{fam}{shade}-O{self.uses[color]}"
        assert code not in self.codes, code
        row = {"code": code, "hex": color, "rgb": list(rgb(color)), "hsl": hsl(color),
               "family": fam, "familyName": fam_name, "shade": shade,
               "occurrence": f"O{self.uses[color]}", "domain": domain,
               "domainName": DOMAINS[domain], "meaning": meaning,
               "speak": f"{code}. {DOMAINS[domain]}, {meaning}. {fam_name}, shade {shade}, use O{self.uses[color]}."}
        self.codes[code] = row; return row

def planet_colors():
    html = (FAC.parent / "index.html").read_text()
    first = html.split("var PLANETS=[", 1)[1].split("];", 1)[0]
    out = dict(re.findall(r"\{id:'(\w+)',name:'[^']+',color:'(#[0-9a-fA-F]{6})'", first))
    assert set(out) == set(loc.PLANETS), out
    return {k: v.lower() for k, v in out.items()}

def gate_of(pid, led):
    n = led["planets"][pid]
    return "sealed" if n["sealed"] else "blocked" if n["blocked"] else "open"
def xy(pid):
    c = loc.place(pid)["coordinates"]; return round(CX + c["x"]), round(CY + c["y"])

# ---------- stdlib PNG: encode, and decode RGB8 with all filters ----------
def png_write(path, px):
    raw = b"".join(b"\x00" + px[y*W*3:(y+1)*W*3] for y in range(H))
    def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" +
        chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)) +
        chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))
def png_read(path):
    d, i, idat, w, h = Path(path).read_bytes(), 8, b"", 0, 0
    assert d[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    while i < len(d):
        n, t = struct.unpack(">I", d[i:i+4])[0], d[i+4:i+8]; body = d[i+8:i+8+n]; i += 12 + n
        if t == b"IHDR":
            w, h, depth, kind = struct.unpack(">IIBB", body[:10])
            assert (depth, kind) == (8, 2), "RGB8 PNG only"
        elif t == b"IDAT": idat += body
    raw, out, prev, p = zlib.decompress(idat), bytearray(), bytearray(w*3), 0
    for _ in range(h):
        f, line = raw[p], bytearray(raw[p+1:p+1+w*3]); p += 1 + w*3
        for j in range(len(line)):
            a = line[j-3] if j >= 3 else 0; b = prev[j]; c = prev[j-3] if j >= 3 else 0
            pred = (0, a, b, (a+b)//2,
                    min((a, b, c), key=lambda v: abs(a+b-c-v)) if False else
                    (a if abs(a+b-c-a) <= min(abs(a+b-c-b), abs(a+b-c-c)) else
                     b if abs(a+b-c-b) <= abs(a+b-c-c) else c))[f]
            line[j] = (line[j] + pred) & 255
        out += line; prev = line
    return w, h, bytes(out)
def pixel(img, x, y):
    w, h, px = img; i = (y*w + x) * 3; return hexof(px[i:i+3])

def render(led=None, png=PNG, svg=SVG):
    """OC's picture of itself. PNG has no text at all: names hidden.
    SVG is the same scene labelled, for human eyes."""
    led = led or B.ledger(); colors = planet_colors()
    px = bytearray(rgb(BG) * (W * H)); scene = {"planets": {}, "sectors": {}, "swatches": {}}
    def setp(x, y, c):
        if 0 <= x < W and 0 <= y < H: px[(y*W+x)*3:(y*W+x)*3+3] = bytes(rgb(c))
    def line(a, b, c):
        n = max(abs(b[0]-a[0]), abs(b[1]-a[1]), 1)
        for i in range(n + 1): setp(round(a[0]+(b[0]-a[0])*i/n), round(a[1]+(b[1]-a[1])*i/n), c)
    def disc(cx, cy, r, c, inner=0):
        for y in range(cy-r, cy+r+1):
            for x in range(cx-r, cx+r+1):
                if (inner*inner < (x-cx)**2 + (y-cy)**2 or not inner) and (x-cx)**2 + (y-cy)**2 <= r*r: setp(x, y, c)
    routes = []
    lf = FAC / "location_ledger.json"
    if lf.exists():
        routes = sorted((json.loads(lf.read_text()).get("movement") or {}).get("routes", {}))
    for r in routes:
        a, b = r.split("->")
        if a != b: line(xy(a), xy(b), ROUTE)
    for s, orbit in SECTOR_ORBIT.items():  # sector rings, map ellipse
        for i in range(3600):
            a = i * math.pi / 1800
            for t in (-1, 0, 1):
                setp(round(CX + math.cos(a)*(orbit+t)), round(CY + math.sin(a)*(orbit+t)*loc.ORBIT_Y), SECTOR_COLORS[s])
        scene["sectors"][s] = {"sample": [CX - orbit, CY], "orbit": orbit}
    for pid in loc.PLANETS:
        x, y = xy(pid); r = 28 if pid == "command" else 17
        disc(x, y, r + 8, GATES[gate_of(pid, led)], inner=r + 3)  # gate ring
        disc(x, y, r, colors[pid])
        scene["planets"][pid] = {"center": [x, y], "radius": r, "gateSample": [x + r + 6, y]}
    x = 70
    for group, table in (("gate", GATES), ("role", ROLES), ("routeState", ROUTE_STATES)):
        for name, c in table.items():
            for yy in range(905, 949):
                for xx in range(x, x + 64): setp(xx, yy, c)
            scene["swatches"][f"{group}:{name}"] = [x + 32, 927]; x += 112
    png_write(png, px)
    bits = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}">',
            f'<rect width="{W}" height="{H}" fill="{BG}"/>',
            '<text x="40" y="45" fill="#ffffff" font-family="sans-serif" font-size="26">Orbital Command — the machine\'s picture of itself</text>']
    for s, o in SECTOR_ORBIT.items():
        bits.append(f'<ellipse cx="{CX}" cy="{CY}" rx="{o}" ry="{o*loc.ORBIT_Y}" fill="none" stroke="{SECTOR_COLORS[s]}" stroke-width="3"/>'
                    f'<text x="{CX-o+6}" y="{CY-8}" fill="#cfe3ff" font-family="sans-serif" font-size="15">{s}</text>')
    for r in routes:
        a, b = r.split("->")
        if a != b: bits.append(f'<line x1="{xy(a)[0]}" y1="{xy(a)[1]}" x2="{xy(b)[0]}" y2="{xy(b)[1]}" stroke="{ROUTE}"/>')
    for pid, p in scene["planets"].items():
        x, y = p["center"]
        bits.append(f'<circle cx="{x}" cy="{y}" r="{p["radius"]+6}" fill="none" stroke="{GATES[gate_of(pid, led)]}" stroke-width="5"/>'
                    f'<circle cx="{x}" cy="{y}" r="{p["radius"]}" fill="{colors[pid]}"/>'
                    f'<text x="{x+22}" y="{y+5}" fill="#ffffff" font-family="sans-serif" font-size="16">{loc.PLANETS[pid][0]}</text>')
    bits.append("</svg>"); Path(svg).write_text("\n".join(bits) + "\n")
    scene["routesRecorded"] = routes
    return scene

def build_index(led=None):
    """Show the picture; read every color back out of the pixels."""
    led = led or B.ledger(); scene = render(led); img = png_read(PNG)
    let, planets = Lettering(), {}
    caps = json.loads((FAC / "capabilities.json").read_text()) if (FAC / "capabilities.json").exists() else {}
    for pid, p in scene["planets"].items():
        seen = pixel(img, *p["center"]); gate_seen = pixel(img, *p["gateSample"])
        gate = next((k for k, v in GATES.items() if v == gate_seen), "UNKNOWN")
        n, name = led["planets"][pid], loc.PLANETS[pid][0]
        rows = {"planet": let.register(seen, "P", name),
                "shelf": let.register(seen, "S", f"{name} filing shelf"),
                "triad": let.register(seen, "T", f"{name} native triad")}
        if pid == "command": rows["headquarters"] = let.register(seen, "H", "Headquarters ATLAS Tova ROUTE-1")
        planets[pid] = {"planet": pid, "name": name, "colorName": COLOR_NAMES[pid],
            "hex": seen, "rgb": list(rgb(seen)), "hsl": hsl(seen), "codes": {k: v["code"] for k, v in rows.items()},
            "sector": loc.SECTOR[pid], "coordinates": loc.place(pid)["coordinates"],
            "pictureCenter": p["center"], "radius": p["radius"], "gate": gate,
            "gateHexSeen": gate_seen, "blocked": n["blocked"], "status": n["status"],
            "shelf": f"shelf:{pid}", "filedTopics": n["filedTopics"], "topics": n["topics"],
            "warehouseDrafts": n["warehouseDrafts"], "triad": [s["id"] for s in B.triads()[pid]["seats"]],
            "logisticsLane": "sealed, no work" if gate == "sealed" else
                "own-planet filing only, blocked gate untouched" if gate == "blocked" else "own-planet filing; cross-planet through HQ",
            "actionAllowed": [] if gate == "sealed" else ["monitor", "plan", "file own recorded packets"] +
                ([] if gate == "blocked" else ["escalate cross-planet to HQ"]),
            "distancesMapUnits": {q: loc.distance(loc.place(pid), loc.place(q)) for q in loc.PLANETS if q != pid},
            "speak": f"{rows['planet']['code']}. {COLOR_NAMES[pid]}. {name}, {loc.SECTOR[pid]} sector, gate {gate}. "
                     f"Shelf {rows['shelf']['code']}, triad {rows['triad']['code']}."}
    groups = {}
    for s, p in scene["sectors"].items():
        groups.setdefault("sectors", {})[s] = {**let.register(pixel(img, *p["sample"]), "Z", f"{s} sector"),
                                               "planets": loc.SECTORS[s], "orbit": p["orbit"]}
    for key, at in scene["swatches"].items():
        group, name = key.split(":")
        domain = {"gate": "G", "role": "L", "routeState": "R"}[group]
        meaning = {"open": "open gate, validated work may move", "blocked": "blocked gate, filing only, never touch the blocker",
          "pending": "pending human approval, stop", "sealed": "sealed, no work", "checker": "independent checker, never maker",
          "monitor": "Monitor reads and alerts, read-only", "planner": "Planner simulates and plans only",
          "executor": "Executor runs validated plans only"}.get(name, f"route {name}")
        groups.setdefault(group + "s", {})[name] = let.register(pixel(img, *at), domain, meaning)
    counts = Counter(hexof(img[2][i:i+3]) for i in range(0, len(img[2]), 3))
    index = {"schema": "oc-color-index-body-model/1", "at": B.now_iso(),
      "idea": "Supreme Grand Architect Dec 15 2026 11:54-11:57 PM PST: show the system its own picture, teach the machine logistics by the color index, O2 O3 O4 lettering, know his own body",
      "bodyModel": "the machine's self map: picture, colors and codes, coordinates, sectors, distances, gates, shelves, triads, HQ, tools, permissions, memory - enough self-data to plan and move a recorded packet",
      "picture": {"png": "factory/oc-self-picture.png", "svgLabelled": "factory/oc-self-picture.svg",
        "source": "rendered from recorded state: index.html planet colors and base-map coordinates, location sectors, location-ledger routes, ledger gates; no earlier screenshot in the repo; PNG has no names",
        "size": [W, H], "sha256": hashlib.sha256(PNG.read_bytes()).hexdigest(),
        "routesRecorded": scene["routesRecorded"],
        "dominantPalette": [{"hex": h, "pixels": n} for h, n in counts.most_common(12)]},
      "lettering": {"format": "<DOMAIN>-<FAMILY><shade>-O<n>", "domains": DOMAINS,
        "rule": "new exact color takes next shade in its hue family; same exact color for another thing keeps counting O1 O2 O3 O4, never a collision; code plus position plus ledger tells same-color meanings apart"},
      "planets": planets, **groups, "codes": let.codes,
      "byHex": {h: [c for c, r in let.codes.items() if r["hex"] == h] for h in {r["hex"] for r in let.codes.values()}},
      "tools": sorted((caps.get("tools") or {}))[:400], "permissions": caps.get("permissions", {}),
      "memory": "factory/triad_memory.json own-planet lessons + factory/color_memory.json HQ color lessons",
      "ledgerVersion": led["version"], "runs": led["runs"],
      "truth": "color routes first; recorded ledger and gates decide; mismatch stops and escalates. Deterministic pixel sampling, not human or LLM vision."}
    index["promptContext"] = prompt_context(index)
    INDEX.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")
    return index

def prompt_context(index):
    p = " ".join(f"{v['codes']['planet']}={v['hex']} {k}/{v['gate']}" for k, v in index["planets"].items())
    g = " ".join(f"{v['code']}={v['hex']} {k}" for k, v in index["gates"].items())
    r = " ".join(f"{v['code']} {k}" for k, v in index["roles"].items())
    return ("COLOR LOGISTICS, your body model. See color, know place/gate/lane, Monitor alerts, "
            f"Planner plans, Executor moves validated only, checker verdict, memory lesson. Planets: {p}. "
            f"Gates: {g}. Roles: {r}. Same color again is O2 O3 O4: code says shelf/triad/HQ. "
            "Ledger beats color; mismatch stop and escalate.")
def load_index():
    return json.loads(INDEX.read_text()) if INDEX.exists() else build_index()
def resolve_code(code, index=None):
    return (index or load_index())["codes"].get(code)
def identify_color(color, index=None, tolerance=24):
    index = index or load_index(); color = color.lower()
    if color in index["byHex"]:
        return {"hex": color, "exact": True, "distance": 0, "codes": index["byHex"][color]}
    best = min(index["byHex"], key=lambda h: sum((a-b)**2 for a, b in zip(rgb(h), rgb(color))))
    d = round(math.sqrt(sum((a-b)**2 for a, b in zip(rgb(best), rgb(color)))), 1)
    return {"hex": color, "exact": False, "nearest": best, "distance": d,
            "codes": index["byHex"][best] if d <= tolerance else []}

def blind_test(index=None, png=PNG):
    """Names hidden: scan pixels only. Unique planet color -> centroid ->
    planet; gate ring around that centroid -> gate. Same-color shelf and
    triad are told apart by code and ledger, never by color alone."""
    index = index or load_index(); w, h, px = png_read(png)
    spots = {}
    for y in range(h):
        for x in range(w):
            c = hexof(px[(y*w+x)*3:(y*w+x)*3+3])
            if c in {v["hex"] for v in index["planets"].values()}:
                spots.setdefault(c, []).append((x, y))
    rows, right = [], 0
    for pid, v in index["planets"].items():
        pts = spots.get(v["hex"], [])
        cx = round(sum(p[0] for p in pts)/len(pts)) if pts else None
        cy = round(sum(p[1] for p in pts)/len(pts)) if pts else None
        ring = Counter()
        if pts:
            for a in range(72):
                t = a * math.pi / 36
                ring[pixel((w, h, px), round(cx + math.cos(t)*(v["radius"]+6)),
                           round(cy + math.sin(t)*(v["radius"]+6)))] += 1
        gate_hex = ring.most_common(1)[0][0] if ring else None
        gate = next((k for k, x in GATES.items() if x == gate_hex), "UNKNOWN")
        ok = bool(pts) and abs(cx-v["pictureCenter"][0]) <= 2 and abs(cy-v["pictureCenter"][1]) <= 2 and gate == v["gate"]
        right += ok
        rows.append({"identifiedByColorOnly": pid, "code": v["codes"]["planet"], "hex": v["hex"],
                     "pixels": len(pts), "centroid": [cx, cy], "gateSeen": gate, "ok": ok,
                     "sameColorCodes": index["byHex"][v["hex"]]})
    c = index["planets"]["command"]
    return {"namesInPicture": "none, PNG has no text", "planets": rows,
            "score": f"{right}/17 planets and gates by color alone", "right": right,
            "sameColorDistinction": {"hex": c["hex"], "discPosition": c["codes"]["planet"],
              "shelfCode": c["codes"]["shelf"], "triadCode": c["codes"]["triad"],
              "headquartersCode": c["codes"]["headquarters"],
              "how": "one cyan, four meanings: position finds the disc, O-code names shelf/triad/HQ, ledger confirms"}}

# ---------- Color-taught logistics: curriculum, packets, practice ----------
CURRICULUM = [
 "1 SEE: sample the color, exact hex first, nearest only inside tolerance",
 "2 KNOW: code gives place, sector, gate, shelf, triad, lane; O2 O3 O4 tells same-color meanings apart",
 "3 MONITOR: read-only alert from ledger, packet carries planet, gate and role colors",
 "4 PLANNER: simulation only, route by body-model distances, fallback named",
 "5 EXECUTOR: validated plan only, lease first, idempotent transaction, receipt",
 "6 CHECKER: independent verdict, maker never checks own work",
 "7 MEMORY: lesson to own planet and HQ; next cycle retrieves it first",
 "STOP RULES: sealed no work, blocked filing only, pending waits, mismatch or unknown color escalates"]
def packet_for(pid, index, led, do="file recorded topics to own shelf index"):
    v = index["planets"][pid]
    return {"schema": "oc-color-packet/1", "planet": pid, "topics": led["planets"][pid]["topics"],
            "units": len(led["planets"][pid]["topics"]), "do": do,
            "colorCode": v["codes"]["shelf"], "hex": v["hex"],
            "gateCode": index["gates"][v["gate"]]["code"], "gateHex": index["gates"][v["gate"]]["hex"],
            "roleCode": index["roles"]["executor"]["code"], "ledgerVersion": led["version"]}
def route_packet(packet, index=None, led=None, executor=None, actor=None, native=True):
    """Color first, ledger decides. Returns a receipt or a stop."""
    index, led = index or load_index(), led or B.ledger(); executor = executor or B.Executor()
    seen = identify_color(packet.get("hex", "#000000"), index)
    code = resolve_code(packet.get("colorCode", ""), index)
    if not seen["codes"] or not code:
        return {"ok": False, "action": "ESCALATE", "refused": "unknown color or code; stop, never guess"}
    if code["hex"] != (seen.get("nearest") or seen["hex"]):
        return {"ok": False, "action": "ESCALATE", "refused": "color and code disagree"}
    pid = next((k for k, v in index["planets"].items() if v["hex"] == code["hex"]), None)
    if not pid: return {"ok": False, "action": "ESCALATE", "refused": "color is not a planet color"}
    if packet.get("planet") != pid or packet.get("topics") != led["planets"][pid]["topics"]:
        return {"ok": False, "action": "ESCALATE", "colorSays": pid,
                "refused": "MISMATCH: color says one planet, ledger packet says another; ledger wins, stop"}
    gate = index["planets"][pid]["gate"]
    if gate == "sealed": return {"ok": False, "action": "STOP", "refused": "sealed color gate, no work"}
    if gate == "blocked" and "file" not in packet.get("do", ""):
        return {"ok": False, "action": "STOP", "refused": "blocked color gate: filing only"}
    tx = packet.get("transaction_id") or f"color-{pid}-r{led['runs']}"
    a = B.alert(tx + "-a", led, pid, "filedTopics", packet["units"], units=min(packet["units"], 50))
    a.update({"from": f"{pid}-monitor" if native else "ATLAS", "to": f"{pid}-planner" if native else "Tova Meridian",
              "colorCode": packet["colorCode"], "hex": packet["hex"]})
    p = B.plan(tx, a, [{"do": packet["do"], "resource": f"shelf:{pid}", "topics": packet["topics"],
                        "colorCode": packet["colorCode"]}], "hold on own shelf, escalate JSON to ATLAS")
    p.update({"from": f"{pid}-planner" if native else "Tova Meridian",
              "to": f"{pid}-executor" if native else "ROUTE-1"})
    r = executor.execute(p, led, actor=actor or (f"{pid}-executor" if native else "ROUTE-1"),
                         owns=("native_execute",) if native else ("logistics_execute",),
                         limit=50 if native else 500, native=native)
    return {"ok": bool(r.get("ok")), "action": "FILED" if r.get("ok") else "STOP", "planet": pid,
            "colorCode": packet["colorCode"], "gate": gate, "alert": a, "plan": p, "receipt": r}

# ---------- Redirect until the color changes + dynamic tracking ----------
# User Dec 15 11:58 PM PST: redirecting so it can pass another gate, move
# it to another spot to pick up data, if still not passed send somewhere
# else, until its color changes; then a dynamic tracking system learns
# the routes for a better success rate. Recorded data only, finite hops,
# human gates (rights/rehearsal/money) are never auto-passed.
def load_tracking():
    return json.loads(TRACKING.read_text()) if TRACKING.exists() else \
        {"schema": "oc-dynamic-tracking/1", "hops": [], "routes": {}, "rounds": []}
def _score(tracking):
    routes = {}
    for h in tracking["hops"]:
        r = routes.setdefault(h["route"], {"attempts": 0, "successes": 0, "needs": {}})
        r["attempts"] += 1; r["successes"] += bool(h["success"])
        n = r["needs"].setdefault(h["need"], {"attempts": 0, "successes": 0})
        n["attempts"] += 1; n["successes"] += bool(h["success"])
    for r in routes.values():
        r["successRate"] = round(r["successes"] / r["attempts"], 3)
        for n in r["needs"].values(): n["successRate"] = round(n["successes"] / n["attempts"], 3)
    tracking["routes"] = routes; return tracking
def redirect_packet(packet, requirements, index=None, led=None, tracking=None,
                    strategy="learned", max_hops=30, round_name="round"):
    """Gate fail -> diagnose -> spot that may hold it -> pick up recorded
    data -> recheck. Color is state and changes only on checker proof."""
    index, led = index or load_index(), led or B.ledger()
    tracking = tracking if tracking is not None else load_tracking()
    at, carried, hops = packet["planet"], dict(packet.get("carried") or {}), []
    state, color = "pending", GATES["pending"]
    for req in requirements:
        need, topic = req["need"], req["topic"]
        if carried.get(need) == topic: continue
        holders = [p for p in loc.PLANETS if topic in led["planets"][p]["topics"]]
        if strategy == "naive":  # practice baseline: nearest color first
            cands = sorted((p for p in loc.PLANETS if led["planets"][p]["topics"]),
                           key=lambda p: index["planets"][at]["distancesMapUnits"].get(p, 0))
        else:  # learned: recorded success first, then ledger holder; bounded exploration
            known = [h["to"] for h in tracking["hops"] if h["need"] == need and h["success"]]
            cands = list(dict.fromkeys(known + holders))
        for dst in cands:
            if len(hops) >= max_hops: break
            if dst == at and topic not in led["planets"][dst]["topics"]: continue
            before, ok = color, topic in led["planets"][dst]["topics"]
            color = ROUTE_STATES["moving"] if ok else ROUTE_STATES["held"]
            hop = {"round": round_name, "packet": packet["id"], "need": need, "topic": topic,
                   "from": at, "to": dst, "route": f"{at}->{dst}",
                   "fromCode": index["planets"][at]["codes"]["planet"],
                   "toCode": index["planets"][dst]["codes"]["planet"],
                   "distanceMapUnits": index["planets"][at]["distancesMapUnits"].get(dst, 0),
                   "colorBefore": before, "colorAfter": color, "success": ok,
                   "reason": "recorded topic picked up from ledger shelf" if ok else
                             "spot does not hold the recorded topic; redirect again, nothing invented",
                   "at": B.now_iso(), "strategy": strategy}
            hops.append(hop); tracking["hops"].append(hop); at = dst
            if ok: carried[need] = topic; break
    passed = all(carried.get(r["need"]) == r["topic"] for r in requirements)
    if passed: state, color = "checker", GATES["checker"]
    human = [g for g in ("rights UNKNOWN" if packet.get("rights") == "UNKNOWN" else None,
             "human rehearsal not done" if packet.get("humanRehearsal") == "not_done" else None) if g]
    if passed: state, color = "receipted", ROUTE_STATES["receipted"]
    _score(tracking)
    return {"packet": packet["id"], "strategy": strategy, "hops": hops, "hopCount": len(hops),
            "successes": sum(h["success"] for h in hops),
            "successRate": round(sum(h["success"] for h in hops)/len(hops), 3) if hops else 0,
            "carried": carried, "internalGate": "checker shelf PASS" if passed else "FAIL, max hops or missing recorded data",
            "colorState": state, "color": color, "colorChangedOnProof": passed,
            "humanGatesStop": human + ["money/publish always owner"],
            "honest": "internal color changed on checker/ledger proof; rights, rehearsal and money were not auto-passed"}
def dynamic_tracking_rehearsal(index=None, led=None):
    index, led = index or load_index(), led or B.ledger()
    draft = json.loads((FAC / "state.json").read_text())["warehouse"][0]
    packet = {"id": draft["sku"], "planet": draft["planet"], "title": draft["title"],
              "files": draft["files"], "rights": draft["rights"],
              "humanRehearsal": draft["humanRehearsal"], "carried": {}}
    reqs = [{"need": "provenance", "topic": "chain of custody"},
            {"need": "scenario testing", "topic": "NIST combinatorial testing for software"},
            {"need": "machine schema", "topic": "JSON Schema 2020-12 explained"}]
    tracking = {"schema": "oc-dynamic-tracking/1", "hops": [], "routes": {}, "rounds": []}
    r1 = redirect_packet(packet, reqs, index, led, tracking, "naive", round_name="round1-nearest-color")
    r2 = redirect_packet(packet, reqs, index, led, tracking, "learned", round_name="round2-learned-routes")
    tracking["rounds"] = [{"round": 1, "hops": r1["hopCount"], "successRate": r1["successRate"]},
                          {"round": 2, "hops": r2["hopCount"], "successRate": r2["successRate"]}]
    tracking["learning"] = "routes scored by recorded hop success per need; next plan prefers a proven holder, exploration only when no success is recorded, finite hops"
    TRACKING.write_text(json.dumps(tracking, indent=1) + "\n")
    return {"realPacket": packet, "requirements": reqs, "round1": r1, "round2": r2,
            "trackingFile": "factory/dynamic_tracking.json", "routeScores": tracking["routes"]}


def teach_and_practice(index=None, led=None, write=True):
    index, led = index or load_index(), led or B.ledger()
    memory = B.load_memory(); ex = B.Executor()
    real = [packet_for(p, index, led) for p in loc.PLANETS if led["planets"][p]["topics"]]
    bad = dict(packet_for("social", index, led), hex=index["planets"]["ebook"]["hex"],
               colorCode=index["planets"]["ebook"]["codes"]["shelf"], transaction_id="color-mistake-1")
    cases = [(p, "FILED") for p in real] + [
        (bad, "ESCALATE"),
        (dict(packet_for("dropworld", index, led), topics=[], transaction_id="color-sealed"), "STOP"),
        (dict(packet_for("patternry", index, led), do="produce the physical pattern",
              transaction_id="color-blocked"), "STOP"),
        (dict(packet_for("social", index, led), hex="#010203", colorCode="S-XXX9-O9",
              transaction_id="color-unknown"), "ESCALATE"),
        (dict(packet_for("command", index, led), transaction_id="color-o2-shelf"), "FILED")]
    # Round 1 naive color-only: files whatever has a color. Honest baseline.
    naive = sum(1 for p, want in cases if ("FILED" if identify_color(p["hex"], index)["codes"] else "ESCALATE") == want)
    results = [route_packet(dict(p), index, led, ex) for p, _ in cases]
    taught = sum(1 for r, (_, want) in zip(results, cases) if r["action"] == want)
    lesson = B.learn(memory, "social", "color_mismatch",
                     "color said ebook, ledger packet was social: stop, recolor from ledger, never file by color alone",
                     results[len(real)].get("refused", "refused"))
    fixed = route_packet(dict(packet_for("social", index, led), transaction_id="color-mistake-fixed"),
                         index, led, ex)
    for pid, v in index["planets"].items():
        if v["gate"] != "sealed":
            B.learn(memory, pid, "color_logistics",
                    f"{v['codes']['planet']} {v['hex']} is {v['name']}; shelf {v['codes']['shelf']}, triad {v['codes']['triad']}, gate {v['gate']}; see color, know place, ledger decides",
                    "ACCEPT")
    # Body-model move: self-data alone plans a real recorded packet HQ-wide.
    src, dst = "assay", "proving"
    body = {"from": index["planets"][src]["codes"]["planet"], "to": index["planets"][dst]["codes"]["planet"],
            "distanceMapUnits": index["planets"][src]["distancesMapUnits"][dst],
            "sectors": [index["planets"][src]["sector"], index["planets"][dst]["sector"]],
            "gates": [index["planets"][src]["gate"], index["planets"][dst]["gate"]],
            "recordedRouteExists": f"{src}->{dst}" in index["picture"]["routesRecorded"],
            "topics": led["planets"][src]["topics"]}
    a = B.alert("color-body-move-a", led, dst, "filedTopics", len(body["topics"]), units=len(body["topics"]))
    p = B.plan("color-body-move", a, [{"do": "move recorded assay topic packet to proving checker shelf by color body model",
               "resource": "shelf:proving", "topics": body["topics"], "bodyModel": body}],
               "hold at assay shelf, escalate to ATLAS", cross=True)
    move = ex.execute(p, led, actor="ROUTE-1", owns=("logistics_execute",), limit=500)
    hq = {"curriculum": CURRICULUM, "seats": ["ATLAS Monitor", "Tova Meridian Planner", "ROUTE-1 Executor",
          "Echo and SEAL-1 independent checkers"], "promptContext": index["promptContext"],
          "lessons": ["see color, know place gate lane; ledger beats color",
                      "same color O2 O3 O4: code plus position plus ledger",
                      "sealed stops, blocked files only, mismatch escalates",
                      "body model distances and gates plan the move; leases stop overlap"]}
    out = {"schema": "oc-color-rehearsal/1", "at": B.now_iso(), "finite": "practice rounds, then stop",
      "curriculum": CURRICULUM, "blind": blind_test(index),
      "practice": {"cases": len(cases), "realPackets": len(real),
        "round1ColorOnly": f"{naive}/{len(cases)} right decisions",
        "round2TaughtLedgerGates": f"{taught}/{len(cases)} right decisions",
        "results": [{"planet": p["planet"], "want": w, "action": r["action"],
                     "refused": r.get("refused"), "colorCode": p["colorCode"]}
                    for (p, w), r in zip(cases, results)]},
      "mistakeThenMemory": {"mistake": results[len(real)], "lesson": lesson,
        "cycle2": {"usedLesson": lesson["detail"], "action": fixed["action"], "ok": fixed["ok"]}},
      "bodyModelMove": {"selfDataUsed": body, "alert": a, "plan": p, "receipt": move,
        "proof": "picture colors/codes, coordinates, distance, sectors, gates, shelf and recorded route were enough to plan and receipt the move; recorded OC command, no real carrier"},
      "dynamicTracking": dynamic_tracking_rehearsal(index, led),
      "hqTeaching": hq,
      "honest": "Deterministic pixel reading and checked memory lessons with practice scores. Not human vision, not LLM vision, not weight training. LLM seats get the color index in their dock prompt and propose language only."}
    if write:
        B.MEMORY_FILE.write_text(json.dumps(memory, indent=1) + "\n")
        MEMORY.write_text(json.dumps(hq, indent=1) + "\n")
        REHEARSAL.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    return out

if __name__ == "__main__":
    idx = build_index(); r = teach_and_practice(idx)
    print(json.dumps({"picture": idx["picture"]["png"], "planets": len(idx["planets"]),
      "codes": len(idx["codes"]), "blind": r["blind"]["score"], "practice": r["practice"],
      "bodyMoveOk": r["bodyModelMove"]["receipt"].get("ok")}, indent=1, default=str)[:2000])
