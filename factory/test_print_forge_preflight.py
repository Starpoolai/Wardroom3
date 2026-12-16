import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import print_forge_preflight as P
d=P.build();c=[]
def t(n,x):c.append((n,bool(x)))
t("static",d["proof"]["staticPass"] and d["gates"]["schemaStaticGeometry"]=="PASS")
t("scad","$fn=64" in d["openscad"] and "cube([x,y,z])" in d["openscad"])
t("tools honest",d["tools"]=={"openscad":None,"prusaSlicer":None,"trimesh":False})
t("blocked",all(str(d["gates"][k]).startswith("BLOCKED") for k in d["gates"] if k!="schemaStaticGeometry"))
t("bad",all(d["proof"]["badCases"]) and len(d["proof"]["badCases"])==6)
t("strikes",d["proof"]["repairThreeStrikes"]["fate"]=="MARLO/human hold" and d["proof"]["repairThreeStrikes"]["truthDeleted"]==0)
t("gates",d["workOrder"]["rights"]=="UNKNOWN" and d["factory"]["sales"]==0)
t("job tree",d["jobTree"]["planet"]=="printforge")
t("cascade",any(a["id"]=="print-forge" for a in json.loads((P.FAC/"cascade_update.json").read_text())["additions"]))
t("honest","no STL" in d["honest"])
for n,ok in c:print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(v for _,v in c)}/{len(c)}");sys.exit(0 if all(v for _,v in c) else 1)
