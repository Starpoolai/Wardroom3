"""Central observability, Dec 16, 2026. Ingredients only from outside
three-layer material, merged into existing spans, Pulse Sense, Master Audit,
Echo/HQ questions, filter/dashboard, resilience and color telemetry.
Red team: no Redis/Kafka/ClickHouse/Grafana/WebSockets/containers claimed;
tick-bounded vitals, only HQ system-wide heartbeat; drones have no minds;
recorded decision summary not invented thought; kill trace refused (judge);
restart container refused (lease expiry/requeue); truth never deleted.
"""
import hashlib, json
from pathlib import Path
FAC=Path(__file__).parent
j=lambda n: json.loads((FAC/n).read_text())
sha=lambda x: hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()[:12]
def build(write=True):
    si=j("system_integration.json"); pr=j("agent_promotion_proof.json"); case=si["disputes"][0]
    events=[]; parent=None
    def ev(kind,agent,task,status,detail,tick):
        nonlocal parent
        e={"trace_id":"TRACE-PUZZLE-001","span_id":"SPAN-"+sha([kind,agent,tick,detail]),
           "parent_span_id":parent,"timestamp":"2026-12-16","tick":tick,"kind":kind,
           "agent":agent,"role":task,"status":status,"color":{"WORKING":"green","IDLE":"green","BLOCKED":"yellow","ERROR":"red"}[status],
           "memory":"recorded caps","tokenComputeBurn":"recorded proof seconds or UNKNOWN",
           "snapshot":{"inputHash":sha(detail),"decisionSummary":str(detail)[:240],"outputSchema":"strict JSON packet"}}
        events.append(e); parent=e["span_id"]; return e
    ev("hq_order","ATLAS","command","WORKING",si["puzzle"]["hqOrder"],1)
    for i,p in enumerate(si["puzzle"]["pieces"],2):
        ev("handoff",p["grabbedBy"],p["piece"],"WORKING",p,i)
    ev("check","VERA Threshold","checker","IDLE","PASS packets, gates stop",5)
    ev("loop",case["parties"][0],"maker","BLOCKED",case["loopEvidence"],6)
    ev("hq_halt","ATLAS","command","BLOCKED",case["hqHalt"],7)
    ev("judge_travel",case["judge"]["who"],"rotating judge","WORKING",case["judge"],8)
    ev("judgment",case["judge"]["who"],"judge","IDLE",case["verdict"],9)
    drill={"label":"LABELLED DRILL","switch":"dead-man: lease heartbeat missed 3 ticks",
      "fired":True,"action":"lease expired, last unacknowledged task re-queued, agent stood down on record; no container restart, cargo preserved"}
    d={"schema":"oc-observability-v1","at":"2026-12-16","events":events,
      "familyTree":"parent_span_id chain reconstructs HQ order -> pieces -> check -> loop -> halt -> judge -> judgment",
      "vitals":{e["agent"]:{"status":e["status"],"color":e["color"],"task":e["role"]} for e in events},
      "pulse":"only core HQ system-wide heartbeat; localized diagnostic pulses; tick/cycle bounded",
      "droneTelemetry":"emitted by pool/controller/lease, not drone minds; regular drones no brain",
      "diagnosticRules":["handoff loop >3 exchanges no new piece","stalled/zombie lease","context bloat >85% librarian compression link+hash","schema drift quarantine VERA","dead-man switch"],
      "echoInspector":{"who":"Echo, read-only, advises never commands","source":"deterministic recorded answer",
        "whyDidThisTraceStall":case["loopEvidence"]["question"]+" — "+case["verdict"]["rootCause"],
        "whoIsDroppingTasks":"UNKNOWN beyond recorded case; no invented blame",
        "resolved":case["verdict"]["directive"]},
      "deadManDrill":drill,"store":"local SQLite/JSON recorded store; server seams PARTIAL/BLOCKED",
      "refused":["Redis/Kafka/ClickHouse/Timescale/Elasticsearch/Grafana/React/WebSockets/containers claimed","kill the trace","restart worker container","paid model fallback","invented chain of thought"],
      "surfaces":"color green/yellow/red speakable/tappable in existing feed/filter/dashboard records; interface otherwise same",
      "aceInLoop":False,"capabilitiesRemoved":0,"truthDeleted":0,
      "factory":{"run":16,"drafts":68,"scoreCapped":79,"rights":"UNKNOWN","buyerReady":0,"sales":0},
      "honest":"local only; static GitHub Pages limits; not live, not phone-verified, not always-on; 0 buyer-ready, 0 sales"}
    if write:
        (FAC/"observability.json").write_text(json.dumps(d,indent=1,sort_keys=True))
        (FAC/"OBSERVABILITY.md").write_text("# Central observability — Dec 16, 2026\n\n"+d["familyTree"]+".\n\nEcho: "+d["echoInspector"]["whyDidThisTraceStall"]+"\n\n"+d["honest"]+"\n")
    return d
if __name__=="__main__":
    d=build();print(len(d["events"]),d["deadManDrill"]["fired"],d["honest"])
