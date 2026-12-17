import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import orbital_cycle_learning as O, swarm_24_more as S24, universe_bible as UB
d=O.build(); c=[]
def t(n,x): c.append((n,bool(x)))
def j(n): return json.loads((O.FAC/n).read_text())
t("hq middle",d["planets"]["command"]["radius"]==0 and d["planets"]["command"]["periodTicks"] is None)
t("own circles",len({v["radius"] for k,v in d["planets"].items() if k!="command"})==15
  and all(v["trackFixed"] and not v["planetFixed"] for k,v in d["planets"].items() if k!="command"))
t("phase",all(0<=v["phase"]<1 and abs(v["sin"]**2+v["cos"]**2-1)<1e-5
  for k,v in d["planets"].items() if k!="command"))
t("programs",d["counts"]=={"activePlanets":16,"programs":66,"nativeLoops":16,"shipLoops":16,
  "dronePools":16,"jobPackets":18,"pairCycles":105})
t("drones bounded",all(not x["brain"] and not x["spark"] and not x["independentDecisions"]
  for x in d["programs"] if x["kind"]=="bounded drone pool"))
t("comet packet",next(x for x in d["programs"] if x["kind"]=="comet job packet")["spark"] is False)
t("program cycles",all(x["periodTicks"]>0 and 0<=x["phase"]<1 and x["workPhase"]
  for x in d["programStatesAt4605"]))
c16=next(x for x in d["learning"]["curve"] if x["samplesPerPair"]==16)
t("learn faster",c16["cycleAware"]["maeUnits"]==0.901 and c16["noCycle"]["maeUnits"]==244.763)
t("window hit",c16["cycleAware"]["windowHitRate"]==1.0 and c16["cycleAware"]["brushCaught"]==59
  and c16["noCycle"]["windowHitRate"]==0.585)
t("samples needed",d["learning"]["samplesNeededMae5Units"]["cycleAware"]==16
  and d["learning"]["samplesNeededMae5Units"]["noCycle"] is None)
t("prior separate",d["learning"]["analyticPrior"]["maeUnits"]==0
  and "not learning" in d["learning"]["analyticPrior"]["reading"])
t("loop",len(d["learningLoop"]["jobs"])==3 and all(x["independentProof"]["checker"]=="Echo"
  and x["act"]["bothPlanetsDecide"] and not x["act"]["autoConnect"] for x in d["learningLoop"]["jobs"]))
t("planning",d["planning"]["backbone"]["allHQReachable"]
  and not d["planning"]["backbone"]["breaksFromDistance"]
  and d["planning"]["bottleneck"]["hqRoutesUsingIt"]>=1
  and d["planning"]["example"]["prepareMaterialByTick"]==209)
t("relative",d["planning"]["example"]["relative"]["synodicPeriodTicks"]>0
  and d["planning"]["example"]["relative"]["nextBrush"]["startTick"]==329)
t("natives know",len(d["nativeAgentMind"])==16
  and all(v["capabilitiesRemoved"]==0 for v in d["nativeAgentMind"].values()))
b=d["badCases"]
t("bad sealed",b["sealed"]["sealed"] and b["sealedState"]["refused"])
t("bad period",b["wrongPeriod"]["wrongPeriodMae"]>100*b["wrongPeriod"]["truePeriodMae"])
t("bad gates",not b["autoConnect"]["ok"] and not b["gateBypass"]["ok"] and not b["rawDream"]["ok"]
  and b["unknownPlanet"]["refused"] and b["negativeHorizon"]["refused"])
t("exact words","learn faster" in d["ownerExact"][1] and "orbit around" in d["ownerExact"][1])
t("registry",any(e["id"]=="oc.orbital_cycle_learning" for e in j("capability_registry.json")["entries"]))
t("audit",j("master_audit.json")["trail"][30]["audit_id"]=="MA-2026-12-16-031")
t("bible","canon:orbital-cycle-learning" in UB.canon()["facts"]
  and "system:orbital-cycle-learning" in (O.FAC/"UNIVERSE-BIBLE.md").read_text())
x=S24.More(); f=S24.UniversalFilter(x,j("swarm_24_more.json"))
t("filter",f.query("system=orbital-cycle-learning")["count"]>=1)
hist=j("swarm_24_more.json")["history"]
t("lore feed",any("cascade-orbital-cycle-learning" in h["id"] for h in hist["entries"])
  and any("cascade-orbital-cycle-learning" in h["id"] for h in hist["surfaces"]["feed"])); x.close()
t("cascade",any(a["id"]=="orbital-cycle-learning" for a in j("cascade_update.json")["additions"])
  and "live display bridge" in json.dumps(j("cascade_update.json")["heldContradictions"]))
p=d["practicalMechanics"]; i=d["integrityChaos"]
t("staging",p["predictiveStaging"]["usableWindowTicks"]=={"staged":143,"baseline":23})
t("slingshot",p["slingshot"]["compressedBytes"]<p["slingshot"]["rawBytes"]
  and all(x["ok"] for x in p["slingshot"]["checked"]))
t("resonance",len(p["resonance"]["realRatios"])==8
  and p["resonance"]["batchProof"]["scheduledWakeups"]==2)
t("state json",len(p["stateJson"])==16 and len(p["programStateJson"])==66
  and p["stateJson"]["m2m"]["radius"]==370)
t("lane consent",p["proximityLane"]["bothYes"] and len(p["proximityLane"]["alwaysReachable"])==3
  and p["proximityLane"]["gracefulClose"]["truthDeleted"]==0)
t("tuning",p["tuning"]["jobThreshold"]["ok"] and not p["tuning"]["planetCircleRefused"]["ok"])
t("chaos",i["integrationTicks"]==1001 and i["chaosTick450"][2]["backboneStillConnected"]==106
  and i["circuitBreaker"]["state"]=="closed" and i["schema"]["malformedQuarantined"])
t("locks deps",not i["writeLock"]["deadlock"] and i["dependencyCascadeAudit"]["tracksMatchDisplay"]
  and not i["dependencyCascadeAudit"]["todoInModule"])
t("idempotent",O.build(write=False)["hash"]==d["hash"])
t("honest",d["factory"]["sales"]==0 and d["factory"]["drafts"]==71
  and "no neural" in d["honest"] and "unchanged" in d["architecture"]["interface"])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(v for _,v in c)}/{len(c)}"); sys.exit(0 if all(v for _,v in c) else 1)
