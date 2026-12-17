import copy, csv, tempfile, hashlib, io, json, sys, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import production_manifest as P
FAC=P.FAC; s=json.loads((FAC/"state.json").read_text())
sha=lambda b: hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
wh=[m for m in s["warehouse"] if m.get("productionManifest")]; c=[]
def t(n,x): c.append((n,bool(x)))
titles=["Agent Handoff Passport","Digital Product Provenance Passport","Canon Slice Builder Kit",
 "Human Gate Window Kit","Agent QA Bouncer Kit","Swarm Drill Pack","AI Climate Dial Cards",
 "Voice-First Shop Intake Kit","Local AI Memory Index Kit","Color-Shape Routing Board"]
t("10 future products",len(wh)==10 and [m["title"] for m in wh]==titles and s["runs"]==17
  and len(s["warehouse"])==71)
t("generic orders not built",not any(x in json.dumps([m["title"] for m in wh])
  for x in ("Quote Follow-Up","Cleaning Checklist","Household Budget","Habit Tracker")))
t("prior remix kept",len([m for m in s["warehouse"] if m.get("productRemix")])==16)
ms=[json.loads((FAC/"production_manifests"/(o["id"]+".json")).read_text()) for o in P.ORDERS]
t("ace orchestrator",all(m["orchestrator"]["who"]=="Ace" and "not the inhabitants" in m["orchestrator"]["rule"]
  and "ATLAS" in m["orchestrator"]["rule"] for m in ms)
  and all(t2["oc_seat"]!="ATLAS" for m in ms for t2 in m["pipeline_tasks"]))
t("manifests valid",all(not P.validate_manifest(m) for m in ms)
  and all(len(m["pipeline_tasks"])==5 for m in ms)
  and all(isinstance(t2["expected_output_schema"],dict) and t2["qa_pass_criteria"]
          for m in ms for t2 in m["pipeline_tasks"]))
t("style canon gates",all(m["product_metadata"]["style_guide"]["hex"].startswith("#")
  and "canon:material-supply" in m["canon_slice"] and "canon:product-remix" in m["canon_slice"]
  and m["gates"]["score_capped"]==79 and m["gates"]["rights"]=="UNKNOWN" for m in ms))
t("worker seats",all([t2["assigned_worker"] for t2 in m["pipeline_tasks"]]==
  ["CONTENT_WORKER","FORMULA_WORKER","VISUAL_WORKER","CODE_PACKAGER","QA_INSPECTOR"]
  and m["pipeline_tasks"][4]["oc_seat"]=="VERA Threshold" for m in ms))
t("gates warehouse",all(m["score_capped"]==79 and m["rights"]=="UNKNOWN" and not m["buyerReady"]
  and m["humanRehearsal"]=="not_done" and m["maker"]!=m["checker"] for m in wh))
t("hashes",all((FAC/"warehouse"/m["sku"]/n).exists()
  and sha((FAC/"warehouse"/m["sku"]/n).read_bytes())==h for m in wh for n,h in m["files"].items()))
def parses(m,o):
 out=FAC/"warehouse"/m["sku"]; ai=json.loads((out/"goods.ai.json").read_text())
 rows=list(csv.reader(io.StringIO((out/ai["csvFile"]).read_text())))
 with zipfile.ZipFile(out/"package.zip") as z: members=z.namelist(); bad=z.testzip()
 md=(out/"goods.md").read_text()
 return (rows[0]==o["fields"] and all(len(r)==len(o["fields"]) for r in rows)
   and len(members)>=6 and bad is None and ai["orchestrator"]=="Ace" and ai["sales"]==0
   and "UTCC" not in md and "No market demand claim" in md and not P.PRIVATE.search(md)
   and json.loads((out/"production-manifest.json").read_text())["manifest_id"]==o["id"])
t("files parse zip",all(parses(m,o) for m,o in zip(wh,P.ORDERS)))
t("formats honest",all(m["productionManifest"]["formats"]==["md","csv","html","json","zip"]
  and m["productionManifest"]["partialSeams"]==["PDF PARTIAL","XLSX PARTIAL"] for m in wh))
t("execution qa",all(m["productionManifest"]["execution"]["state"]=="PASS"
  and len(m["productionManifest"]["execution"]["stages"])==5 for m in wh))
mat=json.loads((FAC/"material_supply.json").read_text())
t("material counts",mat["counts"]["rawWebTopics"]==51 and mat["counts"]["keptReferences"]==51
  and mat["counts"]["organizers"]==32 and mat["counts"]["planets"]==16
  and mat["counts"]["crossPlanetLinks"]==1 and len(mat["counts"]["thinPlanets"])==11)
t("chain who",[x["step"] for x in mat["chain"]]==list(range(1,9))
  and "32 Organizers" in mat["chain"][2]["who"] and "Echo" in mat["chain"][3]["who"]
  and "VERA" in mat["chain"][4]["who"] and "librar" in mat["chain"][5]["who"].lower()
  and mat["chain"][6]["who"].startswith("Ace"))
t("no summaries",all("summary" not in r and r["taint"].startswith("untrusted")
  for p in mat["packets"].values() for r in p["references"]))
t("material per product",all(m["productionManifest"]["materialIds"] for m in wh)
  and all(m["material"]["webReferences"] for m in ms))
t("thin honest",any(m["material"]["thin"] and m["material"]["gap"] for m in ms))
_,b=P.execute_manifest(P.ORDERS[0],ms[0],16,flaw=("T2","once"))
_,q=P.execute_manifest(P.ORDERS[0],ms[0],16,flaw=("T2","always"))
t("bounce quarantine",b["state"]=="PASS" and any(x["bounces"] for x in b["stages"])
  and q["state"]=="QUARANTINE" and q["truthDeleted"]==0 and "header_exact" in str(q["exactError"]))
bad=copy.deepcopy(P.ORDERS[0]); bad["title"]="ADHD tracker"
try: P.make_manifest(bad,P.process_material(s),s); health=False
except ValueError: health=True
t("health gated",health)
again=copy.deepcopy(s); made,rec=P.run_production(again,Path(tempfile.mkdtemp()),FAC/"warehouse",sha)
t("idempotent",made==[] and len(again["warehouse"])==71
  and all(x["why"]=="already in warehouse" for x in rec["skipped"]))
t("registry",all(any(e["id"]==i for e in json.loads((FAC/"capability_registry.json").read_text())["entries"])
  for i in ("oc.production_manifest","oc.material_supply_line")))
t("bible","canon:production-manifest" in (FAC/"UNIVERSE-BIBLE.md").read_text()
  and "canon:material-supply" in (FAC/"UNIVERSE-BIBLE.md").read_text())
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
