import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import native_worker_upgrade as N
d=N.build(write=False);p=d["proof"];c=[]
def t(n,x):c.append((n,bool(x)))
t("16 triads",len(d["triads"])==16 and d["dropworld"]=="sealed")
t("better",p["upgradedMoves"]<p["baselineMoves"] and p["upgradedLaps"]<p["baselineLaps"])
t("vera",p["veraPass"]==6 and p["lessonReused"] and p["aceInLoop"] is False)
t("drones",all("no brain" in x["regularDrones"] for x in d["triads"].values()))
t("deterministic first",all(r["upgraded"]["modelTurns"]==0 for r in p["rows"]))
t("honest",d["factory"]["sales"]==0 and d["capabilitiesRemoved"]==0)
for n,o in c:print(("PASS " if o else "FAIL ")+n)
print(f"{sum(o for _,o in c)}/{len(c)}");sys.exit(0 if all(o for _,o in c) else 1)
