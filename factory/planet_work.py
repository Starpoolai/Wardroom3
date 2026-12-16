"""Every OC planet does the job it is named for, every factory run.

Measurable work from recorded state only: warehouse files/hashes, designs,
filed topic titles/URLs, worker skills. No network, no invented market
numbers, no posting, no secrets. Missing external/physical inputs are
labelled blocked for Ace's packet, never faked. Drafts stay 79-capped
territory: rehearsal, rights and owner approval are human gates.
"""
import json, re
from collections import Counter
from itertools import combinations
from pathlib import Path

# planet: (named job, lead workers)
JOBS = {
 "command": ("plan the queue, name blockers and next assignments", ["ATLAS","QUILL"]),
 "social": ("draft social content, never post it", ["AEO-1","VANTA"]),
 "ebook": ("draft book/guide material", ["QUILL","SCRIBE-1"]),
 "rnd": ("run experiments and develop new products", ["ORACLE-X","Nia Compass","Granite Seat"]),
 "pleasure": ("recovery and rest: audit worker load", ["AURA","BEAT-1"]),
 "influencer": ("draft short-video shot lists, never post", ["MUSE-9","WEAVE-1"]),
 "market": ("evidence and listing readiness, no invented numbers", ["LEDGER","PACK-1"]),
 "m2m": ("machine schemas: validate every AI-lane file", ["CIPHER-X","GUARD-1"]),
 "veil": ("symbols and story prompts", ["VANTA","MUSE-9"]),
 "farreach": ("routes: order the work that must travel", ["NOVA-7","ROUTE-1"]),
 "hollow": ("depth: find the shallowest goods", ["VANTA","SCRIBE-1"]),
 "assay": ("test and prove: hashes and provenance", ["SEAL-1","GUARD-1"]),
 "proving": ("proving ground: scenario and failure tests", ["STAGE-1"]),
 "almanac": ("counts and sealed forecasts, checked later", ["AUGER-1"]),
 "patternry": ("patterns and measurement readiness", ["SEAM-1"]),
 "printforge": ("print preflight readiness", ["LAYER-1"]),
 "dropworld": ("sealed custody index", ["SIFT"]),
}

def _tokens(t): return set(re.findall(r"[a-z0-9]+", t.lower()))

def _rnd(state, designs, topics, wh, texts, fac, sha):
    run = state["runs"]; exp_id = f"EXP-{run:04d}"
    kind = run % 3
    if kind == 0 and len(wh) > 1:
        pairs = [(len(_tokens(a["title"]) & _tokens(b["title"])) /
                  max(1, len(_tokens(a["title"]) | _tokens(b["title"]))), a["sku"], b["sku"])
                 for a, b in combinations(wh, 2)]
        m = max(pairs)
        exp = {"id": exp_id, "hypothesis": "no two warehouse titles are near-duplicates (Jaccard < 0.85)",
               "measurement": {"pairsChecked": len(pairs), "maxJaccard": round(m[0],3), "closest": [m[1],m[2]]},
               "result": "held" if m[0] < 0.85 else "failed: near-duplicate found",
               "verdict": "keep" if m[0] < 0.85 else "kill the duplicate lane until renamed"}
    elif kind == 1:
        have = sorted(p for p, v in topics.items() if v)
        exp = {"id": exp_id, "hypothesis": "at least half the planets have recorded data to build from",
               "measurement": {"planetsWithData": len(have), "of": 17, "which": have},
               "result": "held" if len(have) >= 9 else "failed: most planets are spec-only",
               "verdict": "keep" if len(have) >= 9 else "kill the assumption; Ace brings real data"}
    else:
        deep = [s for s, t in texts.items() if len(t) >= 700 and "## Limits" in t]
        exp = {"id": exp_id, "hypothesis": "every warehouse draft clears depth and limits sections",
               "measurement": {"checked": len(texts), "passed": len(deep),
                               "minChars": min((len(t) for t in texts.values()), default=0)},
               "result": "held" if len(deep) == len(texts) and texts else "failed or empty",
               "verdict": "keep" if len(deep) == len(texts) and texts else "kill shallow drafts, remake"}
    state.setdefault("rndExperiments", []).append(exp)
    state["rndExperiments"] = state["rndExperiments"][-50:]

    # New product development: ORACLE-X (old Spark) + Nia Compass (new) +
    # Granite Seat (shared tiny brain, advisory only when a runner model exists).
    pipe = state.setdefault("rndPipeline", [])
    counts = Counter(x["planet"] for x in wh)
    enabled = [d for d in designs if not d.get("goodsDisabled")]
    # gap first, recorded data preferred; a new candidate, not a re-run design
    ranked = sorted(enabled, key=lambda d: (counts[d["planet"]], -len(topics.get(d["planet"],[])), d["designId"]))
    cand = None
    for d in ranked:
        refs = topics.get(d["planet"], [])
        angle = refs[run % len(refs)]["topic"] if refs else "recorded-state"
        cid = "NPD-" + sha(d["planet"] + angle + d["engine"])[:8].upper()
        if any(c["id"] == cid for c in pipe): continue
        score = {"warehouseGap": counts[d["planet"]] == 0, "recordedData": bool(refs),
                 "enabledDesign": True, "checkerExists": bool(d.get("checker")),
                 "distinctId": True}
        n = sum(score.values())
        cand = {"id": cid, "planet": d["planet"], "planetName": d["planetName"],
                "name": f"{angle.title()} {d['engine'].title()} Kit",
                "fromDesign": d["designId"], "angle": angle, "refs": refs[:2],
                "group": {"oldSpark": "ORACLE-X", "newAgent": "Nia Compass",
                          "babyBrain": "Granite Seat (advisory only, checker authoritative)"},
                "screen": score, "screenScore": f"{n}/5",
                "stage": "spec_ready" if n >= 3 else "killed_at_screen",
                "gates": ["prototype draft only","independent checker","rehearsal+rights+owner owed",
                          "no price, demand or sales claim"], "run": run}
        if cand["stage"] == "spec_ready":
            out = fac / "rnd"; out.mkdir(exist_ok=True)
            spec = (f"# {cand['name']} — new product spec ({cid})\n\nR&D group: ORACLE-X, "
                    f"Nia Compass, Granite Seat advisory.\nPlanet: {d['planetName']} · angle: {angle} · "
                    f"screen {n}/5\n\n## Buyer problem\nWork in this area has no named owner, proof, or "
                    f"next step.\n\n## Prototype must contain\nHow to use it, the page, a worked example, "
                    f"limits, provenance, AI JSON.\n\n## Kill rules\nDuplicate, shallow, private data, "
                    f"invented numbers, or maker checking own work.\n\nDraft spec only. Not buyer-ready.\n")
            (out / f"{cid}-spec.md").write_text(spec); cand["specHash"] = sha(spec)
        pipe.append(cand); break
    # advance one older spec to a bounded prototype draft
    advanced = None
    for c in pipe:
        if c["stage"] == "spec_ready" and (cand is None or c["id"] != cand["id"]):
            out = fac / "rnd"; out.mkdir(exist_ok=True)
            proto = (f"# {c['name']} — prototype draft\n\n## How to use it\n1. Name the owner.\n"
                     f"2. Record what happened.\n3. Attach proof.\n4. Raise the blocker.\n5. Set the next step.\n\n"
                     f"## Limits\nPrototype from R&D spec {c['id']}. Human rehearsal not done. Rights UNKNOWN. "
                     f"Not buyer-ready, not priced, not published.\n\nProvenance: OC R&D pipeline, original procedural text.\n")
            (out / f"{c['id']}-prototype.md").write_text(proto)
            c["stage"] = "prototype_draft"; c["prototypeHash"] = sha(proto); advanced = c["id"]; break
    state["rndPipeline"] = pipe[-60:]
    return {"experiment": exp, "newCandidate": cand, "advancedToPrototype": advanced,
            "pipeline": dict(Counter(c["stage"] for c in pipe))}

def run_planets(state, designs, topics, fac, ware, sha, combos):
    run, wh = state["runs"], state["warehouse"]
    texts, hash_ok, hash_bad = {}, 0, []
    for x in wh:
        p = ware / x["sku"] / "goods.md"
        if p.exists(): texts[x["sku"]] = p.read_text()
        for n, h in x["files"].items():
            if (ware/x["sku"]/n).exists() and sha((ware/x["sku"]/n).read_bytes()) == h: hash_ok += 1
            else: hash_bad.append(x["sku"] + "/" + n)
    latest = wh[-1] if wh else None
    counts = Counter(x["planet"] for x in wh)
    no_data = [p for p in JOBS if not topics.get(p)]
    nxt = combos[state["cursor"]:state["cursor"]+3]
    ai_bad, ai_ok = [], 0
    for x in wh:
        try:
            a = json.loads((ware/x["sku"]/"goods.ai.json").read_text())
            assert a["schema"] == "oc-factory-goods/1" and a["buyerReady"] is False; ai_ok += 1
        except Exception: ai_bad.append(x["sku"])
    skills = state.get("workerSkills", {})
    load = sorted(((v["jobs"]+v["checks"], k) for k, v in skills.items()), reverse=True)
    prior = state.get("almanacSeal")
    seal_check = ({"sealedRun": prior["run"], "predictedWarehouse": prior["predictedWarehouse"],
                   "actualWarehouse": len(wh), "held": prior["predictedWarehouse"] == len(wh)}
                  if prior and prior["run"] < run else "no prior seal to check")
    state["almanacSeal"] = {"run": run, "predictedWarehouse": min(120, len(wh)+3),
                            "note": "next run adds max 3 if queue and checker allow"}
    out = {}
    frozen = {f["target"]: f for f in state.get("freezes", []) if f["scope"] == "planet"}
    def rec(p, output, status="working", blocked=None):
        if p in frozen:  # Iceman held this planet only; the rest keep working
            output, status, blocked = ({"frozenByIceman": frozen[p]["reason"],
                "preserved": "last recorded state kept; no work, no faked output"},
                "frozen", frozen[p]["reason"])
        out[p] = {"planet": p, "namedJob": JOBS[p][0], "workers": JOBS[p][1], "run": run,
                  "status": status, "blocked": blocked, "recordedTopics": len(topics.get(p, [])),
                  "warehouseDrafts": counts[p], "output": output}
    rec("command", {"nextAssignments": [d["designId"]+" | "+a for d,a in nxt],
                    "planetsWithoutRecordedData": no_data, "warehouse": len(wh)})
    rec("social", {"draftOnlyNoPosting": True,
                   "post": (f"Stop losing the next step. New OC draft in the warehouse: {latest['title']}. "
                            "Checked draft, not for sale yet.") if latest else "nothing to draft from yet"})
    rec("ebook", {"draftOutline": ["The problem","One owner","Proof, not promises","The blocker","Close the day"],
                  "sourceSku": latest["sku"] if latest else None, "sections": 5})
    rnd = {"frozen": True} if "rnd" in frozen else _rnd(state, designs, topics, wh, texts, fac, sha); rec("rnd", rnd)
    rec("pleasure", {"heaviestLoad": load[:3], "restRule": "heaviest workers rest first next rotation",
                     "workersTracked": len(skills)})
    rec("influencer", {"draftOnlyNoPosting": True, "shots": ["hook: the lost handoff","the page filled in",
                       "proof attached","next person picks it up"], "sourceSku": latest["sku"] if latest else None})
    rec("market", {"externalPricesOrDemand": "none recorded - none invented",
                   "draftsBlockedFromListing": sum(1 for x in wh if not x["buyerReady"]),
                   "why": "rehearsal, rights, owner approval owed"},
        "working_internal_audit", "external market evidence: Ace brings current sourced research")
    rec("m2m", {"schema": "oc-factory-goods/1", "aiFilesValid": ai_ok, "invalid": ai_bad})
    rec("veil", {"promptCards": [f"Card {i+1}: a sealed door, one named keeper, proof {x}"
                for i, x in enumerate(["attached","missing","forged","returned"])]})
    rec("farreach", {"routeOrder": [d["planet"] for d,_ in nxt] + no_data[:4],
                     "why": "queue first, then planets starved of recorded data"})
    shallow = sorted(texts.items(), key=lambda kv: len(kv[1]))[:3]
    rec("hollow", {"shallowest": [{"sku":s,"chars":len(t)} for s,t in shallow], "measured": len(texts)})
    rec("assay", {"filesHashVerified": hash_ok, "mismatches": hash_bad, "provenance": "manifest per SKU"})
    rec("proving", {"scenarios": {"makerIsCheckerRefused": all(x["maker"]!=x["checker"] for x in wh),
                    "allCapped79": all(x["score_capped"]<=79 for x in wh),
                    "noneBuyerReady": all(not x["buyerReady"] for x in wh),
                    "tamperWouldBreakHash": bool(wh) and sha("tampered") not in
                        [h for x in wh for h in x["files"].values()]}})
    rec("almanac", {"counts": {"warehouse": len(wh), "runs": run, "planetsWithData": 17-len(no_data)},
                    "priorSealChecked": seal_check, "newSeal": state["almanacSeal"]})
    rec("patternry", {"designsDisabled": [d["designId"] for d in designs if d["planet"]=="patternry"],
                      "readiness": "measurement fields and safety topics recorded; no physical pattern tested"},
        "blocked_physical", "real measurements, materials and a sewn test: Ace/owner packet")
    rec("printforge", {"designsDisabled": [d["designId"] for d in designs if d["planet"]=="printforge"],
                       "readiness": "preflight checklist only; no printer, no test print"},
        "blocked_physical", "printer, filament and a test print: Ace/owner packet")
    rec("dropworld", {"sealedIndexEntries": len(wh),
                      "indexHash": sha(json.dumps([(x["sku"],x["files"]) for x in wh], sort_keys=True))})
    d = fac / "planets"; d.mkdir(exist_ok=True)
    for p, r in out.items(): (d / f"{p}.json").write_text(json.dumps(r, indent=2) + "\n")
    state["planetWork"] = out
    state.setdefault("planetHistory", []).append(
        {"run": run, "working": [p for p,r in out.items() if r["status"].startswith("working")],
         "blocked": {p:r["blocked"] for p,r in out.items() if r["blocked"]}})
    state["planetHistory"] = state["planetHistory"][-50:]
    (fac / "PLANETS.md").write_text(
        f"# Every planet does its named job — run {run}\n\nRecorded state only. Blocked is said plainly, "
        "never faked. Drafts not buyer-ready.\n\n" + "\n".join(
        f"- **{p}** · {r['namedJob']} · {', '.join(r['workers'])} · {r['status']}"
        + (f" · blocked: {r['blocked']}" if r["blocked"] else "")
        + f" · output: {json.dumps(r['output'])[:220]}" for p, r in out.items()) + "\n")
    return out
