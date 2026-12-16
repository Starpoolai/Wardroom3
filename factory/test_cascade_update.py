import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import cascade_update as C, swarm_24_more as S24, universe_bible as UB
d=C.build(); c=[]
def t(n,x): c.append((n,bool(x)))
def j(n): return json.loads((C.FAC/n).read_text())
x=S24.More(); f=S24.UniversalFilter(x,j("swarm_24_more.json"))
for s in ("job-trees","ingredient-specs","gated-validation","spatial-routing","cascade-update"):
 t(f"filter {s}",f.query(f"system={s}")["count"]>=1)
hist=j("swarm_24_more.json")["history"]
t("lore",any("cascade-job-trees" in h["id"] for h in hist["entries"]))
t("feed",any("cascade-job-trees" in h["id"] for h in hist["surfaces"]["feed"])
 and len(d["feedEntries"])==15)
x.close()
book=(C.FAC/"UNIVERSE-BIBLE.md").read_text()
t("bible book",all(k in book for k in ("system:job-trees","canon:cascade-update","system:spatial-routing")))
t("bible canon",all(k in UB.canon()["facts"] for k in ("canon:job-trees","canon:cascade-update","canon:ingredient-specs")))
reg={e["id"] for e in j("capability_registry.json")["entries"]}
t("registry",reg>={"oc.job_trees","oc.native_job_tree_mind","oc.ingredient_specs","oc.gated_validation","oc.spatial_routing","oc.cascade_update","oc.print_forge_preflight"}
 and len(reg)>=1245)
t("audit",j("master_audit.json")["trail"][-1]["audit_id"]=="MA-2026-12-16-037")
t("agents know",len(d["characterKnowledge"]["agents"])==56
 and all(v["capabilitiesRemoved"]==0 for v in d["characterKnowledge"]["agents"].values()))
t("planets natives",len(d["characterKnowledge"]["heartsNativesLibrariansSensors"])==16
 and all(v["jobTreeMind"] for v in d["characterKnowledge"]["heartsNativesLibrariansSensors"].values()))
t("no loss",d["countsAfter"]["cheatSheets"]==160 and d["countsAfter"]["truthDeleted"]==0
 and d["countsAfter"]["drafts"]==68 and d["countsAfter"]["registryEntries"]>=d["countsBefore"]["registryEntries"])
t("held",len(d["heldContradictions"])==4 and "CONTRADICTION STOP" in " ".join(d["checklist"]))
t("exact words","crush or get rid of something else" in d["ownerExact"])
t("idempotent",C.build(write=False)["hash"]==d["hash"])
t("honest",d["factory"]["sales"]==0 and "interface unchanged" in d["honest"])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(v for _,v in c)}/{len(c)}"); sys.exit(0 if all(v for _,v in c) else 1)
