#!/usr/bin/env python3
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import capabilities as C
n = f = 0
def c(name, ok):
    global n, f; n += 1
    if not ok: f += 1; print("FAIL", name)
d = C.discover()
c("registry real files", all((C.ROOT / p).exists() for p in d["programs"] + d["ledgersAndData"]))
c("scoped repo only", d["scope"] == "this OC repo only" and not any(".." in p or p.startswith("/") for p in d["programs"]))
c("17 planets triads", len(d["planets"]) == 17 and all(len(v["triad"]) == 3 for v in d["planets"].values()))
c("tools real where", all((C.ROOT / t["where"].split(":")[0]).exists() for t in d["tools"].values()))
c("bind allowed", C.bind("ATLAS", "alert")["ok"] and C.bind("native-executor", "execute_validated")["ok"])
c("bind forbidden escalates", C.PENDING in C.bind("ATLAS", "execute_validated")["refused"])
c("arbitrary tool refused", not C.bind("Ace", "shell")["ok"] and not C.bind("Ace", "http_get")["ok"])
c("fallback sibling", C.with_fallback("ATLAS", "ledger_read", {"state_snapshot"})["used"] == "state_snapshot")
c("no route escalates", C.PENDING in C.with_fallback("ATLAS", "execute_validated", set())["refused"])
c("disabled APIs", all(not C.call_api(a)["ok"] for a in ("REST", "webhook", "WebSocket", "gRPC", "broker", "IPC")))
c("recorded data real", C.call_api("recorded_public_data")["ok"])
o = C.openapi_ingest({"paths": {"/x": {}, "/y": {}}})
c("openapi propose only", o["status"] == C.PENDING and o["proposedAllowlist"] == ["/x", "/y"] and not o["ok"])
with tempfile.TemporaryDirectory() as td:
    base = Path(td); (base / "planets").mkdir(); (base / "planets/social.json").write_text("{}")
    g = C.FileGateway(base)
    c("traversal refused", "traversal" in g.access("Ace", "../secret", "read")["refused"])
    c("delete gated", C.PENDING in g.access("ROUTE-1", "planets/social.json", "delete")["refused"])
    c("monitor read-only", g.access("ATLAS", "planets/social.json", "read")["ok"] and not g.access("ATLAS", "x.json", "write", content="x")["ok"])
    c("planner packet only", g.access("Tova Meridian", "packets/plans/p1.json", "write", content="{}")["ok"] and not g.access("Tova Meridian", "state.json", "write", content="x")["ok"])
    c("executor validated only", not g.access("ROUTE-1", "packets/r.json", "write", content="x")["ok"] and g.access("ROUTE-1", "packets/r.json", "write", content="x", validated=True)["ok"])
    c("native own planet", g.access("native-monitor", "planets/social.json", "read", planet="social")["ok"] and not g.access("native-monitor", "planets/assay.json", "read", planet="social")["ok"])
    c("watch mtime", g.access("Echo", "planets/social.json", "watch")["mtime"] > 0)
src = (Path(__file__).parent / "capabilities.py").read_text()
c("no keys/shell", "subprocess" not in src and "os.environ" not in src and "sk-" not in src)
print(f"capabilities {n-f}/{n}"); sys.exit(1 if f else 0)
