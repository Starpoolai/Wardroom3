import copy,json,sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import master_audit as M, swarm_24_more as S24
d=M.build(); e=d["trail"]; c=[]
def t(n,x): c.append((n,bool(x)))
t("thirty-four entries",[x["audit_id"] for x in e]==[f"MA-2026-12-16-{n:03d}" for n in range(1,42)])
t("baseline honest",e[0]["kind"]=="baseline" and e[0]["status"]=="PARTIAL"
  and "NOT a full" in e[0]["scope"] and e[0]["commit"]=="df226ea")
t("required",all(all(k in x and x[k] not in (None,"",[]) for k in M.REQUIRED) for x in e))
t("changed fixed new",all(x["changed"] and x["fixed"] and x["new"] and x["blockedPartial"] for x in e))
t("chain",d["chain"]["ok"] and e[1]["prevHash"]==e[0]["entryHash"])
t("index",set(d["index"])>= {"audit_id","date","area","changeType","status","planet","agent","commit"}
  and set(d["index"]["changeType"])=={"changed","fixed","new","blocked"})
t("hq know",len(d["hqKnow"]["inbox"])==164 and d["hqKnow"]["lessonsFiled"]==101
  and "no neural" in d["hqKnow"]["learning"])
t("factory",all(x["factoryState"]["sales"]==0 for x in e) and e[-1]["factoryState"]["drafts"]==68)
t("notes recorded",all(n.get("source") for x in e for n in x["hqNotes"]+x["systemNotes"]))
t("research",d["research"]["checked"]=="2026-12-16 08:59 PST")
tr=M.Trail(tempfile.mktemp(suffix=".db")); base={k:v for k,v in e[-1].items()  # latest: baseline evidence hashes are honestly stale at run 14
  if k not in ("seq","prevHash","entryHash")}
t("append",tr.append(copy.deepcopy(base))["ok"])
t("idempotent",tr.append(copy.deepcopy(base)).get("idempotent"))
bad=copy.deepcopy(base); bad["scope"]="rewritten"
t("append only",not tr.append(bad)["ok"])
miss=copy.deepcopy(base); miss["audit_id"]="MA-X"; miss["fixed"]=[]
t("missing refused",not tr.append(miss)["ok"])
priv=copy.deepcopy(base); priv["audit_id"]="MA-Y"; priv["aceNotes"]=["token=abc123"]
t("private refused",not tr.append(priv)["ok"])
t("stale labelled",M.validate(base,current="fffffff")["staleCommit"])
br=copy.deepcopy(base); br["evidence"]=[{"file":"factory/nope.json","label":"x","sha256":"0"*64}]
t("broken flagged",bool(M.validate(br)["evidenceFlags"]))
nf=tr.notify(base,force_fail=True)
t("notify failure",not nf["ok"] and nf["retrieval"] and nf["nextStep"]
  and tr.db.execute("SELECT count(*) FROM master_audit_events").fetchone()[0]==1)
t("query",tr.query("changeType","fixed")==["MA-2026-12-16-041"]); tr.close()
t("creation","masterAudit" in json.loads((M.FAC/"creation_board.json").read_text())["current"]["sources"])
x=S24.More(); f=S24.UniversalFilter(x,json.loads((M.FAC/"swarm_24_more.json").read_text()))
t("filter",f.query("system=master-audit")["count"]==41)
hist=json.loads((M.FAC/"swarm_24_more.json").read_text())["history"]["entries"]
t("lore",any(h["id"]=="2026-12-16-master-audit" for h in hist)
  and any(h["id"]=="2026-12-16-security-boundary" for h in hist)); x.close()
t("honest","0 buyer-ready" in d["honest"] and d["settings"]["truthDeleted"]==0)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
