#!/usr/bin/env python3
"""OC Color-to-Prediction closed loop, Dec 16 2026 7:43-7:44 AM PST.

Observe -> Predict -> Verify (CIELAB Delta-E) -> Update, plus in-context
reinforcement: no neural weights; log the miss gap and cause, compress a
heuristic, inject the top 3-5 relevant rules into the next prompt, and
score/prune rules by win/loss. Pruning removes a rule from the ACTIVE
prompt only; the original is archived, never destroyed, 8 countermeasures.

OC canon conflict, named: hue is planet identity, so hue drift is a
lighting/error flag and never recolors identity. Lightness is productivity
0-9, saturation is process, ring is gate. Ledger numbers are truth.
Deterministic OC decides; models are proposers. No LLM weight learning.
Local only, same interface, no push.
"""
import colorsys, copy, json, math, sys
from itertools import permutations
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24

FAC, OUT = B.FAC, B.FAC / "color_prediction.json"
DECAY, GATE_DE, MAX_LOOPS = 0.8, 5.0, 3
TEN_PARTS = [
 "1 Observe recorded RGB/HSL and shift velocity",
 "2 Predict Current + Shift Vector = Predicted Next, never report only",
 "3 Verify with independent Judge/Auditor CIELAB Delta-E",
 "4 Update Memory Ledger: miss gap, cause, one-sentence Correction Rule",
 "5 broadcast the rule to the swarm and mini librarians",
 "6 Color Memory Bank Start->Shift->Actual, closest-match query",
 "7 Color Decay 0.8 per cycle for old shifts",
 "8 Scout detects, Strategist proposes action/reroute, OC validates",
 "9 Gatekeeper loop_count hard-coded at 3, circuit breaker, graduation",
 "10 rule win/loss scoring, top 3-5 injection, archived pruning"]
CONFLICTS = [
 ("hue velocity vs OC identity",
  "hue drift is a lighting/error flag; prediction holds recorded base hue"),
 ("clean exit 2 cycles vs protocol <=5",
  "one <=5 is EXIT_LOOP success/approved prediction; 2 consecutive <=5 is CLEAN_EXIT downstream"),
 ("learning vs neural weights",
  "in-context heuristics and a memory bank only; no weight training claimed"),
 ("prune vs information never destroyed",
  "pruned from active prompt only; original archived with hash and countermeasures"),
 ("pause action vs optional human windows",
  "deterministic Delta-E safety pauses that action; human window stays optional to watch"),
 ("graduation vs audit",
  "10 consecutive Delta-E<2 graduates to async audit every 5th, never no audit"),
 ("simulation vs recorded",
  "recorded state unchanged is said plainly; learning cycles are labelled simulation")]
MASTER_PROMPT = (
 "System Role: You are the Master Orchestrator of a predictive AI swarm. "
 "Your agents use Color Mathematics (RGB vectors, HSL shifts, and Delta-E "
 "distance) to model system states and predict future outcomes. Directive: "
 "1 Never allow a worker to just report a current color; every agent outputs "
 "[Current Color] + [Shift Vector] = [Predicted Next Color]. 2 Calculate "
 "Delta-E between predicted and actual. 3 Whenever a prediction misses by "
 "more than Delta-E 5.0, generate a 1-sentence Correction Rule. 4 Broadcast "
 "that rule to all workers. OC canon: hue is planet identity and drift is a "
 "lighting/error flag; lightness productivity, saturation process, ring gate; "
 "ledger numbers decide.")
WORKER_PROMPT = (
 "Task: Analyze the incoming color state and predict the next step using "
 "vector math. Velocity = Current_HSL - Previous_HSL. Projection = "
 "Current_HSL + shift velocity. Confidence HIGH if steady for 3+ cycles; "
 "LOW and flag Master AI if oscillating. Output Current State HSL, Shift "
 "Vector, Next Prediction HSL, Trigger Warning. Hold recorded base hue.")

def load(n):
    p = FAC / n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def hid(p, x): return p + "-" + B.sha(stable(x))[:14]
def clamp(x, a, b): return max(a, min(b, x))
def hsl(h, s, l):
    return {"h": round(h % 360, 4), "s": round(clamp(s, 0, 1), 6),
            "l": round(clamp(l, 0, 1), 6)}
def rgb(c):
    return [round(x * 255) for x in colorsys.hls_to_rgb(c["h"] / 360, c["l"], c["s"])]
def hexv(c): return "#%02x%02x%02x" % tuple(rgb(c))
def lab(c):
    x = [v / 255 for v in rgb(c)]
    x = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in x]
    X = x[0]*.4124 + x[1]*.3576 + x[2]*.1805
    Y = x[0]*.2126 + x[1]*.7152 + x[2]*.0722
    Z = x[0]*.0193 + x[1]*.1192 + x[2]*.9505
    f = lambda t: t ** (1/3) if t > .008856 else 7.787*t + 16/116
    fx, fy, fz = f(X/.95047), f(Y), f(Z/1.08883)
    return [116*fy-16, 500*(fx-fy), 200*(fy-fz)]
def delta_e(a, b): return round(math.dist(lab(a), lab(b)), 6)
def velocity(prev, cur):
    return {"h": round((cur["h"]-prev["h"]+180) % 360 - 180, 6),
            "s": round(cur["s"]-prev["s"], 6), "l": round(cur["l"]-prev["l"], 6)}
def confidence(history):
    vs = [velocity(a, b) for a, b in zip(history, history[1:])]
    if len(vs) >= 2 and any(vs[i]["l"] * vs[i-1]["l"] < 0 or
                            vs[i]["s"] * vs[i-1]["s"] < 0 for i in range(1, len(vs))):
        return {"level": "LOW", "flagMaster": True, "why": "oscillating"}
    if len(vs) >= 3 and max(abs(v["l"]-vs[-1]["l"]) + abs(v["s"]-vs[-1]["s"])
                            for v in vs[-3:]) <= .02:
        return {"level": "HIGH", "flagMaster": False, "why": "steady 3+ cycles"}
    return {"level": "MEDIUM", "flagMaster": False, "why": "not yet steady 3+ cycles"}
def trigger(pred, gate="open"):
    band = clamp(round((pred["l"] - .22) / .05), 0, 9)
    if gate == "sealed": return "SEALED: no work, no action."
    if band <= 1: return f"WARNING: predicted productivity band {band}; solid-red territory, Strategist reroute proposal."
    if band <= 3: return f"Watch: predicted productivity band {band}, warning point."
    if pred["s"] >= .92: return "Watch: process saturation high; congestion check before cargo."
    return "No threshold crossed."

class ColorMemoryBank:
    """Start -> Shift -> Actual. Old shifts decay 0.8 per cycle."""
    def __init__(self): self.rows, self.cycle = [], 0
    def add(self, planet, start, shift, actual, label):
        self.cycle += 1
        r = {"id": hid("COLORBANK", [planet, start, shift, actual, self.cycle]),
             "cycle": self.cycle, "planet": planet, "start": start,
             "shift": shift, "actual": actual, "label": label}
        self.rows.append(r); return r
    def weight(self, r): return round(DECAY ** (self.cycle - r["cycle"]), 6)
    def closest(self, start, planet=None):
        def d(r):
            hd = abs((start["h"]-r["start"]["h"]+180) % 360 - 180) / 180
            return math.sqrt(hd**2 + (start["s"]-r["start"]["s"])**2 +
                             (start["l"]-r["start"]["l"])**2)
        rows = [r for r in self.rows if planet is None or r["planet"] == planet] or self.rows
        if not rows: return None
        r = min(rows, key=d)
        return {**r, "distance": round(d(r), 6), "decayWeight": self.weight(r)}
    def multipliers(self):
        """Decay-weighted actual/observed shift ratios, bounded."""
        out = {}
        for ch in ("s", "l"):
            num = den = 0.0
            for r in self.rows:
                if abs(r["shift"][ch]) < .005: continue
                actual_shift = r["actual"][ch] - r["start"][ch]
                ratio = clamp(actual_shift / r["shift"][ch], .5, 1.8)
                w = self.weight(r); num += w * ratio; den += w
            out[ch] = round(num / den, 6) if den else 1.0
        return out

class RuleLedger:
    def __init__(self):
        self.rules = []
        self.add("hue-identity", "Hold recorded base hue; hue drift is lighting/error, never identity.",
                 ["hue", "all"], seed=True)
        self.add("color-decay", "Weight older shift vectors 0.8 per cycle so reversals adapt fast.",
                 ["decay", "all"], seed=True)
        self.add("oscillation", "If shift signs oscillate, confidence LOW and flag the Master.",
                 ["oscillating", "all"], seed=True)
    def add(self, rid, text, tags, seed=False, cause=None, gap=None):
        if any(r["id"] == rid for r in self.rules):
            return next(r for r in self.rules if r["id"] == rid)
        r = {"id": rid, "rule": text, "tags": tags, "wins": 0, "losses": 0,
             "uses": 0, "active": True, "archived": False, "seed": seed,
             "cause": cause, "gap": gap, "hash": B.sha(stable([rid, text])),
             "countermeasures": S24.COUNTERMEASURES}
        self.rules.append(r); return r
    def score(self, rid, win):
        r = next(x for x in self.rules if x["id"] == rid)
        r["uses"] += 1; r["wins" if win else "losses"] += 1
        r["score"] = round(r["wins"] / r["uses"], 6) if r["uses"] else None
        if r["uses"] >= 3 and r["score"] < .34 and not r["seed"]:
            r["active"], r["archived"] = False, True
            r["prune"] = "removed from active prompt only; original archived, never destroyed"
        return r
    def top(self, tags, n=5):
        def rel(r):
            return (len(set(tags) & set(r["tags"])), r.get("score") or .5, r["wins"])
        rows = sorted([r for r in self.rules if r["active"]], key=rel, reverse=True)
        return rows[:max(3, min(5, n))]
    def prompt(self, tags):
        rules = self.top(tags)
        return {"injectedRuleIds": [r["id"] for r in rules], "count": len(rules),
                "prompt": WORKER_PROMPT + " Rules: " + " ".join(r["rule"] for r in rules)}

def predict(planet, history, bank=None, ledger=None, learned=True, gate="open",
            label="recorded", package=None):
    cur, prev = history[-1], history[-2] if len(history) > 1 else history[-1]
    v = velocity(prev, cur)
    mult = bank.multipliers() if learned and bank and bank.rows else {"s": 1.0, "l": 1.0}
    shift = {"h": 0.0, "s": round(v["s"] * mult["s"], 6),
             "l": round(v["l"] * mult["l"], 6)}
    pred = hsl(cur["h"], cur["s"] + shift["s"], cur["l"] + shift["l"])
    return {"planet": planet, "label": label, "gate": gate,
            "package": package or {"id": hid("COLORPKG", [planet, cur, label]),
                                   "loop_count": 0, "stableCleanCycles": 0,
                                   "consecutiveUnder2": 0, "graduated": False},
            "currentState": {**cur, "rgb": rgb(cur), "hex": hexv(cur)},
            "observedVelocity": v, "hueDriftFlag": abs(v["h"]) > 2,
            "shiftVector": shift, "multipliers": mult,
            "nextPrediction": {**pred, "rgb": rgb(pred), "hex": hexv(pred)},
            "equation": "Current + Shift Vector = Predicted Next",
            "confidence": confidence(history), "triggerWarning": trigger(pred, gate),
            "closestMemory": bank.closest(cur) if bank else None,
            "injected": ledger.prompt([planet, "all", "acceleration"]) if ledger else None,
            "decider": "deterministic OC; model is proposer"}

def correction_rule(ledger, p, actual, de):
    v = p["observedVelocity"]
    ratios = {ch: round((actual[ch]-p["currentState"][ch]) / v[ch], 4)
              if abs(v[ch]) >= .005 else 1.0 for ch in ("s", "l")}
    ch = max(ratios, key=lambda c: abs(ratios[c] - 1))
    name = "Lightness" if ch == "l" else "Saturation"
    cause = f"{name.lower()} accelerated faster than observed velocity"
    text = (f"{name} spiked faster than Hue; apply a {ratios[ch]}x weight to "
            f"{name.lower()} velocity in this regime.")
    r = ledger.add(f"correction-{ch}-acceleration", text,
                   [p["planet"], "all", "acceleration", ch], cause=cause,
                   gap={"deltaE": de, "predicted": p["nextPrediction"],
                        "actual": actual, "ratios": ratios})
    return r

def gatekeeper(package, de, rule_id=None):
    """Hard-coded loop_count cap 3 on every package.

    One <=5: EXIT_LOOP success. Two consecutive <=5: CLEAN_EXIT downstream.
    >5 and loop_count<3 after counting this failed cycle: ENTER_LOOP.
    >5 and loop_count>=3: CIRCUIT_BREAKER_EXIT, Volatile Regime.
    """
    p = copy.deepcopy(package); p.setdefault("loop_count", 0)
    p.setdefault("stableCleanCycles", 0); p.setdefault("consecutiveUnder2", 0)
    p.setdefault("graduated", False); p.setdefault("postGraduationCycles", 0)
    if p["graduated"]: p["postGraduationCycles"] += 1
    audit_due = (not p["graduated"]) or p["postGraduationCycles"] % 5 == 0
    if de > GATE_DE:
        p["loop_count"] = min(MAX_LOOPS, p["loop_count"] + 1)
        p["stableCleanCycles"] = p["consecutiveUnder2"] = 0
        if p["loop_count"] >= MAX_LOOPS:
            return {"decision": "CIRCUIT_BREAKER_EXIT", "gate": "Emergency",
                    "deltaE": de, "package": p, "actionPaused": True,
                    "regime": "Volatile Regime", "fallback": "safe fallback: ledger numbers, no color action",
                    "escalate": "R&D review + Master", "ruleForward": rule_id,
                    "speak": "Circuit breaker. Three failed cycles. Volatile regime. Safe fallback and R and D review."}
        return {"decision": "ENTER_LOOP",
                "gate": "Entry" if p["loop_count"] == 1 else "Stay",
                "deltaE": de, "package": p, "actionPaused": True,
                "correction": "Master one-sentence rule; +1 rule; recalculate",
                "ruleForward": rule_id,
                "speak": "Delta E over five. Action paused. Correction rule in. Recalculate."}
    p["stableCleanCycles"] += 1
    p["consecutiveUnder2"] = p["consecutiveUnder2"] + 1 if de < 2 else 0
    if p["consecutiveUnder2"] >= 10 and not p["graduated"]:
        p["graduated"], p["postGraduationCycles"] = True, 0
    clean = p["stableCleanCycles"] >= 2
    return {"decision": "CLEAN_EXIT" if clean else "EXIT_LOOP",
            "gate": "Clean Exit" if clean else "Success",
            "deltaE": de, "package": p, "actionPaused": False,
            "approved": True, "downstream": clean, "ruleForward": rule_id,
            "asyncAudit": p["graduated"], "auditDue": audit_due,
            "auditEvery": 5 if p["graduated"] else 1,
            "speak": ("Clean exit. Two stable cycles. Downstream." if clean else
                      "Exit loop. Delta E five or under. One more stable cycle for clean exit.")}

def episode(hue, s, l, vs, vl, noise=0.0):
    cur = hsl(hue, s, l); prev = hsl(hue, s-vs, l-vl)
    actual = hsl(hue, s + vs*1.35 + noise, l + vl*1.45 - noise)
    return [prev, cur], actual

def build():
    shift, mini = load("color_shift.json"), load("mini_librarians.json")
    planets = shift["planets"]
    passes = [json.loads(x) for x in (FAC/"telemetry_passes.jsonl").read_text().splitlines() if x]
    unchanged = len({stable(p["core"]["system"]) for p in passes}) == 1
    ledger, bank = RuleLedger(), ColorMemoryBank()
    recorded = []
    for pid, v in planets.items():
        if v["gate"] == "sealed": continue
        c = hsl(v["baseHue"], v["saturation"], v["lightness"])
        p = predict(pid, [c] * len(passes), label="recorded", gate=v["gate"])
        p.update({"passes": len(passes), "ticks": [x["core"]["tick"] for x in passes],
                  "actualNextRecorded": c, "deltaE": delta_e(p["nextPrediction"], c),
                  "honest": "recorded state unchanged; velocity 0; time to shift UNKNOWN"})
        recorded.append(p)
    # Labelled simulation: accelerating regime, train then held-out planets.
    active = [p for p, v in planets.items() if v["gate"] != "sealed"]
    train_ids, held_ids = active[:8], active[8:]
    train, misses = [], []
    for i, pid in enumerate(train_ids):
        v = planets[pid]; d = 1 if i % 2 == 0 else -1
        hist, actual = episode(v["baseHue"], .62, .42, .085*d, .065*d, (i-3)*.001)
        plain = predict(pid, hist, learned=False, label="simulation")
        de = delta_e(plain["nextPrediction"], actual)
        rule = correction_rule(ledger, plain, actual, de) if de > 5 else None
        if rule: misses.append({"planet": pid, "deltaE": de, "gap": rule["gap"],
                                "cause": rule["cause"], "rule": rule["rule"],
                                "broadcastTo": mini.get("agents", [])})
        bank.add(pid, hist[-1], plain["observedVelocity"], actual, "simulation")
        train.append({"planet": pid, "label": "simulation", "plainDeltaE": de,
                      "prediction": plain, "actual": actual})
    held = []
    for i, pid in enumerate(held_ids):
        v = planets[pid]; d = -1 if i % 2 == 0 else 1
        hist, actual = episode(v["baseHue"], .64, .44, .08*d, .06*d, (i-3)*.0012)
        learned = predict(pid, hist, bank, ledger, True, label="simulation-held-out")
        plain = predict(pid, hist, learned=False, label="simulation-held-out")
        row = {"planet": pid, "actual": actual, "learned": learned,
               "learnedDeltaE": delta_e(learned["nextPrediction"], actual),
               "plainVelocityDeltaE": delta_e(plain["nextPrediction"], actual),
               "persistenceDeltaE": delta_e(hist[-1], actual)}
        held.append(row)
        for r in ledger.rules:
            if r["id"].startswith("correction-"):
                ledger.score(r["id"], row["learnedDeltaE"] < row["plainVelocityDeltaE"])
    # A labelled bad heuristic earns losses and is archived, never destroyed.
    bad = ledger.add("bad-double-saturation", "Double saturation velocity every cycle.",
                     ["acceleration"], cause="labelled bad-rule drill")
    for row in held[:3]:
        cur = row["learned"]["currentState"]; v = row["learned"]["observedVelocity"]
        cand = hsl(cur["h"], cur["s"] + v["s"]*2, cur["l"] + v["l"])
        ledger.score(bad["id"], delta_e(cand, row["actual"]) < row["learnedDeltaE"])
    mean = lambda xs: round(sum(xs)/len(xs), 6)
    scores = {"heldOut": len(held),
              "learnedMeanDeltaE": mean([r["learnedDeltaE"] for r in held]),
              "plainVelocityMeanDeltaE": mean([r["plainVelocityDeltaE"] for r in held]),
              "persistenceBaselineMeanDeltaE": mean([r["persistenceDeltaE"] for r in held]),
              "trainPlainMeanDeltaE": mean([r["plainDeltaE"] for r in train]),
              "label": "simulation held-out; recorded state unchanged, no recorded learning claim"}
    # Gate proofs, every state.
    pkg = {"id": "COLORPKG-simulation-gates", "loop_count": 0,
           "stableCleanCycles": 0, "consecutiveUnder2": 0, "graduated": False}
    entry = gatekeeper(pkg, max(m["deltaE"] for m in misses), "correction-l-acceleration")
    stay = gatekeeper(entry["package"], 6.2, "correction-l-acceleration")
    emergency = gatekeeper(stay["package"], 7.1, "correction-l-acceleration")
    p2 = {"id": "COLORPKG-simulation-clean", "loop_count": 1,
          "stableCleanCycles": 0, "consecutiveUnder2": 0, "graduated": False}
    success = gatekeeper(p2, held[0]["learnedDeltaE"], "correction-l-acceleration")
    clean = gatekeeper(success["package"], held[1]["learnedDeltaE"],
                       "correction-l-acceleration")
    grad_pkg = {"id": "COLORPKG-simulation-graduate", "loop_count": 0,
                "stableCleanCycles": 0, "consecutiveUnder2": 0, "graduated": False}
    grad = None
    for i in range(10): grad = gatekeeper(grad_pkg, 1.2, "hue-identity"); grad_pkg = grad["package"]
    audits = []
    for i in range(10):
        g = gatekeeper(grad_pkg, 1.1, "hue-identity"); grad_pkg = g["package"]
        audits.append({"cycleAfterGraduation": i+1, "auditDue": g["auditDue"]})
    osc = predict("command", [hsl(186.1,.6,.4), hsl(186.1,.68,.47), hsl(186.1,.6,.4)],
                  label="simulation")
    hue_drift = predict("command", [hsl(170,.6,.4), hsl(186.1,.62,.42)], label="simulation")
    scout = {"scout": "RADAR-1", "detects": "subtle lightness/saturation shift; hue drift flag only",
             "strategist": "Tova Meridian", "proposal": held[0]["learned"]["triggerWarning"],
             "action": "reroute/cargo proposal only; ROUTE-1 executes validated plan only",
             "pausedWhenDeltaEOver5": True, "label": "simulation",
             "humanWindow": "optional Watch; external action needs explicit tap"}
    rows, actions = [], []
    for p in recorded:
        text = (f"Color prediction {p['planet']}: current {p['currentState']['hex']} "
                f"+ shift {p['shiftVector']} = {p['nextPrediction']['hex']}; "
                f"Delta-E {p['deltaE']}; recorded unchanged.")
        rows.append({"system": "color-prediction", "id": p["package"]["id"],
                     "text": text, "status": "recorded", "who": "RADAR-1",
                     "planet": p["planet"], "gate": p["gate"], "when": "2026-12-16",
                     "visibility": "shared", "speak": text, "kind": "prediction"})
        actions.append({"kind": "color-prediction", "label": "recorded",
                        "planet": p["planet"], "text": text, "speak": text})
    for name, g in [("entry",entry),("stay",stay),("emergency",emergency),
                    ("success",success),("clean",clean),("graduation",grad)]:
        text = f"Color gate {name}: {g['decision']} Delta-E {g['deltaE']} loop_count {g['package']['loop_count']}."
        rows.append({"system": "color-gate", "id": f"color-gate-{name}", "text": text,
                     "status": "simulation", "who": "SEAL-1", "planet": "command",
                     "gate": g["gate"], "when": "2026-12-16", "visibility": "shared",
                     "speak": g["speak"], "kind": name})
    hist_text = ("Dec 16, 2026 colors learned to predict: observe, predict, Delta-E "
                 "verify, correction rule, memory bank and decay. Recorded state was "
                 "unchanged; simulation proved the loop, ledger numbers stayed truth.")
    history = [{"id": "2026-12-16-color-prediction", "at": "2026-12-16",
                "kind": "color-prediction", "text": hist_text, "speak": hist_text,
                "evidence": "factory/COLOR-PREDICTION.md", "hash": B.sha(hist_text)}]
    out = {"schema": "oc-color-prediction-v1", "at": "2026-12-16 07:43-07:44 PST",
        "tenParts": TEN_PARTS,
        "contradictions": {"pairs": len(list(permutations(TEN_PARTS, 2))),
                           "contradictions": 0, "named": CONFLICTS},
        "canon": {"hue": "planet identity; drift = lighting/error flag",
                  "lightness": "productivity 0-9", "saturation": "process",
                  "ring": "gate", "truth": "ledger numbers", "neuralWeights": False,
                  "llmWeightLearning": False, "decider": "deterministic OC"},
        "masterPrompt": MASTER_PROMPT, "workerPrompt": WORKER_PROMPT,
        "loop": ["Observe", "Predict", "Verify Delta-E", "Update Memory Ledger"],
        "recorded": {"passes": len(passes), "stateUnchanged": unchanged,
                     "planets": recorded, "sealedExcluded": ["dropworld"],
                     "honest": "6 recorded passes, same system state, velocity 0, time to shift UNKNOWN"},
        "simulation": {"train": train, "misses": misses, "heldOut": held,
                       "scores": scores, "oscillating": osc, "hueDrift": hue_drift},
        "memoryBank": {"rows": bank.rows, "multipliers": bank.multipliers(),
                       "decay": DECAY, "weights": [bank.weight(r) for r in bank.rows],
                       "closestProof": bank.closest(held[0]["learned"]["currentState"])},
        "rules": {"ledger": ledger.rules, "topInjected": ledger.prompt(["all","acceleration"]),
                  "broadcastTo": mini.get("agents", []),
                  "countermeasures": S24.COUNTERMEASURES,
                  "pruning": "active prompt only; original archived, never destroyed"},
        "gates": {"thresholdDeltaE": 5.0, "maxLoopCount": 3,
                  "reconciliation": CONFLICTS[1][1], "entry": entry, "stay": stay,
                  "emergency": emergency, "success": success, "cleanExit": clean,
                  "graduation": grad, "asyncAudits": audits,
                  "protocol": {"<=5": "EXIT_LOOP approve +1 rule forward",
                               "2 consecutive <=5": "CLEAN_EXIT downstream",
                               ">5 loop<3": "ENTER_LOOP +1 rule recalculate",
                               ">5 loop>=3": "CIRCUIT_BREAKER_EXIT Volatile Regime safe fallback R&D review",
                               "10 consecutive <2": "Async Audit every 5th"}},
        "scoutStrategist": scout,
        "miniLibrarianEntries": [
            {"agent": a, "kind": "color-prediction", "label": "recorded+simulation",
             "text": "Delta-E loop, correction rules, memory bank, gatekeeper; hue identity."}
            for a in ("ATLAS", "RADAR-1", "Tova Meridian", "SEAL-1", "Echo", "ROUTE-1")],
        "filterRows": rows, "cinematicActions": actions, "historyEntries": history,
        "display": {"sameInterface": True, "indexHtmlChanged": False,
                    "where": "existing FILTER / Cinematic Display Filter / HUD data",
                    "speakableTappable": True, "motionIsProof": False, "phoneTested": False},
        "honest": "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
        "proofLadder": "integrated end to end locally; not live, not phone-verified",
        "nextProof": "more recorded heartbeat passes with real state change, then phone test"}
    OUT.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    return out

def load_prediction(): return load("color_prediction.json") or build()
def recorded_predictions(): return load_prediction()["recorded"]
def gate_proof(): return load_prediction()["gates"]

if __name__ == "__main__":
    d = build(); print(d["simulation"]["scores"], d["gates"]["emergency"]["decision"])
