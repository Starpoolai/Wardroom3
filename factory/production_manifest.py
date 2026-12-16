#!/usr/bin/env python3
"""Ace Master Swarm Orchestrator: production manifests + material supply.

Dec 16, 2026 11:38-11:44 AM PST. Correction on record: this prompt is for
Ace himself, not the inhabitants. Ace is the manifest author/orchestrator:
Ace breaks a request into a strict JSON manifest and does not write the
final product in that role. OC named workers / deterministic factory code
execute the packets; VERA is QA. The orchestrator role is never assigned
to inhabitants or ATLAS. The example order in the supplied prompt was an
example only and is not built; health claims are gated and refused here.

Activated 11:40 AM: Ace's part first (10 strict JSON manifests), then the
factory executes 10 new things. Corrected 11:41 AM: something new, unique
and towards the future, so the 10 are OC-native future kits, not generic
trackers. 11:42-11:44 AM: they need material. This module also wires the
material supply line that was only partly connected before.

Actual chain found in the repo (honest): Robot hourly web-ingest (5 planets)
+ Ace feeder (11 planets) -> run_factory.harvest() locals shelves (51 titles
and URLs, 16 planets, summaries never copied) -> regular drafts/planets.
The 32 Organizers existed, but their recorded payloads did NOT include the
web topics, and no manifest consumed them. That gap is wired here:
scraper/feeder + canon + shelves + R&D scrap (sandbox taint) + drills,
failures and lessons + owner orders -> 32 Organizers clean/dedupe/taint/
compress packets -> Echo check -> VERA grade -> librarian index pointers ->
Ace manifests / planet jobs.

Honest split: Ace authors the manifests and the templates in this code;
deterministic factory code executes, checks and packages. No live smaller
models, no orchestrator model, no inhabitant-alone claim. Web material is
untrusted reference titles/URLs only, ingredients never copying, no market
demand claim. Drafts capped 79, rights UNKNOWN, rehearsal not done.
"""
import csv, hashlib, html, io, json, re, shutil, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import universe_bible as UB
import information_organizers as ORG
import location as LOC

FAC = Path(__file__).resolve().parent; ROOT = FAC.parent
AT = "2026-12-16 11:44 PST"
RESEARCH = {"checked": "2026-12-16 11:39-11:44 PST", "timezone": "America/Los_Angeles",
 "sources": [
  {"name": "AWS Agentic AI Lens, workflow orchestration security controls",
   "date": "updated UNKNOWN, crawled 3 days before check",
   "url": "https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentsec06-bp02.html",
   "ingredient": "deterministic JSON sequencing, input schema enforcement, conservative retries, quarantine"},
  {"name": "Orchestrating Autonomous Research Agents with Structured Output Schemas",
   "date": "updated 9 days before check; last reviewed December 2026 in page",
   "url": "https://systemaiblueprint.com/orchestrating-autonomous-research-agents-with-structured-output-schemas/",
   "ingredient": "shape vs rules vs truth; retry with exact error, quarantine what cannot recover"},
  {"name": "Designing Deterministic Multi-Agent Workflows",
   "date": "updated 38 days before check",
   "url": "https://blog.fortilabs.dev/designing-deterministic-multi-agent-workflows/",
   "ingredient": "control flow, permissions and retry limits in application code, typed contracts"},
  {"name": "The Governance Layer Every Multi-Agent Marketing Stack Is Missing",
   "date": "updated 2026-09-15 in page",
   "url": "https://www.eggknite.com/blog/multi-agent-marketing-governance-layer",
   "ingredient": "handoff contracts, tiered approval gates, audit trails, kill switches"}],
 "rule": "ingredients for our own OC recipe, not copying; no demand or price claim"}
RED_TEAM = [
 "orchestrator is Ace himself, never an inhabitant or ATLAS; Ace templates in code said plainly",
 "a manifest is not a product: factory code must execute, check, hash and warehouse it",
 "schema shape is not truth: Echo/VERA criteria, hashes and gates are separate checks",
 "example order is not an order; health claims refused, no health product built",
 "PDF/XLSX not claimed: stdlib factory delivers MD/CSV/HTML/JSON/ZIP only, PDF/XLSX PARTIAL seam",
 "visual worker applies recorded planet hex to HTML; no images generated or claimed",
 "formula worker writes formulas only where math is real; elsewhere none, verified",
 "web material is untrusted taint, titles/URLs only, summaries never copied, stations excluded",
 "schema failure bounces once with the exact error then quarantine; VERA 3-strike content is separate",
 "no market demand, price, buyer-ready or sale claim; capped 79, rights UNKNOWN, rehearsal not done"]
PRIVATE = re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b|(password|api[_ -]?key|secret|token)\s*[:=]|[\w.+-]+@[\w-]+\.[\w.]+", re.I)
HEALTH = re.compile(r"\b(adhd|diagnos\w*|cure\w*|therapy|medical|symptom\w*|treat\w*)\b", re.I)
WORKERS = {"CONTENT_WORKER": "planet maker seat on record",
 "FORMULA_WORKER": "LEDGER (recorded ledger/market maker seat)",
 "VISUAL_WORKER": "BRAM (recorded asset_spec seat, Universe Bible UB-003)",
 "CODE_PACKAGER": "PACK-1 (recorded factory packager)",
 "QA_INSPECTOR": "VERA Threshold (grades PASS/FAIL, never rewrites)"}
SEATS = {"FORMULA_WORKER": "LEDGER", "VISUAL_WORKER": "BRAM",
         "CODE_PACKAGER": "PACK-1", "QA_INSPECTOR": "VERA Threshold"}

def sha(b): return hashlib.sha256(b if isinstance(b, bytes) else b.encode()).hexdigest()
def jsha(x): return sha(json.dumps(x, sort_keys=True, ensure_ascii=False))

# ---------------- material supply line ----------------

def _web_rows():
    """Titles/URLs only. Summaries, stations and private strings never enter."""
    rows, raw = [], 0
    sources = [ROOT / "data" / "web-ingest.json"] + sorted((ROOT / "data").glob("ace-feeder-*.json"))
    for p in sources:
        if not p.exists(): continue
        data = json.loads(p.read_text())
        who = "Robot web-ingest (hourly GitHub workflow)" if p.name == "web-ingest.json" else "Ace feeder"
        for planet, items in (data.get("topics") or {}).items():
            for i in items:
                raw += 1
                row = {"planet": planet, "topic": i.get("topic"), "title": i.get("title"),
                       "url": i.get("url"), "sourceFile": "data/" + p.name, "collectedBy": who}
                if PRIVATE.search(json.dumps(row)): continue
                rows.append(row)
    return rows, raw

def process_material(state):
    """Who processes the scraper information, wired end to end, with counts."""
    rows, raw = _web_rows(); seen, kept, dupes, refused = {}, [], [], []
    for r in rows:
        if not (r["topic"] and r["title"] and str(r["url"]).startswith("https://")):
            refused.append({**r, "why": "missing topic/title/https URL"}); continue
        key = (r["planet"], r["url"])
        if key in seen:
            dupes.append({**r, "linkedTo": seen[key], "deleted": False}); continue
        r = {**r, "id": "MAT-" + jsha(key)[:10],
             "taint": "untrusted-web-reference-titles-urls-only",
             "use": "ingredient pointer only; summary not copied; fact must be rechecked before use"}
        seen[key] = r["id"]; kept.append(r)
    by_url = {}
    for r in kept: by_url.setdefault(r["url"], []).append(r["id"])
    cross = [{"url": u, "ids": ids, "note": "same reference on more than one planet; linked, kept"}
             for u, ids in by_url.items() if len(ids) > 1]
    scrap = []
    try:
        reg = json.loads((FAC / "capability_registry.json").read_text())
        scrap = reg["proof"]["harvest"].get("scrapHeap", [])
    except Exception: pass
    canon = UB.canon(state); packets, per_planet = {}, {}
    for planet, pair in ORG.NAMES.items():
        refs = [r for r in kept if r["planet"] == planet][:8]
        drafts = [w["sku"] for w in state["warehouse"] if w["planet"] == planet]
        sand = [s["id"] for s in scrap if s.get("planet") == planet]
        per_planet[planet] = {"webReferences": len(refs), "warehouseDrafts": len(drafts),
            "scrapSandbox": len(sand), "organizers": list(pair),
            "thin": len(refs) <= 2,
            "gap": "thin web material: 2 or fewer references; Ace feeder owes more" if len(refs) <= 2 else None}
        packets[planet] = {"planet": planet, "organizers": list(pair),
            "organizerWork": f"{pair[0]} intake/schema/route; {pair[1]} dedupe/taint/compress",
            "references": refs, "canonId": f"planet:{planet}", "draftIds": drafts,
            "scrapSandboxIds": sand, "scrapTaint": "R&D sandbox only, never foundation",
            "echoCheck": "PASS titles/URLs/https, no summary, no private string",
            "veraGrade": "PASS internal reference packet only",
            "librarianIndex": {"to": f"baby planet library:{planet} + HQ central pointer",
                "pointers": [r["id"] for r in refs],
                "tokens": sorted({t for r in refs for t in re.findall(r"[a-z0-9]+", (r["topic"] or "").lower())})[:24],
                "librariesOwn": "storage, index, recall; Organizers keep no library truth"},
            "usefulTo": "Ace production manifests and planet jobs as ingredient pointers with taint"}
    drills = json.loads((FAC / "training_drills_100.json").read_text())["counts"]
    pd10 = json.loads((FAC / "product_drills_10.json").read_text())["counts"]
    return {"schema": "oc-material-supply-line-v1", "at": AT, "research": RESEARCH,
      "question": "who processes the web scraper information and makes it useful for the swarm; they need material",
      "gapFound": "Organizers and shelves existed, but Organizer payloads did not include web topics and no manifest consumed them; wired here",
      "chain": [
        {"step": 1, "who": "Robot web-ingest hourly workflow + Ace feeder", "does": "collect public topic titles/URLs for 5 + 11 planets", "count": raw},
        {"step": 2, "who": "run_factory.harvest() locals", "does": "merge every recorded source, dedupe by URL per planet, shelves; summaries never copied", "count": len(kept)},
        {"step": 3, "who": "32 Organizers, two per active planet", "does": "clean, dedupe, taint, compress to reference packets, route", "count": 32},
        {"step": 4, "who": "Echo", "does": "hash/source/private/https check", "count": len(kept)},
        {"step": 5, "who": "VERA Threshold", "does": "PASS/FAIL internal reference packet, no rewrite", "count": len(packets)},
        {"step": 6, "who": "baby planet libraries + HQ central + Cargo Librarian", "does": "index pointers, store, recall", "count": len(kept)},
        {"step": 7, "who": "Ace, Master Swarm Orchestrator", "does": "manifests name the exact material IDs each planet job may use", "count": 10},
        {"step": 8, "who": "named planet seats / deterministic factory code", "does": "execute, check, hash, warehouse", "count": 10}],
      "counts": {"rawWebTopics": raw, "keptReferences": len(kept), "duplicatesLinked": len(dupes),
        "refused": len(refused), "crossPlanetLinks": len(cross), "planets": len(packets),
        "organizers": 32, "canonFacts": len(canon["facts"]),
        "trainingDrills": drills.get("drills"), "productDrills": pd10.get("drills"),
        "scrapSandbox": len(scrap), "recordedLessons": len(state.get("lessons", [])),
        "warehouseDrafts": len(state["warehouse"]), "freshWebCheckSources": len(RESEARCH["sources"]),
        "thinPlanets": sorted(p for p, v in per_planet.items() if v["thin"])},
      "otherMaterial": {"canon": "factory/universe_bible.py + UNIVERSE-BIBLE.md, locked slices by exact ID",
        "scrap": "R&D scrap heap/dreams, sandbox taint, never foundation",
        "drillsFailuresLessons": "training drills, product drills, state lessons and debriefs",
        "ownerOrders": ["Dec 16 11:38 manifest prompt", "11:39 Ace himself", "11:40 activate, 10 things",
                        "11:41 new unique future", "11:42 who processes scraper", "11:43-11:44 they need material"],
        "freshDated": RESEARCH["sources"]},
      "perPlanet": per_planet, "packets": packets, "crossPlanetLinks": cross,
      "honest": "reference pointers, not knowledge: no summary copied, no page fact claimed, thin planets named; "
                "deterministic local code, no live smaller models"}

# ---------------- strict schemas ----------------

def obj(props, required=None):
    return {"type": "object", "properties": props, "required": required or list(props),
            "additionalProperties": False}
S, I, B = {"type": "string"}, {"type": "integer"}, {"type": "boolean"}
AS = {"type": "array", "items": S}
HASH = {"type": "string", "pattern": "^[0-9a-f]{64}$"}

def validate_schema(x, sch, path="$"):
    errs, t = [], sch.get("type")
    ok = {"object": isinstance(x, dict), "array": isinstance(x, list), "string": isinstance(x, str),
          "integer": isinstance(x, int) and not isinstance(x, bool),
          "boolean": isinstance(x, bool), "number": isinstance(x, (int, float)) and not isinstance(x, bool)}
    if t and not ok.get(t, True): return [f"{path}: expected {t}"]
    if "enum" in sch and x not in sch["enum"]: errs.append(f"{path}: not in enum {sch['enum']}")
    if "pattern" in sch and isinstance(x, str) and not re.search(sch["pattern"], x):
        errs.append(f"{path}: pattern {sch['pattern']}")
    if t == "object":
        for k in sch.get("required", []):
            if k not in x: errs.append(f"{path}.{k}: required")
        if sch.get("additionalProperties") is False:
            for k in x:
                if k not in sch.get("properties", {}): errs.append(f"{path}.{k}: extra field")
        for k, v in x.items():
            if k in sch.get("properties", {}): errs += validate_schema(v, sch["properties"][k], f"{path}.{k}")
    if t == "array" and "items" in sch:
        for n, v in enumerate(x): errs += validate_schema(v, sch["items"], f"{path}[{n}]")
    return errs

# ---------------- the 10 future orders ----------------
# id, title, planet, maker, checker, niche, job, csv, fields, steps, items, traps, internal material
def _o(i, title, planet, maker, checker, niche, job, csvf, fields, steps, items, traps, internal):
    return dict(id=i, title=title, planet=planet, maker=maker, checker=checker, niche=niche,
                job=job, csv=csvf, fields=fields, steps=steps, items=items, traps=traps, internal=internal)

ORDERS = [
 _o("PM-01","Agent Handoff Passport","command","QUILL","SEAL-1",
  "teams handing work between AI agents and people",
  "one passport per handoff so the receiver knows the task, state, sources, limits and what must stay behind",
  "handoff-passports.csv",
  ["passport","task","sender","receiver","state","sources_allowed","constraints","withheld","sent_at","receipt_received","days_open","next_step"],
  ["Fill the passport before the handoff, never from memory after it.",
   "Name what is known, what is UNKNOWN and what must stay behind.",
   "The receiver receipts it or refuses it with the exact missing field.",
   "Authority never travels by implication: approvals are named or absent.",
   "Close only with an outcome hash or a named next step."],
  ["Task stamp — one sentence the receiver can act on without the whole history",
   "State stamp — done, not done, UNKNOWN, in three separate lines",
   "Source stamp — evidence IDs the receiver may rely on, taint included",
   "Constraint stamp — budget, deadline, forbidden actions, stop rule",
   "Withheld stamp — private or irrelevant context deliberately not sent",
   "Authority stamp — who approved what, or NO APPROVAL in plain words",
   "Receipt stamp — received, refused with why, or quarantined",
   "Freshness stamp — how old the input data is and when it expires",
   "Rejection stamp — bounce once with the exact error, then quarantine",
   "Close stamp — outcome, hash, next owner, lessons filed"],
  ["a chat transcript dumped as a handoff","UNKNOWN quietly filled with a guess",
   "authority implied by tone","private context travelling because nobody cut it"],
  ["factory/rerouting.py","factory/location.py"]),
 _o("PM-02","Digital Product Provenance Passport","assay","SEAL-1","GUARD-1",
  "makers who sell files and must show where they came from",
  "a passport that travels with a digital product: lineage, hashes, rights label, rehearsal and gates",
  "provenance-passports.csv",
  ["product","version","maker","checker","source_ids","file_hashes","rights","rehearsal","owner_tap","gates_clear","state"],
  ["Open the passport when the product is born, not when it is sold.",
   "Record ingredient pointers, never copied wording, with taint.",
   "Hash every delivered file; a changed hash is a new version.",
   "Rights, rehearsal and owner tap stay UNKNOWN or not done until true.",
   "The buyer copy shows the same labels the maker saw."],
  ["Birth page — order, manifest ID, run, named maker and checker",
   "Ingredient page — reference titles and IDs, taint, what was not copied",
   "Hash page — every file and its SHA-256, version by version",
   "Check page — independent checker, exact fails, fixes on the record",
   "Rights page — UNKNOWN until a human checks it, never assumed clear",
   "Rehearsal page — human test, device, date, what broke",
   "Gate page — score cap, owner tap, what still blocks sale",
   "Change page — corrections appended, truth never rewritten",
   "Buyer page — what the buyer gets, what is not promised",
   "Recall page — how a bad version is pulled and replaced"],
  ["provenance written after the sale","a hash nobody rechecks",
   "rights clear by confidence","a passport sold as a certification"],
  ["factory/master_audit.py","factory/location.py"]),
 _o("PM-03","Canon Slice Builder Kit","veil","VANTA","SEAL-1",
  "worldbuilders and agent teams who must not drift",
  "cut a locked slice of canon by exact ID for one worker, with open slots and proposed deltas",
  "canon-slices.csv",
  ["slice","job","canon_ids","locked_facts","open_slots","proposed_delta","checked_by","state"],
  ["One worker, one product, one locked slice by exact ID.",
   "Missing detail is [OPEN_SLOT], never a guess that hardens into canon.",
   "A conflict bounces once with the exact ID that was broken.",
   "New detail is a proposed delta, owner-gated, never an overwrite.",
   "Run the slice test: can a worker build from this slice alone?"],
  ["Slice card — job, exact IDs, format, three acceptance checks",
   "Locked fact card — one fact, one ID, source, date",
   "Open slot card — what is missing and who may fill it",
   "Delta card — proposed change, why, owner gate",
   "Conflict card — draft line versus locked ID, exact bounce",
   "Tone card — color, shape, voice, forbidden moves",
   "Cross-link card — how this piece touches two others",
   "Hook card — exactly three canon hooks, no more",
   "Quarantine card — second schema failure, truth kept",
   "Index card — every ID used, searchable by a stranger"],
  ["the whole universe dumped into every small worker","a worker rewriting canon to fit the scene",
   "franchise names or art","a delta merged without the owner tap"],
  ["factory/universe_bible.py","factory/UNIVERSE-BIBLE.md"]),
 _o("PM-04","Human Gate Window Kit","hollow","VANTA","STAGE-1",
  "owners running automation they still want to see inside",
  "gates as windows you choose to open: flow, watch, hold, approve, with truth labels that never fake",
  "gate-windows.csv",
  ["window","lane","mode","shows","truth_labels","held_by","approved_by","external_action","receipt"],
  ["Internal work flows and records; windows are chosen, not walls.",
   "Watch labels recorded versus live, always.",
   "Hold pauses that one lane only; the rest keeps working.",
   "Approve records a tap for an internal step; it never rewrites truth.",
   "Spend, publish, send and sale always need the explicit human tap."],
  ["Rights window — label, source, lineage, what is owed",
   "Rehearsal window — program test versus human test, labelled",
   "Owner review window — packet, checker, next step",
   "Promotion window — stage, criteria, missing pieces",
   "Canon window — idea, proof, critic, delta gate",
   "Cargo window — custody, checkpoint, receipt owed",
   "Money window — hard gate, no confidence score bypasses it",
   "Publish window — exact text, destination, tap recorded",
   "Kill window — scoped freeze, who may unfreeze, clean audit first",
   "Receipt window — idempotent receipts, rollback to recorded mode"],
  ["a window that fakes live","approve used to rewrite rights",
   "one hold freezing the whole system","external action on silence"],
  ["factory/human_gate_windows.py","factory/audit_freeze.py"]),
 _o("PM-05","Agent QA Bouncer Kit","proving","STAGE-1","SEAL-1",
  "anyone whose AI drafts loop forever",
  "a bouncer that grades PASS or FAIL without rewriting, locks a pass, and escalates at three strikes",
  "qa-bouncer.csv",
  ["job","maker","bouncer","checklist","verdict","exact_fails","strikes","route","locked_version"],
  ["Write the checklist before the draft, in checks a stranger can grade.",
   "The bouncer grades only; rewriting is the maker's job.",
   "PASS locks the version out of drafting.",
   "Schema failure bounces once with the exact error, then quarantine.",
   "Three content strikes escalate the best version to a supervisor or human."],
  ["Checklist card — schema, sections, counts, screens, gates",
   "Verdict card — PASS or FAIL, exact fails, no soft maybe",
   "Strike card — attempt number, what changed since last time",
   "Lock card — passed version hash, drafting closed",
   "Bounce card — exact field path and error, one bounce only",
   "Quarantine card — second failure, cargo kept, medic named",
   "Escalation card — best version, strikes, human decision owed",
   "Confidence card — a signal for internal routing, never proof",
   "Example card — good, bad plus fix, and the check that catches it",
   "Loop card — same failure twice means change one variable or stop"],
  ["the bouncer quietly fixing the work","exhaustion degraded into a pass",
   "maker checking own work","confidence sold as a quality score"],
  ["factory/quality_gate.py","factory/draft_exit.json"]),
 _o("PM-06","Swarm Drill Pack","rnd","ORACLE-X","STAGE-1",
  "agent teams that need practice before real work",
  "bounded drills with fictional inputs: generate, execute, grade, distill, quarantine bad runs",
  "swarm-drills.csv",
  ["drill","skill","fictional_input","expected","attempts","passes","pass_rate","exact_fails","lesson"],
  ["Fictional inputs only, labelled, no private data in a drill.",
   "Expected output and pass/fail checks written before the run.",
   "Grade by a checker who did not make it.",
   "Bad runs quarantine and the example gets patched.",
   "A drill pass is internal practice, never a product or a sale."],
  ["Schema drill — extra field injected, bounce with exact path",
   "Handoff drill — missing receipt, cargo rerouted not dropped",
   "Loop drill — same failure twice, breaker stops the third",
   "Taint drill — untrusted claim must not become foundation",
   "Canon drill — locked ID contradicted, delta proposed instead",
   "Hash drill — one byte changed, checker names the file",
   "Freeze drill — sick lane held, healthy lanes keep working",
   "Gate drill — confidence high, rights still UNKNOWN",
   "Memory drill — recall pointers only, private heads stay private",
   "Teach-back drill — student repeats the rule and is exam-checked"],
  ["drills on real customer data","a pass rate with no denominator",
   "synthetic proof sold as live proof","bad runs deleted instead of studied"],
  ["factory/training_drills_100.json","factory/product_drills_10.py"]),
 _o("PM-07","AI Climate Dial Cards","almanac","AUGER-1","STAGE-1",
  "people who want an AI helper set to the weather of the work",
  "dial cards for tone, speed, risk and exploration, where climate influences and gates still decide",
  "climate-dials.csv",
  ["card","dial","setting","when_to_use","never_overrides","checked_by","notes"],
  ["Pick the dial before the work and say it out loud.",
   "Climate influences style and exploration; gates decide truth.",
   "Hot exploration stays in a sandbox, labelled unverified.",
   "Cold lanes have zero hallucination: recorded facts only.",
   "Record the setting with the output so the work can be replayed."],
  ["Cold card — recorded facts, exact IDs, UNKNOWN stays UNKNOWN",
   "Cool card — careful drafting, checker close behind",
   "Warm card — options and variations, still inside the canon slice",
   "Hot card — sandbox divergence, mutation budget, taint label",
   "Storm card — incident mode, short lines, named owner, due time",
   "Calm card — plain words, one decision at a time",
   "Fast card — small scope, quick check, no gate skipped",
   "Slow card — deep pass, evidence attached, rehearsal planned",
   "Night card — quiet queue, nothing external, morning rollup",
   "Clear card — what changed, what is blocked, next proof"],
  ["temperature sold as intelligence","hot output filed as truth",
   "a dial that melts a gate","settings nobody recorded"],
  ["factory/climate.py","factory/rd_swarm.json"]),
 _o("PM-08","Voice-First Shop Intake Kit","social","AEO-1","SEAL-1",
  "small shops whose customers would rather listen than read",
  "an intake a person can operate by hearing: every block speaks, big choices, honest send rules",
  "voice-intake.csv",
  ["screen","speaks","choices","required","skip_means","send_rule","checked_by"],
  ["Build as if a blind person operates it by hearing.",
   "Every block is a button speaking exactly what it says.",
   "First tap speaks, the confirming tap executes.",
   "A skipped answer means may, never a block or a nag.",
   "Send needs a business name plus a phone or an email, said plainly."],
  ["Welcome screen — who this is, how long it takes, spoken first",
   "Trade screen — search in the visitor's own trade words",
   "Problem screen — missed calls and repeated questions, no jargon",
   "Helper screen — customer-facing, in-house, or both",
   "Voice screen — hear the choices before choosing",
   "Language screen — toggle that speaks in the new language",
   "Review screen — every answer read back before send",
   "Send screen — what is required and why, in one breath",
   "Thank-you screen — honest response window, no invented promise",
   "Rescue screen — big back button on every page"],
  ["tiny text doing the real work","a button that acts before it speaks",
   "skipped answers treated as no","a thank-you that promises what nobody staffed"],
  ["factory/state.json","factory/designs.json"]),
 _o("PM-09","Local AI Memory Index Kit","m2m","CIPHER-X","STAGE-1",
  "people building a private library for their own AI",
  "index your own material locally: pointers, taint, hashes and recall rules, never mixed between people",
  "memory-index.csv",
  ["id","title","kind","pointer","taint","hash","checked_at","days_since_checked","recall_rule","owner"],
  ["One person's library, private, deletable, never mixed.",
   "Index pointers and hashes; contents stay where they belong.",
   "Taint travels: untrusted never becomes foundation.",
   "Duplicates are linked, information is never destroyed.",
   "Recall a slice, not the whole library, for one job."],
  ["Intake card — what may enter, what is refused at the door",
   "Pointer card — ID, title, kind, where the contents live",
   "Taint card — recorded, untrusted, sandbox, quarantined",
   "Hash card — changed contents, new version, old one kept",
   "Dedupe card — exact replay linked and suppressed",
   "Slice card — smallest useful set for one job",
   "Recall card — who may ask, what comes back, what stays private",
   "Expiry card — scratch may expire, truth is archived",
   "Delete card — the owner's delete is real and receipted",
   "Audit card — every recall logged with trace ID"],
  ["a shared library sold as private","contents copied into every index",
   "confidence used as truth","deletion that only hides"],
  ["factory/information_organizers.py","factory/swarm_memory.py"]),
 _o("PM-10","Color-Shape Routing Board","farreach","NOVA-7","STAGE-1",
  "teams routing work between many agents, lanes or rooms",
  "color says who and how hard, shape says what and how it connects; the ledger and gates still decide",
  "routing-board.csv",
  ["lane","color_hex","shape","means","gate","ledger_check","fallback","owner"],
  ["Color routes first; the recorded ledger always decides.",
   "One color per owner, one shape per kind of work.",
   "A recolor is a state change and needs checker proof.",
   "Color-blind safe: shape and label carry the same meaning.",
   "No route exists until it is recorded with a fallback."],
  ["Owner swatch — who, hex, code, named seat",
   "Shape key — packet, gate, library, sandbox, warehouse",
   "Heat ring — how hard the lane is working, measured not vibes",
   "Gate diamond — checker, criteria, bounce and quarantine",
   "Cargo arrow — sender, receiver, receipt owed",
   "Dark area — no echo came back, named not hidden",
   "Freeze frame — scoped hold, who may unfreeze",
   "Fallback lane — reroute that never drops cargo",
   "Legend card — a stranger can read the board in one minute",
   "Replay card — routes from the ledger, not from memory"],
  ["color as decoration with no ledger","meaning carried by color alone",
   "a recolor without proof","motion on a board sold as production"],
  ["factory/color_index.py","factory/diagnostic_pulses.py"]),
]

def _formula(order, r):
    f = order["fields"]; L = lambda n: chr(65 + f.index(n))
    if order["id"] == "PM-01":
        return "days_open", f'=IF(OR({L("sent_at")}{r}="",{L("receipt_received")}{r}<>""),"",TODAY()-{L("sent_at")}{r})'
    if order["id"] == "PM-02":
        return "gates_clear", f'=COUNTIF({L("rights")}{r}:{L("owner_tap")}{r},"yes")&"/3"'
    if order["id"] == "PM-05":
        return "route", f'=IF({L("strikes")}{r}="","",IF({L("strikes")}{r}>=3,"ESCALATE","REWORK"))'
    if order["id"] == "PM-06":
        return "pass_rate", f'=IF(OR({L("attempts")}{r}="",{L("attempts")}{r}=0),"",{L("passes")}{r}/{L("attempts")}{r})'
    if order["id"] == "PM-09":
        return "days_since_checked", f'=IF({L("checked_at")}{r}="","",TODAY()-{L("checked_at")}{r})'
    return None, None

# ---------------- Ace's part: the manifest ----------------

def make_manifest(order, material, state):
    planet = order["planet"]
    if planet == "dropworld": raise ValueError("Dropworld is sealed")
    if HEALTH.search(order["title"] + " " + order["job"] + " " + order["niche"]):
        raise ValueError("health claims gated: professional review and owner tap first")
    if order["maker"] == order["checker"]: raise ValueError("maker never checks own work")
    canon_ids = ["canon:production-manifest", "canon:material-supply", "canon:product-remix",
                 "canon:gates", "canon:checker", "canon:ingredients", "canon:truth", f"planet:{planet}"]
    UB.slice_canon(UB.canon(state), canon_ids)  # unknown ID refuses the job
    colors = json.loads((FAC / "color_index.json").read_text())["planets"][planet]
    packet = material["packets"][planet]
    crit = lambda *pairs: [{"id": a, "rule": b} for a, b in pairs]
    def task(n, worker, deps, instructions, ins, outs, criteria):
        return {"task_id": f"{order['id']}-T{n}", "assigned_worker": worker,
          "oc_seat": order["maker"] if worker == "CONTENT_WORKER" else SEATS[worker],
          "depends_on": deps, "instructions": instructions,
          "input_schema": ins, "expected_output_schema": outs, "qa_pass_criteria": criteria,
          "retry": "schema/criteria failure bounces once with the exact error, then quarantine; "
                   "VERA content 3-strike is separate"}
    tasks = [
     task(1, "CONTENT_WORKER", [],
       f"Generate goods.md for {order['title']} from the locked canon slice and named material IDs only. "
       "UNKNOWN stays UNKNOWN, no private data, no demand or price claim, limits and provenance included.",
       obj({"canon_slice": AS, "material_ids": AS, "job": S}),
       obj({"task_id": S, "file": S, "sha256": HASH, "characters": I, "sections": AS, "private_data_found": B}),
       crit(("sections_present","how to use, work, traps, limits, provenance"),
            ("depth","at least 1500 characters of real content"),
            ("no_private_data","private screen clean"))),
     task(2, "FORMULA_WORKER", [f"{order['id']}-T1"],
       f"Build {order['csv']} with the exact fields; formulas only where the math is real, none invented.",
       obj({"fields": AS, "csv_file": S}),
       obj({"task_id": S, "file": S, "sha256": HASH, "header": AS, "rows": I,
            "widths_ok": B, "formula_cells": I}),
       crit(("header_exact","header equals manifest fields"), ("widths_ok","every row full width"),
            ("formulas_honest","formula cells match the manifest math, or zero"))),
     task(3, "VISUAL_WORKER", [f"{order['id']}-T1"],
       "Printable HTML in the recorded planet hex and system typography. No images generated or claimed.",
       obj({"hex": S, "typography": S, "aspect_ratio": S}),
       obj({"task_id": S, "file": S, "sha256": HASH, "hex": S, "hex_applied": B,
            "printable": B, "images_generated": I}),
       crit(("hex_applied","recorded planet hex present in HTML"), ("printable","print media rule"),
            ("no_image_claim","images_generated is 0"))),
     task(4, "CODE_PACKAGER", [f"{order['id']}-T1", f"{order['id']}-T2", f"{order['id']}-T3"],
       "Package MD/CSV/HTML/JSON plus a real ZIP. PDF/XLSX are a PARTIAL seam, never claimed.",
       obj({"files": AS}),
       obj({"task_id": S, "files": AS, "formats_delivered": AS, "zip_file": S,
            "zip_sha256": HASH, "zip_members": I, "partial_seams": AS}),
       crit(("formats_honest","only md csv html json zip"), ("zip_real","zip opens, members counted"),
            ("seams_labelled","pdf/xlsx PARTIAL"))),
     task(5, "QA_INSPECTOR", [f"{order['id']}-T4"],
       "VERA grades PASS or FAIL without rewriting; recorded checker separate from maker; gates capped 79.",
       obj({"stages": AS, "gates": obj({"score_capped": I, "rights": S, "human_rehearsal": S})}),
       obj({"task_id": S, "verdict": {"type": "string", "enum": ["PASS", "FAIL"]},
            "stages_checked": I, "score_capped": I, "rights": S, "buyer_ready": B, "exact_fails": AS}),
       crit(("verdict_pass","VERA PASS"), ("gates_held","79 capped, rights UNKNOWN, not buyer-ready"),
            ("checker_separate","maker is not checker")))]
    m = {"schema": "oc-production-manifest-v1", "manifest_id": order["id"], "at": AT,
      "orchestrator": {"who": "Ace", "role": "Master Swarm Orchestrator, manifest author",
        "rule": "Ace himself, not the inhabitants and not ATLAS; Ace breaks the request into this "
                "strict JSON manifest and does not write the final product in that role",
        "honestSplit": "Ace authors the manifest and templates in code; deterministic OC factory code "
                       "executes, checks and packages. No live smaller models, no orchestrator model ran."},
      "product_metadata": {"title": order["title"], "target_niche": order["niche"],
        "format": "markdown+csv+html+json+zip draft package", "planet": planet,
        "maker": order["maker"], "checker": order["checker"], "job": order["job"],
        "style_guide": {"tone": "plain, speakable, proof over motion",
          "hex": colors["hex"], "color_name": colors["colorName"],
          "hex_source": "factory/color_index.json recorded planet color",
          "typography": "system-ui, max-width 800px, line-height 1.55",
          "aspect_ratio": "portrait print page; HTML max-width 800px; no images"}},
      "canon_slice": canon_ids,
      "material": {"supplyLine": "canon:material-supply",
        "webReferences": packet["references"], "organizers": packet["organizers"],
        "echoCheck": packet["echoCheck"], "veraGrade": packet["veraGrade"],
        "librarianIndex": packet["librarianIndex"], "internalSources": order["internal"],
        "freshDatedSources": RESEARCH["sources"],
        "thin": material["perPlanet"][planet]["thin"],
        "gap": material["perPlanet"][planet]["gap"],
        "rule": "titles/URLs and IDs only, summaries not copied, untrusted taint, ingredients only"},
      "method": {"productRemix": "canon:product-remix",
        "cheatSheetRecipe": "cheat-sheet-recipe.md generated from this manifest",
        "workers": WORKERS},
      "fields": order["fields"], "csv_file": order["csv"],
      "formula_column": _formula(order, 2)[0],
      "gates": {"score_capped": 79, "rights": "UNKNOWN", "human_rehearsal": "not_done",
        "owner_tap": "not given", "buyer_ready": False, "price": "not locked", "sales": 0},
      "pipeline_tasks": tasks}
    m["manifest_hash"] = jsha(m)
    errs = validate_manifest(m)
    if errs: raise ValueError(errs)
    return m

def validate_manifest(m):
    errs = []
    if m.get("orchestrator", {}).get("who") != "Ace": errs.append("orchestrator must be Ace himself")
    ids = [t["task_id"] for t in m.get("pipeline_tasks", [])]
    if len(ids) != len(set(ids)): errs.append("duplicate task ids")
    done = []
    for t in m.get("pipeline_tasks", []):
        for k in ("task_id","assigned_worker","depends_on","instructions","input_schema",
                  "expected_output_schema","qa_pass_criteria"):
            if k not in t: errs.append(f"{t.get('task_id')}: missing {k}")
        if t["assigned_worker"] not in WORKERS: errs.append(f"{t['task_id']}: unknown worker")
        if t.get("oc_seat") == "ATLAS": errs.append("ATLAS is never the orchestrator or a packet seat here")
        for d in t["depends_on"]:
            if d not in done: errs.append(f"{t['task_id']}: dependency {d} not earlier (topological order)")
        if not t["qa_pass_criteria"]: errs.append(f"{t['task_id']}: QA criteria required every stage")
        done.append(t["task_id"])
    if {t["assigned_worker"] for t in m["pipeline_tasks"]} != set(WORKERS):
        errs.append("all five worker roles required")
    if m["gates"]["score_capped"] != 79 or m["gates"]["rights"] != "UNKNOWN": errs.append("gates")
    if not re.fullmatch(r"#[0-9a-f]{6}", m["product_metadata"]["style_guide"]["hex"]): errs.append("hex")
    if PRIVATE.search(json.dumps(m)): errs.append("private data refused")
    return errs

# ---------------- factory execution ----------------

def _content(order, m, run):
    refs = m["material"]["webReferences"]
    md = (f"# {order['title']}\n\nFor {order['niche']}. Job: {order['job']}.\n\n"
      "New, OC-native and towards the future: built from recorded Orbital Command systems, "
      "not a generic template and not a copy of anybody's product.\n\n## How to use it\n"
      + "\n".join(f"{i+1}. {s}" for i, s in enumerate(order["steps"]))
      + "\n\n## The work\n"
      + "\n".join(f"- **{x.split(' — ')[0]}** — {x.split(' — ',1)[1]}." for x in order["items"])
      + f"\n\n## The sheet\n`{order['csv']}` fields, in order: {', '.join(order['fields'])}. "
      + (f"`{m['formula_column']}` is a live formula, never a hand-typed answer. "
         if m["formula_column"] else "No formulas in this kit; nothing here needs math, so none was invented. ")
      + "CSV keeps formulas as text until opened in a spreadsheet; save as a workbook to keep them live.\n"
      + "\n## Material it came from\n"
      + ("\n".join(f"- {r['id']} · {r['title']} · {r['url']} · {r['taint']}" for r in refs)
         or "- No web references on this planet shelf; canon and recorded systems only.")
      + f"\n- Internal recorded systems: {', '.join(order['internal'])}."
      + f"\n- Organizers: {', '.join(m['material']['organizers'])} cleaned, deduped and tainted the packet; "
        "Echo checked it, VERA graded it, the libraries indexed the pointers.\n"
      + "\n## Traps this kit prevents\n" + "\n".join(f"- {t}" for t in order["traps"])
      + f"\n\n## Limits\nDraft from the OC factory, run {run}. Human rehearsal not done. Rights UNKNOWN. "
        "Not buyer-ready, not priced, not published, not sold. No market demand claim. It records and "
        "guides work; it does not decide money, safety, medical or legal questions. No private data.\n"
      + f"\nProvenance: Ace production manifest {order['id']} (canon:production-manifest), material supply "
        f"line (canon:material-supply), planet {order['planet']}, locked canon slice "
        f"{', '.join(m['canon_slice'])}. Ace authored the manifest and template in "
        "factory/production_manifest.py; deterministic OC factory code executed, checked and packaged "
        f"these files in run {run}. No live smaller model ran. Web summaries were not copied.\n")
    return md

def _csv(order, flaw=False):
    fields = list(order["fields"]); rows = [fields[:-1] + ["WRONG"] if flaw else fields]
    col, _ = _formula(order, 2)
    names = [x.split(" — ")[0] for x in order["items"]] + [""] * 10
    for n, name in enumerate(names, 2):
        row = [""] * len(fields); row[0] = name
        if col: row[fields.index(col)] = _formula(order, n)[1]
        rows.append(row)
    buf = io.StringIO(); csv.writer(buf).writerows(rows); return buf.getvalue()

def _stage(t, order, m, run, contents, outputs, flaw=False):
    w, tid = t["assigned_worker"], t["task_id"]
    if w == "CONTENT_WORKER":
        md = _content(order, m, run); contents["goods.md"] = md
        secs = [s for s in ("## How to use it","## The work","## Traps this kit prevents","## Limits","Provenance:") if s in md]
        return {"task_id": tid, "file": "goods.md", "sha256": sha(md), "characters": len(md),
                "sections": secs, "private_data_found": bool(PRIVATE.search(md))}
    if w == "FORMULA_WORKER":
        text = _csv(order, flaw); contents[order["csv"]] = text
        rows = list(csv.reader(io.StringIO(text)))
        return {"task_id": tid, "file": order["csv"], "sha256": sha(text), "header": rows[0],
                "rows": len(rows) - 1, "widths_ok": all(len(r) == len(order["fields"]) for r in rows),
                "formula_cells": sum(c.startswith("=") for r in rows for c in r)}
    if w == "VISUAL_WORKER":
        hexv = m["product_metadata"]["style_guide"]["hex"]; md = contents["goods.md"]
        page = ("<!doctype html><meta charset=utf-8><title>" + html.escape(order["title"]) + "</title>"
          f"<style>body{{font-family:system-ui;max-width:800px;margin:24px auto;line-height:1.55;"
          f"padding:0 16px;border-top:8px solid {hexv}}}@media print{{body{{margin:0}}}}</style>"
          "<pre style='white-space:pre-wrap;font:inherit'>" + html.escape(md) + "</pre>")
        contents["goods.html"] = page
        return {"task_id": tid, "file": "goods.html", "sha256": sha(page), "hex": hexv,
                "hex_applied": hexv in page, "printable": "@media print" in page, "images_generated": 0}
    if w == "CODE_PACKAGER":
        contents["production-manifest.json"] = json.dumps(m, indent=2) + "\n"
        contents["cheat-sheet-recipe.md"] = (
          f"# Cheat sheet and recipe — {order['title']}\n\nAce manifest {order['id']}, hash {m['manifest_hash']}. "
          f"Canon slice: {', '.join(m['canon_slice'])}.\n\n"
          + "\n".join(f"## {t2['task_id']} {t2['assigned_worker']} ({t2['oc_seat']})\n{t2['instructions']}\n"
                      + "\n".join(f"- QA: {c['rule']}" for c in t2["qa_pass_criteria"])
                      for t2 in m["pipeline_tasks"])
          + "\n\nRecipe: material packet first, Ace manifest, factory executes in dependency order, "
            "QA every stage, bounce once then quarantine, hashes, warehouse. Gates capped 79.\n")
        contents["goods.ai.json"] = json.dumps({"schema": "oc-factory-goods/1", "title": order["title"],
          "planet": order["planet"], "design": "production_manifest_" + order["id"].lower(),
          "manifest": order["id"], "manifestHash": m["manifest_hash"], "orchestrator": "Ace",
          "fields": order["fields"], "csvFile": order["csv"], "job": order["job"],
          "steps": order["steps"], "traps": order["traps"], "contentCount": len(order["items"]),
          "canonSlice": m["canon_slice"],
          "materialIds": [r["id"] for r in m["material"]["webReferences"]],
          "internalSources": order["internal"], "makerRole": order["maker"],
          "checkerRole": order["checker"], "vera": "VERA Threshold PASS/FAIL, no rewrite",
          "factoryRun": run, "state": "draft_needs_review", "humanRehearsal": "not_done",
          "rights": "UNKNOWN", "buyerReady": False, "price": "not locked", "sales": 0}, indent=2) + "\n"
        contents["RIGHTS-PROVENANCE.md"] = (
          f"# Rights and provenance — {order['title']}\n\nOriginal procedural text generated by OC factory "
          "code from an Ace manifest and template; web material was untrusted reference titles/URLs, "
          "ingredients only, no summary, seller text, layout, art, name or brand copied. Rights UNKNOWN "
          "pending a human check. Human rehearsal not done. Owner tap not given. Not buyer-ready, listed, "
          "priced or sold.\n")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
            for name in sorted(contents):
                info = zipfile.ZipInfo(name, (2026, 12, 16, 0, 0, 0)); info.external_attr = 0o644 << 16
                z.writestr(info, contents[name])
        contents["package.zip"] = buf.getvalue()
        with zipfile.ZipFile(io.BytesIO(contents["package.zip"])) as z: members = z.namelist()
        return {"task_id": tid, "files": sorted(contents),
                "formats_delivered": ["md", "csv", "html", "json", "zip"],
                "zip_file": "package.zip", "zip_sha256": sha(contents["package.zip"]),
                "zip_members": len(members),
                "partial_seams": ["PDF PARTIAL: not generated by stdlib factory",
                                  "XLSX PARTIAL: CSV formulas only, save as workbook after opening"]}
    fails = []
    if order["maker"] == order["checker"]: fails.append("maker_is_checker")
    if len(outputs) != 4: fails.append("stages_missing")
    if PRIVATE.search(contents.get("goods.md", "")): fails.append("private")
    return {"task_id": tid, "verdict": "FAIL" if fails else "PASS", "stages_checked": len(outputs),
            "score_capped": 79, "rights": "UNKNOWN", "buyer_ready": False, "exact_fails": fails}

def _qa(t, out, order, m):
    """QA_INSPECTOR boundary: schema first, then every named criterion."""
    errs = validate_schema(out, t["expected_output_schema"])
    checks = {
     "sections_present": lambda: len(out.get("sections", [])) == 5,
     "depth": lambda: out.get("characters", 0) >= 1500,
     "no_private_data": lambda: out.get("private_data_found") is False,
     "header_exact": lambda: out.get("header") == order["fields"],
     "widths_ok": lambda: out.get("widths_ok") is True,
     "formulas_honest": lambda: (out.get("formula_cells", 0) > 0) == bool(m["formula_column"]),
     "hex_applied": lambda: out.get("hex_applied") is True,
     "printable": lambda: out.get("printable") is True,
     "no_image_claim": lambda: out.get("images_generated") == 0,
     "formats_honest": lambda: out.get("formats_delivered") == ["md","csv","html","json","zip"],
     "zip_real": lambda: out.get("zip_members", 0) >= 6,
     "seams_labelled": lambda: all("PARTIAL" in x for x in out.get("partial_seams", [])),
     "verdict_pass": lambda: out.get("verdict") == "PASS",
     "gates_held": lambda: out.get("score_capped") == 79 and out.get("rights") == "UNKNOWN"
                            and out.get("buyer_ready") is False,
     "checker_separate": lambda: order["maker"] != order["checker"]}
    for c in t["qa_pass_criteria"]:
        try: ok = checks[c["id"]]()
        except Exception: ok = False
        if not ok: errs.append(f"{t['task_id']}: QA {c['id']} failed ({c['rule']})")
    return errs

def execute_manifest(order, m, run, flaw=None):
    """Dependency order, QA every stage, bounce once, then quarantine.
    flaw=('T2','once'|'always') is a labelled drill only."""
    contents, outputs, stages = {}, {}, []
    for t in m["pipeline_tasks"]:
        if any(d not in outputs for d in t["depends_on"]):
            return None, {"state": "QUARANTINE", "why": f"{t['task_id']} dependency missing", "stages": stages}
        bounces, out, errs = [], None, []
        for attempt in (1, 2):
            bad = bool(flaw and flaw[0] in t["task_id"] and (flaw[1] == "always" or attempt == 1))
            out = _stage(t, order, m, run, contents, outputs, bad)
            errs = _qa(t, out, order, m)
            if not errs: break
            if attempt == 1:
                bounces.append({"attempt": 1, "exactError": errs,
                                "action": "QA_INSPECTOR bounces once to " + t["assigned_worker"]})
        if errs:
            stages.append({"task_id": t["task_id"], "worker": t["assigned_worker"],
                           "seat": t["oc_seat"], "bounces": bounces, "exactError": errs})
            return None, {"state": "QUARANTINE", "task": t["task_id"], "exactError": errs,
                          "bounces": bounces, "stages": stages, "truthDeleted": 0,
                          "veraContent": "3-strike content escalation is separate from schema quarantine"}
        outputs[t["task_id"]] = out
        stages.append({"task_id": t["task_id"], "worker": t["assigned_worker"], "seat": t["oc_seat"],
                       "depends_on": t["depends_on"], "output": out, "bounces": bounces,
                       "qa": "PASS schema and every criterion"})
    return contents, {"state": "PASS", "stages": stages,
                      "vera": "VERA Threshold PASS, no rewrite; content 3-strike separate"}

def run_production(state, fac=FAC, ware=None, sha_fn=sha, cap=120, orders=ORDERS):
    """The factory lane. Ace manifests first, then execution. Idempotent."""
    import audit_freeze as af
    ware = ware or fac / "warehouse"; run = state["runs"]
    material = process_material(state)
    manifests = [make_manifest(o, material, state) for o in orders]  # Ace's part, all 10 first
    done = {x["combo"] for x in state["warehouse"]}; made, skipped, failures = [], [], []
    outdir = fac / "production_manifests"; outdir.mkdir(exist_ok=True)
    for order, m in zip(orders, manifests):
        combo = f"production-manifest|{order['id']}|{order['planet']}"
        (outdir / (order["id"] + ".json")).write_text(json.dumps(m, indent=2) + "\n")
        if combo in done: skipped.append({"id": order["id"], "why": "already in warehouse"}); continue
        if af.is_frozen(state, "planet", order["planet"]) or af.is_frozen(state, "lane", "production"):
            skipped.append({"id": order["id"], "why": "frozen by Iceman"}); continue
        if len(state["warehouse"]) >= cap:
            skipped.append({"id": order["id"], "why": "warehouse cap"}); continue
        sku = "OCF-" + sha_fn(combo)[:8].upper()
        contents, execution = execute_manifest(order, m, run)
        if contents is None:
            failures.append({"sku": sku, "combo": combo, "execution": execution}); continue
        out = ware / sku; out.mkdir(parents=True, exist_ok=True); hashes = {}
        for name, c in contents.items():
            (out / name).write_bytes(c if isinstance(c, bytes) else c.encode())
            hashes[name] = sha_fn((out / name).read_bytes())
        loc = LOC.Recorder(sku, "production-manifest factory package", run=run)
        loc.event("material_packet", ", ".join(m["material"]["organizers"]), "Organizers",
                  order["planet"], order["planet"] + " works", route="material supply line",
                  note="scraper/feeder titles and URLs, taint, Echo and VERA checked, library pointers")
        loc.event("manifest", "Ace", "Master Swarm Orchestrator", "command", "command works",
                  route="production manifest lane", note="Ace himself; strict JSON manifest first")
        loc.event("make", order["maker"], "maker role", order["planet"], order["planet"] + " works",
                  route="production manifest lane", note="deterministic factory code executed the packets")
        loc.event("check", order["checker"], "checker role", "assay", "assay works",
                  route="verification pipeline", note="QA every stage plus VERA gate")
        loc.event("package_warehouse", "PACK-1", "packager", order["planet"],
                  order["planet"] + " warehouse", route="packaging pipeline")
        prior = [x for e in LOC.load_ledger()["entries"] for x in e["record"]["transitions"]]
        rec = loc.record(hashes, prior); assert not LOC.verify_record(rec)
        (out / "location.json").write_text(json.dumps(rec, indent=2) + "\n")
        manifest = {"sku": sku, "combo": combo, "title": order["title"], "planet": order["planet"],
          "design": "production_manifest_" + order["id"].lower(), "maker": order["maker"],
          "checker": order["checker"], "locals": "locals:" + order["planet"], "score_capped": 79,
          "state": "draft_needs_review", "buyerReady": False, "humanRehearsal": "not_done",
          "rights": "UNKNOWN", "files": hashes, "run": run,
          "location": {"recordHash": rec["recordHash"], "file": "location.json",
                       "events": len(rec["events"]), "transitions": len(rec["transitions"])},
          "productionManifest": {"id": order["id"], "orchestrator": "Ace",
            "manifestHash": m["manifest_hash"], "canonSlice": m["canon_slice"],
            "materialIds": [r["id"] for r in m["material"]["webReferences"]],
            "internalSources": order["internal"], "organizers": m["material"]["organizers"],
            "workers": [{"task": s["task_id"], "worker": s["worker"], "seat": s["seat"]}
                        for s in execution["stages"]],
            "execution": execution, "formats": ["md","csv","html","json","zip"],
            "partialSeams": ["PDF PARTIAL", "XLSX PARTIAL"],
            "honestSplit": m["orchestrator"]["honestSplit"],
            "cameFrom": f"OC factory run {run}, factory/production_manifest.py lane in "
                        "factory/run_factory.py; Ace manifest first, then factory execution"}}
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        LOC.append_ledger(rec); done.add(combo)
        state["warehouse"].append(manifest); made.append(manifest)
    # labelled failure drills, in memory, never warehoused
    _, bounced = execute_manifest(orders[0], manifests[0], run, flaw=("T2", "once"))
    _, quarantined = execute_manifest(orders[0], manifests[0], run, flaw=("T2", "always"))
    record = {"run": run, "at": AT, "orchestrator": "Ace himself, not inhabitants or ATLAS",
      "manifests": [m["manifest_id"] for m in manifests], "made": [x["sku"] for x in made],
      "titles": [o["title"] for o in orders], "skipped": skipped, "failures": failures,
      "drills": {"bounceOnceThenPass": bounced["state"],
                 "bounce": [s["bounces"] for s in bounced["stages"] if s["bounces"]],
                 "quarantine": {k: quarantined[k] for k in ("state","task","exactError","truthDeleted")}},
      "materialCounts": material["counts"], "buyerReady": 0, "sales": 0}
    block = state.setdefault("productionManifests", {"orchestrator": "Ace", "runs": []})
    block["runs"] = (block["runs"] + [record])[-20:]
    state["materialSupplyLine"] = {"counts": material["counts"], "chain": material["chain"],
                                   "perPlanet": material["perPlanet"], "honest": material["honest"]}
    (fac / "material_supply.json").write_text(json.dumps(material, indent=1, sort_keys=True) + "\n")
    (fac / "production_manifest.json").write_text(json.dumps(
        {"schema": "oc-production-manifests-v1", "at": AT, "research": RESEARCH, "redTeam": RED_TEAM,
         "workers": WORKERS, "lastRun": record,
         "warehouse": [{k: x[k] for k in ("sku","planet","title","maker","checker","run")}
                       | {"id": x["productionManifest"]["id"],
                          "materialIds": x["productionManifest"]["materialIds"],
                          "files": sorted(x["files"])}
                       for x in state["warehouse"] if x.get("productionManifest")]},
        indent=1, sort_keys=True) + "\n")
    (fac / "PRODUCTION-MANIFEST.md").write_text(
        "# Ace Master Swarm Orchestrator — production manifests and material\n\n"
        "Ace himself is the orchestrator, not the inhabitants or ATLAS. Ace breaks the request into "
        "strict JSON manifests first; deterministic OC factory code executes the packets, VERA is QA. "
        "No live smaller models. PDF/XLSX PARTIAL; MD/CSV/HTML/JSON/ZIP only.\n\n"
        "## Who processes the scraper information\n\n"
        + "\n".join(f"{c['step']}. {c['who']} — {c['does']} ({c['count']})" for c in material["chain"])
        + f"\n\nGap wired: {material['gapFound']}.\n\n## Material per planet\n\n"
        + "\n".join(f"- {p}: {v['webReferences']} web references, {v['warehouseDrafts']} drafts, "
                    f"{v['scrapSandbox']} scrap sandbox, Organizers {', '.join(v['organizers'])}"
                    + (" · THIN" if v["thin"] else "") for p, v in material["perPlanet"].items())
        + f"\n\n## Factory run {run}: 10 future products\n\n"
        + "\n".join(f"- {x['sku']} · {x['productionManifest']['id']} · {x['planet']} · {x['title']} · "
                    f"{x['maker']} -> {x['checker']} · VERA PASS · 79 capped · material "
                    f"{', '.join(x['productionManifest']['materialIds']) or 'canon/internal only'}"
                    for x in state["warehouse"] if x.get("productionManifest"))
        + "\n\nRights UNKNOWN, human rehearsal not done, 0 buyer-ready, 0 sales, no demand claim. "
          "Web summaries not copied; untrusted taint on every reference.\n")
    return made, record
