import json,sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import security_boundary as S, swarm_24_more as S24
d=S.build(); c=[]
def t(n,x): c.append((n,bool(x)))
t("counts",d["counts"]=={"GOT_LOCAL":10,"PARTIAL":4,"BLOCKED":4})
t("drills",d["proof"]["drillsPassed"]==8 and all(r["pass"] for r in d["proof"]["drills"]))
t("clean flows",d["proof"]["cleanWorkFlows"])
t("lease",d["proof"]["lease"]["network"]=="none" and d["proof"]["lease"]["issuer"]=="GUARD-1"
  and "not a container" in d["proof"]["lease"]["sandbox"])
t("quorum",d["proof"]["handoff"]["ok"] and "no key" in d["proof"]["handoff"]["signed"])
t("blocked recorded",len(d["proof"]["blockedAttempts"])>=5)
t("no cot",all("no private chain-of-thought" in e["trace"] for e in d["proof"]["traces"]))
t("research",d["research"]["checked"]=="2026-12-16 09:00 PST" and len(d["research"]["sources"])==5)
b=S.Boundary(tempfile.mktemp(suffix=".db"))
t("self auth",not b.issue_lease("QUILL","x",issuer="QUILL")["ok"])
tri=b.issue_lease("QUILL","x",private_data=True,untrusted=True,egress=True)
t("trifecta split",not tri["ok"] and len(tri["split"])==3)
l=b.issue_lease("SEAL-1","hash","assay",["hash_check"],["factory/state.json"])["lease"]
t("allowlist",b.tool_call(l["id"],"SEAL-1","hash_check","factory/state.json")["ok"]
  and not b.tool_call(l["id"],"SEAL-1","shell")["ok"]
  and not b.tool_call(l["id"],"SEAL-1","hash_check",egress=True)["ok"])
t("expired",not b.tool_call(l["id"],"SEAL-1","hash_check",now=S.NOW+9999)["ok"])
p={"task_id":"T","sender":"A","receiver":"B","topic":"topic:x","payload":{"a":1},
   "provenance":"recorded","hop_count":1}; p["hash"]=S.packet_hash(p)
t("traffic",b.check_message(p)["ok"] and not b.check_message(dict(p,hash="bad"))["ok"]
  and not b.check_message({"task_id":"T"})["ok"])
t("pause smallest",b.pause("lane","l1","drift")["ok"] and not b.pause("swarm","all","drift")["ok"]
  and b.pause("swarm","all","recorded critical",critical=True)["destruction"]==0)
t("own check",not b.handoff("A",["A","Echo","ATLAS"],{},{"Echo":True,"ATLAS":True})["ok"]); b.close()
t("creation","securityBoundary" in json.loads((S.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); f=S24.UniversalFilter(x,json.loads((S.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=security-boundary")["count"]==19); x.close()
t("honest","no containers" in d["honest"] and d["settings"]["processesKilled"]==0)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
