#!/usr/bin/env python3
"""OC Criteria Programs, Dec 16 2026.

Supreme Grand Architect: a duck smoking a cigarette, somebody adds a hat,
somebody else adds something, finally it can go to sale because it meets
the right criteria. "We gotta have criteria gates saying that something
is done finished or undone. How do you know that and who is judging it
and what is the criteria we have to develop a criteria for each system
as well." Then: "make criteria programs so when you do give them data
and they could copy the criteria. and pass it along. to other systems."

Criteria are copyable, hash-bound data packets. A program judges exact
evidence; SEAL-1/Echo check independently; an LLM may advise on taste
only; a human owns rehearsal and the owner owns sale. Maker never judges
their own work. Color shows state, recorded evidence decides it.
"""
import copy, hashlib, json, math, struct, sys, zlib
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, str(Path(__file__).resolve().parent))
import color_index as CI

FAC = Path(__file__).resolve().parent
INDEX, REHEARSAL = FAC / "criteria_index.json", FAC / "criteria_rehearsal.json"
DUCK = FAC / "criteria_duck"
PROGRAM, SEAL, ECHO, LLM, HUMAN = ("deterministic-program", "SEAL-1", "Echo",
                                    "LLM-advisory-only", "human/owner")
def now(): return datetime.now(ZoneInfo("America/Los_Angeles")).isoformat(timespec="seconds")
def canon(x): return json.dumps(x, sort_keys=True, separators=(",", ":"))
def sha(x): return hashlib.sha256(x.encode() if isinstance(x, str) else x).hexdigest()
def packet_hash(p): return sha(canon({k: v for k, v in p.items() if k != "hash"}))
def read(name): return json.loads((FAC / name).read_text())
def _substantive(x):
    x = json.loads(json.dumps(x))  # tuples -> lists, same as recorded JSON
    # timestamps and hashes derived from them; all content fields still compared
    if isinstance(x, dict):
        return {k: _substantive(v) for k, v in x.items()
                if k not in ("at", "madeAt", "judgedAt", "hash", "adaptedHash", "parentHash",
                             "originalHash", "packetHash", "transactionId")}
    if isinstance(x, list): return [_substantive(v) for v in x]
    return x

def states(idx=None):
    idx = idx or CI.load_index()
    r, g = idx["routeStates"], idx["gates"]
    return {
      "undone": {"color": r["held"]["hex"], "code": r["held"]["code"],
                 "meaning": "a required build criterion is missing or failed; route to pick up the named data"},
      "done": {"color": r["receipted"]["hex"], "code": r["receipted"]["code"],
               "meaning": "every hard machine/build criterion passed on evidence; not finished, not for sale"},
      "finished": {"color": g["open"]["hex"], "code": g["open"]["code"],
                   "meaning": "done plus independent checker, audit at least 80, rights CLEAR and human rehearsal"},
      "sale_stopped": {"color": g["pending"]["hex"], "code": g["pending"]["code"],
                       "meaning": "finished or done work still waiting for a human gate or the owner sale tap"}}

def route(idx, planet, pick):
    v = idx["planets"][planet]
    return {"planet": planet, "spot": v["shelf"], "color": v["hex"],
            "colorCode": v["codes"]["shelf"], "gate": v["gate"], "pickUp": pick}
def crit(idx, cid, name, kind, key, threshold=True, judge=PROGRAM, planet="proving",
         pick=None, phase="build", hard=True, weight=1, evidence=None):
    return {"id": cid, "criterion": name,
            "test": {"kind": kind, "key": key, "threshold": threshold},
            "evidence": evidence or f"recorded evidence[{key!r}]",
            "threshold": threshold, "weight": weight,
            "gate": "hard" if hard else "soft", "phase": phase, "judge": judge,
            "failRoute": route(idx, planet, pick or name)}

def universal(idx):
    c = crit
    return [
      c(idx,"recorded_truth","every claim resolves to recorded OC evidence; nothing invented","equals","recordedTruth",True,PROGRAM,"command","ledger packet and sources",weight=3),
      c(idx,"lineage","maker, contributors, inputs, hops and hashes are recorded","present","lineage",True,PROGRAM,"assay","provenance lineage",weight=2),
      c(idx,"independent_checker","independent checker passed it and maker is not the judge","checker","checker",True,SEAL,"proving","independent SEAL-1/Echo verdict",phase="check",weight=3),
      c(idx,"audit_80","independent audit score is at least 80 (capped at 79 while rights or rehearsal are missing)","min","auditScore",80,SEAL,"assay","audit evidence",phase="finished",weight=3),
      c(idx,"rights_clear","rights are explicitly CLEAR, never UNKNOWN","equals","rights","CLEAR",HUMAN,"assay","owner rights attestation and licence review",phase="finished",weight=3),
      c(idx,"human_rehearsal","a real human used it for the real job and the result is recorded","equals","humanRehearsal","done",HUMAN,"proving","human rehearsal report",phase="finished",weight=3),
      c(idx,"owner_sale_tap","owner tapped sale/publish/price approval for this exact hash","present","ownerSaleTap",True,HUMAN,"command","owner allow/deny tap",phase="sale",weight=3)]

# Concrete system tests: id, words, kind, evidence key, threshold, judge,
# fail planet. Keys are the data a system must hand the criteria program.
S = {
"command":[("one_owner","exactly one accountable owner is named","present","owner",True,PROGRAM,"command"),("next_step","one next step with due time exists","present","nextStep",True,PROGRAM,"command"),("escalation","escalation threshold and human route are explicit","present","escalationRule",True,SEAL,"command")],
"social":[("dated_source","every business claim has source URL and checked date","equals","claimsDated",True,PROGRAM,"social"),("reply_only","message work is reply-only, on topic, one intake link","equals","replyGate",True,SEAL,"social"),("length","outgoing reply is at most 380 characters","max","replyCharacters",380,PROGRAM,"social")],
"ebook":[("chapters","at least one complete chapter with lesson, example and exercise","min","completeChapters",1,PROGRAM,"ebook"),("accessibility","EPUB accessibility checks pass","equals","epubAccessibility",True,PROGRAM,"ebook"),("exports","readable export opens and hash matches manifest","equals","exportOpens",True,SEAL,"ebook")],
"rnd":[("hypothesis","hypothesis, variable and control recorded before result","equals","experimentPreregistered",True,PROGRAM,"rnd"),("measurement","numeric measurement with unit and method","present","measurement",True,PROGRAM,"rnd"),("keep_kill","keep/kill verdict follows recorded result","present","keepKill",True,SEAL,"proving")],
"pleasure":[("rest","sleep, meals, movement and rest blocks are all present","includes_all","plannerSections",["sleep","meals","movement","rest"],PROGRAM,"pleasure"),("no_medical","no diagnosis or medical promise","equals","medicalClaims",0,SEAL,"proving"),("licensed","ambience source licence is recorded or blank","present","licenceStatus",True,PROGRAM,"assay")],
"influencer":[("shots","every shot has scene, angle, movement, seconds and transition","equals","shotRowsComplete",True,PROGRAM,"influencer"),("captions","captions or transcript exist for spoken video","equals","captions",True,PROGRAM,"influencer"),("consistency","never-change character facts match reference","equals","characterConsistent",True,SEAL,"influencer")],
"market":[("market_dated","competitor evidence is current, dated and sourced","equals","marketResearchDated",True,PROGRAM,"market"),("listing_files","title, photos, description and deliverable files present","includes_all","listingParts",["title","photos","description","files"],PROGRAM,"market"),("price_owner","price is owner decision, never agent invention","equals","priceDecisionOwner",True,HUMAN,"command")],
"m2m":[("schema_valid","payload validates against its JSON schema","equals","schemaValid",True,PROGRAM,"m2m"),("idempotent","same transaction id replays one receipt, never double work","equals","idempotent",True,PROGRAM,"m2m"),("privacy","every field says where it goes and its privacy rule","equals","privacyComplete",True,SEAL,"m2m")],
"veil":[("original","symbols and story pieces are original or licensed","present","originalityRecord",True,SEAL,"assay"),("deck","every card has meaning, colors and prompt","equals","cardsComplete",True,PROGRAM,"veil"),("speakable","meaning is in words, never symbol or color alone","equals","speakable",True,PROGRAM,"veil")],
"farreach":[("legs","every leg has from, to, distance, stops and arrival","equals","legsComplete",True,PROGRAM,"farreach"),("distances","distances come from body model or recorded source","equals","distancesRecorded",True,PROGRAM,"farreach"),("fallback","blocked leg has a finite fallback or escalation","present","fallback",True,SEAL,"command")],
"hollow":[("exit","every level has an exit route","equals","exitRoutes",True,PROGRAM,"hollow"),("hazards","hazards, air and turn-back rule recorded","includes_all","safetyParts",["hazards","air","turnBackRule"],SEAL,"hollow"),("fictional","fictional map is labelled fictional","equals","fictionalLabel",True,PROGRAM,"hollow")],
"assay":[("hashes","every file SHA-256 recomputes exactly","files_hash","files",True,PROGRAM,"assay"),("custody","chain of custody has no missing holder","equals","custodyComplete",True,SEAL,"assay"),("sources","source URLs and checked dates recorded where used","equals","sourcesDated",True,PROGRAM,"assay")],
"proving":[("scenarios","normal, ugly, tamper and gate scenarios all ran","includes_all","scenarioKinds",["normal","ugly","tamper","gates"],PROGRAM,"proving"),("pass_rate","required scenarios pass 100 percent","min","scenarioPassRate",1.0,SEAL,"proving"),("evidence","each verdict points to evidence, not opinion","equals","verdictEvidence",True,ECHO,"proving")],
"almanac":[("sealed_first","forecast was sealed before the observed result","equals","sealedBeforeObserved",True,PROGRAM,"almanac"),("score","verification score recomputes from H, E and T","equals","scoreRecomputes",True,PROGRAM,"almanac"),("source","forecast source and valid period recorded","present","forecastSource",True,SEAL,"almanac")],
"patternry":[("units","measurements carry units and seam allowance","includes_all","patternParts",["measurements","units","seamAllowance"],PROGRAM,"patternry"),("sizes","size table is internally consistent","equals","sizesConsistent",True,PROGRAM,"patternry"),("test_fit","physical test fit recorded before finished","equals","testFit","done",HUMAN,"patternry")],
"printforge":[("dimensions","dimensions, units, material and tolerance recorded","includes_all","printParts",["dimensions","units","material","tolerance"],PROGRAM,"printforge"),("model_valid","model file opens and is manifold or labelled template","equals","modelValid",True,PROGRAM,"printforge"),("test_print","physical test print recorded before finished","equals","testPrint","done",HUMAN,"printforge")],
"dropworld":[("sealed","capsule stays sealed; no work inside","equals","sealed",True,SEAL,"dropworld"),("custody_hash","sealed hash and holder recorded","present","sealedHash",True,PROGRAM,"assay"),("open_rule","open rule names who may open it and when","present","openRule",True,HUMAN,"command")],
"hq_logistics":[("ledger_first","Monitor queried current ledger version before alert","present","ledgerVersion",True,PROGRAM,"command"),("roles","ATLAS read-only, Tova simulation, ROUTE-1 validated only","equals","roleBoundaries",True,SEAL,"command"),("lease","one lease per task, resource and lane; no overlap","equals","leaseHeld",True,PROGRAM,"command"),("transaction","unique transaction id and idempotent receipt","present","transactionId",True,PROGRAM,"m2m"),("fallback","plan has finite fallback and human thresholds","present","fallback",True,SEAL,"command"),("tracking","dynamic tracking filed route, colors, time and result","equals","trackingFiled",True,PROGRAM,"farreach")],
"factory_goods":[("design","enabled recorded design, maker and different checker","equals","designEnabled",True,PROGRAM,"command"),("files","all promised files exist and hashes recompute","files_hash","files",True,PROGRAM,"assay"),("similarity","similarity to existing goods at most 0.65","max","similarity",0.65,PROGRAM,"proving"),("buyer_job","one buyer, one job, exact instructions","includes_all","goodsParts",["buyer","job","instructions"],SEAL,"proving"),("package","manifest and package open clean","equals","packageOpens",True,PROGRAM,"market"),("draft_exit","10x10 draft-exit state recorded","present","draftExitStep",True,PROGRAM,"proving")],
"image_art":[("subject","named subject is present in element manifest","present","subject",True,PROGRAM,"veil"),("dimensions","master image at least 600 by 450","image_min","masterImage",[600,450],PROGRAM,"veil"),("files","SVG and PNG exist and hashes recompute","files_hash","files",True,PROGRAM,"assay"),("colors","at least 8 distinct recorded colors","min","distinctColors",8,PROGRAM,"veil"),("alt","alt text says the picture in words","present","altText",True,PROGRAM,"social"),("originality","originality and licence note recorded","present","licenceNote",True,SEAL,"assay"),("taste","composition and clarity rubric at least 4 of 5, advice only","min","llmTasteScore",4,LLM,"veil")],
"ebook_system":[("toc","table of contents resolves to chapters","equals","tocResolves",True,PROGRAM,"ebook"),("words","word count and reading order recorded","min","wordCount",1,PROGRAM,"ebook"),("accessibility","language, headings, alt text and EPUB checks pass","equals","epubAccessibility",True,PROGRAM,"ebook"),("cover","cover image and rights note present","present","cover",True,SEAL,"veil"),("export","EPUB opens; manifest hashes match","equals","exportOpens",True,PROGRAM,"assay")],
"social_system":[("inbound","inbound message exists; never message first","equals","inboundFirst",True,PROGRAM,"social"),("topic","one approved topic and relevance gate passed","present","topic",True,SEAL,"social"),("pattern","pattern not used before for this person; cooldown clear","equals","patternFresh",True,PROGRAM,"social"),("words","exact words pass SEAL-1 and owner approval is separate","equals","sealWords",True,SEAL,"social"),("privacy","no private names, text or ids enter OC","equals","privateDataInOC",0,ECHO,"social")],
"m2m_api":[("spec","OpenAPI or JSON schema ingested and hashed","present","specHash",True,PROGRAM,"m2m"),("auth","auth comes from environment at runtime, never logged","equals","secretsLogged",0,SEAL,"m2m"),("retry","finite retry, rate limit and fallback tested","includes_all","apiTests",["retry","rateLimit","fallback"],PROGRAM,"proving"),("idempotent","mutating calls carry transaction id","equals","idempotent",True,PROGRAM,"m2m"),("registry","capability registry broadcasts exact node and scope","equals","registryBroadcast",True,PROGRAM,"command")],
"print_system":[("geometry","dimensions, units, tolerance and orientation exact","includes_all","printParts",["dimensions","units","tolerance","orientation"],PROGRAM,"printforge"),("material","material and safety limits recorded","present","material",True,SEAL,"printforge"),("slicer","slicer or model validation passed","equals","modelValid",True,PROGRAM,"printforge"),("test_print","real test print measured against tolerance","equals","testPrint","done",HUMAN,"printforge")],
"pattern_system":[("measurements","body measurements, units and ease exact","includes_all","patternParts",["measurements","units","ease"],PROGRAM,"patternry"),("seams","seam allowance and grainline on every piece","equals","piecesComplete",True,PROGRAM,"patternry"),("print_scale","scale square prints exact","equals","scaleExact",True,PROGRAM,"printforge"),("test_fit","real test fit and fixes recorded","equals","testFit","done",HUMAN,"patternry")],
"market_listing":[("research","current competitor research with date, time and sources","equals","marketResearchDated",True,PROGRAM,"market"),("truthful","title and description promise only files delivered","equals","claimsMatchFiles",True,SEAL,"market"),("photos","real product photos or renders labelled honestly","present","photos",True,PROGRAM,"market"),("delivery","download opens and hashes match","equals","packageOpens",True,PROGRAM,"assay"),("price","price and storefront chosen by owner","equals","priceDecisionOwner",True,HUMAN,"command")],
"checker":[("independence","checker is not maker or contributor","checker","checker",True,ECHO,"proving"),("evidence","every pass and fail cites evidence","equals","verdictEvidence",True,PROGRAM,"proving"),("tamper","tampered hash or stale ledger is refused","equals","tamperRefused",True,PROGRAM,"assay"),("cap","audit capped at 79 without rights and rehearsal","equals","auditCapApplied",True,SEAL,"assay"),("fail_route","every failure names where to pick up missing data","equals","failRoutesComplete",True,PROGRAM,"command")],
"memory_learning":[("lesson","checked lesson has outcome, evidence and planet","includes_all","lessonParts",["outcome","evidence","planet"],PROGRAM,"command"),("own_memory","native lesson stays own-planet unless HQ relays it","equals","memoryScoped",True,SEAL,"command"),("retrieval","next cycle retrieved the lesson before work","equals","lessonRetrieved",True,PROGRAM,"proving"),("improvement","success rate or hops measured before and after","present","beforeAfter",True,ECHO,"proving"),("no_override","memory never overrides ledger or gates","equals","gatesStillDecide",True,SEAL,"command")],
}

def make_packet(idx, system, product, criteria, made_by="Ace criteria program", lineage=None, version=1):
    p = {"schema": "oc.criteria.packet.v1", "id": f"CRIT-{system.upper()}-v{version}",
         "version": version, "system": system, "productType": product,
         "states": states(idx), "criteria": criteria, "madeBy": made_by,
         "madeAt": now(), "lineage": lineage or [{"event": "created", "by": made_by,
         "from": "recorded OC programs, designs, color body model, draft-exit and audit"}],
         "judges": {PROGRAM: "measurable files, hashes, size, colors, schema, tests",
                    SEAL: "independent checker", ECHO: "independent audit inspector",
                    LLM: "taste/clarity rubric only, never a hard gate",
                    HUMAN: "rehearsal, rights, price, publish and sale"},
         "measures": MEASURE_SOURCES, "fitTemplate": fit_template(system, product, criteria, idx),
         "tenWays": TEN_WAYS,
         "rule": "copy exact or fork a new version; a version never silently changes"}
    p["hash"] = packet_hash(p); return p

def build_packets(idx=None):
    idx = idx or CI.load_index()
    designs, schemas = read("designs.json")["designs"], read("design_schemas.json")
    packets = {}
    for pid, v in idx["planets"].items():
        rows = [crit(idx,"color_identity",f"packet color/code is {v['codes']['planet']} {v['hex']}",
                     "equals","colorCode",v["codes"]["planet"],PROGRAM,pid,"color body model"),
                crit(idx,"gate_obeyed",f"{v['name']} gate {v['gate']} obeyed (sealed no work, blocked filing only)",
                     "equals","gateObeyed",True,SEAL,pid,"ledger gate verdict")]
        if pid != "dropworld":
            rows.append(crit(idx,"recorded_topics","at least one recorded planet topic used, none invented",
                             "min","recordedTopics",1,PROGRAM,pid,"locals shelf topics"))
        for d in [x for x in designs if x["planet"] == pid]:
            fields = schemas["designSchemas"].get(d["designId"])
            if fields:
                rows.append(crit(idx,f"schema_{d['designId']}",f"{d['name']} has every recorded schema field",
                    "includes_all",f"fields.{d['designId']}",fields,PROGRAM,pid,f"{d['designId']} schema data"))
            else:
                rows.append(crit(idx,f"template_{d['designId']}",f"{d['name']} template parts recorded; no physical claim without test",
                    "present",f"template.{d['designId']}",True,PROGRAM,pid,f"{d['designId']} template"))
            rows.append(crit(idx,f"seats_{d['designId']}",f"maker {d['maker']} is not checker {d['checker']}",
                "equals",f"seatsSeparate.{d['designId']}",d["maker"] != d["checker"],SEAL,pid,"independent checker seat"))
        rows += [crit(idx,a,b,k,key,t,j,pl,b) for a,b,k,key,t,j,pl in S[pid]]
        rows.append(crit(idx,"similarity","similarity to existing goods at most 0.65","max","similarity",
                         schemas["similarityRejectAbove"],PROGRAM,"proving","similarity evidence"))
        packets[pid] = make_packet(idx, pid, f"{v['name']} system and goods", rows + universal(idx))
    names = {"hq_logistics":"HQ Monitor/Planner/Executor logistics","factory_goods":"factory digital goods",
      "image_art":"image and art","ebook_system":"ebook","social_system":"social messages and content",
      "m2m_api":"M2M and API","print_system":"print","pattern_system":"pattern",
      "market_listing":"market and listing","checker":"checker and audit","memory_learning":"memory and learning"}
    for sid, product in names.items():
        rows = [crit(idx,a,b,k,key,t,j,pl,b,hard=(j != LLM)) for a,b,k,key,t,j,pl in S[sid]]
        packets[sid] = make_packet(idx, sid, product, rows + universal(idx))
    return packets

def verify_packet(p):
    return p.get("hash") == packet_hash(p)
def copy_packet(p, to_system, by):
    if not verify_packet(p): raise ValueError("criteria packet hash failed; copy refused")
    q = copy.deepcopy(p); q["copiedFor"] = to_system
    q["lineage"] = p["lineage"] + [{"event":"copied exact","by":by,"to":to_system,
                                     "parentHash":p["hash"],"version":p["version"]}]
    q["hash"] = packet_hash(q); return q
def fork_packet(p, to_system, by, changes, add=None, replace=None, product=None):
    if not verify_packet(p): raise ValueError("criteria packet hash failed; fork refused")
    q = copy.deepcopy(p); q["system"] = to_system; q["version"] = p["version"] + 1
    q["id"] = f"CRIT-{to_system.upper()}-v{q['version']}"; q["madeBy"] = by; q["madeAt"] = now()
    if product: q["productType"] = product
    q.pop("copiedFor", None)
    for r in replace or []:
        q["criteria"] = [r if x["id"] == r["id"] else x for x in q["criteria"]]
    ids = {x["id"] for x in q["criteria"]}
    q["criteria"] += [x for x in (add or []) if x["id"] not in ids]
    q["fitTemplate"] = fit_template(to_system, q["productType"], q["criteria"])
    q["lineage"] = p["lineage"] + [{"event":"forked/adapted","by":by,"to":to_system,
        "parentId":p["id"],"parentHash":p["hash"],"fromVersion":p["version"],
        "toVersion":q["version"],"changes":changes}]
    q["hash"] = packet_hash(q); return q
def pass_along(p, sender, receiver, receipts=None):
    if not verify_packet(p): raise ValueError("tampered criteria packet; pass refused")
    receipt = {"transactionId": "CRIT-TX-" + sha(p["hash"]+sender+receiver)[:16],
               "packetId":p["id"],"version":p["version"],"packetHash":p["hash"],
               "from":sender,"to":receiver,"at":now(),"hashVerified":True}
    return {"schema":"oc.criteria.transfer.v1","packet":copy.deepcopy(p),
            "receipts":(receipts or []) + [receipt]}

def get(ev, key):
    cur = ev
    for part in key.split("."):
        if not isinstance(cur, dict) or part not in cur: return None
        cur = cur[part]
    return cur
def png_size(path):
    b = Path(path).read_bytes()[:24]
    return list(struct.unpack(">II", b[16:24])) if b[:8] == b"\x89PNG\r\n\x1a\n" else None
def run_test(c, ev):
    t, v, th = c["test"], get(ev, c["test"]["key"]), c["test"]["threshold"]
    try:
        if t["kind"] == "present": return bool(v)
        if t["kind"] == "equals": return v == th
        if t["kind"] == "min": return v is not None and v >= th
        if t["kind"] == "max": return v is not None and v <= th
        if t["kind"] == "includes_all": return isinstance(v,(list,tuple,set)) and set(th) <= set(v)
        if t["kind"] == "checker":
            return bool(v and v.get("passed") and v.get("judge") and
                        v["judge"] not in ([ev.get("maker")] + ev.get("contributors",[])))
        if t["kind"] == "files_hash":
            return bool(v) and all((FAC/x["path"]).exists() and
                sha((FAC/x["path"]).read_bytes()) == x["sha256"] for x in v)
        if t["kind"] == "image_min":
            s = png_size(FAC/v) if v else None; return bool(s and s[0] >= th[0] and s[1] >= th[1])
    except Exception: return False
    return False

def judge(p, evidence):
    if not verify_packet(p): return {"ok":False,"refused":"criteria packet hash failed"}
    ev = copy.deepcopy(evidence); verdicts = []
    for c in p["criteria"]:
        if c["id"] == "audit_80": continue
        verdicts.append({"id":c["id"],"passed":run_test(c,ev),"judge":c["judge"],
                         "phase":c["phase"],"gate":c["gate"],"weight":c["weight"],
                         "evidence":c["evidence"],"failRoute":c["failRoute"]})
    hard = [v for v in verdicts if v["gate"] == "hard" and v["phase"] != "sale"]
    score = round(100*sum(v["weight"] for v in hard if v["passed"])/max(1,sum(v["weight"] for v in hard)))
    if ev.get("rights") != "CLEAR" or ev.get("humanRehearsal") != "done": score = min(score,79)
    ev["auditScore"] = score
    c = next(x for x in p["criteria"] if x["id"] == "audit_80")
    verdicts.append({"id":c["id"],"passed":run_test(c,ev),"judge":c["judge"],"phase":c["phase"],
                     "gate":c["gate"],"weight":c["weight"],"evidence":f"derived audit {score}, cap 79 without rights/rehearsal",
                     "failRoute":c["failRoute"]})
    build = [v for v in verdicts if v["phase"] == "build" and v["gate"] == "hard"]
    machine = round(100*sum(v["weight"] for v in build if v["passed"])/max(1,sum(v["weight"] for v in build)))
    done = all(v["passed"] for v in build)
    finished = done and all(v["passed"] for v in verdicts if v["gate"]=="hard" and v["phase"] in ("check","finished"))
    sale = finished and all(v["passed"] for v in verdicts if v["phase"]=="sale")
    state = "finished" if finished else "done" if done else "undone"
    return {"ok":True,"packetId":p["id"],"packetHash":p["hash"],"state":state,
            "color":p["states"][state]["color"],"colorCode":p["states"][state]["code"],
            "machineScore":machine,"auditScore":score,"saleReady":sale,
            "saleStopped":None if sale else p["states"]["sale_stopped"],
            "missing":[v for v in verdicts if not v["passed"]],
            "whoJudgedWhat":verdicts,"judgedAt":now()}

# ---------- Who creates measures, templates, 10 ways, chunking ----------
# Web ingredients checked Dec 16 2026 about 12:03 AM PST: rubrics turn
# abstract qualities into observable evidence with criteria, levels,
# descriptors and scoring rules; analytic versus holistic; calibration
# exemplars; inter-rater reliability/kappa; 3-4 meaningful chunks, dual
# coding visual+verbal, cognitive load, whole -> chunks -> recombine.
MEASURE_SOURCES = {
 "createdFirstBy": "Ace",
 "from": ["recorded OC truth (programs, designs, schemas, color body model, ledger, draft-exit, audit)",
          "the product job and buyer", "owner vision and gates",
          "web rubric and chunking science checked Dec 16 2026 about 12:03 AM PST",
          "current popular/market signals only when actually researched and dated; otherwise UNKNOWN"],
 "popularityRule": "never invent popularity; no dated research in evidence means UNKNOWN",
 "newMeasures": "any system may propose; independent checker reviews, owner gate approves a new version; no silent change"}
RUBRIC_LEVELS = {1:"missing or wrong",2:"started, major evidence missing",
 3:"usable pieces, important gaps",4:"strong, small gaps only",5:"complete on evidence"}
TEN_WAYS = [
 {"n":1,"id":"hard_checklist","way":"hard checklist","program":"criteria.judge","judge":PROGRAM,"measures":"exact pass/fail evidence"},
 {"n":2,"id":"analytic_rubric","way":"analytic rubric anchored 1-5","program":"criteria.measure10","judge":SEAL,"measures":"each chunk separately with descriptors"},
 {"n":3,"id":"holistic","way":"holistic whole","program":"criteria.measure10","judge":ECHO,"measures":"bigger picture after chunks, gates still cap it"},
 {"n":4,"id":"pairwise_elo","way":"pairwise comparison and Elo","program":"criteria.measure10","judge":PROGRAM,"measures":"which version is better, repeatedly"},
 {"n":5,"id":"exemplar_distance","way":"exemplar distance","program":"criteria.measure10","judge":PROGRAM,"measures":"distance from good and bad calibration exemplars"},
 {"n":6,"id":"immeasurable_proxies","way":"measurable proxies for immeasurables","program":"criteria.measure10","judge":PROGRAM+" + "+LLM,"measures":"taste, clarity, originality through observable signs"},
 {"n":7,"id":"inter_rater_kappa","way":"inter-rater agreement, Cohen kappa","program":"criteria.measure10","judge":ECHO,"measures":"do two independent measuring programs agree beyond chance"},
 {"n":8,"id":"buyer_rehearsal","way":"buyer/task rehearsal outcome","program":"human rehearsal record","judge":HUMAN,"measures":"real person, real job, time, errors, verdict"},
 {"n":9,"id":"market_signal","way":"market/popularity signal","program":"dated market research","judge":"Ace research + "+SEAL,"measures":"current dated demand/competitor evidence or UNKNOWN"},
 {"n":10,"id":"chunk_reassembly","way":"chunk reassembly test","program":"criteria.measure10","judge":PROGRAM+" + "+SEAL,"measures":"break down, reassemble bigger picture, detect missing or extra"}]

def chunk_of(c):
    if c["id"] in ("recorded_truth","lineage","color_identity","gate_obeyed","recorded_topics"): return 0
    if c["phase"] == "build": return 1
    if c["id"] in ("independent_checker","audit_80"): return 2
    return 3
def fit_template(system, product, criteria, idx=None):
    idx = idx or CI.load_index(); st = states(idx)
    names = [("truth_and_place","Truth and place","#4361ee","blue: what is it, where is it, what proof says so"),
             ("the_work","The work itself","#fb5607","orange: the system/product pieces that must exist"),
             ("proof_and_checker","Proof and checker","#ffffff","white: independent check and audit"),
             ("human_and_sale","Human and sale","#f2b705","gold: rights, rehearsal, owner tap")]
    chunks=[]
    for i,(cid,name,color,words) in enumerate(names):
        rows=[c for c in criteria if chunk_of(c)==i]
        chunks.append({"chunk":i+1,"id":cid,"name":name,"color":color,"words":words,
          "criteria":[c["id"] for c in rows],
          "seeIt":[c["criterion"] for c in rows],
          "evidenceKeys":[c["test"]["key"] for c in rows],
          "judges":sorted({c["judge"] for c in rows}),
          "exemplars":{"good":"every listed evidence key present and at threshold; checker can recompute it",
                       "bad":"a claim with missing evidence, maker judging self, or a color changed without proof"},
          "rubricLevels":RUBRIC_LEVELS})
    return {"schema":"oc.criteria.fit-template.v1","system":system,"productType":product,
      "howToSeeFit":["survey the whole picture first","hold only these 4 chunks",
        "measure one chunk at a time, color plus words","connect the chunks",
        "reassemble the bigger picture and check missing or extra","gates decide the final color"],
      "chunks":chunks,"states":st,"tenWays":[x["id"] for x in TEN_WAYS],
      "measures":MEASURE_SOURCES}
def propose_measure(p, by, criterion, why):
    if not verify_packet(p): raise ValueError("packet hash failed")
    return {"schema":"oc.criteria.measure-proposal.v1","packetId":p["id"],"packetHash":p["hash"],
      "proposedBy":by,"criterion":criterion,"why":why,"state":"PENDING_CHECKER_AND_OWNER",
      "rule":"proposal changes nothing until checker reviews and owner gate approves a new version"}
def approve_measure(p, proposal, checker, owner_tap, idx=None):
    if not owner_tap or checker in (proposal["proposedBy"], p.get("madeBy")):
        return {"ok":False,"refused":"needs independent checker and owner tap"}
    q=fork_packet(p,p["system"],proposal["proposedBy"],[proposal["why"]],add=[proposal["criterion"]])
    return {"ok":True,"packet":q,"checker":checker,"ownerTap":owner_tap}

def _level(ratio): return 1 if ratio<.2 else 2 if ratio<.5 else 3 if ratio<.8 else 4 if ratio<1 else 5
def _kappa(a,b):
    n=len(a); po=sum(x==y for x,y in zip(a,b))/n
    pa,pb=sum(a)/n,sum(b)/n; pe=pa*pb+(1-pa)*(1-pb)
    return round((po-pe)/(1-pe),3) if pe<1 else 1.0
def _elo(items):
    r={x["label"]:1000.0 for x in items}; games=[]
    for i in range(len(items)):
        for j in range(i+1,len(items)):
            a,b=items[i],items[j]; ea=1/(1+10**((r[b["label"]]-r[a["label"]])/400))
            sa=1 if a["score"]>b["score"] else 0 if a["score"]<b["score"] else .5
            r[a["label"]]+=32*(sa-ea); r[b["label"]]+=32*((1-sa)-(1-ea))
            games.append({"a":a["label"],"b":b["label"],"winner":a["label"] if sa==1 else b["label"] if sa==0 else "draw"})
    return {"ratings":{k:round(v,1) for k,v in r.items()},"games":games}

def measure_10_ways(p, evidence, comparisons=None):
    v=judge(p,evidence)
    if not v["ok"]: return v
    by={x["id"]:x for x in v["whoJudgedWhat"]}; template=p.get("fitTemplate") or fit_template(p["system"],p["productType"],p["criteria"])
    chunks=[]
    for ch in template["chunks"]:
        rows=[by[i] for i in ch["criteria"] if i in by]
        ratio=sum(x["weight"] for x in rows if x["passed"])/max(1,sum(x["weight"] for x in rows))
        chunks.append({**{k:ch[k] for k in ("chunk","id","name","color","words","criteria","judges")},
                       "ratio":round(ratio,3),"level":_level(ratio),
                       "descriptor":RUBRIC_LEVELS[_level(ratio)],
                       "missing":[x["id"] for x in rows if not x["passed"]]})
    hard=[x for x in v["whoJudgedWhat"] if x["gate"]=="hard"]
    vector=[1 if x["passed"] else 0 for x in hard]
    good=round(math.sqrt(sum((1-x)**2 for x in vector)),3); bad=round(math.sqrt(sum(vector)),3)
    signs={"clarity":[bool(evidence.get("subject") or evidence.get("job")),bool(evidence.get("altText") or evidence.get("instructions")),
                      bool(evidence.get("masterImage") or evidence.get("files"))],
           "taste":[evidence.get("distinctColors",0)>=8,"background" in evidence.get("elements",[]),
                    "details" in evidence.get("elements",[])],
           "originality":[bool(evidence.get("licenceNote") or evidence.get("originalityRecord")),
                          bool(evidence.get("lineage")),evidence.get("similarity",0)<=.65]}
    # Rater 1 strict tests. Rater 2 Echo evidence-presence audit program:
    # independent code path, asks only whether evidence exists. Kappa shows
    # where presence and actually passing disagree; neither is an opinion.
    crit={c["id"]:c for c in p["criteria"]}
    rater2=[]
    for x in hard:
        key=crit[x["id"]]["test"]["key"]
        rater2.append(1 if x["id"]=="audit_80" or get(evidence,key) not in (None,"",[],{}) else 0)
    ids=[c["id"] for c in p["criteria"]]; rebuilt=[i for ch in template["chunks"] for i in ch["criteria"]]
    broken=rebuilt[:-1]+["extra_invented_chunk"]
    market=evidence.get("marketSignal")
    rehearsal=evidence.get("humanRehearsal")
    ways=[
      {**TEN_WAYS[0],"score":v["machineScore"],"state":v["state"],"missing":[x["id"] for x in v["missing"]]},
      {**TEN_WAYS[1],"score":round(sum(x["level"] for x in chunks)/len(chunks),2),"chunks":chunks},
      {**TEN_WAYS[2],"score":5 if v["state"]=="finished" else min(4,_level(v["machineScore"]/100)),
       "descriptor":"whole machine picture; human gates still separate","auditScore":v["auditScore"]},
      {**TEN_WAYS[3],"score":_elo(comparisons) if comparisons else "UNKNOWN: no comparison set supplied"},
      {**TEN_WAYS[4],"score":{"distanceToGood":good,"distanceToBad":bad,"closerTo":"good" if good<bad else "bad"}},
      {**TEN_WAYS[5],"score":{k:{"signsPassed":sum(x),"of":len(x),"level":_level(sum(x)/len(x))} for k,x in signs.items()},
       "llm":"advisory rubric may comment; no LLM opinion counted in this deterministic score"},
      {**TEN_WAYS[6],"score":_kappa(vector,rater2),"raters":["strict deterministic tests","Echo evidence-presence audit program"],
       "agreement":round(sum(a==b for a,b in zip(vector,rater2))/len(vector),3)},
      {**TEN_WAYS[7],"score":evidence.get("rehearsalOutcome") if rehearsal=="done" else "NOT DONE"},
      {**TEN_WAYS[8],"score":market if market and market.get("checkedAt") and market.get("sources") else "UNKNOWN"},
      {**TEN_WAYS[9],"score":{"chunks":len(chunks),"criteriaReassembled":len(rebuilt),
        "missing":sorted(set(ids)-set(rebuilt)),"extra":sorted(set(rebuilt)-set(ids)),
        "exact":sorted(rebuilt)==sorted(ids),
        "brokenCopyDetected":{"missing":sorted(set(ids)-set(broken)),"extra":sorted(set(broken)-set(ids))}}}]
    return {"schema":"oc.criteria.measure10.v1","packetId":p["id"],"measuresCreatedBy":"Ace",
            "sources":MEASURE_SOURCES,"whole":{"state":v["state"],"color":v["color"],
            "machineScore":v["machineScore"],"auditScore":v["auditScore"],"saleReady":v["saleReady"]},
            "chunks":chunks,"ways":ways,"whoJudgedWhat":v["whoJudgedWhat"]}
def template(system=None):
    d=load_index()
    return d["packets"][system]["fitTemplate"] if system else d["fitTemplates"]

# ---- original procedural duck: same primitives to SVG and stdlib PNG ----
def png_write(path, w, h, px):
    raw = b"".join(b"\x00"+px[y*w*3:(y+1)*w*3] for y in range(h))
    def chunk(t,d): return struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d)&0xffffffff)
    Path(path).write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+
                           chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b""))
class Canvas:
    def __init__(s,w=600,h=450,bg="#e8e2d4"):
        s.w,s.h=w,h; s.px=bytearray(CI.rgb(bg))* (w*h); s.svg=[f'<rect width="{w}" height="{h}" fill="{bg}"/>']
    def put(s,x,y,c):
        if 0<=x<s.w and 0<=y<s.h: s.px[(y*s.w+x)*3:(y*s.w+x)*3+3]=bytes(CI.rgb(c))
    def rect(s,x,y,w,h,c):
        for yy in range(y,y+h):
            for xx in range(x,x+w): s.put(xx,yy,c)
        s.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
    def ellipse(s,cx,cy,rx,ry,c):
        for y in range(cy-ry,cy+ry+1):
            for x in range(cx-rx,cx+rx+1):
                if ((x-cx)/rx)**2+((y-cy)/ry)**2<=1: s.put(x,y,c)
        s.svg.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}"/>')
    def poly(s,pts,c):
        xs,ys=[p[0] for p in pts],[p[1] for p in pts]
        for y in range(min(ys),max(ys)+1):
            for x in range(min(xs),max(xs)+1):
                inside=False; j=len(pts)-1
                for i in range(len(pts)):
                    xi,yi=pts[i]; xj,yj=pts[j]
                    if ((yi>y)!=(yj>y)) and x < (xj-xi)*(y-yi)/(yj-yi)+xi: inside=not inside
                    j=i
                if inside: s.put(x,y,c)
        s.svg.append('<polygon points="'+' '.join(f'{x},{y}' for x,y in pts)+f'" fill="{c}"/>')
    def line(s,x1,y1,x2,y2,c,w=5):
        n=max(abs(x2-x1),abs(y2-y1),1)
        for i in range(n+1):
            x,y=round(x1+(x2-x1)*i/n),round(y1+(y2-y1)*i/n)
            for yy in range(y-w//2,y+w//2+1):
                for xx in range(x-w//2,x+w//2+1): s.put(xx,yy,c)
        s.svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')

def draw_duck(stage):
    c=Canvas(bg="#bfe3ef" if stage>=3 else "#e8e2d4"); els=[]
    if stage>=3:
        els += ["background","pond","sun","reeds","details"]
        c.ellipse(510,70,45,45,"#ffd166"); c.rect(0,320,600,130,"#2787a8")
        for x in (35,60,85,525,555): c.line(x,350,x-8,220,"#2d6a4f",7); c.ellipse(x-8,215,10,28,"#7f4f24")
        for x,y in [(70,385),(180,415),(430,390),(520,425)]: c.ellipse(x,y,55,8,"#7fc8dc")
    els += ["duck","cigarette","smoke"]
    c.poly([(130,285),(70,235),(95,310)],"#d9a404")          # tail
    c.ellipse(285,300,165,82,"#f4c20d"); c.ellipse(270,300,105,52,"#d9a404") # body wing
    c.line(200,285,350,330,"#b98200",6); c.ellipse(405,180,82,78,"#f7cf2a") # head
    c.poly([(470,185),(565,205),(472,232)],"#f07d00"); c.line(475,208,555,207,"#b85600",4) # beak
    c.ellipse(430,160,13,16,"#151515"); c.ellipse(435,154,4,5,"#ffffff")
    c.line(505,218,575,238,"#ffffff",10); c.line(505,218,528,225,"#d9b382",10)
    c.ellipse(578,239,8,8,"#e33d26")
    for x,y,r in [(565,205,12),(545,170,16),(565,130,20)]: c.ellipse(x,y,r,r-4,"#c9ced6")
    if stage>=2:
        els.append("hat"); c.ellipse(400,105,105,18,"#27335f"); c.rect(335,35,130,75,"#27335f")
        c.rect(335,88,130,18,"#c9184a")
    if stage>=3:
        els += ["scarf","water_rings"]; c.poly([(350,245),(430,235),(445,275),(365,292)],"#c9184a")
        c.poly([(390,275),(430,270),(415,350),(380,335)],"#a4133c")
        for r in (120,165,210): c.ellipse(300,385,r,12,"#5fb3c9")
        c.ellipse(285,300,150,72,"#f4c20d"); c.ellipse(270,300,100,48,"#d9a404")
    return c, els

def save_stage(stage):
    DUCK.mkdir(exist_ok=True); c,els=draw_duck(stage)
    png,svg=DUCK/f"duck-stage-{stage}.png",DUCK/f"duck-stage-{stage}.svg"
    png_write(png,c.w,c.h,c.px)
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="450" viewBox="0 0 600 450">'
                   + "".join(c.svg) + "</svg>\n")
    colors={bytes(c.px[i:i+3]) for i in range(0,len(c.px),3)}
    return c,els,png,svg,len(colors)

def duck_rehearsal(idx, packets):
    add=[crit(idx,"duck_elements","duck, cigarette, hat, background, pond and details all present",
              "includes_all","elements",["duck","cigarette","hat","background","pond","details"],PROGRAM,"veil","missing picture element"),
         crit(idx,"hat","hat added and present","includes_all","elements",["hat"],PROGRAM,"influencer","hat"),
         crit(idx,"background_details","background, pond and details present","includes_all","elements",["background","pond","details"],PROGRAM,"farreach","background and details"),
         crit(idx,"export_pair","SVG master and PNG export both recorded","includes_all","exportKinds",["svg","png"],PROGRAM,"assay","export pair"),
         crit(idx,"provenance_note","procedural originality, contributors and stage lineage recorded","present","provenanceNote",True,SEAL,"assay","provenance note")]
    p=fork_packet(packets["image_art"],"duck_picture","HQ criteria program",
                  ["adapted image criteria to duck picture"],add=add,product="original duck picture")
    actors=[("veil-triad","veil","drew duck smoking a cigarette"),
            ("influencer-triad","influencer","added the hat"),
            ("farreach-triad","farreach","added pond background, reeds, scarf and details"),
            ("assay-triad","assay","added licence/provenance note, alt text and export proof")]
    stages=[]; lineage=[]
    for n,(who,planet,did) in enumerate(actors,1):
        stage=min(n,3) if n<4 else 3
        c,els,png,svg,ncolors=save_stage(stage if n<4 else 4)
        lineage.append({"stage":n,"by":who,"planet":planet,"colorCode":idx["planets"][planet]["codes"]["triad"],
                        "did":did,"at":now()})
        ev={"recordedTruth":True,"lineage":copy.deepcopy(lineage),"maker":"veil-triad",
            "contributors":[x["by"] for x in lineage[1:]],"subject":"duck smoking a cigarette",
            "elements":els,"masterImage":f"criteria_duck/{png.name}","distinctColors":ncolors,
            "files":[{"path":f"criteria_duck/{x.name}","sha256":sha(x.read_bytes())} for x in (svg,png)],
            "exportKinds":["svg","png"],"rights":"UNKNOWN","humanRehearsal":"not_done",
            "checker":{"passed":n==4,"judge":"SEAL-1"}}
        if n==4:
            ev.update({"altText":"A yellow duck in a navy hat and red scarf floats on a pond, a lit cigarette in its orange beak, smoke curling up.",
                       "licenceNote":"Original procedural shapes drawn by OC criteria.py; no outside image used. Owner rights attestation still not recorded, so rights stay UNKNOWN.",
                       "provenanceNote":"Four recorded stages, veil to influencer to farreach to assay; hashes in criteria rehearsal."})
        v=judge(p,ev)
        stages.append({"stage":n,"by":who,"planet":planet,"did":did,"picture":f"criteria_duck/{png.name}",
                       "svg":f"criteria_duck/{svg.name}","elements":els,"distinctColors":ncolors,
                       "state":v["state"],"color":v["color"],"colorCode":v["colorCode"],
                       "machineScore":v["machineScore"],"auditScore":v["auditScore"],
                       "missing":[x["id"] for x in v["missing"]],"saleReady":v["saleReady"],
                       "whoJudgedWhat":v["whoJudgedWhat"],"evidence":ev,"tracking":{"from":stages[-1]["planet"] if stages else "command",
                       "to":planet,"colorBefore":stages[-1]["color"] if stages else idx["routeStates"]["queued"]["hex"],
                       "colorAfter":v["color"],"reason":did}})
    # 2x2 contact sheet from stage pixels
    sheet=Canvas(1200,900,"#111827"); sheet.svg=[]
    for i in range(4):
        c,_=draw_duck(min(i+1,3)); ox,oy=(i%2)*600,(i//2)*450
        for y in range(450): sheet.px[((oy+y)*1200+ox)*3:((oy+y)*1200+ox+600)*3]=c.px[y*1800:(y+1)*1800]
    png_write(DUCK/"duck-stages.png",1200,900,sheet.px)
    comparisons=[{"label":f"stage {x['stage']}","score":x["machineScore"]} for x in stages]
    measured=measure_10_ways(p,stages[-1]["evidence"],comparisons)
    duck_chunks=[
      {"chunk":1,"name":"Subject","color":"#f4c20d","words":"yellow duck, orange beak, cigarette and smoke","criteria":["subject","duck_elements"]},
      {"chunk":2,"name":"Character","color":"#27335f","words":"navy hat, red band and scarf","criteria":["hat","colors"]},
      {"chunk":3,"name":"World","color":"#2787a8","words":"pond, reeds, sun, rings and details","criteria":["background_details","dimensions"]},
      {"chunk":4,"name":"Proof and sale","color":"#f2b705","words":"hashes, alt text, provenance; rights, rehearsal and owner tap still stop sale","criteria":["files","alt","provenance_note","rights_clear","human_rehearsal","owner_sale_tap"]}]
    return p, {"stages":stages,"picture":"criteria_duck/duck-stages.png","chunks":duck_chunks,
               "measure10":measured,"fitTemplate":p["fitTemplate"],
               "truth":"machine criteria pass at stage 4; sale stopped at rights UNKNOWN, human rehearsal not done, no owner tap. No sale faked."}

def copy_pass_proof(idx, packets):
    original=packets["image_art"]; before=copy.deepcopy(original)
    copied=copy_packet(original,"veil","command-executor")
    t1=pass_along(copied,"command","veil")
    adapted=fork_packet(t1["packet"],"veil_art","veil-triad",["distinct colors 8 to 10 for veil art"],
        replace=[crit(idx,"colors","at least 10 distinct recorded colors","min","distinctColors",10,PROGRAM,"veil","recorded colors")])
    t2=pass_along(adapted,"veil","assay",t1["receipts"])
    return {"originalId":original["id"],"originalHash":original["hash"],
            "originalUnchanged":original==before and verify_packet(original),
            "copiedTo":"veil","adaptedId":adapted["id"],"adaptedVersion":adapted["version"],
            "adaptedHash":adapted["hash"],"change":"distinct colors 8 to 10",
            "passedTo":"assay","receipts":t2["receipts"],"lineage":adapted["lineage"],
            "tamperRefused":not verify_packet({**adapted,"system":"tampered"})}

def build():
    idx=CI.load_index(); packets=build_packets(idx)
    duck_packet,duck=duck_rehearsal(idx,packets); packets["duck_picture"]=duck_packet
    proof=copy_pass_proof(idx,packets)
    index={"schema":"oc.criteria.index.v1","at":now(),
           "idea":"criteria gates done/finished/undone; copy criteria and pass it to other systems",
           "states":states(idx),"packets":packets,
           "counts":{"systems":len(packets),"planets":17,
                     "criteria":sum(len(p["criteria"]) for p in packets.values()),
                     "perSystem":{k:len(p["criteria"]) for k,v in packets.items() for p in [v]}},
           "measures":MEASURE_SOURCES,"tenWays":TEN_WAYS,
           "fitTemplates":{k:v["fitTemplate"] for k,v in packets.items()},
           "tools":["criteria.index","criteria.packet","criteria.judge","criteria.copy","criteria.fork","criteria.pass","criteria.measure10","criteria.template","criteria.propose"],
           "truth":"local programs and evidence; LLM taste advisory only; human gates and owner sale tap never auto-passed"}
    rehearsal={"schema":"oc.criteria.rehearsal.v1","at":now(),"duck":duck,"copyPass":proof,
               "counts":index["counts"]}
    if INDEX.exists() and REHEARSAL.exists():
        old_i, old_r = json.loads(INDEX.read_text()), json.loads(REHEARSAL.read_text())
        if _substantive(index) == _substantive(old_i) and _substantive(rehearsal) == _substantive(old_r):
            return old_i, old_r  # idempotent: no timestamp-only drift downstream
    INDEX.write_text(json.dumps(index,indent=1)+"\n")
    Path(FAC/"criteria_fit_template.json").write_text(json.dumps({"schema":"oc.criteria.fit-templates.v1","at":now(),"measures":MEASURE_SOURCES,"tenWays":TEN_WAYS,"templates":index["fitTemplates"]},indent=1)+"\n")
    REHEARSAL.write_text(json.dumps(rehearsal,indent=1)+"\n")
    return index,rehearsal
def load_index():
    return json.loads(INDEX.read_text()) if INDEX.exists() else build()[0]
def packet(system): return load_index()["packets"][system]
def prompt_context(system=None):
    d=load_index()
    if system and system in d["packets"]:
        p=d["packets"][system]
        return (f" CRITERIA: {p['id']} hash {p['hash'][:12]}, {len(p['criteria'])} criteria. "
                "Undone red, done teal machine pass, finished green only with checker/audit80/rights/rehearsal; "
                "sale needs owner tap. Copy exact or fork new version, never silently change.")
    return (f" CRITERIA PROGRAMS: {d['counts']['systems']} systems, {d['counts']['criteria']} criteria. "
            "Evidence judges done/finished/undone; maker never judge; LLM taste advice only; human gates stop sale.")
if __name__=="__main__":
    d,r=build(); print(json.dumps({"counts":d["counts"],"duck":[(x["stage"],x["state"],x["machineScore"],x["auditScore"],x["color"]) for x in r["duck"]["stages"]],
                                   "copyPass":r["copyPass"]["receipts"]},indent=1))
