#!/usr/bin/env python3
"""Proof in temp copies: Echo audit, scoped Iceman freezes, systemic whole
freeze, Ace/owner-only unfreeze after a clean audit. Real state untouched."""
import json, pathlib, shutil, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parents[1]
checks = []
def c(n, ok): checks.append((n, bool(ok)))
def copy():
    d = pathlib.Path(tempfile.mkdtemp(prefix="oc-audit-"))
    shutil.copytree(ROOT / "factory", d / "factory")
    if (ROOT / "data").exists(): shutil.copytree(ROOT / "data", d / "data")
    return d
def run(d, *args):
    r = subprocess.run([sys.executable, str(d / "factory/run_factory.py"), *args],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return json.loads(r.stdout)
def state(d): return json.loads((d / "factory/state.json").read_text())

# healthy
d = copy(); n0 = len(state(d)["warehouse"]); out = run(d, "--max", "3"); s = state(d)
c("healthy: Echo critical 0, no freeze, products made",
  out["echoCritical"] == 0 and not s["freezes"] and len(s["warehouse"]) == n0 + 3)
c("healthy: audit covers state/hashes/planets/queue/loops/gates",
  s["audits"][-1]["auditor"] == "Ace Echo" and len(s["audits"][-1]["checked"]) == 8)

# one hash-broken job: that job freezes, the factory keeps working
d = copy(); s = state(d); victim = s["warehouse"][0]
f = d / "factory/warehouse" / victim["sku"] / "goods.md"; original = f.read_bytes()
f.write_bytes(original + b"\ntampered\n"); n0 = len(s["warehouse"])
out = run(d, "--max", "3"); s = state(d)
c("scoped: hash fault freezes only that job",
  [(x["scope"], x["target"]) for x in s["freezes"]] == [("job", victim["design"])])
c("scoped: other work continues, damaged state preserved",
  len(s["warehouse"]) == n0 + 3 and s["freezes"][0]["preserved"]["warehouse"] == n0)
c("worker cannot unfreeze", not run(d, "--unfreeze", f"job:{victim['design']}", "--by", "QUILL")["ok"])
c("Ace cannot unfreeze a live fault",
  not run(d, "--unfreeze", f"job:{victim['design']}", "--by", "Ace")["ok"])
f.write_bytes(original)
c("Ace unfreezes after clean audit",
  run(d, "--unfreeze", f"job:{victim['design']}", "--by", "Ace", "--reason", "file restored")["ok"]
  and not state(d)["freezes"] and state(d)["freezeHistory"][-1]["unfrozenBy"] == "Ace")

# planet and lane scopes
d = copy(); run(d, "--freeze", "planet:rnd", "--reason", "test"); out = run(d, "--max", "3"); s = state(d)
c("planet freeze: R&D held plainly, others work",
  s["planetWork"]["rnd"]["status"] == "frozen" and out["planetsWorking"] >= 13)
d = copy(); run(d, "--freeze", "lane:production", "--reason", "test")
n0 = len(state(d)["warehouse"]); out = run(d, "--max", "3")
c("lane freeze: no drafts, planets still run", out["made"] == [] and out["warehouse"] == n0 and out["planetsWorking"] >= 13)
d = copy(); run(d, "--freeze", "agent:QUILL", "--reason", "test"); run(d, "--max", "3"); s = state(d)
c("agent freeze: QUILL makes/checks nothing new, jobs deferred not lost",
  all("QUILL" not in (x["maker"], x["checker"]) for x in s["warehouse"] if x["run"] == s["runs"]))

# systemic: duplicate recorded truth freezes the whole situation down
d = copy(); s = state(d); s["warehouse"].append(dict(s["warehouse"][0]))
(d / "factory/state.json").write_text(json.dumps(s, indent=2))
before = (s["runs"], s["cursor"], len(s["warehouse"]))
out = run(d, "--max", "3"); s = state(d)
c("systemic: whole factory frozen with reason",
  out["frozen"] == "whole" and any(x["scope"] == "whole" for x in s["freezes"]))
c("systemic: state preserved, nothing produced",
  (s["runs"], s["cursor"], len(s["warehouse"])) == before)
out2 = run(d, "--max", "3")
c("scheduled run cannot thaw itself", out2["frozen"] == "whole" and state(d)["runs"] == before[0])

for n, ok in checks: print(("PASS " if ok else "FAIL ") + n)
print(f"{sum(o for _, o in checks)}/{len(checks)}")
sys.exit(0 if all(o for _, o in checks) else 1)
