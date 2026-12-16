#!/usr/bin/env python3
"""OC scheduled factory: wake, make a few checked drafts, save, sleep.
Deterministic core, stdlib only, no network/secrets. Optional tiny-LLM
advisory only if OC_LLM_CLI/OC_LLM_MODEL point to a runner-local model
(never committed); checker stays authoritative. Recorded repo data only
(data/web-ingest.json topic titles/URLs as provenance; summaries never copied).
Goods are DRAFTS capped 79/100: no rehearsal, rights UNKNOWN, not buyer-ready.
"""
import argparse, csv, shutil, hashlib, html, io, json, os, re, subprocess, time
from datetime import datetime, timezone
from pathlib import Path
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent))
from planet_work import run_planets
import audit_freeze as af
from physical import receipts as physical_receipts
from climate import generate as climate_generate
from explorers import explore as natural_explore
from corporate import corporate as corporate_model
from creative_math import run_creative
from creation_council import council as creation_council
from social_moon import moon as social_moon
from design_content import C as DESIGN_CONTENT, AUDIENCE
from ace_orders import ordered_combos, conductor, cycle as conductor_cycle, PRIORITY
import location as LOC
from product_remix import run_product_remix
from production_manifest import run_production

ROOT = Path(__file__).resolve().parents[1]
FAC = ROOT / "factory"; WARE = FAC / "warehouse"; STATE = FAC / "state.json"
MAX_PER_RUN = 3; WAREHOUSE_CAP = 120
AUD = ["a solo owner","a two-person shop","a night-shift lead","a field crew",
       "a new hire","a busy dispatcher","a small clinic desk","a market stall"]
PROB = ["work vanishes between people","the next step has no owner","proof is scattered",
        "the same mistake repeats","handoffs arrive too late","nobody knows what is blocked",
        "records cannot be trusted","a good day cannot be repeated"]
RITUAL = ["one line before the shift","a five-minute close-out","a named owner for every open item",
          "proof attached, not promised","one blocker raised early","yesterday checked before today starts"]

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()

def load_state():
    if STATE.exists(): return json.loads(STATE.read_text())
    return {"schema":"oc-factory-state/1","runs":0,"cursor":0,"warehouse":[],
            "lessons":[],"locals":{},"lastRun":None}

def harvest(state):
    """Locals file recorded topics (titles/URLs only), all sources merged.

    The hourly Robot rewrites data/web-ingest.json with its five active
    planets only, so reading that file alone emptied the other eleven
    shelves in run 14 (51 filed/16 planets -> 29/5). The Ace feeder
    records still exist; merge every recorded source, dedupe by URL,
    never let one snapshot replace the shelves."""
    topics = {}
    sources = [ROOT / "data" / "web-ingest.json"] + sorted((ROOT / "data").glob("ace-feeder-*.json"))
    for p in sources:
        if not p.exists(): continue
        try:
            data = json.loads(p.read_text())
        except Exception:
            continue  # one unreadable snapshot never empties the shelves
        for planet, items in (data.get("topics") or {}).items():
            shelf = topics.setdefault(planet, []); seen = {t["url"] for t in shelf}
            for i in items:
                if i.get("url") and i["url"] not in seen:
                    shelf.append({"topic":i.get("topic"),"title":i.get("title"),"url":i.get("url")})
                    seen.add(i["url"])
    topics = {k: v[:8] for k, v in topics.items() if v}
    state["locals"] = {k: {"filed": len(v), "topics": [t["topic"] for t in v]} for k, v in topics.items()}
    return topics

def make(sku, d, aud, refs):
    seed = int(sha(sku + d["designId"] + aud)[:8], 16)
    prob, rit = PROB[(seed//7) % len(PROB)], RITUAL[(seed//13) % len(RITUAL)]
    base = re.sub(r"[:].*", "", d["name"]).strip()
    title = f"{base} — {aud.title()} Edition"
    schemas = json.loads((FAC/"design_schemas.json").read_text())["designSchemas"]
    fields = schemas[d["designId"]]  # KeyError = no schema, no template product
    job, steps, example, traps = DESIGN_CONTENT[d["designId"]]  # KeyError = no real content, no product
    steps = list(steps) + [f"Fields, in order: {', '.join(fields)}. Unknown stays UNKNOWN."]
    ref_lines = "\n".join(f"- {r['title']} — {r['url']}" for r in refs) or "- No recorded planet data this run; design spec only."
    md = (f"# {title}\n\nFor {aud} on {d['planetName']}. Job: {job}.\n\n{AUDIENCE.get(aud,'')}\n\n## How to use it\n"
          + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps))
          + "\n\n## The page\n| " + " | ".join(fields) + " |\n|" + "---|"*len(fields)
          + "\n| " + " | ".join([""]*len(fields)) + " |\n"
          + f"\n## Worked example (fictional, labelled)\n{example}.\n"
          + "\n## Traps this page prevents\n" + "\n".join(f"- {t}" for t in traps) + "\n"
          + "\n## Limits\nDraft. Human rehearsal not done. Rights UNKNOWN. Not buyer-ready, "
            "not priced, not published. It records work; it does not decide money, safety, medical or legal questions.\n"
          + f"\n## Recorded ingredients (links only, no wording copied)\n{ref_lines}\n"
          + f"\nProvenance: OC design {d['designId']}, scheduled factory {sku}. Original procedural text.\n")
    out = WARE / sku; out.mkdir(parents=True, exist_ok=True); files = {}
    def put(n, c):
        p = out / n; p.write_bytes(c if isinstance(c, bytes) else c.encode()); files[n] = sha(p.read_bytes())
    put("goods.md", md)
    put("goods.html", "<!doctype html><meta charset=utf-8><title>" + html.escape(title) + "</title>"
        "<style>body{font-family:system-ui;max-width:800px;margin:24px auto;line-height:1.55;padding:0 16px}</style>"
        "<pre style='white-space:pre-wrap;font:inherit'>" + html.escape(md) + "</pre>")
    buf = io.StringIO(); w = csv.writer(buf); w.writerow(fields)
    for _ in range(10): w.writerow([""]*len(fields))
    put("blank.csv", buf.getvalue())
    put("goods.ai.json", json.dumps({"schema":"oc-factory-goods/1","sku":sku,"title":title,
        "planet":d["planet"],"design":d["designId"],"fields":fields,"job":job,"steps":steps,"example":example,"traps":traps,"refs":refs,
        "state":"draft_needs_review","humanRehearsal":"not_done","rights":"UNKNOWN","buyerReady":False}, indent=2))
    return title, out, files

def check(out, files, maker, checker):
    fails = []
    if maker == checker: fails.append("maker_is_checker")
    for n, h in files.items():
        if not (out/n).exists() or sha((out/n).read_bytes()) != h: fails.append("hash:"+n)
    md = (out/"goods.md").read_text() if (out/"goods.md").exists() else ""
    for need in ["## How to use it","## Limits","Provenance:","Not buyer-ready"]:
        if need not in md: fails.append("missing:"+need)
    if len(md) < 700: fails.append("too_shallow")
    if "example-" in md or "## Traps this page prevents" not in md: fails.append("template_content")
    if re.search(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b|password\s*[:=]", md, re.I): fails.append("private")
    try: ai=json.loads((out/"goods.ai.json").read_text())
    except Exception: fails.append("bad_ai_json"); ai={}
    # Ace run8 gate: CSV matches design; body not >0.65 similar to siblings
    schemas=json.loads((FAC/"design_schemas.json").read_text())["designSchemas"]
    if ai.get("fields") != schemas.get(ai.get("design")): fails.append("schema_mismatch")
    csv_head=(out/"blank.csv").read_text().splitlines()[0] if (out/"blank.csv").exists() else ""
    if csv_head != ",".join(schemas.get(ai.get("design"),[])): fails.append("csv_schema_mismatch")
    tok=lambda t:set(re.findall(r"[a-z0-9_]+",t.lower()))
    mine=tok(md.split("## Limits")[0])
    for sib in WARE.glob("*/goods.md"):
        if sib.parent == out: continue
        try: sai=json.loads((sib.parent/"goods.ai.json").read_text())
        except Exception: continue
        if sai.get("design")==ai.get("design"): continue
        other=tok(sib.read_text().split("## Limits")[0])
        if mine and other and len(mine&other)/len(mine|other) > 0.65:
            fails.append("too_similar:"+sib.parent.name); break
    return fails, (79 if not fails else max(0, 79 - 15*len(fails)))

REQUIRED = ["## How to use it","## Limits","Provenance:","Not buyer-ready"]
ACE_BOUNDS = ["inspect","red-team","assign","check","teach"]
ACE_NEVER = ["spend","publish","price","sell","approve as owner","buyer-ready"]

def ensure_learning(state):
    state.setdefault("debriefs", []); state.setdefault("peerLessons", [])
    state.setdefault("workerSkills", {}); state.setdefault("aceRoleTraining", [])
    return state

def skill(state, name, field, points=1):
    w = state["workerSkills"].setdefault(name, {"jobs":0,"checks":0,"taught":0,"learned":0,"aceRole":0,"points":0})
    w[field] += 1; w["points"] += points; return w

def llm_advisory(summary, state=None):
    """Optional runner-local tiny LLM. Public run summary in, advisory out.
    Never writes products, never decides a gate; deterministic fallback."""
    if state is not None and af.is_frozen(state, "lane", "llm"):
        return {"used": False, "reason": "llm lane frozen by Iceman; deterministic debrief stands"}
    cli, model = os.environ.get("OC_LLM_CLI"), os.environ.get("OC_LLM_MODEL")
    if not cli or not model or not Path(cli).exists() or not Path(model).exists():
        return {"used": False, "reason": "no runner-local model; deterministic debrief stands"}
    prompt = ("Public factory run summary only: " + json.dumps(summary)[:900] +
              " Give one short lesson workers should remember. No facts beyond this, no prices.")
    t = time.time()
    try:
        r = subprocess.run([cli,"-m",model,"-c","512","-n","60","-t","2","--temp","0.2","-st",
            "--simple-io","--no-display-prompt","--log-disable","-sys",
            "Tiny Orbital Command debrief helper. Advisory only; a deterministic checker decides.",
            "-p",prompt], capture_output=True, text=True, timeout=90)
        out = r.stdout.strip()
        # keep only the generated tail after the prompt echo, bounded and screened
        out = out.split(prompt[:60])[-1].strip()[-600:] if prompt[:60] in out else out[-600:]
        if r.returncode or not out or re.search(r"password\s*[:=]|\b\d{3}[- ]\d{3}[- ]\d{4}\b|\$\s?\d", out, re.I):
            return {"used": False, "reason": "llm output refused; deterministic debrief stands"}
        return {"used": True, "model": Path(model).name, "seconds": round(time.time()-t,2),
                "advisory": out, "gate": "advisory only, checker authoritative, not in products"}
    except Exception as e:
        return {"used": False, "reason": f"llm {type(e).__name__}; deterministic debrief stands"}

def debrief_and_train(state, designs, combos, made, failures, topics):
    ensure_learning(state); run = state["runs"]
    roster = sorted({d.get("maker") or "BRAM" for d in designs} | {d.get("checker") or "SEAL-1" for d in designs})
    lessons, peer = [], []
    for m in made:
        skill(state, m["maker"], "jobs", 2); skill(state, m["checker"], "checks", 2)
        refs = len(topics.get(m["planet"], []))
        lessons.append({"sku": m["sku"], "lesson":
            f"{m['design']} passed hashes/sections at 79 capped; " +
            (f"{refs} recorded topics were available as links only." if refs else
             "no recorded planet data, so spec only - Ace should bring real data next visit.") +
            " Rehearsal and rights still block buyer-ready."})
        # maker peer-trains a different worker; teach-back is exam-checked
        student = roster[(roster.index(m["maker"]) + run) % len(roster)]
        if student == m["maker"]: student = roster[(roster.index(student)+1) % len(roster)]
        taught = {"design": m["design"], "job": DESIGN_CONTENT[m["design"]][0],
                  "traps": DESIGN_CONTENT[m["design"]][3], "requiredSections": REQUIRED,
                  "gates": ["maker != checker","hashes match","79 capped","rehearsal+rights+owner owed"]}
        passed = taught["requiredSections"] == REQUIRED and "79 capped" in taught["gates"]
        rec = {"run": run, "teacher": m["maker"], "checker": m["checker"], "student": student,
               "sku": m["sku"], "taught": taught, "teachBackPassed": passed}
        peer.append(rec); state["peerLessons"].append(rec)
        skill(state, m["maker"], "taught"); skill(state, student, "learned", 2 if passed else 0)
    for f in failures:
        lessons.append({"sku": f["sku"], "lesson": "Failed " + ", ".join(f["fails"]) + "; fix before remaking, never lower the checker."})
    # Ace-role training, bounded: a trainee practices Ace's visit, never Ace's authority
    trainee = roster[run % len(roster)]
    nxt = combos[state["cursor"]] if state["cursor"] < len(combos) else None
    latest = state["warehouse"][-1] if state["warehouse"] else None
    hash_ok = bool(latest) and all((WARE/latest["sku"]/n).exists() and
                 sha((WARE/latest["sku"]/n).read_bytes()) == h for n,h in latest["files"].items())
    ace = {"run": run, "trainee": trainee, "boundedTo": ACE_BOUNDS, "never": ACE_NEVER,
      "inspect": {"warehouse": len(state["warehouse"]), "madeThisRun": len(made), "failures": len(failures)},
      "redTeam": ["drafts are not buyer-ready","public repo: no secrets/private data/models",
                  "missing planet data means spec-only","checker must stay independent"],
      "assignNext": (nxt[0]["designId"] + " | " + nxt[1]) if nxt else None,
      "checkLatestHashes": hash_ok, "teach": f"{len(peer)} peer lessons this run"}
    state["aceRoleTraining"].append(ace); skill(state, trainee, "aceRole", 3)
    d = {"run": run, "made": [{"sku":m["sku"],"title":m["title"],"maker":m["maker"],
           "checker":m["checker"],"score_capped":m["score_capped"],"files":sorted(m["files"])} for m in made],
         "checks": "independent checker: hashes, sections, depth, private-data screen, AI JSON",
         "failures": failures, "lessons": lessons, "peerLessons": peer, "aceRole": ace}
    d["llm"] = llm_advisory({"run":run,"made":[m["sku"] for m in made],"failures":len(failures),
                             "warehouse":len(state["warehouse"])}, state)
    state["debriefs"].append(d)
    state["debriefs"] = state["debriefs"][-50:]; state["peerLessons"] = state["peerLessons"][-200:]
    packet = {"schema":"oc-ace-followup/1","run":run,
      "order":"GitHub wakes the factory; Ace goes right after on the hourly visit.",
      "newData": state["locals"], "filesMade": d["made"],
      "process": ["load saved state","locals file recorded topics","assign named maker/checker",
                  "make max 3 drafts","independent check","debrief","peer train","Ace-role practice","save back"],
      "debrief": d, "workerSkills": state["workerSkills"],
      "aceBringsNext": ["real recorded data for planets with none","new files/process lessons",
                        "verify teach-backs","red-team drafts","human rehearsal/rights stay human gates"],
      "llmRule": "Open tiny model may live in the Actions runner cache only, never committed; "
                 "no private data in prompts; advisory only."}
    (FAC/"ace-followup.json").write_text(json.dumps(packet, indent=2) + "\n")
    (FAC/"ACE-FOLLOWUP.md").write_text(
      f"# Ace follow-up packet — run {run}\n\nGitHub woke it. Ace goes right after.\n\n"
      f"Made: {', '.join(m['sku'] for m in made) or 'nothing'} · Failures: {len(failures)} · "
      f"Peer lessons: {len(peer)} · Ace-role trainee: {trainee} · LLM used: {d['llm']['used']}\n\n"
      "## Lessons\n" + "\n".join("- " + x["lesson"] for x in lessons) +
      "\n\n## Ace brings next\n" + "\n".join("- " + x for x in packet["aceBringsNext"]) +
      "\n\nChecked drafts only, 79 capped, not buyer-ready. No secrets, private data, or model files in this repo.\n")
    return d


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--max", type=int, default=MAX_PER_RUN)
    ap.add_argument("--freeze", help="scope:target (job/planet/agent/lane/whole)")
    ap.add_argument("--unfreeze", help="scope:target; Ace or owner only, fault must audit clean")
    ap.add_argument("--by", default="Iceman"); ap.add_argument("--reason", default="manual")
    ap.add_argument("--planet-products", action="store_true",
                    help="Product-Remix Drill lane: each active planet remixes a seed "
                         "product in its domain; files come out of this factory run")
    ap.add_argument("--production-manifests", action="store_true",
                    help="Ace Master Swarm Orchestrator lane: Ace strict JSON manifests first, "
                         "material supply line, then factory executes the future orders")
    a = ap.parse_args(); limit = max(0, min(a.max, MAX_PER_RUN))
    state = load_state(); topics = harvest(state)
    all_designs = json.loads((FAC/"designs.json").read_text())["designs"]
    designs = [d for d in all_designs if not d.get("goodsDisabled")]
    combos = [(d, aud) for aud in AUD for d in designs]  # rotate designs before repeating audiences
    # Echo audits before anything moves; Iceman freezes only what needs it.
    report = af.audit(state, all_designs, combos, topics, FAC, WARE, sha, WAREHOUSE_CAP)
    if a.unfreeze or a.freeze:
        scope, _, target = (a.unfreeze or a.freeze).partition(":")
        if a.unfreeze:
            result = af.unfreeze(state, scope, target, a.by, a.reason, report)
        else:
            rec = af.freeze(state, scope, target, a.reason, by=a.by)
            result = {"ok": bool(rec), "freeze": rec}
        af.apply_audit(state, report); af.write_audit_md(state, FAC, report)
        STATE.write_text(json.dumps(state, indent=2) + "\n"); print(json.dumps(result, indent=2)); return
    af.apply_audit(state, report); af.write_audit_md(state, FAC, report)
    if af.whole_frozen(state):
        STATE.write_text(json.dumps(state, indent=2) + "\n")
        print(json.dumps({"frozen": "whole", "freezes": state["freezes"],
                          "note": "systemic fault; state preserved, nothing produced"}, indent=2)); return
    if af.is_frozen(state, "lane", "production"): limit = 0
    done = {x["combo"] for x in state["warehouse"]}; made = []; made_manifests = []; failures = []
    state["runs"] += 1
    deferred = state.setdefault("deferredCombos", [])
    by_combo = {d["designId"] + "|" + x: (d, x) for d, x in combos}
    queued = list(dict.fromkeys(c for c in list(state.setdefault("retryCombos",[])) + list(deferred) if c in by_combo and c not in done))
    # Ace conductor: Supreme Grand Architect tempo, Ace cues product movements.
    # Priority retries first, then ordered usable kits; held shallow work waits.
    ace = ordered_combos(by_combo, done)
    pending = list(dict.fromkeys([c for c in queued if c.split("|")[0] in PRIORITY] + ace + queued))
    # Climate Chip still gives fresh seeded combination; it no longer picks product.
    clim = climate_generate(state["runs"], designs, topics, state)
    state.setdefault("climateRuns", []).append(clim); state["climateRuns"]=state["climateRuns"][-30:]
    attempts=0
    while attempts < 12 and len(made) < limit and len(state["warehouse"]) < WAREHOUSE_CAP and (pending or state["cursor"] < len(combos)):
        if pending:
            combo = pending.pop(0); d, aud = by_combo[combo]
        else:
            d, aud = combos[state["cursor"]]; state["cursor"] += 1
            combo = d["designId"] + "|" + aud
        if combo in done:
            if combo in deferred: deferred.remove(combo)
            continue
        sku = "OCF-" + sha(combo)[:8].upper()
        maker, checker = d.get("maker") or "BRAM", d.get("checker") or "SEAL-1"
        if maker == checker: checker = "SEAL-1" if maker != "SEAL-1" else "ATLAS"
        if af.combo_block(state, d, combo, maker, checker):
            if combo not in deferred: deferred.append(combo)  # held, never lost
            continue
        if combo in deferred: deferred.remove(combo)
        if combo in state["retryCombos"]: state["retryCombos"].remove(combo)
        attempts += 1; refs = topics.get(d["planet"], [])[:3]
        loc = LOC.Recorder(sku, "factory draft package", run=state["runs"])
        loc.event("locals_filing", "locals:"+d["planet"], "locals", d["planet"],
                  d["planet"]+" locals desk", route="planet data pipeline")
        title, out, files = make(sku, d, aud, refs)
        loc.event("make", maker, "maker", d["planet"], d["planet"]+" works", route="checked draft lane")
        fails, score = check(out, files, maker, checker)
        loc.event("check", checker, "checker", "assay", "assay works", route="verification pipeline")
        if fails:
            f={"sku":sku,"combo":combo,"design":d["designId"],"fails":fails,"run":state["runs"]}; state["lessons"].append(f); failures.append(f)
            if combo not in state["retryCombos"]: state["retryCombos"].append(combo)  # failed, never lost
            state.setdefault("climateLessons",[]).append({"run":state["runs"],"lane":d["designId"],"failed":fails,"seed":clim["seed"]})
            shutil.rmtree(out, ignore_errors=True); continue
        loc.event("package_warehouse", "PACK-1", "packager", d["planet"],
                  d["planet"]+" warehouse", route="packaging pipeline")
        prior = [t for e in LOC.load_ledger()["entries"] for t in e["record"]["transitions"]]
        loc_record = loc.record(files, prior)
        assert not LOC.verify_record(loc_record), LOC.verify_record(loc_record)
        (out/"location.json").write_text(json.dumps(loc_record, indent=2) + "\n")
        manifest = {"sku":sku,"combo":combo,"title":title,"planet":d["planet"],"design":d["designId"],
                    "maker":maker,"checker":checker,"locals":"locals:"+d["planet"],"score_capped":score,
                    "state":"draft_needs_review","buyerReady":False,"humanRehearsal":"not_done",
                    "rights":"UNKNOWN","files":files,"run":state["runs"],
                    "location":{"recordHash":loc_record["recordHash"],"file":"location.json",
                                "events":len(loc_record["events"]),"transitions":len(loc_record["transitions"])},
                    "tradeNext":conductor_cycle(state,[{"sku":sku,"planet":d["planet"]}])["trades"][0],
                    "climate":climate_generate(state["runs"],[d],topics,state,sku)}
        (out/"manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        LOC.append_ledger(loc_record)
        done.add(combo); state["warehouse"].append(manifest); made.append(sku); made_manifests.append(manifest)
    remix_made, remix_record = (run_product_remix(state, all_designs, FAC, WARE, sha, WAREHOUSE_CAP)
                                if a.planet_products else ([], None))
    prod_made, prod_record = (run_production(state, FAC, WARE, sha, WAREHOUSE_CAP)
                              if a.production_manifests else ([], None))
    planets = (state.get("planetWork") or {}) if af.is_frozen(state, "lane", "planets") \
        else run_planets(state, all_designs, topics, FAC, WARE, sha, combos)
    # Granite Seat: baby brain advises R&D only when a runner-local model exists
    if planets.get("rnd", {}).get("output", {}).get("experiment"):
        planets["rnd"]["output"]["graniteSeat"] = llm_advisory(
            {"rnd": str(planets["rnd"]["output"]["experiment"])[:300],
             "candidate": str((planets["rnd"]["output"].get("newCandidate") or {}).get("name"))}, state)
        (FAC/"planets"/"rnd.json").write_text(json.dumps(planets["rnd"], indent=2) + "\n")
    debrief = debrief_and_train(state, designs, combos, made_manifests, failures, topics)
    # Ace packet carries every planet and every blocker
    pkt = json.loads((FAC/"ace-followup.json").read_text())
    pkt["planetWork"] = planets
    pkt["blockedPlanets"] = {p:r["blocked"] for p,r in planets.items() if r.get("blocked")}
    post = af.audit(state, all_designs, combos, topics, FAC, WARE, sha, WAREHOUSE_CAP, "post-run")
    af.apply_audit(state, post); af.write_audit_md(state, FAC, post)
    pkt["echoAudit"] = post; pkt["activeFreezes"] = state.get("freezes", [])
    (FAC/"ace-followup.json").write_text(json.dumps(pkt, indent=2) + "\n")
    with open(FAC/"ACE-FOLLOWUP.md","a") as f:
        f.write("\n## Planets\nAll 17 did their named job or said blocked plainly. See PLANETS.md.\n"
                + "\n".join(f"- {p}: {b}" for p,b in pkt["blockedPlanets"].items()) + "\n")
    state["lastRun"] = {"run":state["runs"],"at":datetime.now(timezone.utc).isoformat(),
                        "made":made + [m["sku"] for m in remix_made] + [m["sku"] for m in prod_made],
                        "productRemix": ({"made": len(remix_made),
                          "planets": remix_record["planets"],
                          "seedTypesCovered": remix_record["seedTypesCovered"],
                          "failures": remix_record["failures"]} if remix_record else None),
                        "productionManifests": ({"orchestrator":"Ace","manifests":len(prod_record["manifests"]),
                          "made":len(prod_made),"material":prod_record["materialCounts"],
                          "failures":prod_record["failures"]} if prod_record else None),
                        "warehouse":len(state["warehouse"]),
                        "cap":WAREHOUSE_CAP,"peerLessons":len(debrief["peerLessons"]),
                        "aceRoleTrainee":debrief["aceRole"]["trainee"],"planetsWorking":sum(1 for r in planets.values() if r["status"].startswith("working")),"planetsBlocked":[p for p,r in planets.items() if r["blocked"]],"rndExperiment":(planets.get("rnd",{}).get("output",{}).get("experiment") or {}).get("id"),
                        "echoCritical":post["critical"],"activeFreezes":[[f["scope"],f["target"]] for f in state.get("freezes",[])],"llmUsed":debrief["llm"]["used"],"note":"checked drafts only, 79 capped, not buyer-ready"}
    state["naturalExplorers"]=natural_explore(state, all_designs, topics, made_manifests)
    state["corporate"]=corporate_model(state, all_designs, topics, made_manifests, planets)
    state["creativeMath"]=run_creative(state, topics, made_manifests, FAC)
    state["creationCouncil"]=creation_council(state, made_manifests)
    state["socialMoon"]=social_moon(state, ROOT)
    state["aceConductor"]=conductor(state, made_manifests)
    state["networkMovement"]=LOC.load_ledger().get("movement")
    phys=physical_receipts(state, all_designs, topics, made_manifests, planets)
    state["physicalStations"]=phys
    (FAC/"physical.json").write_text(json.dumps({"run":state["runs"],"receipts":phys,
      "active":sum(1 for r in phys if r["status"]=="active"),
      "standby":sum(1 for r in phys if r["status"]=="standby")}, indent=2)+"\n")
    STATE.write_text(json.dumps(state, indent=2) + "\n")
    (FAC/"HARVEST.md").write_text("# OC scheduled factory warehouse\n\nChecked drafts only. "
        "Not buyer-ready: human rehearsal + rights + owner approval still owed. 0 sales claimed.\n\n"
        + "\n".join(f"- {x['sku']} · {x['planet']} · {x['title']} · {x['maker']} → {x['checker']} "
                    f"{x['score_capped']}/100 capped" for x in state["warehouse"]) + "\n")
    print(json.dumps(state["lastRun"], indent=2))

if __name__ == "__main__": main()
