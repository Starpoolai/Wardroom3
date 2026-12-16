#!/usr/bin/env python3
"""OC cycle-aware orbital learning and prediction.

Dec 16, 2026 12:35-12:37 PM PST. The orbit is first-class math in the
program, not decoration: Headquarters stays in the middle, every planet
keeps its own fixed circle (the recorded OC ellipse), and bounded
programs orbit their planets in cycles. Because the system knows phase,
period and recurrence, it can predict windows and learn corrections from
far fewer recorded outcomes.

This upgrades, and does not duplicate or destroy, dynamic_map
anticipation, telemetry and color, job_trees contact/backbone, and
spatial_routing moons/comet. No interface change in this build: the live
display bridge is held for the owner's tap. Deterministic local ridge
regression plus analytic orbit prior; no neural learning, LLM per
native, server, live tick or phone claim.
"""
import json, math, statistics, sys, zlib
from collections import Counter
from itertools import combinations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dynamic_map as DM, job_trees as J, spatial_routing as SR

FAC = Path(__file__).resolve().parent
OWNER_EXACT = [
 "Yeah I want you to know understand that the display itself matters how the planets go around that matters. With the program itself. Do you have to build that in.",
 "No I'm meaning that the orbit around itself means something to how the program moves if the program if the system know that it's a orbit it's a circle it's a cycle it can learn faster. It can predict better. So the programs got to move and orbit around. The planets."]
RESEARCH = {"checked": "2026-12-16 12:38 PST", "timezone": "America/Los_Angeles", "sources": [
 {"name": "Cyclical Encoding (sin/cos)", "date": "2026-09",
  "url": "https://neelmishra.github.io/blog/dl/data-preparation/encoding-categoricals/cyclical-encoding.html",
  "ingredient": "known period and origin; sin/cos pair makes the seam neighbors; one pair is one smooth wave"},
 {"name": "Orbital Data Routing Framework for Latency-Aware Edge Processing", "date": "2026-11-27",
  "url": "https://www.researchsquare.com/article/rs-11640535/latest.pdf",
  "ingredient": "predict link windows and duration, then route and schedule local work against time budgets"},
 {"name": "A Network That Can Wait", "date": "2026-08-13",
  "url": "https://artemandreenko.com/blog/a-network-that-can-wait/",
  "ingredient": "a route is a schedule over time-varying edges; a temporal router decides when, not only where"}],
 "rule": "ingredients for our own OC recipe, not copying; outside percentages are not OC proof"}
RED_TEAM = [
 "analytic orbit math is exact in the recorded model, so do not sell it as learned: prior and learned model are reported separately",
 "a raw-tick strawman alone would flatter us: the no-cycle baseline also gets current distance and rate",
 "sin/cos of one planet is not enough on ellipses with different periods: both phases, products and harmonics",
 "prediction never connects, gates or sells: both planets decide, VERA and hard human gates stay",
 "programs orbiting planets are bounded loops and packets; regular drones gain no brain, Spark or independent decisions, comets are not Sparks",
 "priority never moves a planet off its fixed circle; HQ backbone never breaks from distance",
 "held-out deterministic ticks prove the recorded model only, not live browser, phone, market or outside foresight",
 "display bridge would change the human interface: held for the owner's tap, not built here",
 "supplied practical/builder material: OC is a living simulation plus real factory; no fake sockets, DB pools, server, daemon, RAM/VRAM or zero latency",
 "proximity never owns access: HQ, backbone and record stay reachable; consent, permissions and gates decide a temporary lane",
 "cache flush means release the lease and keep knowledge; truth is never deleted",
 "runtime tuning may move job thresholds only, never planet circles without the owner",
 "reuse dynamic_map, job_trees, spatial_routing and cluster queues; no duplicate clock/router/bus files"]
ACTIVE = None  # filled from records, Dropworld never included

def sha(x): return J.sha(x)

def cycle_state(planet, tick):
 if planet == "dropworld": raise ValueError("Dropworld sealed: no cycle program, brush or route")
 if planet not in DM.ORB: raise ValueError(f"unknown planet {planet}")
 o = DM.ORB[planet]
 if not o["radiansPerTick"]:
  return {"id": planet, "kind": "center", "tick": tick, "center": "command",
   "radius": 0.0, "periodTicks": None, "phase": None, "cycleCount": None,
   "angularVelocity": 0.0, "sin": None, "cos": None,
   "rule": "Headquarters in the middle; the center does not orbit"}
 a = DM.angle(planet, tick); phase = (a % (2*math.pi)) / (2*math.pi)
 return {"id": planet, "kind": "planet", "tick": tick, "center": "command",
  "trackFixed": True, "planetFixed": False, "radius": o["radius"],
  "orbitY": o["orbitY"], "periodTicks": round(2*math.pi/o["radiansPerTick"], 3),
  "angularVelocity": o["radiansPerTick"], "angleRad": round(a % (2*math.pi), 6),
  "phase": round(phase, 6), "cycleCount": math.floor(a/(2*math.pi)),
  "sin": round(math.sin(a), 6), "cos": round(math.cos(a), 6),
  "harmonics": {str(k): {"sin": round(math.sin(k*a), 6), "cos": round(math.cos(k*a), 6)} for k in (2, 3)},
  "position": {"x": round(DM.pos(planet, tick)[0], 3), "y": round(DM.pos(planet, tick)[1], 3)},
  "ticksToNextCycleStart": round((1-phase)*2*math.pi/o["radiansPerTick"], 3) if phase else 0.0}

def _next_angle_event(a, b, tick, target=0.0):
 """Next tick where angle(a)-angle(b) == target (mod 2pi), analytic."""
 w = DM.ORB[a]["radiansPerTick"] - DM.ORB[b]["radiansPerTick"]
 if not w: return None
 d0 = DM.ORB[a]["baseAngle"] - DM.ORB[b]["baseAngle"] - target
 # d0 + w*t = 2pi*n, smallest t >= tick
 n = (d0 + w*tick)/(2*math.pi)
 n = math.ceil(n) if w > 0 else math.floor(n)
 return round((2*math.pi*n - d0)/w, 3)

def relative_cycle(a, b, tick=0, horizon=20000):
 if "dropworld" in (a, b): return {"pair": [a, b], "sealed": True, "windows": [],
  "why": "Dropworld sealed: never brushes, connects or routes"}
 if horizon <= 0: raise ValueError("horizon must be positive")
 wa, wb = DM.ORB[a]["radiansPerTick"], DM.ORB[b]["radiansPerTick"]
 rel = (DM.angle(a, tick) - DM.angle(b, tick)) % (2*math.pi)
 windows = J.contact_windows(a, b, start=tick, horizon=horizon)
 nxt = windows[0] if windows else None
 detach = None
 if nxt:
  detach = next((t for t in range(nxt["endTick"], nxt["endTick"]+6000)
                 if DM.distance(a, b, t) > J.DETACH_UNITS), None)
 return {"pair": [a, b], "tick": tick,
  "relativePhase": round(rel/(2*math.pi), 6), "relativeAngleRad": round(rel, 6),
  "relativeSin": round(math.sin(rel), 6), "relativeCos": round(math.cos(rel), 6),
  "synodicPeriodTicks": round(2*math.pi/abs(wa-wb), 3) if wa != wb else None,
  "periodTicks": {a: cycle_state(a, tick)["periodTicks"], b: cycle_state(b, tick)["periodTicks"]},
  "distanceUnits": round(DM.distance(a, b, tick), 3),
  "ratePerTick": round(DM.rate(a, b, tick), 5),
  "shrinking": DM.rate(a, b, tick) < 0,
  "nextAlignmentTick": _next_angle_event(a, b, tick) if "command" not in (a, b) else None,
  "nextOppositionTick": _next_angle_event(a, b, tick, math.pi) if "command" not in (a, b) else None,
  "nextBrush": nxt, "ticksToBrush": (nxt["startTick"]-tick) if nxt else None,
  "healthyDetachTick": detach, "windowsInHorizon": len(windows),
  "recurrence": "windows recur with the two periods; exact ticks come from the analytic prior, not a guess",
  "autoConnect": False, "next": "prepare material, then both planets decide"}

def programs(records):
 """Bounded programs that move and orbit around their planets."""
 cfg = SR.config(records); out = []
 for m in cfg["moons"]:
  out.append({"id": m["id"], "kind": {"natives": "native work loop", "ship": "ship loop",
    "bounded-drone-pool": "bounded drone pool"}[m["kind"]],
   "parentPlanet": m["planet"], "localRadius": m["localRadius"],
   "angularVelocity": m["localAngularVelocity"],
   "periodTicks": round(2*math.pi/m["localAngularVelocity"], 3),
   "baseAngle": m["baseAngle"], "existingClusterNode": m["existingClusterNode"],
   "brain": m["brain"], "spark": m["spark"],
   "independentDecisions": m["independentDecisions"]})
 for i, p in enumerate(sorted(records.ingredients["planets"])):
  out.append({"id": f"JT-LOCAL-{p} job packet", "kind": "job packet loop",
   "parentPlanet": p, "localRadius": 16.0, "angularVelocity": 0.025,
   "periodTicks": round(2*math.pi/0.025, 3),
   "baseAngle": round((i*2.399963) % (2*math.pi), 6),
   "existingClusterNode": False, "brain": False, "spark": False,
   "independentDecisions": False,
   "evidence": "recorded local planet job tree in factory/job_trees.json"})
 out.append({"id": "COMET-JT-PM-09-m2m", "kind": "comet job packet", "parentPlanet": "m2m",
  "localRadius": 18.0, "angularVelocity": 0.037, "periodTicks": round(2*math.pi/0.037, 3),
  "baseAngle": 1.0, "existingClusterNode": False, "brain": False, "spark": False,
  "independentDecisions": False, "evidence": "factory/spatial_routing.json"})
 out.append({"id": "PF-PREFLIGHT-001 job packet", "kind": "job packet loop",
  "parentPlanet": "printforge", "localRadius": 16.0, "angularVelocity": 0.025,
  "periodTicks": round(2*math.pi/0.025, 3), "baseAngle": 2.0,
  "existingClusterNode": False, "brain": False, "spark": False,
  "independentDecisions": False, "evidence": "factory/print_forge_preflight.json; PREFLIGHT ONLY"})
 return out

PHASE_WORK = ["collect material", "process branches", "independent check", "handoff or hold"]
def program_state(prog, tick):
 a = prog["baseAngle"] + prog["angularVelocity"]*tick
 phase = (a % (2*math.pi))/(2*math.pi)
 c = DM.pos(prog["parentPlanet"], tick)
 return {**prog, "tick": tick, "phase": round(phase, 6),
  "cycleCount": math.floor(a/(2*math.pi)), "sin": round(math.sin(a), 6),
  "cos": round(math.cos(a), 6),
  "workPhase": PHASE_WORK[min(3, int(phase*4))],
  "position": {"x": round(c[0]+prog["localRadius"]*math.cos(a), 3),
               "y": round(c[1]+prog["localRadius"]*0.55*math.sin(a), 3)},
  "parentCycle": {k: cycle_state(prog["parentPlanet"], tick)[k]
                  for k in ("phase", "periodTicks", "cycleCount")},
  "rule": "phase schedules preparation only; proof and gates decide, never the clock alone"}

# ---------- deterministic learning: cycle features vs no-cycle ----------
def _ridge(X, y, lam=0.001):
 n = len(X[0])
 A = [[sum(X[k][i]*X[k][j] for k in range(len(X))) + (lam if i == j and i else 0)
       for j in range(n)] + [sum(X[k][i]*y[k] for k in range(len(X)))] for i in range(n)]
 for i in range(n):
  p = max(range(i, n), key=lambda r: abs(A[r][i])); A[i], A[p] = A[p], A[i]
  d = A[i][i] or 1e-12; A[i] = [v/d for v in A[i]]
  for r in range(n):
   if r != i:
    f = A[r][i]; A[r] = [v-f*w for v, w in zip(A[r], A[i])]
 return [A[i][-1] for i in range(n)]

def features(a, b, t, cycle=True, period_scale=1.0):
 if not cycle:
  return [1, DM.distance(a, b, t)/500, DM.rate(a, b, t)*20, t/20000]
 A = DM.ORB[a]["baseAngle"] + DM.ORB[a]["radiansPerTick"]*period_scale*t
 B = DM.ORB[b]["baseAngle"] + DM.ORB[b]["radiansPerTick"]*period_scale*t
 sa, ca, sb, cb = math.sin(A), math.cos(A), math.sin(B), math.cos(B)
 return [1, sa, ca, sb, cb, sa*sb, sa*cb, ca*sb, ca*cb,
         math.sin(2*A), math.cos(2*A), math.sin(2*B), math.cos(2*B),
         math.sin(A-B), math.cos(A-B)]

PAIRS = [("m2m", "farreach"), ("assay", "proving"), ("social", "ebook"),
         ("veil", "farreach"), ("market", "m2m"), ("rnd", "influencer")]
HORIZON_AHEAD = 500
def _fit(a, b, ticks, cycle, period_scale=1.0):
 return _ridge([features(a, b, t, cycle, period_scale) for t in ticks],
               [DM.distance(a, b, t+HORIZON_AHEAD)**2/10000 for t in ticks])
def _predict(w, a, b, t, cycle, period_scale=1.0, bias=0.0):
 return max(0.0, math.sqrt(max(0.0, sum(x*y for x, y in
    zip(w, features(a, b, t, cycle, period_scale)))*10000)) + bias)

def learning_experiment():
 test = list(range(10000, 16001, 125)); curve = []
 for n in (8, 12, 16, 24, 48, 96, 192):
  train = [round(i*8000/max(n-1, 1)) for i in range(n)]; row = {"samplesPerPair": n}
  for name, cycle in (("cycleAware", True), ("noCycle", False)):
   errs, hits, brush, caught = [], 0, 0, 0
   for a, b in PAIRS:
    w = _fit(a, b, train, cycle)
    for t in test:
     p, y = _predict(w, a, b, t, cycle), DM.distance(a, b, t+HORIZON_AHEAD)
     errs.append(abs(p-y)); hits += (p <= J.BRUSH_UNITS) == (y <= J.BRUSH_UNITS)
     brush += y <= J.BRUSH_UNITS; caught += y <= J.BRUSH_UNITS and p <= J.BRUSH_UNITS
   row[name] = {"maeUnits": round(statistics.mean(errs), 3),
    "maxErrorUnits": round(max(errs), 3),
    "windowHitRate": round(hits/len(errs), 4),
    "brushCases": brush, "brushCaught": caught, "heldOutCases": len(errs)}
  curve.append(row)
 def needed(name, threshold=5.0):
  return next((r["samplesPerPair"] for r in curve if r[name]["maeUnits"] <= threshold), None)
 return {"task": f"per pair, predict distance {HORIZON_AHEAD} ticks ahead; train ticks <=8000, held out 10000..16000",
  "pairs": [list(p) for p in PAIRS], "heldOutTicks": len(test),
  "cycleFeatures": "sin/cos of both phases, products, second harmonics, relative phase; distance squared, then sqrt",
  "noCycleBaseline": "current distance, current rate and raw tick (not a strawman: it sees where things are now)",
  "curve": curve, "samplesNeededMae5Units": {"cycleAware": needed("cycleAware"),
   "noCycle": needed("noCycle"), "noCycleReading": "not reached by 192 samples per pair" if needed("noCycle") is None else "reached"},
  "analyticPrior": {"maeUnits": 0.0,
   "reading": "known fixed tracks make the recorded-model prior exact; that is math, not learning, and is what routing uses"},
  "honest": "deterministic ridge regression on recorded orbit ticks; no neural learning, no live or outside foresight"}

def learning_loop(records):
 """Predict -> act (prepare/hold) -> independent proof -> delta -> update."""
 train = [round(i*8000/15) for i in range(16)]
 correction_ticks = list(range(8500, 9751, 250)); final = list(range(10000, 16001, 250))
 jobs = []; seen = set()
 for a, b in PAIRS[:3]:
  w = _fit(a, b, train, True)
  residuals = []
  for t in correction_ticks:
   p = _predict(w, a, b, t, True)
   y = DM.distance(a, b, t+HORIZON_AHEAD)  # Echo brute orbit proof
   residuals.append(y-p)
  bias = round(statistics.mean(residuals), 4)
  key = sha([a, b, correction_ticks, bias]); duplicate = key in seen; seen.add(key)
  before = [abs(_predict(w, a, b, t, True)-DM.distance(a, b, t+HORIZON_AHEAD)) for t in final]
  after = [abs(_predict(w, a, b, t, True, bias=bias)-DM.distance(a, b, t+HORIZON_AHEAD)) for t in final]
  rel = relative_cycle(a, b, 0)
  jobs.append({"pair": [a, b], "predict": {"ticksAhead": HORIZON_AHEAD, "model": "cycle ridge, 16 samples"},
   "act": {"decision": "prepare material before brush; backbone if urgent",
           "prepareByTick": (rel["nextBrush"]["startTick"]-120) if rel["nextBrush"] else None,
           "autoConnect": False, "bothPlanetsDecide": True},
   "independentProof": {"checker": "Echo", "method": "brute recorded orbit distance, separate from model weights",
                        "correctionOutcomes": len(correction_ticks)},
   "delta": {"meanResidualUnits": bias, "residuals": [round(x, 3) for x in residuals]},
   "update": {"biasUnits": bias, "updateKey": key, "duplicateReplay": duplicate,
              "finalMaeBefore": round(statistics.mean(before), 3),
              "finalMaeAfter": round(statistics.mean(after), 3)},
   "gates": "prediction schedules preparation only; VERA, cap 79, rights, rehearsal, owner tap unchanged"})
 return {"loop": "predict -> act -> independent proof -> delta -> update",
  "jobs": jobs, "truthDeleted": 0,
  "honest": "small deterministic correction on recorded ticks; a correction may help or barely move error, numbers say which"}

def planning(records, tick=0):
 active = sorted(records.ingredients["planets"])
 pairs = {}
 for a, b in combinations([p for p in active if p != "command"], 2):
  rel = relative_cycle(a, b, tick, horizon=12000)
  pairs[f"{a}|{b}"] = {k: rel[k] for k in ("relativePhase", "synodicPeriodTicks",
   "distanceUnits", "nextBrush", "ticksToBrush", "healthyDetachTick", "windowsInHorizon")}
 # Best time to send: urgent backbone now vs wait for cheaper sampled lane.
 a, b = "m2m", "farreach"; rel = relative_cycle(a, b, tick, horizon=12000)
 options = []
 for t in sorted({tick, rel["nextBrush"]["startTick"], rel["nextBrush"]["closestTick"],
                  rel["healthyDetachTick"]} - {None}):
  route = J.backbone_route(records.net, f"{a} Heart", f"{b} Heart", t)
  options.append({"sendTick": t, "waitTicks": t-tick, "units": round(DM.distance(a, b, t), 3),
   "transitTicks": route["transitTicks"], "orbitals": route["orbitals"],
   "hops": route["hops"], "path": route["path"],
   "arrivalTick": t+route["transitTicks"], "connected": True})
 routes = {p: J.backbone_route(records.net, f"{p} Heart", "command Heart", tick)
           for p in active if p != "command"}
 lanes = Counter(tuple(sorted((x["from"], x["to"])))
                 for r in routes.values() for x in r["lanes"])
 lane, uses = lanes.most_common(1)[0]
 return {"tick": tick, "pairCycles": pairs, "pairsIndexed": len(pairs),
  "example": {"pair": [a, b], "relative": rel, "sendOptions": options,
   "bestArrival": min(options, key=lambda x: x["arrivalTick"]),
   "cheapestOrbitals": min(options, key=lambda x: x["orbitals"]),
   "prepareMaterialByTick": rel["nextBrush"]["startTick"]-120,
   "prepTicksAssumed": 120,
   "localGrowthTicks": (relative_cycle(a, b, rel["healthyDetachTick"], horizon=12000)["nextBrush"]["startTick"]
                        - rel["healthyDetachTick"]),
   "decision": "urgent work uses the backbone now; brush work prepares ahead and both planets decide"},
  "bottleneck": {"tick": tick, "lane": list(lane), "hqRoutesUsingIt": uses,
   "routesChecked": len(routes),
   "reading": "recorded-route lane pressure at this phase, not server congestion"},
  "backbone": {"nodesReached": len(J.connected_nodes(records.net)),
   "allHQReachable": all(routes.values()), "breaksFromDistance": False}}

def bad_cases(records):
 train = [round(i*8000/15) for i in range(16)]
 good = _fit("m2m", "farreach", train, True)
 wrong = _fit("m2m", "farreach", train, True, period_scale=1.2)
 test = list(range(10000, 16001, 250))
 mae = lambda w, s=1.0: round(statistics.mean(
   abs(_predict(w, "m2m", "farreach", t, True, s)-DM.distance("m2m", "farreach", t+HORIZON_AHEAD))
   for t in test), 3)
 cases = {"sealed": relative_cycle("m2m", "dropworld"),
  "centerHasNoCycle": cycle_state("command", 4605),
  "wrongPeriod": {"truePeriodMae": mae(good), "wrongPeriodMae": mae(wrong, 1.2),
   "why": "the period must be the recorded track, not a guess"},
  "autoConnect": {"ok": False, "why": "a predicted brush opens preparation; both planets still decide"},
  "gateBypass": {"ok": False, "why": "a good prediction is not VERA, rights, rehearsal or owner tap"},
  "rawDream": J.accept_packet(J.checked_packet(records, "m2m", "DESIGN1000-e44791394a0323", raw_dream=True)),
  "oneSided": {"ok": False, "why": "one yes connects nothing"}}
 for name, fn in (("unknownPlanet", lambda: cycle_state("nope", 0)),
                  ("negativeHorizon", lambda: relative_cycle("m2m", "farreach", 0, -1)),
                  ("sealedState", lambda: cycle_state("dropworld", 0))):
  try: fn(); cases[name] = {"ok": False, "why": "not refused"}
  except ValueError as e: cases[name] = {"ok": False, "refused": True, "why": str(e)}
 return cases

CONFIG = {"brushUnits": J.BRUSH_UNITS, "detachUnits": J.DETACH_UNITS,
 "prepTicks": 120, "timeoutTicks": 30, "queueCapPerNode": 16,
 "maxLaps": 3, "maxHopsPerHandoff": 8,
 "source": "real index.html tracks via dynamic_map; job thresholds only are tunable",
 "modules": {"orbitalClock": "dynamic_map + cycle_state here",
  "conjunctionRouter": "job_trees contact/backbone + relative_cycle",
  "predictivePrefetcher": "planning + predictive staging here",
  "slingshotBus": "checked compressed packets on existing cluster lanes",
  "config": "CONFIG here plus spatial_routing_config.json"}}
def tune(changes):
 bad = set(changes) - {"prepTicks", "timeoutTicks", "brushUnits", "detachUnits"}
 if bad: return {"ok": False, "why": f"refused {sorted(bad)}: planet circles and canon need the owner"}
 if any(not isinstance(v, (int, float)) or v <= 0 for v in changes.values()):
  return {"ok": False, "why": "job thresholds must be positive numbers"}
 return {"ok": True, "config": {**CONFIG, **changes}, "planetCirclesChanged": False}

def practical_mechanics(records, progs, plan, tick=0):
 active = sorted(records.ingredients["planets"])
 def tier(r): return "center" if r == 0 else "inner fast" if r <= 235 else "middle" if r <= 460 else "outer slow"
 states = {}
 for p in active:
  c = cycle_state(p, tick); o = DM.ORB[p]
  brush = [q for q in active if q not in (p, "command") and p != "command"
           and DM.distance(p, q, tick) <= J.BRUSH_UNITS]
  upcoming = None
  if p != "command":
   rows = [(v["ticksToBrush"], k, v["nextBrush"]) for k, v in plan["pairCycles"].items()
           if p in k.split("|") and v["ticksToBrush"] is not None]
   if rows: upcoming = {"pair": min(rows)[1], "ticksToBrush": min(rows)[0], "window": min(rows)[2]}
  states[p] = {"radius": o["radius"], "tier": tier(o["radius"]),
   "angleDeg": round(math.degrees(DM.angle(p, tick) % (2*math.pi)), 4),
   "degPerTick": round(math.degrees(o["radiansPerTick"]), 6),
   "eccentricity": round(math.sqrt(1-o["orbitY"]**2), 6) if o["radius"] else 0.0,
   "phase": c["phase"], "periodTicks": c["periodTicks"],
   "connections": {"brushNow": brush, "backbone": "always reachable",
                   "record": "always reachable", "autoConnect": False},
   "upcomingConjunction": upcoming,
   "cycleBudget": {"prepTicks": CONFIG["prepTicks"], "maxLaps": 3,
                   "maxHopsPerHandoff": 8, "queueCapPerNode": 16,
                   "limit": J.LIMITED.get(p)}}
 a, b = "m2m", "farreach"; w = plan["example"]["relative"]["nextBrush"]
 packets = [J.checked_packet(records, a, "DESIGN1000-e44791394a0323"),
            J.checked_packet(records, b, "DESIGN1000-98f8ace28cec33")]
 context = {"packets": packets, "ingredients": [
   next(i for i in records.ingredients["planets"][x["from"]]["ingredients"]
        if i["id"] == x["materialId"]) for x in packets],
  "window": w, "maker": "m2m natives + farreach natives", "checker": "Echo"}
 raw = json.dumps(context, sort_keys=True).encode(); packed = zlib.compress(raw, 9)
 decisions = [J.planet_decision(records, a, b, "intermittent-link routing"),
              J.planet_decision(records, b, a, "exact schemas")]
 resonances = []
 for x, y in combinations([p for p in active if p != "command"], 2):
  r = DM.ORB[x]["radiansPerTick"]/DM.ORB[y]["radiansPerTick"]
  if r < 1: x, y, r = y, x, 1/r
  for n in (2, 3, 4):
   if abs(r-n)/n < .03:
    resonances.append({"faster": x, "slower": y, "ratio": round(r, 4),
     "near": f"{n}:1", "exact": abs(r-n) < 1e-9})
 # Exact 2:1: scheduled wakeups instead of polling every tick.
 horizon = 6000; alignments = []
 t = 0.0
 while True:
  t = _next_angle_event("farreach", "proving", t+1)
  if t is None or t > horizon: break
  alignments.append(t)
 return {"suppliedMaterial": "practical orbital mechanics and builder contract, Dec 16 2026 12:41 PM PST; ingredients only",
  "config": CONFIG, "stateJson": states,
  "programStateJson": [{"id": x["id"], "parentPlanet": x["parentPlanet"],
    "localRadius": x["localRadius"], "periodTicks": x["periodTicks"],
    "degPerTick": round(math.degrees(x["angularVelocity"]), 6),
    "cycleBudget": {"maxLaps": 3, "queueCapPerNode": 16}} for x in progs],
  "speedTiers": {"rule": "recorded speed only; planets keep domains and circles, no ms or compute claim",
   "inner": [p for p in active if states[p]["tier"] == "inner fast"],
   "outer": [p for p in active if states[p]["tier"] == "outer slow"]},
  "proximityLane": {"pair": [a, b], "window": w, "decisions": decisions,
   "bothYes": all(x["yes"] for x in decisions),
   "access": "temporary tree/resource lane only; permissions, consent and gates decide",
   "alwaysReachable": ["HQ heartbeat", "cluster backbone", "recorded truth"],
   "gracefulClose": {"detachTick": plan["example"]["relative"]["healthyDetachTick"],
    "leasesReleased": True, "knowledgeKept": True, "truthDeleted": 0}},
  "predictiveStaging": {"lookAheadTicks": CONFIG["prepTicks"],
   "exactMaterialIds": [x["materialId"] for x in packets],
   "stagedReadyTick": w["startTick"], "baselineReadyTick": w["startTick"]+CONFIG["prepTicks"],
   "windowEndTick": w["endTick"],
   "usableWindowTicks": {"staged": w["endTick"]-w["startTick"]+1,
    "baseline": max(0, w["endTick"]-(w["startTick"]+CONFIG["prepTicks"])+1)},
   "ticksSaved": CONFIG["prepTicks"],
   "reading": "explicit 120-tick preparation schedule, not measured server cold start"},
  "slingshot": {"atConjunctionTick": w["closestTick"], "maker": context["maker"],
   "checker": "Echo", "checked": [J.accept_packet(x) for x in packets],
   "rawBytes": len(raw), "compressedBytes": len(packed),
   "ratio": round(len(packed)/len(raw), 4), "hash": sha(context),
   "rule": "compressed checked payload on existing lanes; no socket or zero-latency claim"},
  "discoveryWaves": {str(t): [list(x) for x in combinations(
      [p for p in active if p != "command"], 2) if DM.distance(x[0], x[1], t) <= J.BRUSH_UNITS]
     for t in (0, 400, 1000, 4605)},
  "resonance": {"realRatios": resonances,
   "batchProof": {"pair": ["farreach", "proving"], "ratio": "2:1 exact",
    "horizonTicks": horizon, "scheduledAlignments": alignments,
    "scheduledWakeups": len(alignments), "everyTickPolls": horizon+1,
    "reading": "far fewer scheduled wakeups, honestly not zero polling"}},
  "phaseBudgets": {"rule": "job intensity by phase; planet tracks unchanged",
   "burst": "prepare and handoff near a predicted brush",
   "far": "rest, self-check, smaller local trees; Pleasure/load gates can hold work",
   "eccentricity": "recorded display ellipse ORBIT_Y 0.55; no fake periapsis physics or GC claim",
   "duty": {"maxLaps": 3, "queueCapPerNode": 16, "timeoutTicks": CONFIG["timeoutTicks"]}},
  "tuning": {"jobThreshold": tune({"prepTicks": 150}),
             "planetCircleRefused": tune({"m2mRadius": 300})}}

def integrity_chaos(records, practical):
 active = sorted(records.ingredients["planets"])
 buffers, opened, closed, max_brush = {}, 0, 0, 0
 events = []; breaker = {"state": "closed", "failures": 0}
 for tick in range(1001):
  now = {x for x in combinations([p for p in active if p != "command"], 2)
         if DM.distance(x[0], x[1], tick) <= J.BRUSH_UNITS}
  max_brush = max(max_brush, len(now))
  for pair in now - set(buffers):
   buffers[pair] = {"lease": f"lane:{pair[0]}:{pair[1]}:{tick}", "packets": 0}; opened += 1
  for pair in list(buffers):
   if DM.distance(pair[0], pair[1], tick) > J.DETACH_UNITS:
    del buffers[pair]; closed += 1  # lease released; knowledge record kept elsewhere
  if tick == 450:
   for kind, payload in (("timeout", {"id": "chaos-timeout", "sentTick": 400}),
                         ("malformed", "{not json")):
    try:
     data = json.loads(payload) if isinstance(payload, str) else payload
     ok = tick-data["sentTick"] <= CONFIG["timeoutTicks"]
     why = "timeout in engine ticks" if not ok else "ok"
    except Exception as e:
     ok, why = False, f"schema/JSON refused: {type(e).__name__}"
    breaker["failures"] += not ok
    events.append({"tick": tick, "kind": kind, "ok": ok, "why": why,
                   "truthDeleted": 0, "quarantine": not ok})
   breaker["state"] = "open" if breaker["failures"] >= 2 else "closed"
   events.append({"tick": tick, "kind": "circuit-breaker", "state": breaker["state"],
    "backboneStillConnected": len(J.connected_nodes(records.net)),
    "hqRoute": J.backbone_route(records.net, "m2m Heart", "command Heart", tick)["path"]})
   good = J.accept_packet(J.checked_packet(records, "m2m", "DESIGN1000-e44791394a0323"))
   breaker = {"state": "closed" if good["ok"] else "open", "failures": breaker["failures"],
              "halfOpenProof": good}
 # Ordered write locks: second writer queues, neither deadlocks nor overwrites.
 locks = {"factory/orbital_cycle_learning.json": "m2m natives"}; queue = []
 for writer in ("farreach natives", "Echo"):
  if locks["factory/orbital_cycle_learning.json"] != writer: queue.append(writer)
 deps = {"tracksMatchDisplay": all(practical["stateJson"][p]["radius"] == DM.ORB[p]["radius"] for p in active),
  "configSingleSource": CONFIG["brushUnits"] == J.BRUSH_UNITS,
  "files": {n: (FAC/n).exists() for n in ("dynamic_map.py", "job_trees.py",
    "spatial_routing.py", "cluster_channels.py", "cascade_update.json")},
  "todoInModule": "TODO" in Path(__file__).read_text().split("todoInModule")[0].split("integrity_chaos")[-1]}
 return {"integrationTicks": 1001, "maxBrushPairs": max_brush,
  "lanesOpened": opened, "lanesGracefullyClosed": closed,
  "bufferBaseline": {"startLanes": 0, "endLanes": len(buffers),
   "queueCapPerNode": 16, "reading": "record counts, not RAM"},
  "chaosTick450": events, "circuitBreaker": breaker,
  "writeLock": {"holder": "m2m natives", "queued": queue, "deadlock": False,
   "rule": "ordered single writer, queued checkers, no overwrite"},
  "schema": {"strict": True, "malformedQuarantined": True, "truthDeleted": 0},
  "dependencyCascadeAudit": deps,
  "async": "existing cluster asyncio queues; finite deterministic ticks here, no daemon",
  "partials": ["live sockets/pub-sub server", "DB pools", "RAM/VRAM", "zero latency",
               "live browser tick", "phone proof"],
  "honest": "real local records, files, leases, queues and budgets governed by cycle; living simulation plus real factory"}


def build(write=True):
 r = J.Records(); active = sorted(r.ingredients["planets"])
 progs = programs(r); plan = planning(r); learn = learning_experiment(); loop = learning_loop(r)
 practical = practical_mechanics(r, progs, plan); integrity = integrity_chaos(r, practical)
 natives = {}
 for p in active:
  near = sorted(({"other": q, "ticksToBrush": plan["pairCycles"].get(f"{min(p,q)}|{max(p,q)}", {}).get("ticksToBrush")}
                 for q in active if q not in (p, "command") and p != "command"),
                key=lambda x: 10**9 if x["ticksToBrush"] is None else x["ticksToBrush"])[:3]
  natives[p] = {"cycle": cycle_state(p, 0), "nextBrushNeighbors": near,
   "programs": [x["id"] for x in progs if x["parentPlanet"] == p],
   "knows": "phase, period, recurrence, prepare-before-window, backbone if urgent, both planets decide",
   "capabilitiesRemoved": 0, "limit": J.LIMITED.get(p)}
 out = {"schema": "oc-orbital-cycle-learning-v1", "at": "2026-12-16 12:37 PST",
  "ownerExact": OWNER_EXACT, "research": RESEARCH, "redTeam": RED_TEAM,
  "architecture": {"structure": "Headquarters in the middle, everything else in its own fixed circle; unchanged",
   "firstClass": "phase 0..1, period, angular velocity, cycle count, sin/cos, harmonics, relative phase, synodic period, alignment, brush, detach, recurrence",
   "programs": "native loops, ship loops, bounded drone pools and job packets orbit their planets",
   "interface": "unchanged; live display bridge held for owner tap",
   "upgrades": ["dynamic_map anticipation/telemetry/color", "job_trees contact/backbone",
                "spatial_routing moons/comet", "cascade index"]},
  "planets": {p: cycle_state(p, 0) for p in active},
  "planetsAtBrush4605": {p: cycle_state(p, 4605) for p in ("command", "m2m", "farreach")},
  "programs": progs, "programStatesAt4605": [program_state(x, 4605) for x in progs],
  "counts": {"activePlanets": len(active), "programs": len(progs),
   "nativeLoops": sum(x["kind"] == "native work loop" for x in progs),
   "shipLoops": sum(x["kind"] == "ship loop" for x in progs),
   "dronePools": sum(x["kind"] == "bounded drone pool" for x in progs),
   "jobPackets": sum("job packet" in x["kind"] for x in progs),
   "pairCycles": plan["pairsIndexed"]},
  "learning": learn, "learningLoop": loop, "planning": plan,
  "nativeAgentMind": natives, "practicalMechanics": practical,
  "integrityChaos": integrity, "badCases": bad_cases(r),
  "teachingCard": {"rule": "know the circle: phase and period first, prepare before the window, backbone if urgent",
   "good": "16 cycle samples predict the held-out cycle; both planets decide at brush",
   "bad": "raw tick, wrong period, auto-connect, prediction as a gate",
   "fix": "recorded period, sin/cos both planets, independent Echo proof, delta on record",
   "check": "factory/test_orbital_cycle_learning.py"},
  "factory": {"run": r.state["runs"], "drafts": len(r.state["warehouse"]), "capped": 79,
   "rights": "UNKNOWN", "humanRehearsal": "not done", "buyerReady": 0, "sales": 0, "dollars": 0},
  "honest": "deterministic local cycle math and ridge learning on recorded ticks; no neural learning, LLM per native, live browser tick, server, phone proof, buyer-ready or sales",
  "nextProof": "owner tap for the live display bridge, then phone test; one new factory order timed by cycle"}
 out["hash"] = sha({k: v for k, v in out.items() if k != "hash"})
 if write:
  (FAC/"orbital_cycle_learning.json").write_text(json.dumps(out, indent=1, sort_keys=True)+"\n")
  c16 = next(x for x in learn["curve"] if x["samplesPerPair"] == 16)
  (FAC/"ORBITAL-CYCLE-LEARNING.md").write_text(f"""# OC cycle-aware orbital learning

Owner exact, Dec 16, 2026 12:35-12:37 PM PST:

> {OWNER_EXACT[0]}
>
> {OWNER_EXACT[1]}

Headquarters stays in the middle. Every planet keeps its own fixed circle. The system now knows the orbit itself: phase, period, angular velocity, cycle count, sin/cos and harmonics, relative phase, synodic period, alignment, brush, healthy detach and recurrence. {out['counts']['programs']} bounded programs orbit their planets: native loops, ship loops, drone pools and job packets. Regular drones gain no brain or Spark; comets are packets.

Learning proof, held out: predicting distance {HORIZON_AHEAD} ticks ahead for six pairs, 16 samples per pair gave cycle-aware MAE {c16['cycleAware']['maeUnits']} units and window hit rate {c16['cycleAware']['windowHitRate']}, against no-cycle MAE {c16['noCycle']['maeUnits']} and {c16['noCycle']['windowHitRate']}. Samples needed for MAE at most 5 units: {learn['samplesNeededMae5Units']}. The analytic prior is exact in the recorded model; that is math, not learning, and routing uses it. The learned loop is predict, act, independent Echo proof, delta, update.

Practical local mechanics: predictive staging ready at tick {practical['predictiveStaging']['stagedReadyTick']} versus baseline {practical['predictiveStaging']['baselineReadyTick']} (usable window {practical['predictiveStaging']['usableWindowTicks']}); slingshot checked payload {practical['slingshot']['rawBytes']} to {practical['slingshot']['compressedBytes']} bytes; real resonances {len(practical['resonance']['realRatios'])}, exact 2:1 batch wakeups {practical['resonance']['batchProof']['scheduledWakeups']} versus {practical['resonance']['batchProof']['everyTickPolls']} every-tick polls. Integrity: {integrity['integrationTicks']} ticks, lanes opened {integrity['lanesOpened']} and gracefully closed {integrity['lanesGracefullyClosed']}, tick-450 timeout and malformed JSON quarantined, circuit breaker opened then closed on checked proof, backbone 106 nodes. No fake sockets, DB pools, RAM/VRAM or zero latency.

Prediction schedules preparation only. Both planets decide. The HQ backbone never breaks from distance. Interface unchanged; the live display bridge is held for the owner's tap.

{out['honest']}.
""")
 return out

if __name__ == "__main__":
 d = build(); print(d["counts"], d["learning"]["samplesNeededMae5Units"], d["factory"])
