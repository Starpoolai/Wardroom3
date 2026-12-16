import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import capability_registry as R, swarm_24_more as S24
d=R.build(); c=[]; p=d["proof"]; u=p["upgrades"]
def t(n,x): c.append((n,bool(x)))
t("counts",d["counts"]["entries"]==1237 and d["counts"]["GOT_LOCAL"]==588
  and d["counts"]["PARTIAL"]==602 and d["counts"]["BLOCKED"]==47)
t("schemas",all(e["id"] and e["version"] and len(e["hash"])==64 and e["inputs"]
  and e["outputs"] and e["checker"] for e in d["entries"]))
t("unknown cost",all(e["cost"]=="UNKNOWN" and e["latency"]=="UNKNOWN" for e in d["entries"]))
t("blocked inactive",all(not e["active"] for e in d["entries"] if e["status"]!="GOT_LOCAL")
  and not p["blockedNeverActive"]["active"])
t("hot swap",p["hotSwap"]["before"]=="1.0.0" and p["hotSwap"]["after"]=="1.1.0"
  and not p["hotSwap"]["restart"])
t("rollback",not p["failedVersion"]["ok"] and p["failedVersion"]["active"]=="1.1.0")
t("refusals",all(not p[k]["ok"] for k in ("stale","duplicate","unauthorized")))
t("intent",p["intentSearch"][0]["id"]=="oc.retrieval_router")
t("broadcasts",len(p["broadcasts"]["topic:capability_global"])==2
  and all(len(p["broadcasts"][f"topic:capability:{x}"])==1 for x in ("assay","natives","drones")))
t("acks",len(p["acks"])==5 and all(a["heartbeat"]=="ACK" for a in p["acks"]))
t("drone slice","fixed lookup" in p["contexts"]["assay regular drone"]["rule"])
t("need 11",len(d["need"])==11 and len(d["alreadyGot"])==4 and len(d["discard"])==6)
t("memory labels",d["counts"]["memoryRecords"]==709
  and d["counts"]["memoryLabels"]=={"episodic":170,"procedural":432,"semantic":107})
t("promotion",u["memory"]["promotion"]["ok"] and not u["memory"]["tooFew"]["ok"]
  and not u["memory"]["unverified"]["ok"])
t("alliance",u["alliance"]["smallestCrew"]==2 and u["alliance"]["orbBudget"]==24)
t("cheap first",u["retrievalRouter"]["easy"]["stagesRun"]==["keyword"]
  and u["retrievalRouter"]["hard"]["stagesRun"][-1]=="hybrid rerank")
t("weights",u["retrievalRouter"]["weights"]["afterCheckedOutcome"]["keyword"]==1.05)
t("recall 3",len(u["decisionRecall"])==3 and all(x["trap"] for x in u["decisionRecall"]))
t("taint",u["cascadeBreaker"]["downstream"]["state"]=="QUARANTINE")
t("governor",u["governor"]["hqGrant"]["grant"]==64 and u["governor"]["noGap"]["grant"]==0)
t("overhead",u["overhead"]["beforePercent"]==72.7 and u["overhead"]["afterPercent"]<72.7
  and u["overhead"]["tokens"]=="UNKNOWN")
t("creation","capabilityRegistry" in json.loads((R.FAC/"creation_board.json").read_text())["current"]["sources"])
t("audit",json.loads((R.FAC/"master_audit.json").read_text())["trail"][-1]["audit_id"]=="MA-2026-12-16-023")
x=S24.More(); f=S24.UniversalFilter(x,json.loads((R.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=capability-registry")["count"]==13)
hist=json.loads((R.FAC/"swarm_24_more.json").read_text())["history"]["entries"]
t("lore",any(h["id"]=="2026-12-16-capability-registry" for h in hist)); x.close()
t("dream",u["dreamLane"]["measured"]=={"sparks":3,"kept":1,"verifiedPieces":1,"discarded":1}
  and u["dreamLane"]["coldLane"]["hallucination"]==0)
t("divergence",len(p["divergence"]["dreams"])==10 and len(p["divergence"]["grounded"])==2
  and p["divergence"]["package"]["manifest"]["scoreCapped"]==79
  and not p["divergence"]["mutationBudget"]["round4"]["ok"])
t("dream100",len(p["dream100"]["pipelines"])==100
  and len({x["category"] for x in p["dream100"]["pipelines"]})==10
  and all(x["scoreCapped"]==79 and x["prompts"]["dreamer"] for x in p["dream100"]["pipelines"]))
t("dream gates","expert review" in p["dream100"]["pipelines"][42]["gates"]
  and "defensive" in p["dream100"]["pipelines"][22]["gates"]
  and p["dream100"]["proof"]["manifest"]["buyerReady"] is False)
t("escalation",p["escalationRoute"]["rdNoticeFirst"]
  and len(p["escalationRoute"]["route"])==5
  and all(x["taint"]=="DREAM/UNVERIFIED" for x in p["escalationRoute"]["route"]))
h=p["harvest"]
t("harvest",h["measured"]=={"dreams":8,"extracted":6,"noiseDiscardedOnRecord":2,"groundedCandidates":1,"truthDeleted":0,"coreMemoryTouched":0} and len(h["templates"])==50 and h["convergence"]["candidate"]["name"]=="Bug Apothecary")
t("scrap heap",all(x["taint"]=="DREAM/UNVERIFIED" and x["sandboxCargo"] and not x["coreMemory"] for x in h["scrapHeap"]) and len(h["escalation"]["route"])==5)
t("harvest100",len(h["techniques100"])==100 and len({x["phase"] for x in h["techniques100"]})==5 and all(x["prompt"] and x["schema"] and x["roles"] for x in h["techniques100"]))
t("harvest gates","never purged" in h["techniques100"][65]["gates"] and "own code only" in h["techniques100"][80]["gates"] and h["phaseProofs"]["phase4Governance"]["ttl72h"]["purged"]==0 and h["phaseProofs"]["phase1Trigger"]["bannedHits"]==[])
t("direction",h["direction"]["system"].startswith("R&D") and len(h["direction"]["flow"])==7 and not h["direction"]["gateProof"]["rawToBuilders"]["ok"] and h["direction"]["gateProof"]["cleanToBuilders"]["ok"])
cc=p["clusterChannels"]
t("cluster topology",cc["topology"]["nodes"]==106 and len(cc["topology"]["clusters"])==17 and cc["topology"]["center"] is None)
t("any origin",[x["origin"] for x in cc["proof"]["pulses"]]==["ATLAS","assay Heart","veil natives","MARLO Outway","rnd ship"])
t("hq quiet",cc["proof"]["hqQuiet"]["reached"]>=80 and "command" not in cc["proof"]["hqQuiet"]["clusters"])
t("fade amplify",cc["proof"]["weakFades"]["reached"]<20 and cc["proof"]["stats"]["amplified"]>0)
t("raw scoped",cc["proof"]["rawDreamScoped"]["clusters"]==["rnd"])
t("poison replay",all(not x["ok"] for x in cc["proof"]["refused"]) and cc["proof"]["replay"]["replayReached"]==0)
t("backpressure reroute",cc["proof"]["backpressure"]["events"]>0 and cc["proof"]["reroute"]["missed"]==3 and cc["proof"]["synthesis5th"]["atPulse"]==5)
dp=p["diagnosticPulses"]
t("hq only",dp["moments"][0]["reached"]==106 and all(not r["ok"] for r in dp["refused"]))
t("bigger bigger",dp["moments"][1]["reached"]>dp["moments"][2]["reached"]>dp["moments"][3]["reached"])
t("blocked drill",dp["moments"][-1]["didNotComeBack"]>=1 and "offline" in dp["moments"][-1]["stoppedBy"] and dp["moments"][-1]["bottleneck"]["node"])
t("echo",dp["echoSearch"][0]["pulses"]==0 and all(e["echoCount"]>0 for e in dp["echoSearch"][1:4]) and dp["echoSearch"][4]["darkAreas"]==["market"])
t("introspection",dp["introspection"]["proof"]["duplicate"]["exists"] and not dp["introspection"]["proof"]["thirdQueryRefused"]["ok"] and "read-only" in dp["introspection"]["layers"]["3_scopedPermissions"]["smallWorkers"])
t("filter diag",sum(1 for r in d["filterRows"] if r["system"]=="diagnostic-pulse")==7)
t("one feature",dp["feature"]["name"]=="OC Pulse Sense" and len(dp["feature"]["wired"])>=8 and dp["schema"]=="oc-pulse-sense-v1")
og=p["organizers"]
t("organizer species",og["species"]["count"]==32 and og["species"]["planets"]==16 and len({x["name"] for x in og["species"]["people"]})==32 and all(not x["ownWorkIndex"]["miniLibrarian"] for x in og["species"]["people"]))
t("organizer pipeline",og["proof"]["topics"]["swarm.dead_letter"]==2 and len(og["proof"]["duplicates"])==1 and len(og["proof"]["quarantine"])==3 and len(og["proof"]["rawDreamRDOnly"])==2)
t("compression",max(i["fromPayloads"] for i in og["proof"]["insights"])==10 and all(i["citations"] for i in og["proof"]["insights"]))
t("hand in hand",all(h["receipt"] and h["backReceipt"] for h in og["proof"]["libraryHandoffs"]) and "namespaces" in og["species"]["handInHand"]["separate"])
t("features25",len(og["features25"])==25 and og["featureCounts"]=={"GOT_LOCAL":23,"PARTIAL":2} and og["proof"]["rollup"]["externalActions"]==0)
t("filter organizers",sum(1 for r in d["filterRows"] if r["system"]=="organizers")==37)
t("honest","0 buyer-ready" in d["honest"] and "lexical-concept not neural" in d["honest"])
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
