#!/usr/bin/env python3
"""OC 10x10 steps, Dec 15 2026. Supreme Grand Architect: "how do we even
give them for each step 10 steps... Is that too much is that possible. When
they operating in a draft mode give them 10 more steps to get out of the
draft mode."

Answer in code: yes, possible, and not too much, because a program never
sees 100 steps. Steps are DATA, one file per main step
(factory/steps10/draft_exit/NN_*.json); the index holds titles only.
load_step() reads the index plus the ONE active step file: current step +
its 10 concrete substeps (do, owner, input, output, proof, fail).

Draft-mode exit = 10 main steps x 10 substeps. Run here on one real capped
draft in record mode. Preparatory packets may be built, but a blocked gate
stops release: no fake human rehearsal, rights never CLEAR from hope, no
owner tap invented, 79 cap unmoved, nothing buyer-ready/published/priced.
Deterministic, stdlib, no network/secrets/private data, finite, then stop.
"""
import csv, hashlib, io, json, re, shutil, sys, tempfile, zipfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, str(Path(__file__).resolve().parent))
import practice as P
import run_factory
import location as LOC
from design_content import C as DESIGN_CONTENT

FAC = Path(__file__).resolve().parent
DATA = FAC / "steps10"; OUT = FAC / "draft_exit"
SKU = P.SKU
LOADED = []  # proof of active-step loading: files actually read

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
def read_json(p): LOADED.append(str(p.relative_to(FAC))); return json.loads(Path(p).read_text())

def index(plan="draft_exit"):
    return read_json(DATA / f"{plan}.json")          # titles only, no substeps

def load_step(n, plan="draft_exit"):
    """The whole trick: index + one step file. 10 substeps in hand, not 100."""
    meta = next(s for s in index(plan)["steps"] if s["n"] == n)
    step = read_json(DATA / meta["file"])
    assert len(step["substeps"]) == 10
    return step

def verdict(n, status, detail, proof=None):
    s = load_step(n)
    return {"n": n, "id": s["id"], "title": s["title"], "gate": s["gate"],
            "substeps": len(s["substeps"]), "status": status,
            "detail": detail, "proof": proof or {}}

def run(write=True):
    state = json.loads((FAC / "state.json").read_text())
    d = next(w for w in state["warehouse"] if w["sku"] == SKU)
    src = FAC / "warehouse" / SKU; v2 = OUT / f"{SKU}-v2"; steps = []
    rec_loc = LOC.Recorder(SKU + "-v2-candidate", "draft-exit candidate package", run=state.get("runs"))

    # 01 freeze v1
    fresh = {n: sha((src / n).read_bytes()) for n in d["files"]}
    ok = fresh == d["files"] and all((src / n).stat().st_size > 0 for n in d["files"])
    freeze = sha(json.dumps(d["files"], sort_keys=True))
    steps.append(verdict(1, "done" if ok else "blocked",
        f"v1 immutable, {len(fresh)} files, hashes match recorded" if ok else "hash drift",
        {"freezeHash": freeze, "files": fresh, "maker": d["maker"], "checker": d["checker"],
         "score_capped": d["score_capped"], "humanRehearsal": d["humanRehearsal"], "rights": d["rights"]}))

    rec_loc.event("01_freeze", d["checker"], "checker", d["planet"], f"{d['planet']} warehouse")
    # 02 program practice (existing practice.json, verified against this SKU)
    pr = json.loads((FAC / "practice.json").read_text())
    assert pr["draft"]["sku"] == SKU and pr["finite"] and not pr["infiniteLoop"]
    steps.append(verdict(2, "done_with_failures",
        f"{pr['roundsPlanned']} finite rounds {pr['totals']['passed']}/{pr['totals']['total']}; "
        f"failures routed to step 03: {'; '.join(pr['remaining'])}",
        {"totals": pr["totals"], "remaining": pr["remaining"], "at": pr["at"]}))

    rec_loc.event("02_practice_record_checked", d["checker"], "checker", "proving", "proving works",
                  route="checked draft lane", note="existing practice.json verified now; practice itself ran at its recorded time")
    # 03 fix as v2, v1 untouched
    if v2.exists(): shutil.rmtree(v2)
    shutil.copytree(src, v2); (v2 / "manifest.json").unlink(missing_ok=True)
    md = (v2 / "goods.md").read_text()
    fixed = DESIGN_CONTENT[d["design"]][1]
    fields_line = next(l for l in md.splitlines() if l.startswith("6. Fields, in order:"))
    body = "\n".join(f"{i}. {t}" for i, t in enumerate(fixed, 1))
    body += f"\n{len(fixed)+1}. " + fields_line.split(". ", 1)[1]
    md2 = re.sub(r"(## How to use it\n).*?(\n\n## The page)", r"\g<1>" + body + r"\g<2>", md, flags=re.S)
    (v2 / "goods.md").write_text(md2)
    html = (src / "goods.html").read_text()
    (v2 / "goods.html").write_text(html[:html.index("<pre")] +
        "<pre style='white-space:pre-wrap;font:inherit'>" + md2 + "</pre>")
    ai = json.loads((v2 / "goods.ai.json").read_text())
    ai["steps"] = fixed + [fields_line.split(". ", 1)[1]]; ai["version"] = "v2-candidate"
    (v2 / "goods.ai.json").write_text(json.dumps(ai, indent=1, ensure_ascii=False) + "\n")
    v2h = {n: sha((v2 / n).read_bytes()) for n in d["files"]}
    probes = {"sha256_howto": "sha256" in md2.lower() and "64 characters" in md2,
              "where_to_file": bool(re.search(r"file the finished page", md2, re.I)),
              "v1_untouched": {n: sha((src / n).read_bytes()) for n in d["files"]} == d["files"],
              "csv_identical": v2h["blank.csv"] == d["files"]["blank.csv"],
              "gates_in_json": ai["humanRehearsal"] == "not_done" and ai["rights"] == "UNKNOWN"
                               and ai["buyerReady"] is False}
    steps.append(verdict(3, "done" if all(probes.values()) else "blocked",
        "v2 candidate built from generator fix; both practice failures now pass; v1 untouched",
        {"probes": probes, "v2Hashes": v2h, "parentFreeze": freeze}))

    rec_loc.event("03_fix_v2", d["maker"], "maker", d["planet"], f"{d['planet']} works", route="checked draft lane")
    # 04 independent checker
    fails, score = run_factory.check(v2, v2h, d["maker"], d["checker"])
    audit = (state.get("audits") or [{}])[-1]
    steps.append(verdict(4, "done" if not fails and not state.get("freezes") else "blocked",
        f"{d['checker']} checked {d['maker']}'s work: fails={fails}, capped {score}; "
        f"Echo critical {audit.get('critical')}, freezes {state.get('freezes')}",
        {"fails": fails, "score_capped": score}))

    rec_loc.event("04_independent_check", d["checker"], "checker", "assay", "assay works", route="verification pipeline")
    # 05 rights packet: assembled, gate blocked
    packet = {"schema": "oc-rights-packet/1", "sku": SKU, "version": "v2-candidate",
      "parentFreeze": freeze, "maker": d["maker"], "run": d["run"], "design": d["design"],
      "ingredients": ai.get("refs", []), "ingredientsRule": "links only, no wording copied; original procedural text",
      "assets": sorted(v2h), "outsideAssets": [], "rights": "UNKNOWN",
      "missing": ["owner rights attestation", "licence/mark review of ingredient links and names"],
      "rule": "UNKNOWN never becomes CLEAR without recorded evidence"}
    (v2 / "rights-packet.json").write_text(json.dumps(packet, indent=1, ensure_ascii=False) + "\n")
    steps.append(verdict(5, "blocked",
        "packet assembled (links only, OC-made files), but rights UNKNOWN: "
        + "; ".join(packet["missing"]), {"packetHash": sha((v2 / 'rights-packet.json').read_bytes())}))

    rec_loc.event("05_rights_packet", d["checker"], "checker", "assay", "assay works", route="verification pipeline")
    # 06 buyer instructions test (program buyer, temp copy)
    fields = ai["fields"]
    with tempfile.TemporaryDirectory() as td:
        filed = Path(td) / "with-the-thing-it-describes" / "provenance.csv"; filed.parent.mkdir()
        buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=fields)
        w.writeheader(); w.writerow(P.FICTIONAL); filed.write_text(buf.getvalue())
        back = list(csv.DictReader(io.StringIO(filed.read_text())))[0]
        bfails = P.validate_row(back, fields)
    buyer_ok = not bfails and all(probes.values())
    steps.append(verdict(6, "done" if buyer_ok else "blocked",
        "program buyer followed v2 words: fictional row, sha256 64 chars, UNKNOWN kept, "
        f"filed and read back; validator fails={bfails}", {"fails": bfails}))

    rec_loc.event("06_buyer_instructions_test", "program buyer", "tester", "proving", "proving works", route="scenario pipeline")
    # 07 package + manifest (candidate only), location + spatial timing inside
    rec_loc.event("07_package", "PACK-1", "packager", "market", "market warehouse", route="packaging pipeline")
    prior = [t for e in LOC.load_ledger()["entries"] for t in e["record"]["transitions"]]
    loc_record = rec_loc.record(v2h, prior)
    assert not LOC.verify_record(loc_record), LOC.verify_record(loc_record)
    (v2 / "location.json").write_text(json.dumps(loc_record, indent=1, ensure_ascii=False) + "\n")
    names = sorted(v2h) + ["rights-packet.json", "location.json"]
    manifest = {"schema": "oc-draft-exit-package/1", "sku": SKU, "title": d["title"],
      "version": "v2-candidate", "label": "CANDIDATE - DRAFT, NOT BUYER-READY",
      "parentFreeze": freeze, "score_capped": 79, "humanRehearsal": "not_done",
      "rights": "UNKNOWN", "buyerReady": False, "price": None, "published": False,
      "location": {"recordHash": loc_record["recordHash"], "events": len(loc_record["events"]),
                   "transitions": len(loc_record["transitions"]), "file": "location.json"},
      "files": {n: sha((v2 / n).read_bytes()) for n in names}}
    (v2 / "manifest.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n")
    zpath = OUT / f"{SKU}-v2-candidate.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names + ["manifest.json"]:
            info = zipfile.ZipInfo(n, (2026, 12, 15, 23, 8, 0)); info.external_attr = 0o644 << 16
            z.writestr(info, (v2 / n).read_bytes())
    with zipfile.ZipFile(zpath) as z:
        inner = {n: sha(z.read(n)) for n in z.namelist()}
    pkg_ok = all(inner[n] == h for n, h in manifest["files"].items())
    if pkg_ok: LOC.append_ledger(loc_record)
    steps.append(verdict(7, "done" if pkg_ok else "blocked",
        f"candidate zip {zpath.stat().st_size} bytes, {len(inner)} files, inner hashes = manifest; "
        "labelled DRAFT, NOT BUYER-READY", {"zip": zpath.name, "zipHash": sha(zpath.read_bytes())}))

    # 08 listing draft: words done, price/publish blocked
    listing = (f"# {d['title']}\n\nDRAFT LISTING - NOT PUBLISHED, NO PRICE SET.\n\n"
      f"{ai['job']}. For a two-person shop; maker and checker split, never check your own row.\n\n"
      "In the package: goods.md, goods.html, blank.csv, goods.ai.json, rights-packet.json, manifest.json.\n\n"
      "Limits: it records work; it does not decide money, safety, medical or legal questions. "
      "Human rehearsal not done. Rights UNKNOWN.\n\n"
      "Price: NOT SET - current market research required first. Publish: owner tap required.\n")
    (v2 / "listing-draft.md").write_text(listing)
    steps.append(verdict(8, "blocked",
        "listing words drafted with limits, no claims beyond proof; blocked: no dated market "
        "research price, no owner publish tap", {"listingHash": sha(listing)}))

    # 09 human rehearsal / 10 release
    rehearsal = OUT / f"{SKU}-rehearsal.json"
    steps.append(verdict(9, "done" if rehearsal.exists() else "blocked",
        "rehearsal record present" if rehearsal.exists() else
        "humanRehearsal=not_done; no rehearsal.json; program practice does not count"))
    blocked = [s["id"] for s in steps if s["status"] == "blocked"]
    reasons = blocked + ["audit 79 capped < 80", "rights UNKNOWN", "no owner tap recorded"]
    steps.append(verdict(10, "blocked", "release stopped: " + "; ".join(reasons),
                         {"released": False, "blockedSteps": blocked}))

    rec = {"schema": "oc-draft-exit/1",
      "at": datetime.now(ZoneInfo("America/Los_Angeles")).strftime("%Y-%m-%d %I:%M %p %Z"),
      "timezone": "America/Los_Angeles", "sku": SKU, "title": d["title"],
      "plan": {"mainSteps": 10, "substepsEach": 10, "total": 100,
               "seenAtOnce": 10, "loading": "index titles + ONE active step file"},
      "activeStep": next((s["n"] for s in steps if s["status"] == "blocked"), None),
      "steps": steps, "released": False, "state": "draft_needs_review",
      "score_capped": 79, "humanRehearsal": "not_done", "rights": "UNKNOWN",
      "buyerReady": False, "sales": (state.get("corporate") or {}).get("realSales"),
      "finite": True, "infiniteLoop": False,
      "honest": "Program steps done where programs can; rights, price/publish, human rehearsal "
                "and owner tap blocked on real missing evidence. Draft stays draft."}
    if write:
        OUT.mkdir(exist_ok=True)
        (FAC / "draft_exit.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        lines = [f"# Draft-mode exit, 10x10 — {SKU}", "",
                 f"{rec['at']} (America/Los_Angeles). 10 steps x 10 substeps = 100, "
                 "seen 10 at a time (active step file only).", ""]
        lines += [f"{s['n']}. **{s['title']}** — {s['status'].upper()}: {s['detail']}" for s in steps]
        lines += ["", rec["honest"], "79 capped, rights UNKNOWN, human rehearsal not done, "
                  "0 buyer-ready, 0 sales, $0. Local only, nothing published or priced."]
        (FAC / "DRAFT-EXIT.md").write_text("\n".join(lines) + "\n")
    return rec

if __name__ == "__main__":
    r = run()
    for s in r["steps"]: print(s["n"], s["status"], s["title"], "-", s["detail"])
    print("active", r["activeStep"], "released", r["released"], r["at"])
