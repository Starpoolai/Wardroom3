#!/usr/bin/env python3
"""Echo audits before things break. Iceman freezes only what needs freezing.

Ace Echo (existing OC inspection agent) checks recorded factory truth every
run: state, hashes, warehouse, planets, queue, loops, duplicates, gates.
Iceman is a NEW seat named by the owner on 2026-12-15 -- no earlier agent by
that name exists in the roster, and no past is invented for him. His one job
is the circuit breaker.

Scoped first: a bad job freezes that job, a sick planet that planet, a
faulting agent that agent, a bad lane that lane. The WHOLE factory freezes
only when the fault is systemic (recorded truth itself cannot be trusted).
A freeze stops work in its scope, preserves state exactly as recorded, and
writes the reason. Only Ace or the owner can unfreeze, and only once the
fault that caused it audits clean. Scheduled runs can never unfreeze.
"""
import json, re
from collections import Counter
from datetime import datetime, timezone
from itertools import combinations

SCOPES = ("job", "planet", "agent", "lane", "whole")
LANES = ("production", "planets", "llm")
UNFREEZERS = ("Ace", "owner")
PRIVATE = re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b|password\s*[:=]", re.I)


def _f(sev, code, scope, target, detail):
    return {"severity": sev, "code": code, "scope": scope, "target": target, "detail": detail}


def audit(state, designs, combos, topics, fac, ware, sha, cap, when="pre-run"):
    """Echo's health check. Returns findings; criticals carry a freeze scope."""
    out = []
    crit = lambda c, s, t, d: out.append(_f("critical", c, s, t, d))
    warn = lambda c, s, t, d: out.append(_f("warning", c, s, t, d))
    # --- state itself: if recorded truth is malformed, that is systemic
    if not isinstance(state, dict) or state.get("schema") != "oc-factory-state/1":
        crit("state_schema", "whole", "factory", "state schema missing or wrong"); state = {"runs": 0, "warehouse": []}
        return _report(state, out, when)
    wh = state.get("warehouse")
    if not isinstance(wh, list) or not all(isinstance(state.get(k), int) and state[k] >= 0
                                           for k in ("runs", "cursor")):
        crit("state_types", "whole", "factory", "warehouse/runs/cursor malformed")
        return _report({**state, "warehouse": []}, out, when)
    if state["cursor"] > len(combos):
        crit("cursor_past_queue", "whole", "factory", f"cursor {state['cursor']} > {len(combos)} combos")
    if (state.get("lastRun") or {}).get("run", 0) > state["runs"]:
        crit("run_clock", "whole", "factory", "lastRun is ahead of the run counter")
    if len(wh) > cap:
        crit("warehouse_over_cap", "whole", "factory", f"{len(wh)} > cap {cap}")
    # --- designs and planets on the roster
    ids = [d["designId"] for d in designs]
    if len(ids) != len(set(ids)):
        crit("duplicate_designs", "whole", "factory", "design index has duplicate ids")
    planets = sorted({d["planet"] for d in designs})
    if len(planets) != 17:
        crit("planet_roster", "whole", "factory", f"{len(planets)} planets in designs, expected 17")
    # --- warehouse truth: duplicates are systemic, single damage is scoped
    for key in ("sku", "combo"):
        dup = [k for k, n in Counter(x.get(key) for x in wh).items() if n > 1]
        if dup:
            crit(f"duplicate_{key}", "whole", "factory", f"recorded truth ambiguous: {dup}")
    hash_bad, gate_bad = [], []
    for x in wh:
        bad = [n for n, h in (x.get("files") or {}).items()
               if not (ware / x["sku"] / n).exists() or sha((ware / x["sku"] / n).read_bytes()) != h]
        if bad or not x.get("files"):
            hash_bad.append(x)
        if x.get("buyerReady") or x.get("score_capped", 0) > 79:
            gate_bad.append(x)
        if x.get("maker") == x.get("checker"):
            crit("maker_is_checker", "agent", x.get("maker"), f"{x['sku']}: maker checked own work")
        md = ware / x["sku"] / "goods.md"
        if md.exists() and PRIVATE.search(md.read_text()):
            crit("private_data", "job", x["design"], f"{x['sku']} screens private; job held for Ace")
    if len(hash_bad) >= 3:
        crit("hash_damage_wide", "whole", "factory", f"{len(hash_bad)} SKUs fail hashes: storage untrusted")
    else:
        for x in hash_bad:
            crit("hash_mismatch", "job", x["design"], f"{x['sku']} files missing or hash-broken")
    if len(gate_bad) >= 3:
        crit("gates_wide", "whole", "factory", f"{len(gate_bad)} drafts claim past the gates")
    else:
        for x in gate_bad:
            crit("gate_breach", "job", x["design"], f"{x['sku']} buyerReady/score past 79 capped")
    orphans = sorted(p.name for p in ware.iterdir() if p.is_dir()) if ware.exists() else []
    orphans = [o for o in orphans if o not in {x["sku"] for x in wh}]
    if len(orphans) >= 3:
        crit("orphans_wide", "whole", "factory", f"{len(orphans)} unrecorded warehouse folders")
    else:
        for o in orphans:
            crit("orphan_folder", "job", o, "warehouse folder with no recorded manifest")
    # --- near duplicates: hold the later job, not the factory
    tok = lambda t: set(re.findall(r"[a-z0-9]+", t.lower()))
    for a, b in combinations(wh, 2):
        ta, tb = tok(a["title"]), tok(b["title"])
        if ta and tb and len(ta & tb) / len(ta | tb) >= 0.85 and a["combo"] != b["combo"]:
            crit("near_duplicate", "job", b["design"], f"{a['sku']} ~ {b['sku']} titles >=0.85")
    # --- planets: missing/stale records freeze that planet only
    work = state.get("planetWork") or {}
    if work:
        missing = [p for p in planets if p not in work]
        if len(missing) > 3:
            crit("planet_records_wide", "whole", "factory", f"{len(missing)} planet records missing")
        else:
            for p in missing:
                crit("planet_record_missing", "planet", p, "no recorded named-job output")
        for p, r in work.items():
            if r.get("run", state["runs"]) < state["runs"] - 1 and not is_frozen(state, "planet", p):
                crit("planet_stale", "planet", p, f"record from run {r.get('run')}, factory at {state['runs']}")
    for p in planets:
        if not topics.get(p):
            warn("no_recorded_data", "planet", p, "spec-only until Ace brings real data")
    # --- queue and loops
    left = len(combos) - state["cursor"] + len(state.get("deferredCombos", []))
    if left <= 0:
        warn("queue_exhausted", "lane", "production", "every design/audience combo used; Ace brings new designs")
    elif left < 10:
        warn("queue_low", "lane", "production", f"{left} combos left")
    if len(wh) >= cap - 6:
        warn("warehouse_near_cap", "lane", "production", f"{len(wh)}/{cap}")
    runs_seen = [d.get("run") for d in state.get("debriefs", [])]
    if len(runs_seen) != len(set(runs_seen)):
        crit("loop_duplicate_runs", "whole", "factory", "same run debriefed twice: loop or replay")
    fails = Counter(x.get("sku") for x in state.get("lessons", []) if x.get("fails"))
    for sku, n in fails.items():
        if n >= 3:
            design = next((x["design"] for x in wh if x["sku"] == sku), sku)
            crit("loop_repeated_failure", "job", design, f"{sku} failed {n} times; fix, never lower the checker")
    return _report(state, out, when)


def _report(state, out, when):
    return {"schema": "oc-echo-audit/1", "when": when, "auditor": "Ace Echo",
            "at": datetime.now(timezone.utc).isoformat(), "runs": state.get("runs", 0),
            "checked": ["state", "hashes", "warehouse", "planets", "queue", "loops", "duplicates", "gates"],
            "warehouse": len(state.get("warehouse") or []), "findings": out,
            "critical": sum(1 for f in out if f["severity"] == "critical"),
            "warnings": sum(1 for f in out if f["severity"] == "warning")}


def active(state):
    return state.setdefault("freezes", [])


def is_frozen(state, scope, target):
    return any(f["scope"] == scope and f["target"] == target for f in state.get("freezes", []))


def whole_frozen(state):
    return is_frozen(state, "whole", "factory")


def freeze(state, scope, target, reason, by="Iceman", code="manual"):
    if scope not in SCOPES:
        raise ValueError(f"scope must be one of {SCOPES}")
    if is_frozen(state, scope, target):
        return None
    rec = {"id": f"FRZ-{len(state.get('freezeHistory', [])) + len(active(state)) + 1:04d}",
           "scope": scope, "target": target, "code": code, "reason": reason, "by": by,
           "seat": "Iceman, circuit breaker (new seat named by the owner 2026-12-15)",
           "at": datetime.now(timezone.utc).isoformat(), "runs": state.get("runs"),
           "preserved": {"warehouse": len(state.get("warehouse", [])), "cursor": state.get("cursor"),
                         "stateKeptExactlyAsRecorded": True},
           "unfreeze": "Ace or owner only, after the fault audits clean"}
    active(state).append(rec)
    return rec


def apply_audit(state, report):
    """Iceman acts on Echo's criticals, smallest scope that holds the fault."""
    active(state); state.setdefault("audits", []).append(report)
    state["audits"] = state["audits"][-50:]
    new = []
    for f in report["findings"]:
        if f["severity"] == "critical":
            r = freeze(state, f["scope"], f["target"], f["detail"], code=f["code"])
            if r:
                new.append(r)
    report["freezesApplied"] = new
    return new


def unfreeze(state, scope, target, by, reason, fresh_report):
    if by not in UNFREEZERS:
        return {"ok": False, "why": f"{by} cannot unfreeze; Ace or owner only"}
    still = [f for f in fresh_report["findings"] if f["severity"] == "critical"
             and f["scope"] == scope and f["target"] == target]
    if still:
        return {"ok": False, "why": "fault still audits critical: " + still[0]["detail"]}
    hit = [f for f in active(state) if f["scope"] == scope and f["target"] == target]
    if not hit:
        return {"ok": False, "why": f"no active {scope} freeze on {target}"}
    state["freezes"] = [f for f in active(state) if f not in hit]
    for f in hit:
        state.setdefault("freezeHistory", []).append(
            {**f, "unfrozenBy": by, "unfreezeReason": reason,
             "unfrozenAt": datetime.now(timezone.utc).isoformat()})
    return {"ok": True, "unfrozen": [f["id"] for f in hit], "by": by}


def combo_block(state, design, combo, maker, checker):
    """Why this job may not run now, or None. Scoped freezes only hold their scope."""
    if whole_frozen(state):
        return "whole factory frozen"
    if is_frozen(state, "lane", "production"):
        return "production lane frozen"
    if is_frozen(state, "planet", design["planet"]):
        return f"planet {design['planet']} frozen"
    if is_frozen(state, "job", design["designId"]) or is_frozen(state, "job", combo):
        return f"job {design['designId']} frozen"
    for a in (maker, checker):
        if is_frozen(state, "agent", a):
            return f"agent {a} frozen"
    return None


def write_audit_md(state, fac, report):
    fr = state.get("freezes", [])
    (fac / "AUDIT.md").write_text(
        "# Echo audit · Iceman freeze\n\n"
        "Ace Echo audits every run before things break: state, hashes, warehouse, planets, "
        "queue, loops, duplicates, gates. Iceman (new seat, named by the owner 2026-12-15) "
        "freezes only the job, planet, agent or lane that needs it; the whole factory only "
        "when a fault is systemic. Only Ace or the owner unfreezes, after a clean audit.\n\n"
        f"Last audit: {report['when']} · runs {report['runs']} · critical {report['critical']} · "
        f"warnings {report['warnings']}\n\n## Active freezes\n"
        + ("\n".join(f"- **{f['scope']} {f['target']}** · {f['code']} · {f['reason']} · by {f['by']}"
                     for f in fr) or "- none. Machine working.")
        + "\n\n## Findings\n"
        + "\n".join(f"- {f['severity']} · {f['code']} · {f['scope']}/{f['target']} · {f['detail']}"
                    for f in report["findings"]) + "\n")
