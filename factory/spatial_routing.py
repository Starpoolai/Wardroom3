#!/usr/bin/env python3
"""OC modular spatial routing layer. Dec 16, 2026 12:22 PM PST.

Supplied spatial-coordination and engineering material is ingredients only.
OC canon wins: fixed elliptical planet tracks around Command, moving
planets, proximity opens a brush window and never auto-connects, both
planets decide, priority moves a job through task-state rings or a faster
recorded lane and never shrinks a planet track, leases prevent duplicate
work instead of repulsion moving planets, and the persistent cluster/HQ
backbone does not break from distance.

Local deterministic ticks only. Static OC has no WebSocket server, Redis,
100 ms daemon or new dashboard here; live browser tick is UNKNOWN headless.
Coordinates are data for the existing map/filter. Moons are existing
native/ship nodes and bounded drone pools. A comet is a temporary job
packet and lease, never a Spark being.
"""
import argparse, json, math, sys
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, cluster_channels as CC, dynamic_map as DM, job_trees as J

FAC = Path(__file__).resolve().parent
SCHEMA = {
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "OC spatial routing config", "type": "object",
 "additionalProperties": False,
 "required": ["schema", "center", "brushUnits", "detachUnits",
              "payloadSchemas", "planets", "moons", "limits"],
 "properties": {
  "schema": {"const": "oc-spatial-routing-config-v1"},
  "center": {"const": "command"},
  "brushUnits": {"type": "number", "exclusiveMinimum": 0},
  "detachUnits": {"type": "number", "exclusiveMinimum": 0},
  "payloadSchemas": {"type": "object"},
  "planets": {"type": "array", "minItems": 16, "maxItems": 16},
  "moons": {"type": "array"},
  "limits": {"type": "object"}}}
PAYLOADS = {
 "checked-knowledge": {"required": ["from", "materialId", "taint", "rights",
                                     "provenanceHash", "checker", "hash"],
                       "rule": "checked packets only; raw dreams stay R&D sandbox"},
 "diagnostic-pulse": {"required": ["origin", "topic", "hash"],
                      "rule": "localized except core HQ system heartbeat"},
 "cargo": {"required": ["id", "from", "to", "hash", "custody"],
           "rule": "store-and-forward backbone; truth never deleted"},
 "comet-job": {"required": ["id", "planet", "manifest", "lease", "ring", "hash"],
               "rule": "temporary bounded packet, not a Spark being"}}

def config(records=None):
 r = records or J.Records(); planets = []; moons = []
 for p in sorted(r.ingredients["planets"]):
  o = DM.ORB[p]; mind = J.NativeJobMind(r, p)
  planets.append({
   "id": p, "name": mind.spec["name"], "center": "command",
   "track": {"fixed": True, "shape": "center" if p == "command" else "ellipse",
             "radius": o["radius"], "orbitY": o["orbitY"],
             "baseAngle": o["baseAngle"], "angularVelocity": o["radiansPerTick"],
             "periodTicks": o["periodTicks"]},
   "planetFixed": p == "command", "connectionRange": J.BRUSH_UNITS,
   "detachRange": J.DETACH_UNITS, "computeWeight": "UNKNOWN",
   "acceptedPayloadSchemas": sorted(PAYLOADS),
   "clusterTopics": sorted(r.net.nodes[f"{p} Heart"].topics),
   "limit": J.LIMITED.get(p), "autoConnect": False,
   "consent": "both planets decide from common ground, need and capacity"})
  # Local routing coordinates only, not new map sprites or minds.
  for kind, node, radius, speed in (
      ("natives", f"{p} natives", 12.0, 0.031),
      ("ship", f"{p} ship", 22.0, 0.019),
      ("bounded-drone-pool", f"{p} bounded drone pool", 30.0, 0.043)):
   moons.append({"id": node, "planet": p, "kind": kind,
    "existingClusterNode": node in r.net.nodes,
    "localRadius": radius, "localAngularVelocity": speed,
    "baseAngle": round((len(moons) * 2.399963) % (2 * math.pi), 6),
    "computeWeight": "UNKNOWN",
    "capabilities": mind.know()["droneCapabilities"] if kind == "bounded-drone-pool" else "recorded cluster node",
    "brain": False if kind == "bounded-drone-pool" else "deterministic recorded seat",
    "spark": False if kind == "bounded-drone-pool" else "not created by this layer",
    "independentDecisions": False if kind == "bounded-drone-pool" else "bounded recorded rules"})
 return {"schema": "oc-spatial-routing-config-v1", "center": "command",
  "brushUnits": J.BRUSH_UNITS, "detachUnits": J.DETACH_UNITS,
  "payloadSchemas": PAYLOADS, "planets": planets, "moons": moons,
  "limits": {"interface": "unchanged; data for existing map/filter",
   "server": "none; no Redis, WebSocket or daemon claim",
   "liveBrowserTick": "UNKNOWN headless", "sealed": "dropworld excluded",
   "branch": "existing local oc-push-ready isolation; no new branch or GitHub push",
   "install": "stdlib only; no dependency installer or auto-commit"}}

def validate(cfg):
 errors = []
 if set(cfg) != set(SCHEMA["required"]): errors.append("exact top-level keys required")
 if cfg.get("schema") != "oc-spatial-routing-config-v1": errors.append("schema")
 if cfg.get("center") != "command": errors.append("Command must be center")
 if not cfg.get("detachUnits", 0) > cfg.get("brushUnits", 0) > 0: errors.append("ranges")
 ids = [p.get("id") for p in cfg.get("planets", [])]
 if len(ids) != 16 or len(set(ids)) != 16 or "dropworld" in ids: errors.append("16 active planets")
 for p in cfg.get("planets", []):
  o = DM.ORB.get(p.get("id"), {})
  if p.get("track", {}).get("radius") != o.get("radius"): errors.append(f"{p.get('id')} track changed")
  if p.get("autoConnect") is not False: errors.append(f"{p.get('id')} auto-connect refused")
  if p.get("computeWeight") != "UNKNOWN": errors.append(f"{p.get('id')} invented compute weight")
  if not set(p.get("acceptedPayloadSchemas", [])) <= set(cfg.get("payloadSchemas", {})):
   errors.append(f"{p.get('id')} unknown payload schema")
 for m in cfg.get("moons", []):
  if m["kind"] == "bounded-drone-pool" and (m["brain"] or m["spark"] or m["independentDecisions"]):
   errors.append(f"{m['id']} drone boundary")
 return {"ok": not errors, "errors": sorted(set(errors)), "planets": len(ids),
         "moons": len(cfg.get("moons", [])), "schema": SCHEMA}

def spatial_state(cfg, tick):
 planets = {}
 for p in cfg["planets"]:
  o = DM.ORB[p["id"]]; x, y = DM.pos(p["id"], tick); a = DM.angle(p["id"], tick)
  w = o["radiansPerTick"]
  planets[p["id"]] = {"id": p["id"], "x": round(x, 3), "y": round(y, 3),
   "radius": o["radius"], "angle": round(a % (2 * math.pi), 6),
   "phase": round((a % (2 * math.pi)) / (2 * math.pi), 6),
   "angularVelocity": w,
   "velocity": {"x": round(-o["radius"] * math.sin(a) * w, 6),
                "y": round(o["radius"] * o["orbitY"] * math.cos(a) * w, 6)},
   "connectionRange": cfg["brushUnits"]}
 moons = {}
 for m in cfg["moons"]:
  c = planets[m["planet"]]; a = m["baseAngle"] + m["localAngularVelocity"] * tick
  moons[m["id"]] = {"id": m["id"], "planet": m["planet"], "kind": m["kind"],
   "x": round(c["x"] + m["localRadius"] * math.cos(a), 3),
   "y": round(c["y"] + m["localRadius"] * 0.55 * math.sin(a), 3),
   "localRadius": m["localRadius"], "angle": round(a % (2 * math.pi), 6)}
 brush = []
 for a, b in combinations(sorted(planets), 2):
  d = DM.distance(a, b, tick)
  if d <= cfg["brushUnits"]:
   brush.append({"pair": [a, b], "units": round(d, 3),
                 "state": "BRUSH WINDOW ONLY", "autoConnect": False,
                 "next": "both planets decide"})
 return {"tick": tick, "planets": planets, "moons": moons, "brush": brush}

def comet_and_lease(r):
 """Temporary PM-09 job packet; priority moves job state, not M2M."""
 leases = B.Leases()
 first = leases.claim("m2m natives", {"job-tree"}, "job-tree",
                      "JT-PM-09-m2m", "PM-09", now=4605, ttl=300)
 duplicate = leases.claim("farreach natives", {"job-tree"}, "job-tree",
                          "JT-PM-09-m2m", "PM-09", now=4606, ttl=300)
 packet = {"id": "COMET-JT-PM-09-m2m", "planet": "m2m", "manifest": "PM-09",
  "lease": first["lease"]["id"], "ring": "outer", "priority": "high",
  "kind": "temporary bounded job packet", "sparkBeing": False,
  "jobGravity": [{"ring": x, "jobStateLevel": i, "planetRadius": DM.ORB["m2m"]["radius"]}
                 for i, x in enumerate(("core", "inner", "middle", "outer"))][::-1],
  "rule": "proof moves the job inward; priority may choose a faster recorded lane; M2M track never shrinks"}
 packet["hash"] = J.sha(packet)
 released = leases.release(first["lease"]["id"], "m2m natives")
 return {"packet": packet, "firstLease": first, "duplicateWork": duplicate,
         "released": released, "repulsion": "refused: leases, claims and dedupe; planet angles stay fixed by track"}

def dry_run(ticks=50, start=4600, records=None, cfg=None):
 if not 1 <= ticks <= 10000: raise ValueError("ticks must be 1..10000")
 r = records or J.Records(); cfg = cfg or config(r); check = validate(cfg)
 if not check["ok"]: raise ValueError(check["errors"])
 rows = []
 for tick in range(start, start + ticks):
  s = spatial_state(cfg, tick)
  rows.append({"tick": tick, "brushPairs": s["brush"],
   "clusterNodesReached": len(J.connected_nodes(r.net)),
   "hqReachable": all(J.backbone_route(r.net, f"{p['id']} Heart", "command Heart", tick)
                      for p in cfg["planets"]),
   "m2m": s["planets"]["m2m"], "farreach": s["planets"]["farreach"],
   "m2mFarreachUnits": round(DM.distance("m2m", "farreach", tick), 3)})
 return {"schema": "oc-spatial-telemetry-v1", "startTick": start, "ticks": ticks,
  "finite": True, "daemon": False, "liveBrowserTick": "UNKNOWN headless",
  "validation": {k: check[k] for k in ("ok", "errors", "planets", "moons")},
  "telemetry": rows}

def build(write=True):
 r = J.Records(); cfg = config(r); contact = J.orbital_contact_proof(r)
 cycle = J.cycle_backbone_proof(r, contact)
 out = {"schema": "oc-spatial-routing-v1", "at": "2026-12-16 12:22 PST",
  "redTeam": ["proximity is a brush window, never auto-connect",
   "job gravity never shrinks a fixed planet track",
   "leases replace repulsion for duplicate work",
   "moons are recorded nodes/bounded pools; comets are packets, not Spark beings",
   "no server, Redis, WebSocket, 100 ms daemon, install script, new branch or GitHub push",
   "same interface; coordinates feed existing map/filter data"],
  "config": cfg, "validation": validate(cfg),
  "stateAtBrush": spatial_state(cfg, 4605),
  "stateAtFarthest": spatial_state(cfg, cycle["summary"]["farthestM2MFarreach"]["tick"]),
  "comet": comet_and_lease(r), "dryRun": dry_run(50, 4600, r, cfg),
  "backboneSummary": cycle["summary"], "farthest": cycle["special"]["farthest"],
  "honest": "deterministic local spatial data and routing; static OC, live tick UNKNOWN, not live or phone-verified"}
 if write:
  (FAC / "spatial_routing_config.json").write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
  (FAC / "spatial_routing.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
 return out

if __name__ == "__main__":
 ap = argparse.ArgumentParser(description="Finite OC spatial routing validator/dry-run")
 ap.add_argument("--ticks", type=int, default=50); ap.add_argument("--start", type=int, default=4600)
 ap.add_argument("--validate-only", action="store_true"); a = ap.parse_args()
 r = J.Records(); cfg = config(r)
 print(json.dumps(validate(cfg) if a.validate_only else dry_run(a.ticks, a.start, r, cfg),
                  indent=1, sort_keys=True))
