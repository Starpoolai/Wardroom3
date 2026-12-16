import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import observability as O
d=O.build(write=False);c=[]
def t(n,x):c.append((n,bool(x)))
t("trace",len(d["events"])==9 and d["events"][1]["parent_span_id"]==d["events"][0]["span_id"])
t("judge not kill","kill the trace" in d["refused"] and d["events"][-1]["kind"]=="judgment")
t("echo","read-only" in d["echoInspector"]["who"])
t("drill",d["deadManDrill"]["fired"] and "DRILL" in d["deadManDrill"]["label"])
t("drones","no brain" in d["droneTelemetry"])
t("honest",d["factory"]["sales"]==0 and d["aceInLoop"] is False)
for n,o in c:print(("PASS " if o else "FAIL ")+n)
print(f"{sum(o for _,o in c)}/{len(c)}");sys.exit(0 if all(o for _,o in c) else 1)
