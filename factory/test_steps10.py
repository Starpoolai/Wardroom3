#!/usr/bin/env python3
"""Harness for OC 10x10 draft-exit steps. Run: python3 factory/test_steps10.py"""
import json, shutil, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import steps10 as S, run_factory

ok = []
def t(name, cond): ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

idx = S.index()
t("index: 10 main steps, titles only", len(idx["steps"]) == 10 and all("substeps" in s and isinstance(s["substeps"], int) for s in idx["steps"]))
allsubs = []
for n in range(1, 11):
    s = S.load_step(n); allsubs += s["substeps"]
    t(f"step {n} {s['id']}: exactly 10 concrete substeps",
      len(s["substeps"]) == 10 and all(all(x.get(k) for k in ("do","owner","input","output","proof","fail")) for x in s["substeps"]))
t("100 substeps total, all 'do' unique", len(allsubs) == 100 and len({x["do"] for x in allsubs}) == 100)

S.LOADED.clear(); s5 = S.load_step(5)
t("active-step loading: index + ONE step file, 10 in hand not 100",
  S.LOADED == ["steps10/draft_exit.json", "steps10/draft_exit/05_rights.json"] and len(s5["substeps"]) == 10)

r = S.run()
by = {s["n"]: s for s in r["steps"]}
t("real draft: 1,3,4,6,7 done", all(by[n]["status"] == "done" for n in (1,3,4,6,7)))
t("practice failures routed, not hidden", by[2]["status"] == "done_with_failures" and len(by[2]["proof"]["remaining"]) == 2)
t("rights/listing/human/release blocked", all(by[n]["status"] == "blocked" for n in (5,8,9,10)))
t("blocked gate stops release", r["released"] is False and by[10]["proof"]["released"] is False
  and set(by[10]["proof"]["blockedSteps"]) == {"05_rights","08_listing","09_human"})
t("active step is first blocked (5)", r["activeStep"] == 5)
t("gates unmoved: 79, not_done, UNKNOWN, not buyer-ready, 0 sales",
  (r["score_capped"], r["humanRehearsal"], r["rights"], r["buyerReady"], r["sales"]) == (79, "not_done", "UNKNOWN", False, 0))
t("finite, no infinite loop", r["finite"] and not r["infiniteLoop"] and len(r["steps"]) == 10)

state = json.loads((S.FAC / "state.json").read_text())
d = next(w for w in state["warehouse"] if w["sku"] == S.SKU)
v2 = S.OUT / f"{S.SKU}-v2"; v2h = by[3]["proof"]["v2Hashes"]
t("v1 untouched after v2", {n: S.sha((S.FAC/'warehouse'/S.SKU/n).read_bytes()) for n in d["files"]} == d["files"])
with tempfile.TemporaryDirectory() as td:
    c = Path(td) / "v2"; shutil.copytree(v2, c)
    (c / "goods.md").write_text((c / "goods.md").read_text() + "\nTAMPER\n")
    f, _ = run_factory.check(c, v2h, d["maker"], d["checker"])
    t("tamper caught by hash", "hash:goods.md" in f)
    (c / "goods.md").unlink()
    f2, _ = run_factory.check(c, v2h, d["maker"], d["checker"])
    t("missing proof/file fails", "hash:goods.md" in f2 and len(f2) > 1)
t("no rehearsal/tap evidence invented", not (S.OUT / f"{S.SKU}-rehearsal.json").exists())
man = json.loads((v2 / "manifest.json").read_text())
t("package labelled draft, no price, not published",
  "NOT BUYER-READY" in man["label"] and man["price"] is None and man["published"] is False)
print(f"\n{sum(ok)}/{len(ok)}")
sys.exit(0 if all(ok) else 1)
