import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import planet_topics as T, run_factory as R
d=T.build(); c=[]
def t(n,x): c.append((n,bool(x)))
def j(n): return json.loads((T.FAC/n).read_text())
st=j("state.json"); specs=j("ingredient_specs.json")["planets"]
t("16x10=160",d["counts"]["total"]==160 and len(d["planets"])==16
  and all(v["filed"]==10 for v in d["planets"].values()))
t("dropworld 0","dropworld" not in d["planets"] and "dropworld" not in st["locals"])
t("state matches module",st["locals"]==d["locals"]
  and all(v["filed"]==10 and len(v["topics"])==10 for v in st["locals"].values()))
t("no duplicates per planet",all(len({x.casefold() for x in v["topics"]})==10
  for v in st["locals"].values())
  and all(len({e.get("sourceId") for e in v["topics"]})==10 for v in d["planets"].values()))
web=T.recorded_web()
t("51 recorded kept word for word",sum(len(v) for v in web.values())==51 and all(
  [x["topic"] for x in web[p]]==st["locals"][p]["topics"][:len(web[p])] for p in web))
ids={p:{i["id"]:i for i in v["ingredients"]} for p,v in specs.items()}
t("sources resolve with exact hash/taint/rights",all(
  e["sourceId"] in ids[p] and e["specHash"]==ids[p][e["sourceId"]]["hash"]
  and e["source"]==ids[p][e["sourceId"]]["source"]
  and e["taint"]==ids[p][e["sourceId"]]["taint"]
  and e["rights"]==ids[p][e["sourceId"]]["rights"] and e["whyUseful"]
  for p,v in d["planets"].items() for e in v["topics"]))
t("web rights UNKNOWN, no summaries",all("UNKNOWN" in e["rights"]
  and "summary" not in e for v in d["planets"].values() for e in v["topics"]
  if e["kind"]=="web-reference"))
t("sort receipts all 160",all(e["agentSort"]["receipt"]
  and e["agentSort"]["receipt"]["to"]=="locals:"+p
  for p,v in d["planets"].items() for e in v["topics"]))
t("blocked honest",all(d["planets"][p]["blocked"] and all(
  e["agentSort"]["sorted"]=="blocked" for e in d["planets"][p]["topics"])
  for p in ("market","patternry","printforge")))
t("gates cold",st["runs"]==17 and len(st["warehouse"])==71
  and all(w["score_capped"]==79 and not w["buyerReady"] for w in st["warehouse"])
  and d["factory"]["sales"]==0)
s2={"locals":{}}; R.harvest(s2)
t("factory harvest refiles, never wipes",s2["locals"]==st["locals"])
t("idempotent",T.build(write=False)["hash"]==d["hash"])
t("cascade surfaces",len(d["filterRows"])==16 and d["historyEntries"]
  and "oc.planet_topics" in {e["id"] for e in j("capability_registry.json")["entries"]}
  and j("master_audit.json")["trail"][-1]["audit_id"]=="MA-2026-12-16-041")
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(v for _,v in c)}/{len(c)}"); sys.exit(0 if all(v for _,v in c) else 1)
