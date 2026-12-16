import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import product_drills_10 as D
d=D.build(); c=[]
def t(n,x): c.append((n,bool(x)))
t("ten drills",[x["drill_id"] for x in d["drills"]]==[f"PD10-{n:02d}" for n in range(1,11)])
t("internal pass",d["counts"]=={"drills":10,"internalPass":10,"buyerReady":0,"listed":0,"sold":0,"dollars":0})
t("gates",all(x["gates"]["rights"].startswith("UNKNOWN") and not x["gates"]["buyerReady"]
  and x["gates"]["price"]=="not locked" for x in d["drills"]))
t("checker not maker",all(x["maker"]!=x["checker"] for x in d["drills"]))
t("canon recorded",all("canon:gates" in x["canonSlice"] and x["planet"] in x["canonSlice"] for x in d["drills"]))
t("cheat sheets",all(len(x["generate"]["steps"])==5 and x["distill"]["good"] and x["distill"]["bad"]
  and x["distill"]["fix"] and len(x["grade"]["acceptanceChecks"])==4
  and len(x["duplicationRecipe"])==6 for x in d["drills"]))
t("fictional only",all(x["execute"]["fictionalInputsOnly"] for x in d["drills"]))
e={x["drill_id"]:x["execute"]["evidence"] for x in d["drills"]}
t("queue",e["PD10-01"]["queue"]==["F3","F1","F2"])
t("gating caught",e["PD10-02"]["gatingCaught"]==1 and "sentiment-conditional" in d["checkerFix"])
t("inventory",[r["status"] for r in e["PD10-05"]["rows"]]==["OK","LOW","OUT"])
t("no-show math",e["PD10-06"]["ratePct"]==15.0)
t("canon bounce",e["PD10-10"]["bounced"]==["canon:gates"])
t("md",(D.FAC/"PRODUCT-DRILLS-10.md").read_text().count("## PD10-")==10)
t("honest","NOT buyer-ready" in d["honest"] and "0 sales" in d["honest"])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
