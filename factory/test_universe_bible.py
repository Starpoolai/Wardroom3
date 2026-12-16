import copy,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import universe_bible as U
d=U.build(); p=d["proof"]; c=[]
def t(n,x): c.append((n,bool(x)))
t("batch 3-8",3<=len(p["batch"]["worker_jobs"])<=8)
t("roles formats",{j["role"] for j in p["batch"]["worker_jobs"]}==U.ROLES and {j["deliverable_format"] for j in p["batch"]["worker_jobs"]}==U.FORMATS)
t("3 checks",all(len(j["acceptance_checks"])==3 for j in p["batch"]["worker_jobs"]))
t("delta gated",p["batch"]["universe_delta"]["status"]=="PROPOSED_OWNER_GATE" and not p["batch"]["universe_delta"]["added"])
t("slices locked",all([f["id"] for f in x["locked_canon_slice"]]==x["job"]["inputs_needed"] for x in p["packets"]))
t("passed quarantine",d["counts"]=={"jobs":4,"passed":3,"quarantined":1,"bounced":2})
t("bounce fixed",any(x["job_id"]=="UB-002" and x["bounces"] for x in p["results"]))
t("quarantine exact",p["quarantine"][0]["job_id"]=="UB-003" and "invented_faction" in str(p["quarantine"][0]["exactError"]))
t("open slot hooks",all("[OPEN_SLOT]" in x["product"] and len(x["canon_hooks"])==3 for x in p["results"]))
t("cross links",len(p["batch"]["cross_links"])==3)
t("maker checker",all(x["maker"]!=x["checker"] for x in p["results"]))
t("vera separate",all("3 strikes" in x["vera"] for x in p["results"]))
t("unknown canon refused",bool(U.validate_batch({**p["batch"],"worker_jobs":[{**p["batch"]["worker_jobs"][0],"inputs_needed":["canon:nope"]}]+p["batch"]["worker_jobs"][1:]},U.canon())))
t("honest",d["factory"]["drafts"]==42 and "no live smaller" in d["honest"] and d["factory"]["sales"]==0)
t("research",len(d["research"]["sources"])==3)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
