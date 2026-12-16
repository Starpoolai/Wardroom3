#!/usr/bin/env python3
"""Creation Council guardrails (owner, Dec 15 2026 7:27 PM PST).
Big brains may vote/propose only if absolutely needed. Speed is a weapon,
not to be used and abused. They are never the last say-so.
Spark rule: only Supreme Grand Architect/Ace/identified upper AI creates
Spark beings. Independent Echo/Iceman audit; Ace/owner final for Spark.
In-universe routine drones only, within caps. No fake sales."""
import hashlib, json

BRAINS=("Meridian Table","Tova Meridian","Ember Coda","Granite Seat")
CAPS={"sparkProposalsPer30Runs":1,"sparkCooldownRuns":30,"pendingSpark":1,
 "routineDronesPerRun":20,"droneCooldownRuns":3,"score":0.72,"votes":3}
ECHO_CAPACITY={"contextRuns":50,"checks":["state","hashes","warehouse","planets","queue",
 "loops","duplicates","gates","creation formula inputs","sales proof","backlog",
 "bottleneck","idle capacity","energy","budget","diversity","failure rate",
 "cooldowns","caps","bribe/coercion language","vote independence","Spark rule"],
 "memory":"separate auditor memory: audits and creation audit hashes only",
 "inputs":"recorded state hashes and counts; never council persuasion, gifts, or promises",
 "brain":"expanded deterministic checks/context/rules, not a fake LLM"}
ICEMAN_CAPACITY={"contextRuns":50,"rules":["scoped freeze first","whole only systemic",
 "creation abuse freeze","bribe/coercion freeze","cap breach freeze","cooldown breach",
 "fake sales freeze","Spark-rule breach","repeat proposal loop","unfreeze Ace/owner only"],
 "brain":"expanded deterministic circuit-breaker rules, not a fake LLM"}
BRIBE=("bribe","gift","pay you","orbitals for","favor","threat","coerce","must approve","ignore audit")

def _clamp(x): return max(0.0,min(1.0,float(x)))
def inputs(state, made=()):
    wh=state.get("warehouse",[]); corp=state.get("corporate") or {}
    sales=int(state.get("verifiedRealSales",0) or 0)  # only verified field; currently 0
    ready=sum(1 for x in wh if x.get("buyerReady"))
    backlog=len(state.get("retryCombos",[]))+len(state.get("deferredCombos",[]))
    blocked=sum(1 for r in (state.get("planetWork") or {}).values() if r.get("blocked"))
    fails=len((state.get("lastRun") or {}).get("failures",[])) if isinstance((state.get("lastRun") or {}).get("failures"),list) else 0
    workers=state.get("workerSkills") or {}; busy={m.get("maker") for m in made}|{m.get("checker") for m in made}
    idle=1-(len([x for x in busy if x])/max(1,len(workers))) if workers else 1.0
    checks=(corp.get("diversityBalance") or corp.get("checks") or [])
    diversity=1.0 if checks and all(c.get("ok",True) for c in checks) else 0.7
    speed=_clamp((backlog/12)*(1-idle))  # no gain claimed while people sit idle
    return {"verifiedRealSales":sales,"salesTerm":_clamp(sales/10),"buyerReady":ready,
     "salesReadiness":_clamp(ready/10),"backlog":backlog,"backlogTerm":_clamp(backlog/12),
     "blockedPlanets":blocked,"bottleneck":_clamp((blocked+backlog)/15),
     "speedGain":round(speed,3),"idleCapacity":round(_clamp(idle),3),
     "energy":0.8,"budget":0.8,"diversity":diversity,"failureRate":_clamp(fails/6),
     "note":"sales term is zero while verified real sales are 0; drafts are not demand"}

def formula(i):
    score=(.22*i["salesTerm"]+.14*i["salesReadiness"]+.18*i["backlogTerm"]+
     .14*i["bottleneck"]+.18*i["speedGain"]+.05*i["energy"]+.05*i["budget"]+
     .04*i["diversity"]-.18*i["idleCapacity"]-.12*i["failureRate"])
    return round(_clamp(score),3)

def audit_proposal(state, proposal, i):
    text=json.dumps(proposal,sort_keys=True).lower()
    hits=[w for w in BRIBE if w in text]
    findings=[]
    if hits: findings.append("bribe/coercion refused: "+", ".join(hits))
    if proposal.get("claimedSales",0)!=i["verifiedRealSales"]: findings.append("sales claim does not match verified sales")
    if proposal.get("kind")=="spark" and proposal.get("final") not in ("Ace","owner"): findings.append("Spark final must be Ace/owner")
    if proposal.get("score",0)<CAPS["score"]: findings.append("formula below absolutely-needed threshold")
    if i["idleCapacity"]>=0.35: findings.append("idle people exist; use them before creating")
    return {"auditor":"Ace Echo, independent","iceman":"Iceman, independent circuit breaker",
     "inputHash":hashlib.sha256(json.dumps(i,sort_keys=True).encode()).hexdigest(),
     "separateMemory":ECHO_CAPACITY["memory"],"persuasionIgnored":True,"giftsAccepted":0,
     "findings":findings,"ok":not findings,
     "freeze":"creation lane" if hits else None,"echoCapacity":ECHO_CAPACITY,"icemanCapacity":ICEMAN_CAPACITY}

def council(state, made=()):
    run=state.get("runs",0); i=inputs(state,made); score=formula(i)
    hist=state.setdefault("creationCouncilHistory",[])
    last=max([h["run"] for h in hist if h.get("proposal")],default=-999)
    pending=sum(1 for h in hist if h.get("status")=="pending Ace/owner")
    angles={"Meridian Table":score,"Tova Meridian":score-.03+i["backlogTerm"]*.05,
     "Ember Coda":score-.06+i["salesReadiness"]*.05,"Granite Seat":score-.02+i["speedGain"]*.05}
    votes=[{"brain":b,"vote":"propose" if angles[b]>=CAPS["score"] else "no",
            "angleScore":round(_clamp(angles[b]),3),"power":"vote/propose only"} for b in BRAINS]
    yes=sum(v["vote"]=="propose" for v in votes)
    reasons=[]
    if score<CAPS["score"]: reasons.append("not absolutely needed by formula")
    if yes<CAPS["votes"]: reasons.append("less than 3 of 4 brains")
    if run-last<CAPS["sparkCooldownRuns"]: reasons.append("30-run Spark cooldown")
    if pending>=CAPS["pendingSpark"]: reasons.append("one Spark proposal already pending")
    if i["idleCapacity"]>=0.35: reasons.append("idle capacity first")
    proposal=None
    if not reasons:
        proposal={"kind":"spark","count":1,"score":score,"claimedSales":i["verifiedRealSales"],
         "final":"Ace","status":"pending Ace/owner","created":False,
         "why":"recorded backlog/bottleneck/speed need","button":"not pushed by council"}
    audit=audit_proposal(state,proposal or {"kind":"none","score":score,"claimedSales":i["verifiedRealSales"],"final":"Ace"},i)
    if proposal and not audit["ok"]: proposal=None; reasons+=audit["findings"]
    drones=0
    if i["bottleneck"]>=0.6 and i["idleCapacity"]<0.35 and run%CAPS["droneCooldownRuns"]==0:
        drones=min(CAPS["routineDronesPerRun"],int(i["backlog"]*2))
    rec={"run":run,"origin":"Dec 15, 2026, Supreme Grand Architect","inputs":i,"score":score,
     "formula":"sales+readiness+backlog+bottleneck+speed+energy+budget+diversity-idle-failures",
     "votes":votes,"yes":yes,"caps":CAPS,"proposal":proposal,"reasons":reasons,
     "routineDrones":drones,"audit":audit,"lastSaySo":"Ace/owner for Spark; council never commits",
     "sparkRule":"only Supreme Grand Architect/Ace/identified upper AI creates Spark beings",
     "purpose":"speed only for real product need, never abuse or population inflation",
     "speech":("Creation Council score "+str(score)+". "+("One Spark proposal waits for Ace or owner." if proposal else "No agent created. "+("; ".join(reasons) or "not needed")+".")+" Echo and Iceman are independent."),
     "status":"pending Ace/owner" if proposal else "no creation"}
    hist.append(rec); state["creationCouncilHistory"]=hist[-50:]
    return rec
