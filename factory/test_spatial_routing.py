import copy,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import spatial_routing as S
d=S.build(); c=[]
def t(n,x): c.append((n,bool(x)))
t("config valid",d["validation"]["ok"] and d["validation"]["planets"]==16 and d["validation"]["moons"]==48)
t("real fixed tracks",all(p["track"]["fixed"] and p["center"]=="command" for p in d["config"]["planets"]))
t("moving state",d["stateAtBrush"]["planets"]["m2m"]["x"]!=d["stateAtFarthest"]["planets"]["m2m"]["x"] and d["stateAtBrush"]["planets"]["m2m"]["velocity"]["x"]!=0)
t("brush no auto",any(x["pair"]==["farreach","m2m"] for x in d["stateAtBrush"]["brush"]) and all(not x["autoConnect"] for x in d["stateAtBrush"]["brush"]))
t("moons bounded",len(d["stateAtBrush"]["moons"])==48 and all(not m["brain"] and not m["spark"] for m in d["config"]["moons"] if m["kind"]=="bounded-drone-pool"))
t("comet packet",not d["comet"]["packet"]["sparkBeing"] and all(x["planetRadius"]==370 for x in d["comet"]["packet"]["jobGravity"]))
t("lease duplicate",d["comet"]["firstLease"]["ok"] and not d["comet"]["duplicateWork"]["ok"] and d["comet"]["released"]["ok"])
t("dry run 50",d["dryRun"]["ticks"]==50 and len(d["dryRun"]["telemetry"])==50 and all(x["hqReachable"] and x["clusterNodesReached"]==106 for x in d["dryRun"]["telemetry"]))
t("far connected",d["farthest"]["m2mFarreachUnits"]>800 and d["farthest"]["clusterNodesReached"]==106 and d["farthest"]["m2mToHQ"]["path"][-1]=="command Heart")
t("payloads unknown weight",set(d["config"]["payloadSchemas"])=={"checked-knowledge","diagnostic-pulse","cargo","comet-job"} and all(p["computeWeight"]=="UNKNOWN" for p in d["config"]["planets"]))
bad=copy.deepcopy(d["config"]); bad["planets"][1]["autoConnect"]=True
t("bad config",not S.validate(bad)["ok"])
t("honest","live tick UNKNOWN" in d["honest"] and "no server" in d["redTeam"][4])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
