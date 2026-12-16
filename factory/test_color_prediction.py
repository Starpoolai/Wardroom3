#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import color_prediction as C, async_nervous_system as A, planet_sheets as PS
d=C.build(); a=A.build(); n=0
def ck(c,m):
    global n; assert c,m; n+=1; print("PASS",m)
ck(len(d["tenParts"])==10 and d["contradictions"]["pairs"]==90,"10 parts 90 pairs")
ck(d["canon"]["hue"].startswith("planet identity") and not d["canon"]["neuralWeights"],"hue identity no weights")
ck(d["recorded"]["stateUnchanged"] and d["recorded"]["passes"]==6,"recorded unchanged 6")
ck(len(d["recorded"]["planets"])==16 and all(p["deltaE"]==0 and p["shiftVector"]["h"]==0 for p in d["recorded"]["planets"]),"16 recorded velocity 0")
ck(all(p["package"]["loop_count"]==0 for p in d["recorded"]["planets"]),"loop_count every package")
s=d["simulation"]["scores"]
ck(s["heldOut"]==8 and s["learnedMeanDeltaE"]<s["plainVelocityMeanDeltaE"]<s["persistenceBaselineMeanDeltaE"],"heldout beats baselines")
ck(d["simulation"]["misses"] and all(m["deltaE"]>5 and m["cause"] and len(m["broadcastTo"])==58 for m in d["simulation"]["misses"]),"miss gap cause broadcast 58")
ck(d["memoryBank"]["rows"] and d["memoryBank"]["closestProof"],"memory bank closest")
ck(d["memoryBank"]["decay"]==.8 and d["memoryBank"]["weights"][0]<d["memoryBank"]["weights"][-1],"decay 0.8")
ck(3<=d["rules"]["topInjected"]["count"]<=5,"top 3-5 rules")
bad=next(r for r in d["rules"]["ledger"] if r["id"]=="bad-double-saturation")
ck(not bad["active"] and bad["archived"] and bad["losses"]==3,"bad rule archived")
ck(len(d["rules"]["countermeasures"])==8,"8 countermeasures")
g=d["gates"]
ck(g["entry"]["decision"]=="ENTER_LOOP" and g["entry"]["gate"]=="Entry" and g["entry"]["actionPaused"],"entry")
ck(g["stay"]["decision"]=="ENTER_LOOP" and g["stay"]["gate"]=="Stay","stay")
ck(g["emergency"]["decision"]=="CIRCUIT_BREAKER_EXIT" and g["emergency"]["package"]["loop_count"]==3,"circuit breaker 3")
ck(g["emergency"]["regime"]=="Volatile Regime" and "R&D" in g["emergency"]["escalate"],"volatile RD")
ck(g["success"]["decision"]=="EXIT_LOOP" and not g["success"]["downstream"],"single success")
ck(g["cleanExit"]["decision"]=="CLEAN_EXIT" and g["cleanExit"]["downstream"],"clean exit 2")
ck(g["graduation"]["package"]["graduated"] and g["graduation"]["package"]["consecutiveUnder2"]==10,"graduate 10 under2")
ck([x["cycleAfterGraduation"] for x in g["asyncAudits"] if x["auditDue"]]==[5,10],"async audit every 5")
ck(d["simulation"]["oscillating"]["confidence"]["level"]=="LOW","oscillating LOW")
ck(d["simulation"]["hueDrift"]["hueDriftFlag"],"hue drift flag")
ck(d["scoutStrategist"]["scout"]=="RADAR-1" and d["scoutStrategist"]["strategist"]=="Tova Meridian","scout strategist")
ck(d["filterRows"] and d["cinematicActions"] and d["historyEntries"] and d["miniLibrarianEntries"],"surfaces")
# async nervous system
p=a["proof"]; r={x["signal"]:x["decision"] for x in p["receipts"]}
ck(a["bus"]["topics"]==["sensor_input","state_shift","escalation","cargo","color"],"topics")
ck(r["SIG-color-normal"]=="REFLEX_EXECUTED_INTERNAL","reflex >=.85")
ck(r["SIG-color-anomaly"]=="CORTEX_ESCALATION" and r["SIG-low-confidence"]=="CORTEX_ESCALATION","cortex anomaly low")
ck(r["SIG-ttl"]=="DROP_TO_RD" and p["rdLog"],"ttl RD")
ck(r["SIG-external"]=="NEEDS_EXPLICIT_TAP" and r["SIG-sealed"]=="STOP_SEALED","rails")
ck(p["staleArchived"]==["SIG-stale"] and p["truthDeleted"]==0,"blackboard archive")
ck(p["finite"] and not p["daemon"] and p["duplicate"]["duplicate"],"finite idempotent")
ck(a["tokenStreaming"]["modelConnected"] is False and "PARTIAL" in a["bus"]["redis"],"partials plain")
q=PS.build()
ck(q["counts"]=={"activePlanets":16,"cheatSheets":160,"schematics":160,"dropworldActive":0},"160+160 sealed none")
ck(all(len(x["cheatSheets"])==10 and len(x["schematics"])==10 for x in q["planets"].values()),"10 and 10 each")
ck("checks" in q["planets"]["assay"]["current"]["produces"],"assay produces checks")
ck(all("Unblock" in q["planets"][p]["cheatSheets"][0]["rules"][-1] for p in ("market","patternry","printforge")),"unblock sheets")
ck(q["proof"]["allHashesExact"] and q["proof"]["auditCap"]==79 and not q["proof"]["buyerReady"],"assay real use")
ck(C.build()==d and A.build()==a and PS.build()==q,"idempotent")
print(f"color-prediction-nervous {n}/{n}")
