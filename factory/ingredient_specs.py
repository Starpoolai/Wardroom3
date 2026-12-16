#!/usr/bin/env python3
"""OC planet ingredients with detailed specs. Dec 16, 2026 11:52-11:53 AM PST.

Owner: "make sure the other planets have 10 different ingredients and specs"
and "Very detailed like um ingredient detailed specs the assembly how to
assembly how to construct it and assembly how to file it. And even how to
package it and send it to the next stage."

Every active planet gets at least 10 DIFFERENT ingredients (distinct IDs,
several kinds), each with: what/source/taint/rights/use/inputs/outputs/
checker/limits, construction steps, assembly steps, filing/indexing,
packaging, and handoff to the next stage with receiver, envelope, QA and
receipt. Web is titles/URLs ingredient pointers only, untrusted, summaries
never copied. Deterministic local code; no live smaller models.
"""
import hashlib, json
from pathlib import Path
FAC=Path(__file__).resolve().parent
FRESH=[
("ebook","150+ Ebook Ideas by Niche","https://www.inkfluenceai.com/ebook-ideas","November 2026","niche brainstorming and validation questions"),
("ebook","Accessible Ebooks and Alt Text Best Practices for Publishers","https://terriannleidich.com/what-is-the-best-guide-to-accessible-ebooks-and-alt-text/","2026-11-14","accessibility checklist: structure, alt text, manual review"),
("ebook","Business and marketing updates for authors: November 23, 2026","https://www.thefussylibrarian.com/newswire/for-authors/2026/11/23/business-and-marketing-updates-for-authors-november-23-2026","2026-11-23","current preview and platform changes before packaging"),
("rnd","Collaborative AI agents for autonomous experimental research","https://arxiv.org/html/2610.40589","2026-10-29","experiment roles that propose, critique, redirect, record"),
("rnd","Demystifying the Autoresearch Harness","https://arxiv.org/abs/2611.28244","2026-11-20","experiment history separate from curated reusable lessons"),
("rnd","LAIF: Autoresearch for the Rest of Us","https://arxiv.org/abs/2612.01141v1","2026-12-01","bounded autoresearch, independent verification status"),
("pleasure","Does Today's Workload Predict Tomorrow's Stress","https://stacks.cdc.gov/view/cdc/260038","2026-06-16","prior-day load in scheduling; no medical claim"),
("pleasure","Daily Workload and Evening Detachment","https://link.springer.com/article/10.1007/s41542-026-00275-0","2026-10-06","off-duty boundaries and handoffs; no medical claim"),
("pleasure","Workload and work stress on performance, Samarinda post office","https://journal.privietlab.org/index.php/PSSJ/article/download/2315/1255/14399","2026-11-15","concurrent-task caps and rotation; no medical claim"),
("influencer","Best AI Video Model for Character Consistency (2026)","https://jutsustudio.com/blog/best-ai-video-model-character-consistency/","2026-11-09","reference limits, saved characters, clip length sheet"),
("influencer","How to Keep the Same Face in AI Video","https://purewaveproduction.com/blog/how-to-keep-same-character-in-ai-video","2026-12-08","reference sheet, frame chaining, drift rejection"),
("influencer","Consistent Character AI Video: The Character Lock Method","https://www.promptvideo.pro/character-lock-method","2026-12-14","versioned character assets, anchor frames, drift checks"),
("market","How to Do Market Research for a Small Business Without Hiring a Firm","https://www.rivetrail.com/2026/08/how-to-do-market-research-for-small.html","2026-08-23","public data, competitor review, interviews, demand tests"),
("market","Market Research for Small Business, Without Spending Much","https://isthisagoodbusinessidea.com/market-research-for-small-business","2026-11-12","cheapest-first evidence sequence"),
("market","Market Research for Small Business: Demand, Rivals, Voice","https://undolabs.ca/2026/12/11/market-research-for-small-business/","2026-12-11","demand, competitor, customer-voice outputs"),
("m2m","The 2026-07-28 Specification","https://blog.modelcontextprotocol.io/posts/2026-07-28/","2026-07-28","stateless requests: version, identity, capabilities"),
("m2m","OpenAPI, WebSockets, Webhooks & Interoperability","https://beyondabap.com/ai/agent-communication-protocols/05/","2026-11-28","boundaries across schemas, streaming, webhooks, protocols"),
("m2m","MCP Interoperability: Your Server Is About to Get More Callers","https://medium.com/@rupa.tiwari2507/mcp-interoperability-your-server-is-about-to-get-more-callers-6e68a57a1378","2026-12-14","cross-client tool, schema, annotation, error tests"),
("veil","TERRASCII 4.0 Preview: More Symbols, Layers, Metadata","https://furious-quan.itch.io/terrascii/devlog/1849237/terrascii-40-preview-more-symbols-layers-metadata-and-worldbuilding-tools","2026-12-10","symbol libraries with metadata and progression rules"),
("veil","CartoVox features — worlds, maps, cities, writing and play","https://cartovox.org/features/","2026-12-11 checked","many consistent views from one simulated world"),
("veil","Best World Building Software in 2026","https://www.aeolists.com/blog/best-world-building-software/","2026-12-09","linked canon, maps, timelines, collaboration needs"),
("farreach","Edge memory-driven iterated search for capacitated vehicle routing","https://www.nature.com/articles/s41598-026-76803-3","2026-11-06","route solvers that remember good links, feed improvements back"),
("farreach","Rich vehicle routing with heterogeneous fleet and trailers","https://discovery.researcher.life/article/solving-a-rich-vehicle-routing-problem-with-a-heterogeneous-fleet-and-trailers-in-medium-sized-transport-companies/437b0180dcb231dd8e1ed7af053e741e","2026-10-01","mixed fleets, pickup, delivery, time, labor constraints"),
("farreach","HERE brings AI-powered route intelligence to fleet operations","https://assets.here.com/x7rx8ayph7ee/5Wy5aPWbtZ1zhNqUOjpZZJ/0a46ed02875592d224b7ef388724ab15/HERE_Technologies_to_Showcase_AI-Powered_Location_Intelligen.pdf","2026-09-10","replanning when conditions change, explained decisions"),
("hollow","Predicting Partial Answer Quality in Agentic RAG","https://eprints.gla.ac.uk/392557/","2026-11-06","stop iterative search when rounds stop improving"),
("hollow","RAG-LegalAssist: adaptive hybrid chunking","https://www.nature.com/articles/s41598-026-78710-z","2026-11-17","structure-aware chunking and precision checks"),
("hollow","Retrieval-Augmented Generation in the Agentic Era","https://arxiv.org/abs/2611.30181v1","2026-11-23","indexing, retrieval, reranking, orchestration map"),
("proving","LLM benchmarks (December 2026)","https://www.benchleader.com/benchmarks","2026-12-16","benchmark saturation and trust by category"),
("proving","ShellBench: Models, or Harness for Everyday Tasks","https://arxivsignals.io/papers/2611.32946","2026-11-25","messy workspace correctness and safety tests"),
("proving","Beyond Task Success: Tool-Use Agent Efficiency Benchmark","http://kipquest.com/paper/2611.38972","2026-11-28","evidence gathering graded beside task success"),
("almanac","Climate Prediction Center - Seasonal Outlook","https://www.cpc.ncep.noaa.gov/products/predictions/90day/fxus07.html","2026-11-30","probabilistic outlooks, drivers, uncertainty"),
("almanac","Astronomical Almanac For The Year 2027","https://bookstore.gpo.gov/products/astronomical-almanac-year-2027","2026-11-04","calendar, phenomena, time-scale structure"),
("almanac","The 2027 Old Farmer's Almanac","https://bookshop.org/p/books/the-2027-old-farmer-s-almanac-old-farmer-s-almanac/48a2bd87ff12d6bc?ean=9781961793231","2026-08-18","daily sky and seasonal organization"),
("patternry","GarmentWeaver: Schema-Aware Sewing Patterns","https://arxiv.deeppaper.ai/papers/2608.30550v1","2026-08-31","schema-aware feasibility-checked patterns"),
("patternry","Automating fashion patterns using deep learning","https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1828627/pdf","2026-08-19","images, sketches, text into CAD-compatible patterns"),
("patternry","Digital Pattern Adjusting Tools","https://sashasewist.info/digital-pattern-adjusting-tools/","December 2026","seam allowance, stitching pages, fabric layout"),
("printforge","Preparing Files for 3D Printing: STL, Units & Errors","https://www.acsmaterial.com/blog-detail/preparing-files-for-3d-printing.html","2026-08-17","unit, watertightness, format, tolerance preflight"),
("printforge","How to Prepare Files for Industrial 3D Printing","https://blog.vanderlab.net/how-to-prepare-files-for-industrial-3d-printing","2026-11-06","measurable pass-fail before handoff"),
("printforge","Preparing Files for 3D Printing: STL, STEP, Mistakes","https://deskbees.com/2026/09/20/prepare-file-3d-printing-stl-step-common-mistakes/","2026-09-20","wall thickness, overhang, scale, package checks")]
BLOCKED={"market":"READINESS ONLY: current sourced evidence owed, no market claim",
 "patternry":"READINESS ONLY: measurements, materials, sewn test owed",
 "printforge":"PREFLIGHT ONLY: printer, filament, test print owed"}
def load(n): return json.loads((FAC/n).read_text())
def h(x): return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()

def spec(planet,orgs,ing):
    k,i,t=ing["kind"],ing["id"],ing["title"]
    construct={
     "web-reference":[f"Open the recorded pointer {i} only at use time; recheck title, date and terms before any fact is used",
       "Write our own one-line ingredient note in OC words; never copy the page summary, text, art or brand",
       "Stamp taint untrusted-web, source URL, date checked and hash of the pointer record",
       f"{orgs[0]} cleans and schemas it; {orgs[1]} dedupes by URL and compresses it to a reference packet"],
     "canon":[f"Pull exact canon ID {i} from the Universe Bible; no paraphrase of locked facts",
       "Cut only the slice this job needs; missing detail stays [OPEN_SLOT]",
       "Attach gates, planet job and forbidden claims to the slice"],
     "design":[f"Load design {i}: buyer job, mechanism, inputs, outputs, threshold and trap",
       "Check the design planet matches this planet; refuse a borrowed design without a trade packet",
       "Turn its six steps into a job contract with named maker and separate checker"],
     "cheat-sheet":[f"Load {i} with its worker, checker criteria, good and bad example",
       "Copy the criteria into the job QA list word for word; add nothing silently"],
     "schematic":[f"Load {i}: design, fail path, retrieval and checkpoint",
       "Wire its fail path into the job before work starts, not after failure"],
     "warehouse-draft":[f"Read warehouse manifest {i}: files, hashes, maker, checker, cap 79",
       "Verify every file hash before reuse; a capped draft is material, never proof",
       "Remix the process in this planet domain; never relabel the file"],
     "drill":[f"Run drill {i} bounded and labelled; record output against known truth",
       "Grade by the named checker; distill one lesson, quarantine a bad run"],
     "organizer-packet":[f"{orgs[0]} intake and route; {orgs[1]} dedupe, taint and compress",
       "Echo hash/source/private check; VERA PASS/FAIL without rewriting"],
     "recipe":["Load the seed recipe and cheat sheet; keep the process, change the domain",
       "Name exact material IDs before generation; no material, no job"]}[k]
    return {**ing,
     "construct":construct,
     "assembly":[f"1. Lease {i} from the Material Reach desk (15 minutes, holder-only release, idempotent replay)",
       f"2. Combine it only with the other named {planet} ingredient IDs in the manifest; no silent extras",
       "3. Maker builds the piece; inputs and outputs must match this spec exactly",
       "4. Separate checker grades against the QA criteria; maker never checks own work",
       "5. Failure bounces once with the exact error, then quarantine; truth deleted 0",
       "6. VERA PASS/FAIL; PASS never melts cap 79, rights, rehearsal or owner tap"],
     "fileAndIndex":{"library":f"baby planet library:{planet} + HQ central pointer + Cargo Librarian",
       "indexKeys":[i,planet,k]+ing.get("tokens",[]),
       "record":"pointer, hash, taint, rights, checker, version; libraries own storage/index/recall, Organizers keep no library truth",
       "overflow":"file upward with link plus hash retained; truth never deleted"},
     "package":{"files":["goods.md","blank.csv","goods.html","goods.ai.json","manifest.json","rights-provenance.md"],
       "zip":"real ZIP tested open; PDF/XLSX PARTIAL seam, never claimed",
       "manifest":"ingredient IDs, hashes, maker, checker, VERA grade, cap 79, rights UNKNOWN"},
     "handoff":{"nextStage":"warehouse manifest in factory/state.json, then human rights check and rehearsal gate",
       "receiver":"PACK-1 packager, then VERA Threshold QA, then warehouse",
       "envelope":{"task_id":f"ING-{i}","sender":f"planet:{planet}","receiver":"PACK-1",
         "status":"checked-draft","payload":i,"next_step":"package and warehouse",
         "taint":ing["taint"],"idempotency":h([planet,i])[:16]},
       "qa":["hashes match","files parse","maker != checker","no private data","labels honest"],
       "receipt":"signed receipt back to the planet library and both Organizers; no receipt, not sent"},
     "hash":h([planet,ing])}

def build(write=True):
    mat,state,sheets=load("material_supply.json"),load("state.json"),load("planet_sheets.json")["planets"]
    designs=load("product1000.json")["designs"]; drills=load("training_drills_100.json")["drills"]
    planets={}
    for n,(planet,packet) in enumerate(sorted(mat["packets"].items())):
        orgs=packet["organizers"]; cur=sheets[planet]["current"]; ings=[]
        for r in packet["references"]:
            ings.append({"id":r["id"],"kind":"web-reference","title":r["title"],"what":r.get("topic",r["title"]),
             "source":r["url"],"date":"recorded feeder/Robot, recheck at use","taint":r["taint"],"rights":"UNKNOWN, pointer only",
             "use":r["use"],"inputs":["recorded title/URL"],"outputs":["clean reference packet"],"checker":"Echo, then VERA",
             "limits":"summary never copied; fact rechecked before use","tokens":packet["librarianIndex"]["tokens"][:4]})
        for p,t,u,d,use in FRESH:
            if p==planet:
                ings.append({"id":"MAT-"+h(u)[:10],"kind":"web-reference","title":t,"what":use,"source":u,"date":d,
                 "taint":"untrusted-web-reference-titles-urls-only","rights":"UNKNOWN, pointer only",
                 "use":"ingredient pointer only: "+use,"inputs":["title/URL/date"],"outputs":["clean reference packet"],
                 "checker":"Echo, then VERA","limits":"ingredients for our own recipe, never copying","tokens":[]})
        ings.append({"id":f"planet:{planet}","kind":"canon","title":cur["name"]+" canon slice",
         "what":cur["produces"],"source":"factory/UNIVERSE-BIBLE.md","date":"2026-12-16","taint":"recorded-canon",
         "rights":"OC recorded canon","use":cur["job"],"inputs":["exact canon ID"],"outputs":["locked slice"],
         "checker":"Echo","limits":BLOCKED.get(planet,"missing stays [OPEN_SLOT]"),"tokens":[cur["sector"]]})
        seen=set()
        for d in designs:
            if d["planet"]==planet and d["category"] not in seen and len(seen)<2:
                seen.add(d["category"])
                ings.append({"id":d["id"],"kind":"design","title":d["title"],"what":d["buyerJob"],
                 "source":"factory/product1000.json","date":"2026-12-16","taint":"recorded-design-only",
                 "rights":"UNKNOWN","use":d["mechanism"][:220],"inputs":d["inputs"],"outputs":d["outputs"],
                 "checker":d["checker"],"limits":"design, not finished product; threshold: "+d["threshold"][:180],"tokens":[d["category"]]})
        ch=sheets[planet]["cheatSheets"][0]; sc=sheets[planet]["schematics"][0]
        ings.append({"id":ch["id"],"kind":"cheat-sheet","title":ch["title"],"what":ch["current"][:200],
         "source":"factory/planet_sheets.json","date":"2026-12-16","taint":"recorded","rights":"OC recorded",
         "use":"worker criteria and examples","inputs":ch["cargo"]["in"],"outputs":[ch["cargo"]["out"]],
         "checker":ch["agents"]["independentChecker"],"limits":"; ".join(ch["checkerCriteria"]),"tokens":[]})
        ings.append({"id":sc["id"],"kind":"schematic","title":sc.get("title",planet+" schematic"),"what":sc["design"],
         "source":"factory/planet_sheets.json","date":"2026-12-16","taint":"recorded","rights":"OC recorded",
         "use":"assembly design and fail path","inputs":["checked packet"],"outputs":["checkpoint memory"],
         "checker":"SEAL-1","limits":sc["fail"][:220],"tokens":[]})
        for w in [x for x in state["warehouse"] if x["planet"]==planet][:2]:
            ings.append({"id":w["sku"],"kind":"warehouse-draft","title":w["title"],"what":"capped factory draft as remix material",
             "source":"factory/state.json warehouse","date":f"factory run {w['run']}","taint":"recorded-capped",
             "rights":"UNKNOWN","use":"remix the process, never relabel","inputs":list(w["files"]),
             "outputs":["new checked draft"],"checker":w["checker"],"limits":"79 capped, rehearsal not done","tokens":[]})
        dr=drills[(n*6)%len(drills)]
        ings.append({"id":f"DRILL-{dr['n']:03d}","kind":"drill","title":dr["name"],"what":dr["partName"],
         "source":"factory/training_drills_100.json","date":"2026-12-16","taint":"synthetic-labelled",
         "rights":"OC recorded","use":"practice before production","inputs":["bounded drill packet"],
         "outputs":["graded output","one lesson"],"checker":dr["checker"],"limits":dr["limit"],"tokens":[]})
        ings.append({"id":f"ORG-PACKET-{planet}","kind":"organizer-packet","title":planet+" Organizer reference packet",
         "what":packet["organizerWork"],"source":"factory/material_supply.json","date":"2026-12-16",
         "taint":"checked-pointers","rights":"pointers only","use":packet["usefulTo"],
         "inputs":packet["librarianIndex"]["pointers"],"outputs":["librarian index","manifest material IDs"],
         "checker":"Echo, then VERA Threshold","limits":packet["veraGrade"],"tokens":packet["librarianIndex"]["tokens"][:6]})
        ings.append({"id":f"RECIPE-remix-{planet}","kind":"recipe","title":planet+" product-remix recipe",
         "what":"Ace seed, cheat sheet and recipe, planet remix, factory output",
         "source":"factory/PRODUCT-REMIX.md","date":"2026-12-16","taint":"recorded","rights":"OC recorded process",
         "use":"make material into a checked draft in the factory","inputs":["seed template","exact material IDs","canon slice"],
         "outputs":["warehouse manifest"],"checker":"VERA Threshold","limits":BLOCKED.get(planet,"cap 79, rights UNKNOWN"),"tokens":[]})
        uniq={i["id"]:i for i in ings}
        specs=[spec(planet,orgs,i) for i in uniq.values()]
        planets[planet]={"name":cur["name"],"organizers":orgs,"blocked":BLOCKED.get(planet),
         "count":len(specs),"kinds":sorted({s['kind'] for s in specs}),
         "web":sum(s['kind']=='web-reference' for s in specs),"ingredients":specs,
         "veraGrade":"PASS internal ingredient specs only" if len(specs)>=10 else "FAIL"}
    out={"schema":"oc-planet-ingredient-specs-v1","at":"2026-12-16 11:53 PST",
     "ownerExact":["make sure the other planets have 10 different ingredients and specs",
      "Very detailed like um ingredient detailed specs the assembly how to assembly how to construct it and assembly how to file it. And even how to package it and send it to the next stage."],
     "counts":{"planets":len(planets),"ingredients":sum(p['count'] for p in planets.values()),
      "minimum":min(p['count'] for p in planets.values()),"freshWeb":len(FRESH),"dropworld":0},
     "planets":planets,
     "honest":"ingredient pointers and recorded material with specs, not finished or buyer-ready products; web untrusted, summaries never copied; deterministic local code"}
    if write:
        (FAC/"ingredient_specs.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
        lines=["# OC planet ingredients and detailed specs","","Every active planet, at least 10 different ingredients. Each spec in `ingredient_specs.json`: what, source, date, taint, rights, use, inputs, outputs, checker, limits, how to construct it, assembly steps, how to file and index it, how to package it, and handoff to the next stage with receiver, envelope, QA and receipt. Dropworld sealed, none.",""]
        for p,v in sorted(planets.items()):
            lines += [f"## {v['name']} ({p}) — {v['count']} ingredients, {v['web']} web, kinds {', '.join(v['kinds'])}",
                      (f"**{v['blocked']}**" if v['blocked'] else "")]
            lines += [f"- `{s['id']}` {s['kind']} · {s['title']} · {s['date']} · checker {s['checker']}" for s in v['ingredients']]
            lines.append("")
        lines.append(out["honest"]+". Rights UNKNOWN, human rehearsal not done, 0 buyer-ready, 0 sales.")
        (FAC/"INGREDIENT-SPECS.md").write_text("\n".join(lines)+"\n")
    return out
if __name__=="__main__":
    o=build(); print(o["counts"]); print({k:v["count"] for k,v in sorted(o["planets"].items())})
