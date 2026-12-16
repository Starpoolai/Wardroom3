#!/usr/bin/env python3
"""OC location + spatial timing, Dec 15 2026. Supreme Grand Architect:
"We need location recording and when they made the package" and "record
spatial timing because you see how the network moves."

Every new package/product/packet handoff records who/role, sector, planet,
station, coordinates, real PST+UTC time, run/tick/step, and from->to
movement (distance, depart/arrive, travel/wait, speed, route, congestion,
trail). Hash-chained ledger: tamper is caught.

Honest basis, never invented:
- Coordinates are the RECORDED base map (index.html PLANETS orbit/angle,
  ORBIT_Y 0.55). The browser animates angles; the headless factory has no
  live angle, so live position is UNKNOWN and distance says "base map".
- Times are the real program clock at each step. Travel time is real
  handoff elapsed in the runner, not ship flight. Wait/trail strength are
  UNKNOWN unless a record measures them (factory trails have no number).
- Stations are assigned work stations (physical.py names), not proof an
  inhabitant physically travelled. Old drafts: sidecar only, missing
  stays UNKNOWN, immutable hashes untouched.
Deterministic structure, stdlib, no network/secrets/private data.
"""
import hashlib, json, math, time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

FAC = Path(__file__).resolve().parent
LEDGER = FAC / "location_ledger.json"
UNKNOWN = "UNKNOWN"; ORBIT_Y = 0.55
# id: (name, orbit, base angle) copied from index.html PLANETS; test re-parses it
PLANETS = {
 "command": ("Command HQ",0,0), "social": ("Social Media Hub",90,.4),
 "ebook": ("E-Book Nexus",140,2.1), "rnd": ("R&D Laboratory",190,4),
 "pleasure": ("Pleasure Planet",235,3), "influencer": ("AI Influencer World",280,5.3),
 "market": ("Consumer Market",325,1.2), "m2m": ("M2M Exchange",370,3.4),
 "veil": ("The Veil",420,1.8), "farreach": ("Far Reach",460,4.6),
 "hollow": ("The Hollow",500,2.9), "assay": ("The Assay",540,1.0),
 "proving": ("The Proving Ground",580,3.5), "almanac": ("The Almanac",620,5.0),
 "patternry": ("The Patternry",660,1.35), "printforge": ("The Print Forge",688,1.55),
 "dropworld": ("Dropworld",720,4.4)}
# No sectors existed in the map; simple orbit-ring sectors, no renames.
SECTORS = {"core": ["command"], "inner": ["social","ebook","rnd","pleasure"],
 "middle": ["influencer","market","m2m"], "remote": ["veil","farreach","hollow"],
 "outer": ["assay","proving","almanac","patternry","printforge","dropworld"]}
SECTOR = {p: s for s, ps in SECTORS.items() for p in ps}

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
def canon(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)

def place(planet, station=None):
    if planet not in PLANETS:
        return {"sector": UNKNOWN, "planet": planet or UNKNOWN, "planetName": UNKNOWN,
                "station": station or UNKNOWN, "coordinates": UNKNOWN}
    name, orbit, angle = PLANETS[planet]
    return {"sector": SECTOR[planet], "planet": planet, "planetName": name,
            "station": station or f"{planet} works",
            "coordinates": {"x": round(math.cos(angle)*orbit, 2),
                            "y": round(math.sin(angle)*orbit*ORBIT_Y, 2),
                            "orbit": orbit, "baseAngle": angle, "units": "map units",
                            "basis": "recorded base map index.html; live browser angle UNKNOWN headless"}}

def stamp(ns=None):
    ns = time.time_ns() if ns is None else ns
    utc = datetime.fromtimestamp(ns/1e9, timezone.utc)
    return {"pst": utc.astimezone(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d %I:%M:%S.%f %p %Z"),
            "utc": utc.isoformat(), "epochNs": ns, "timezone": "America/Los_Angeles"}

def distance(a, b):
    ca, cb = a.get("coordinates"), b.get("coordinates")
    if not isinstance(ca, dict) or not isinstance(cb, dict): return UNKNOWN
    return round(math.hypot(ca["x"]-cb["x"], ca["y"]-cb["y"]), 2)

class Recorder:
    """One subject (package/product/packet) moving through assigned stations."""
    def __init__(self, subject, kind, run=None, tick=None):
        self.subject, self.kind, self.run, self.tick = subject, kind, run, tick
        self.events = []
    def event(self, step, who, role, planet, station=None, route=None, note=""):
        e = {"n": len(self.events)+1, "step": step, "who": who, "role": role,
             "where": place(planet, station), "when": stamp(),
             "run": self.run if self.run is not None else UNKNOWN,
             "tick": self.tick if self.tick is not None else UNKNOWN,
             "route": route or UNKNOWN, "note": note}
        self.events.append(e); return e
    def transitions(self, prior=()):
        out = []
        for a, b in zip(self.events, self.events[1:]):
            d = distance(a["where"], b["where"])
            secs = (b["when"]["epochNs"] - a["when"]["epochNs"]) / 1e9
            route = f"{a['where']['planet']}->{b['where']['planet']}"
            out.append({"from": a["where"], "to": b["where"], "fromStep": a["step"],
              "toStep": b["step"], "route": route, "pipeline": b["route"],
              "distanceMapUnits": d, "depart": a["when"], "arrive": b["when"],
              "travelSeconds": round(secs, 6), "waitSeconds": UNKNOWN,
              "speedMapUnitsPerSecond": round(d/secs, 2) if isinstance(d,(int,float)) and secs > 0 else UNKNOWN,
              "congestionRecordedHandoffsOnRoute": sum(1 for t in prior if t.get("route") == route),
              "trailStrength": UNKNOWN,
              "basis": "real program-clock handoff between assigned stations; base-map distance; not ship flight"})
        return out
    def record(self, content_hashes=None, prior=()):
        r = {"schema": "oc-location-spatial/1", "subject": self.subject, "kind": self.kind,
             "run": self.run if self.run is not None else UNKNOWN,
             "tick": self.tick if self.tick is not None else UNKNOWN,
             "events": self.events, "transitions": self.transitions(prior),
             "contentHashes": content_hashes or {},
             "honest": "Assigned stations, real program clock, recorded base-map coordinates. "
                       "Live angle, wait and trail strength UNKNOWN where not measured."}
        r["recordHash"] = sha(canon(r)); return r

def verify_record(r):
    if not isinstance(r, dict) or not r.get("events"): return ["missing_location"]
    body = {k: v for k, v in r.items() if k != "recordHash"}
    fails = [] if sha(canon(body)) == r.get("recordHash") else ["location_tampered"]
    for e in r["events"]:
        if not e.get("who") or e["where"].get("planet") in (None, UNKNOWN): fails.append("event_incomplete")
        if not e.get("when", {}).get("utc"): fails.append("event_no_time")
    return sorted(set(fails))

def load_ledger(path=LEDGER):
    return json.loads(Path(path).read_text()) if Path(path).exists() else \
        {"schema": "oc-location-ledger/1", "sectors": SECTORS, "entries": []}

def append_ledger(record, path=LEDGER):
    fails = verify_record(record)
    if fails: raise ValueError(f"refusing ledger append: {fails}")
    led = load_ledger(path)
    prev = led["entries"][-1]["chainHash"] if led["entries"] else "GENESIS"
    entry = {"prev": prev, "record": record}
    entry["chainHash"] = sha(prev + canon(record))
    led["entries"].append(entry); led["movement"] = movement_summary(led)
    Path(path).write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")
    return entry

def verify_ledger(led):
    prev, fails = "GENESIS", []
    for i, e in enumerate(led.get("entries", [])):
        if e.get("prev") != prev: fails.append(f"chain_break:{i}")
        if sha(prev + canon(e["record"])) != e.get("chainHash"): fails.append(f"chain_tampered:{i}")
        fails += [f"{f}:{i}" for f in verify_record(e["record"])]
        prev = e.get("chainHash")
    return fails

def movement_summary(led):
    """How the network moves, over runs: routes, counts, distance, timing."""
    routes, timeline = {}, []
    for e in led.get("entries", []):
        r = e["record"]
        for t in r["transitions"]:
            x = routes.setdefault(t["route"], {"handoffs": 0, "distanceMapUnits": t["distanceMapUnits"],
                                               "travelSeconds": [], "runs": []})
            x["handoffs"] += 1; x["travelSeconds"].append(t["travelSeconds"])
            if r["run"] not in x["runs"]: x["runs"].append(r["run"])
            timeline.append({"at": t["arrive"]["utc"], "pst": t["arrive"]["pst"], "run": r["run"],
                             "subject": r["subject"], "route": t["route"], "step": t["toStep"],
                             "distanceMapUnits": t["distanceMapUnits"],
                             "travelSeconds": t["travelSeconds"]})
    for x in routes.values():
        s = x.pop("travelSeconds")
        x["avgTravelSeconds"] = round(sum(s)/len(s), 6) if s else UNKNOWN
        x["congestion"] = x["handoffs"]; x["trailStrength"] = UNKNOWN
    return {"routes": routes, "timeline": sorted(timeline, key=lambda z: z["at"])[-200:],
            "subjects": len(led.get("entries", [])),
            "basis": "recorded ledger handoffs only; congestion = recorded handoffs per route"}

def old_drafts_sidecar(state):
    """Proven facts only. Sector derived from orbit now, labelled as such."""
    last = state.get("lastRun") or {}
    rows = []
    for w in state.get("warehouse", []):
        rows.append({"sku": w["sku"], "planet": w["planet"],
          "sectorDerivedNow": SECTOR.get(w["planet"], UNKNOWN),
          "station": UNKNOWN, "coordinatesAtMake": UNKNOWN, "maker": w.get("maker"),
          "checker": w.get("checker"), "run": w.get("run", UNKNOWN), "tick": UNKNOWN,
          "packageTime": UNKNOWN,
          "runRecordedAtUtc": last.get("at") if w["sku"] in (last.get("made") or []) else UNKNOWN,
          "transitions": UNKNOWN, "files": w.get("files", {}),
          "honest": "made before location recording; missing stays UNKNOWN, hashes untouched"})
    return {"schema": "oc-location-old-drafts/1", "drafts": rows,
            "note": "Sidecar only. Immutable draft files and hashes not rewritten."}

if __name__ == "__main__":
    state = json.loads((FAC / "state.json").read_text())
    (FAC / "location_old_drafts.json").write_text(
        json.dumps(old_drafts_sidecar(state), indent=1, ensure_ascii=False) + "\n")
    led = load_ledger()
    print(json.dumps({"sectors": SECTORS, "oldDrafts": len(state.get("warehouse", [])),
                      "ledgerEntries": len(led["entries"]), "fails": verify_ledger(led),
                      "movement": led.get("movement")}, indent=1))
