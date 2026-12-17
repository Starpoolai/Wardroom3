import planet_sheets as P
d=P.build(); c=[]
def ck(n,x): c.append((n,bool(x)))
ck("160+160",d["counts"]["cheatSheets"]==160==d["counts"]["schematics"])
ck("old thin named",d["quality"]["oldAudit"]["uniqueRules"]==180)
ck("unique jobs",d["quality"]["new"]["uniqueJobs"]==160)
ck("no duplicates",d["quality"]["new"]["duplicates"]==0)
ck("none below",d["quality"]["new"]["belowThreshold"]==0)
ck("bigger",d["quality"]["new"]["avgBytes"]>2500)
a=d["planets"]["assay"]["cheatSheets"][0]
ck("assay recorded",a["recorded"]["currentOutput"]["filesHashVerified"]==356)
ck("steps",len(a["steps"])==6); ck("examples",a["examples"]["good"] and a["examples"]["bad"])
ck("schematic interfaces",d["planets"]["rnd"]["schematics"][0]["interfaces"]["handoff"])
ck("blocked", "printer" in str(d["planets"]["printforge"]["cheatSheets"][0]))
ck("dropworld", "dropworld" not in d["planets"])
ck("proof",d["proof"]["allHashesExact"] and not d["proof"]["buyerReady"])
ck("speak",all(x["speak"] for p in d["planets"].values() for x in p["cheatSheets"]))
for n,x in c: print(("PASS " if x else "FAIL ")+n)
print(f"{sum(x for _,x in c)}/{len(c)}"); raise SystemExit(0 if all(x for _,x in c) else 1)
