#!/usr/bin/env python3
"""Harness: OC location + spatial timing. python3 factory/test_location.py"""
import copy, json, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import location as L, practice

FAC = L.FAC; ok = []
def t(name, cond): ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

# coordinates really are the recorded map, not invented here
html = (FAC.parent / "index.html").read_text()
parsed = {m[0]: (m[1], float(m[2]), float(m[3])) for m in re.findall(
    r"\{id:'(\w+)',name:'([^']+)',color:'[^']+',orbit:([\d.]+),speed:[\d.]+,angle:([\d.]+)", html)}
t("17 planets, coordinates match index.html base map",
  len(parsed) == 17 and all(L.PLANETS[k][0] == v[0] and L.PLANETS[k][1] == v[1]
                            and L.PLANETS[k][2] == v[2] for k, v in parsed.items()))
t("5 orbit sectors cover 17 planets once",
  sorted(p for ps in L.SECTORS.values() for p in ps) == sorted(L.PLANETS))
t("unknown planet stays UNKNOWN", L.place("nowhere")["coordinates"] == "UNKNOWN")
t("distance base map assay->proving > 0, same planet 0",
  L.distance(L.place("assay"), L.place("proving")) > 0
  and L.distance(L.place("assay"), L.place("assay")) == 0)

led = L.load_ledger(); r = [e["record"] for e in led["entries"] if e["record"].get("run") == 12][-1]  # proof package; later runs append
t("ledger hash chain verifies", L.verify_ledger(led) == [])
t("proof package: 7 events, 6 transitions, who/sector/station/time/run",
  len(r["events"]) == 7 and len(r["transitions"]) == 6 and all(
    e["who"] and e["role"] and e["where"]["sector"] != "UNKNOWN" and e["where"]["station"]
    and e["when"]["pst"].endswith(("PST", "PDT")) and e["when"]["utc"] and e["run"] == 12
    for e in r["events"]))
t("spatial timing: distance/depart/arrive/travel/speed/route, wait+trail UNKNOWN",
  all(x["distanceMapUnits"] != "UNKNOWN" and x["travelSeconds"] >= 0
      and x["waitSeconds"] == "UNKNOWN" and x["trailStrength"] == "UNKNOWN"
      and x["depart"]["utc"] <= x["arrive"]["utc"] for x in r["transitions"]))
t("movement summary: routes, congestion, timeline",
  led["movement"]["routes"] and led["movement"]["timeline"]
  and all(x["congestion"] == x["handoffs"] for x in led["movement"]["routes"].values()))
bad = copy.deepcopy(r); bad["events"][0]["where"]["planet"] = "command"
t("tampered location caught", "location_tampered" in L.verify_record(bad))
t("missing location fails new package", L.verify_record({}) == ["missing_location"])
badled = copy.deepcopy(led); badled["entries"][0]["record"]["subject"] = "FAKE"
t("tampered ledger chain caught", bool(L.verify_ledger(badled)))

v2 = FAC / "draft_exit" / "OCF-D664499A-v2"
man = json.loads((v2 / "manifest.json").read_text())
with zipfile.ZipFile(FAC / "draft_exit" / "OCF-D664499A-v2-candidate.zip") as z:
    inside = json.loads(z.read("location.json"))
t("location.json inside zip, hash-bound to manifest, still draft",
  inside["recordHash"] == man["location"]["recordHash"] and L.verify_record(inside) == []
  and man["buyerReady"] is False and man["rights"] == "UNKNOWN")

old = json.loads((FAC / "location_old_drafts.json").read_text())
state = json.loads((FAC / "state.json").read_text())
t("old 36 sidecar: time/station UNKNOWN, hashes untouched",
  len(old["drafts"]) == 36 and all(x["packageTime"] == "UNKNOWN" and x["station"] == "UNKNOWN"
    for x in old["drafts"])
  and [x["files"] for x in old["drafts"]] == [w["files"] for w in state["warehouse"][:36]])
p, _ = practice.make_packet(state, "assay", state["locals"]["assay"]["topics"][0])
t("practice packet carries sector/place/time",
  p["location"]["sector"] == "outer" and p["when"]["utc"])

with tempfile.TemporaryDirectory() as td:  # factory wiring, test copy only
    root = Path(td) / "oc"; shutil.copytree(FAC.parent, root,
        ignore=shutil.ignore_patterns(".git", "__pycache__"))
    out = subprocess.run([sys.executable, "factory/run_factory.py", "--max", "1"],
                         cwd=root, capture_output=True, text=True, timeout=300)
    st = json.loads((root / "factory/state.json").read_text())
    made = json.loads(out.stdout)["made"] if out.returncode == 0 else []
    new = [w for w in st["warehouse"] if w["sku"] in made and w.get("location")]
    loc = json.loads((root / "factory/warehouse" / new[-1]["sku"] / "location.json").read_text()) if new else {}
    t("factory test copy: new draft has location.json + tradeNext + movement",
      out.returncode == 0 and len(new) == 1 and L.verify_record(loc) == []
      and [e["step"] for e in loc["events"]] == ["locals_filing", "make", "check", "package_warehouse"]
      and new[-1]["tradeNext"]["to"] != new[-1]["planet"] and st.get("networkMovement"))
    t("factory gates unmoved in test copy",
      new[-1]["score_capped"] == 79 and new[-1]["buyerReady"] is False
      and new[-1]["rights"] == "UNKNOWN" and new[-1]["humanRehearsal"] == "not_done")
print(f"\n{sum(ok)}/{len(ok)}")
sys.exit(0 if all(ok) else 1)
