import json, sys, tempfile
from collections import Counter
from pathlib import Path
sys.path.insert(0, __file__.rsplit('/',1)[0])
import golden_examples as G
tmp=Path(tempfile.mkdtemp())/"brain.db"; d=G.build(tmp,write=False); n=0
def ck(c,msg):
 global n; n+=1; assert c,msg
ck(len(d["tenParts"])==10 and d["contradictions"]["orderedPairsChecked"]==90 and not d["contradictions"]["contradictions"],"10 parts")
ck(d["tasks"]==["color_shifting","packet_routing","data_sorting","monitoring","rd","librarian"],"six tasks")
ck(all(3<=v<=5 for v in Counter(e["task"] for e in d["goldenPath"]).values()) and len(d["goldenPath"])==24,"golden 3-5 each")
ck(all(set(e)>={"input","action","output","source"} for e in d["goldenPath"]),"input action output")
ck(len(d["edgeFailure"])==18 and all("fallback" in e["note"] for e in d["edgeFailure"]),"edge failure")
ck(all(v and v[0].startswith("1 ") for v in d["reasoningChains"].values()),"numbered chains")
ck(all(not p["REJECT"]["verdict"]["ok"] and p["ACCEPT"]["verdict"]["ok"] for p in d["boundaryPairs"]),"reject accept")
ck("#FF5733" in json.dumps(d["boundaryPairs"]) and "never a recolored planet" in json.dumps(d["boundaryPairs"]),"pasted color corrected")
ck(len(d["package"]["ideal3"])==3 and len(d["package"]["failure2"])==2 and len(d["package"]["newVariations20"])==20,"3+2 -> 20")
ck(d["variations"]["count"]>=300 and set(d["variations"]["perTask"])==set(d["tasks"]),"hundreds")
ck(len(d["ruleTemplates"])==6 and all(v["schema"] and v["steps"] for v in d["ruleTemplates"].values()),"templates")
h=d["studentHeldOut"]
ck(h["correct"]==h["n"]==83 and h["recordedUnseen"]==24 and "not LLM" in h["honest"],"held out honest")
p=d["pruningCountermeasures"]; c=p["countermeasures"]
ck(set(c)==set(G.COUNTERMEASURES) and len(c)==8,"eight countermeasures")
ck(all(v["afterBytes"]<v["beforeBytes"] and v["cutPct"]>70 for v in p["measured"].values()),"pruning benefits measured")
ck(c["original_versioned"]["unchanged"] and all(v["hash"] for v in c["original_versioned"]["originals"].values()),"original versioned")
ck(c["golden_regression"]["passed"]==c["golden_regression"]["of"]==42,"golden regression")
ck(c["canary"]["passed"] and c["canary"]["seatsInCanary"]==1,"canary")
ck(c["missing_rule_detector"]["cutRightsRuleCaught"]==["rights UNKNOWN"],"missing rule")
ck(not p["gateProof"]["missingAuditRefused"]["ok"] and p["gateProof"]["missingAuditRefused"]["missingCountermeasures"]==["audit"],"always countermeasures gate")
ck(not c["full_context_escalation"]["result"]["ok"] and "never guess" in c["full_context_escalation"]["action"],"full context escalation")
ck("SEAL-1" in c["checker"]["checker"] and c["audit"]["rows"]>=1,"checker audit")
ck(c["rollback"]["rolledBackTo"]["hash"]==c["original_versioned"]["originals"]["data_sorting"]["hash"],"rollback")
g=G.GoldenExamples(tmp); e=d["goldenPath"][0]; task=g.task_of(e)
ck(not g.validate(task,"plain text")["ok"] and not g.validate(task,"")["ok"],"plain empty rejected")
ck(g.missing_rules("rd_gate",["sealed duplicate rights canon"])==["never sold"],"detector direct")
g.close(); d2=G.build(tmp,write=False)
ck(d2["counts"]["storedRows"]==d["counts"]["storedRows"],"repeat idempotent rows")
import swarm_capability as S
sw=S.build_swarm(registry_file=Path(tempfile.mkdtemp())/"c.json"); ck(all(k in sw.tools for k in ("golden.report","golden.examples","golden.templates","golden.validate","golden.build")),"registry")
print(f"golden-examples {n}/{n}; registry {len(sw.tools)} tools")
