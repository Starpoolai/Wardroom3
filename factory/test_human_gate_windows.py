#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import human_gate_windows as H
d=H.build(); p=d["proof"]; n=0
def ck(c,m):
    global n; assert c,m; n+=1; print("PASS",m)
ck(len(d["tenParts"])==10 and d["contradictions"]["pairs"]==90,"10 parts 90 pairs")
ck(set(d["modes"])=={"flow","watch","hold","approve"},"four modes")
ck(len(d["windows"])==6,"six windows")
ck(p["packet"]=="NPD-4411EDDA" and p["flowMoved"]==5,"real packet flowed 5")
ck(all(f["truth"]["rights"]=="UNKNOWN" and not f["truth"]["buyerReady"] for f in p["flowSteps"]),"labels stay")
ck(p["watch"]["label"]=="recorded" and not p["watch"]["live"],"watch recorded")
ck(p["watch"]["decision"]["decision"]=="FLOW_WATCHING","watch flows")
ck(p["hold"]["decision"]=="HELD" and p["otherLaneStillFlows"]["decision"]=="FLOW","hold one lane")
ck(p["approve"]["decision"]=="FLOW_APPROVED_INTERNAL","approve internal")
ck(all(v["decision"]=="NEEDS_EXPLICIT_TAP" for v in p["externalWithoutTap"].values()),"external tap")
ck(not p["externalWithTap"]["executedHere"],"nothing external ran")
ck(p["sealed"]["decision"]=="STOP" and p["badHash"]["decision"]=="STOP","safety decides")
ck(d["display"]["sameInterface"] and not d["display"]["indexHtmlChanged"],"same interface")
ck(len(d["filterRows"])>=11 and d["historyEntries"] and d["cinematicActions"],"filter history cinematic")
e=d["improvementWays"]["way1"]
ck(not e["sent"] and e["recipientInOC"] is None and e["product"]["sku"]=="OCF-8B292DA3","way1 email packet not sent")
ck(e["complete"] and e["missing"] and e["voiceReadout"]["placeholder"],"close final window")
ck(d["improvementWays"]["way2"]["status"]=="pending his words","way2 pending")
ck(H.build()==d,"idempotent")
print(f"human-gate-windows {n}/{n}")
