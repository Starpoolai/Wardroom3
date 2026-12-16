import json,sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import immune_access as IA, rerouting as R, swarm_24_more as S24
d=R.build(); p=d["proof"]; c=[]
def t(n,x): c.append((n,bool(x)))
t("56 nodes",p["nodes"]==56 and p["specializedSkills"]>50)
t("main reroute",p["main"]["status"]=="completed" and p["main"]["by"]=="Mira Summit")
t("real hashes",p["main"]["output"]["files"]==4 and p["main"]["output"]["mismatches"]==[] and p["main"]["output"]["cap"]==79)
t("NACK preflight",[e["kind"] for e in p["main"]["events"]]==["NACK","preflight+reroute"])
t("gossip",p["gossip"]["rounds"]==2 and len(p["gossip"]["nodesSeen"])>5 and p["gossip"]["babyContents"]=="none")
t("local table",p["localTable"] and all("cost" in e and "skills" in e for e in p["localTable"].values()))
t("heartbeat",p["heartbeat"]["degraded"]["status"]=="DEGRADED" and p["heartbeat"]["dead"]["status"]=="DEAD")
t("breaker",p["breaker"]["open"]=="open" and p["breaker"]["halfOpenAfter30s"]=="half-open")
t("DLQ medic",p["dlq"]["status"]=="DLQ" and p["dlq"]["medic"]=="Echo" and "no infinite" in p["dlq"]["why"])
t("TTL",p["ttl"]["status"]=="DLQ" and p["ttl"]["why"]=="TTL expired")
t("backpressure",p["backpressure"]["after"]>p["backpressure"]["before"])
t("hedge",p["hedge"]["ok"] and p["hedge"]["winner"]=="Mira Summit" and "cancelled" in p["hedge"]["duplicate"])
t("hedge critical only",not p["hedgeRefused"]["ok"])
t("probe",p["probe"]["zeroPayload"] and p["probe"]["payload"]=={})
t("replay",p["replay"]["replay"])
t("codes counts",d["immuneAccess"]["counts"]=={"guest":100,"ownerReturn":10,"used":0,"revoked":0,"plainCodesInRepo":0})
h=json.loads((R.FAC/"immune_access_hashes.json").read_text())
t("hashes only",len(h["codes"])==110 and len({x["hash"] for x in h["codes"]})==110
  and all(set(x)=={"id","kind","salt","hash","expires"} for x in h["codes"]))
# synthetic gate only: real codes are never read, used, or printed in tests
syn=str(10**19+12345); salt="00"*16
fake={"codes":[{"id":"G-T","kind":"guest","salt":salt,"hash":IA._hash(salt,syn),
                "expires":IA.NOW+86400},
               {"id":"G-R","kind":"guest","salt":salt,"hash":IA._hash(salt,str(10**19+67890)),
                "expires":IA.NOW+86400}]}
with tempfile.TemporaryDirectory() as td:
 g=IA.Gate(fake,Path(td)/"t.db")
 ok=g.redeem(syn,"Test Guest AI"); again=g.redeem(syn,"Test Guest AI")
 wrong=[g.redeem(str(10**19+999),"Bad") for _ in range(6)]
 rev=g.revoke("G-R","Ace"); g.close()
t("one use",ok["ok"] and not again["ok"] and "one use" in again["refused"])
t("rate limit revoke",not wrong[-1]["ok"] and "rate limited" in wrong[-1]["refused"] and rev["ok"])
t("creation","rerouting" in json.loads((R.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); f=S24.UniversalFilter(x,json.loads((R.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=rerouting")["count"]==10); x.close()
t("honest","0 buyer-ready" in d["honest"] and d["settings"]["truthDeleted"]==0)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
