#!/usr/bin/env python3
"""OC Capability Registry, Dec 15 2026 11:30 PM PST.

An outside "maximal capability multi-agent swarm" prompt, red-teamed hard.
Ingredients, our recipe: discovery, registry, routing, adapters and
self-healing YES - unbounded access NO. Scoped to this OC repo only, never
the whole machine, home or secrets. Allowlist tool binding only: no
arbitrary code import/execution, no shell, no arbitrary endpoints, no keys
or tokens anywhere here, no auto-elevated scopes, no borrowed credentials.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, location as loc
FAC, ROOT, PENDING = B.FAC, B.FAC.parent, B.PENDING

# Registered tools = real OC functions only. Seams are labelled, not claimed.
TOOLS = {
 "ledger_read": {"where": "factory/brain_dock.py:ledger", "io": "recorded state -> Network Ledger JSON",
                 "roles": ["ATLAS", "Tova Meridian", "ROUTE-1", "Echo", "SEAL-1", "native-monitor", "native-planner", "native-executor", "Ace"],
                 "fallback": "state_snapshot"},
 "state_snapshot": {"where": "factory/state.json", "io": "read recorded factory state",
                    "roles": ["ATLAS", "Echo", "SEAL-1", "Ace"], "fallback": None},
 "alert": {"where": "factory/brain_dock.py:alert", "io": "ledger -> NetworkStateAlert",
           "roles": ["ATLAS", "native-monitor"], "fallback": None},
 "plan": {"where": "factory/brain_dock.py:plan", "io": "alert -> ExecutionPlan (simulation)",
          "roles": ["Tova Meridian", "native-planner"], "fallback": None},
 "execute_validated": {"where": "factory/brain_dock.py:Executor", "io": "validated plan -> ExecutionReceipt",
                       "roles": ["ROUTE-1", "native-executor"], "fallback": None},
 "leases": {"where": "factory/brain_dock.py:Leases", "io": "claim/heartbeat/release, anti-overlap",
            "roles": ["ATLAS", "Tova Meridian", "ROUTE-1", "native-monitor", "native-planner", "native-executor", "Ace"], "fallback": None},
 "llm_dock": {"where": "factory/brain_dock.py:Dock", "io": "capped recorded facts -> advisory proposal + receipt",
              "roles": ["ATLAS", "Tova Meridian", "ROUTE-1", "Echo", "SEAL-1", "Ace"], "fallback": "ledger_read"},
 "native_reasoning": {"where": "factory/brain_dock.py:native_reasoning", "io": "low-end classify/sort/anomaly, advisory",
                      "roles": ["native-monitor", "native-planner"], "fallback": "ledger_read"},
 "location": {"where": "factory/location.py:place", "io": "planet -> sector/station/coordinates",
              "roles": ["ATLAS", "Tova Meridian", "ROUTE-1", "Echo", "SEAL-1", "native-monitor", "native-planner", "native-executor", "Ace"], "fallback": None},
 "practice": {"where": "factory/practice.py", "io": "finite program practice rounds", "roles": ["Ace", "Echo"], "fallback": None},
 "draft_exit": {"where": "factory/steps10.py", "io": "10x10 draft-mode exit, active step", "roles": ["Ace", "SEAL-1"], "fallback": None},
}
ADAPTERS = {k: {"kind": k, "status": "DISABLED seam - static/local OC, no server, no keys",
                "rule": "enable only as an approved registered route; auth server-side later; finite rate-limit/retry"}
            for k in ("REST", "webhook", "WebSocket", "gRPC", "broker", "IPC")}
ADAPTERS["recorded_public_data"] = {"kind": "file", "status": "REAL: Ace feeder / locals recorded topics in factory/state.json",
                                    "rule": "recorded links/facts only, no live fetch by agents"}

def discover():
    """Actual OC repo discovery, scoped. No home, no secrets, no model files."""
    programs = sorted(str(p.relative_to(ROOT)) for p in list(FAC.glob("*.py")) + list(ROOT.glob("*.js")))
    ledgers = sorted(str(p.relative_to(ROOT)) for p in FAC.glob("*.json"))
    return {"schema": "oc-capabilities-1", "scope": "this OC repo only",
            "regenerated": B.now_iso(), "programs": programs, "ledgersAndData": ledgers,
            "planets": {p: {"name": v[0], "sector": loc.SECTOR[p], "triad": [f"{p}-monitor", f"{p}-planner", f"{p}-executor"]}
                        for p, v in loc.PLANETS.items()},
            "seats": {k: {"level": v["level"], "owns": v["owns"], "never": v["never"]} for k, v in B.SEATS["seats"].items()},
            "tools": TOOLS, "adapters": ADAPTERS,
            "never": ["arbitrary code/shell/endpoints", "keys or tokens in code/manifest/browser",
                      "auto-elevated scopes", "borrowed credentials", "delete (owner gate; archive/quarantine)",
                      "drones with an LLM", "money/price/publish/spend/send/rights/buyer-ready"],
            "routing": "orchestrator routes a task to the exact registered node whose role permits the tool; missing permission = " + PENDING}

def bind(role, tool):
    t = TOOLS.get(tool)
    if not t: return {"ok": False, "refused": "not a registered OC tool; no arbitrary binding"}
    if role not in t["roles"]:
        return {"ok": False, "refused": f"{PENDING}: {role} has no permission for {tool}; never auto-elevated"}
    return {"ok": True, "tool": tool, "where": t["where"], "io": t["io"]}

def with_fallback(role, tool, available):
    """Self-healing: registered sibling only, then escalate. No new access."""
    if tool in available and bind(role, tool)["ok"]: return {"ok": True, "used": tool}
    sib = (TOOLS.get(tool) or {}).get("fallback")
    if sib and sib in available and bind(role, sib)["ok"]:
        return {"ok": True, "used": sib, "fallbackFrom": tool}
    return {"ok": False, "refused": f"{PENDING}: no registered route {role} may use; no elevated scope requested"}

class FileGateway:
    """Scoped lanes. Monitor read-only, Planner plan packets only,
    Executor validated writes only, natives own planet, delete gated."""
    def __init__(self, base=FAC): self.base = Path(base).resolve()
    def _path(self, rel):
        p = (self.base / rel).resolve()
        return p if str(p).startswith(str(self.base) + "/") or p == self.base else None
    def access(self, role, rel, op, planet=None, content=None, validated=False):
        p = self._path(rel)
        if p is None: return {"ok": False, "refused": "path traversal outside OC lane refused"}
        if op == "delete": return {"ok": False, "refused": PENDING + ": delete is owner gate; archive/quarantine instead"}
        if role.startswith("native") and planet and not (rel.startswith(f"packets/{planet}/") or rel == f"planets/{planet}.json" or rel == "triad_memory.json"):
            return {"ok": False, "refused": "natives: own planet lane only"}
        if op in ("read", "watch"):
            if not p.exists(): return {"ok": False, "refused": "UNKNOWN: no such recorded file"}
            return {"ok": True, "mtime": p.stat().st_mtime, "text": p.read_text()[:4000] if op == "read" else None}
        if op != "write": return {"ok": False, "refused": "unknown op"}
        if role in ("ATLAS", "native-monitor", "Echo", "SEAL-1"): return {"ok": False, "refused": "read-only role"}
        if role in ("Tova Meridian", "native-planner") and "/plans/" not in f"/{rel}" and not rel.startswith("packets/"):
            return {"ok": False, "refused": "planner writes plan packets only"}
        if role in ("ROUTE-1", "native-executor") and not validated:
            return {"ok": False, "refused": "executor: validated writes only"}
        p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content or "")
        return {"ok": True, "wrote": rel, "sha256": B.sha(content or "")}

def call_api(adapter, endpoint=None):
    a = ADAPTERS.get(adapter)
    if not a or a["status"].startswith("DISABLED"):
        return {"ok": False, "refused": f"{adapter} is a disabled seam; no arbitrary endpoints, no keys"}
    return {"ok": True, "note": a["status"]}

def openapi_ingest(spec):
    """Parse + propose an allowlist for owner approval. Never auto-execute."""
    paths = sorted((spec or {}).get("paths", {}))
    return {"ok": False, "status": PENDING, "proposedAllowlist": paths,
            "rule": "owner approves exact routes first; auth server-side; nothing executed"}

if __name__ == "__main__":
    d = discover(); (FAC / "capabilities.json").write_text(json.dumps(d, indent=1))
    print(json.dumps({"programs": len(d["programs"]), "ledgers": len(d["ledgersAndData"]),
                      "tools": len(d["tools"]), "planets": len(d["planets"]),
                      "adaptersDisabled": sum(1 for a in d["adapters"].values() if a["status"].startswith("DISABLED"))}))
