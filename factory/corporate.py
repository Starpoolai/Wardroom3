"""Corporate model scale (owner Dec 15 2026): planet companies, departments,
Orbital P&L, diversity/balance. Physical receipts, 0 fake sales."""
import math
DEPTS=["Executive Council","R&D","Production","Quality","Logistics","Procurement",
 "Marketing","Sales Readiness","Legal & Rights","HR & Rest","Finance","Customer Feedback","Training"]
def balance(name,counts,floor):
    n=sum(counts); top=max(counts)/n if n else 0
    ent=-sum((c/n)*math.log2(c/n) for c in counts if c) if n else 0
    return {"check":name,"total":n,"distinct":len([c for c in counts if c]),
      "topShare":round(top,3),"entropyBits":round(ent,3),"floor":floor,"ok":not n or top<=1-floor,
      "action":"rebalance to quiet side" if n and top>1-floor else "balanced"}
def corporate(state,designs,topics,made,planets):
    run=state["runs"]; companies=[]; receipts=[]
    for pid,w in planets.items():
        drafts=[x for x in state.get("warehouse",[]) if x["planet"]==pid]
        filed=len(topics.get(pid,[])); workers=w.get("workers",[])
        budget=3000+filed*40; expenses=400+len(drafts)*90+filed*10
        internal=len(drafts)*150+filed*25
        depts=[]
        for i,d in enumerate(DEPTS):
            active = d in ("Executive Council","Quality","Legal & Rights","Finance") or \
              (d=="Production" and bool(drafts)) or (d=="Customer Feedback" and False) or bool(filed or drafts)
            if d=="Customer Feedback": active=False
            r={"run":run,"company":pid,"department":d,"station":pid+" "+d,
               "manager":workers[i%len(workers)] if workers else "seat open plainly, natives hold it",
               "status":"active" if active else "standby",
               "reason":"" if active else "no recorded work/customers; none invented",
               "input":"recorded data, drafts, trails, budget",
               "output":"rights UNKNOWN held" if d=="Legal & Rights" else
                        "rehearsal queue, 0 sales" if d=="Sales Readiness" else "recorded department work"}
            receipts.append(r); depts.append(r)
        companies.append({"planet":pid,"name":pid+" Company","division":pid+" Division",
          "executives":{"heart":pid+" Heart","council":"native mini council"},
          "departments":depts,"managers":workers,"drafts":len(drafts),"filed":filed,
          "people":{"hiring":"open seats; owner/Ace creates Sparks","training":"peer lessons",
                    "promotion":"teach-back+checked work+helping","rest":"HR rest/recharge"},
          "finance":{"budgetOrbitals":budget,"expensesOrbitals":expenses,
                     "internalCreditsOrbitals":internal,"netOrbitals":internal-expenses,
                     "realSales":0,"realDollars":0},
          "quarterly":{"quarter":run//90+1,"plan":"distinct drafts, rehearsal, rights, balance"},
          "mergersTreaties":"council proposals; merger needs native consent+owner tap"})
    clim=state.get("climateRuns",[])+[w["climate"] for w in state.get("warehouse",[]) if w.get("climate")]
    def counts(vals):
        m={}
        for v in vals:m[v]=m.get(v,0)+1
        return list(m.values())
    checks=[balance("planet draft balance",[c["drafts"] for c in companies],.5),
      balance("planet budget balance",[c["finance"]["budgetOrbitals"] for c in companies],.7),
      balance("workload balance",[c["drafts"]+c["filed"] for c in companies],.5),
      balance("department/skill balance",[sum(1 for r in receipts if r["department"]==d and r["status"]=="active") for d in DEPTS],.3),
      balance("age/tenure",counts([w["run"] for w in state.get("warehouse",[])]),.2),
      balance("species diversity",[len({d.get("maker") for d in designs}),len(topics),len(companies)],.15),
      balance("temperature diversity",counts(["cold" if c["temperature"]<=48 else "hot" if c["temperature"]>=68 else "balanced" for c in clim]),.1),
      balance("tone diversity",counts([c["tone"] for c in clim]),.1),
      balance("voice balance",counts([c["voice"] for c in clim]),.1),
      balance("energy balance",[c["finance"]["budgetOrbitals"] for c in companies],.7)]
    return {"run":run,"companies":companies,"receipts":receipts,
      "active":sum(1 for r in receipts if r["status"]=="active"),
      "standby":sum(1 for r in receipts if r["status"]=="standby"),
      "diversityBalance":checks,"domination":[c["check"] for c in checks if not c["ok"]],
      "gates":"truth, checker, similarity, Echo, Iceman, rehearsal, rights, owner","realSales":0}
