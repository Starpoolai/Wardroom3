import copy, csv, hashlib, io, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import product_remix as R, product_drills_10 as D
FAC=R.FAC; s=json.loads((FAC/"state.json").read_text())
sha=lambda b: hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
wh=[m for m in s["warehouse"] if m.get("productRemix")]; c=[]
def t(n,x): c.append((n,bool(x)))
t("16 planets",len(wh)==16 and len({m["planet"] for m in wh})==16)
t("dropworld none",all(m["planet"]!="dropworld" for m in wh))
t("10 types",{m["productRemix"]["seedType"] for m in wh}=={f"{n:02d}" for n in range(1,11)})
t("first run method",all(m["productRemix"]["firstRun"] and m["productRemix"]["method"]=="canon:product-remix"
  and "no desk file copied" in m["productRemix"]["cameFrom"] for m in wh))
t("standing method",s["productRemix"]["method"]["name"]=="Product-Remix Drill"
  and "reusable" in s["productRemix"]["method"]["standing"]
  and "No live smaller models" in s["productRemix"]["method"]["honestSplit"])
t("gates",all(m["score_capped"]==79 and m["rights"]=="UNKNOWN" and not m["buyerReady"]
  and m["humanRehearsal"]=="not_done" and m["maker"]!=m["checker"]
  and m["productRemix"]["vera"]=="PASS" for m in wh))
t("hashes",all((FAC/"warehouse"/m["sku"]/n).exists()
  and sha((FAC/"warehouse"/m["sku"]/n).read_bytes())==h for m in wh for n,h in m["files"].items()))
def parses(m):
 out=FAC/"warehouse"/m["sku"]; ai=json.loads((out/"goods.ai.json").read_text())
 rows=list(csv.reader(io.StringIO((out/ai["csvFile"]).read_text())))
 return (rows[0]==ai["fields"] and all(len(r)==len(ai["fields"]) for r in rows)
   and (out/"goods.html").read_text().startswith("<!doctype html>")
   and ai["schema"]=="oc-factory-goods/1" and ai["sales"]==0
   and not R.check_product(out,m["files"],ai,m["maker"],m["checker"],sha))
t("files parse and recheck",all(parses(m) for m in wh))
t("canon organizers",all("canon:product-remix" in m["productRemix"]["canonSlice"]
  and f"planet:{m['planet']}" in m["productRemix"]["canonSlice"]
  and len(m["productRemix"]["organizers"])==2 for m in wh))
by={m["planet"]:m for m in wh}
t("blocked honest","READINESS ONLY" in by["market"]["productRemix"]["readiness"]
  and "no market claims" in by["market"]["productRemix"]["readiness"]
  and "sewn test" in by["patternry"]["productRemix"]["readiness"]
  and "PREFLIGHT ONLY" in by["printforge"]["productRemix"]["readiness"])
t("drills",D.build(write=False)["counts"]["internalPass"]==10
  and all(m["productRemix"]["drillInternal"]=="PASS" for m in wh))
t("unique",len({m["sku"] for m in s["warehouse"]})==len(s["warehouse"])
  and len({m["combo"] for m in s["warehouse"]})==len(s["warehouse"]))
a=R.ASSIGNMENTS[0]; ids,_=R.canon_slice(s,a[0])
t("determinism",R.build_content(a,"M","C",["A","B"],15,ids)==R.build_content(a,"M","C",["A","B"],15,ids))
designs=json.loads((FAC/"designs.json").read_text())["designs"]
again=copy.deepcopy(s); made,rec=R.run_product_remix(again,designs,FAC,FAC/"warehouse",sha)
t("idempotent",made==[] and len(again["warehouse"])==len(s["warehouse"])
  and all(x["why"]=="already in warehouse" for x in rec["skipped"]))
t("registry",any(e["id"]=="oc.product_remix_drill"
  for e in json.loads((FAC/"capability_registry.json").read_text())["entries"]))
t("bible","canon:product-remix" in (FAC/"UNIVERSE-BIBLE.md").read_text())
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); sys.exit(0 if all(x for _,x in c) else 1)
