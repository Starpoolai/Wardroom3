#!/usr/bin/env python3
"""OC Gated Validation Pipeline, five planets only. Dec 16, 2026 11:56 AM PST.

Owner: "18 and 2 five planets that may need this not all planets you gotta
have room for rerouting" (transcription as supplied). Read conservatively:
the FULL gated pipeline applies to five planets that need it most, not all;
the other eleven keep creative and rerouting room. Hard sale gates (cap 79,
rights, human rehearsal, owner tap) stay universal on every planet.

Red-team: no invented complaints, quotes or demand - problem-first seeding
uses recorded design buyer jobs plus recorded web pointers, and a real human
complaint stays [OPEN_SLOT] until a sourced one is filed. Pricing tier is
UNKNOWN, never locked by AI. No model temperatures: deterministic local code,
temperature UNKNOWN. Sandbox runs safe arithmetic and CSV only, never
arbitrary code. Web check Dec 16, 2026, ingredients only: schema first, then
rules, then groundedness, then risk gate; generator never grades itself.
"""
import ast, copy, csv, hashlib, io, json, re
from pathlib import Path
FAC=Path(__file__).resolve().parent
FIVE={
 "market":"blocked READINESS ONLY, current sourced evidence owed; highest invented-claim risk",
 "rnd":"Dreamers and slight hallucination live here; divergence must prove itself before assembly",
 "m2m":"schemas, intake JSON and machine contracts; one vague field breaks every receiver",
 "proving":"the sandbox planet itself; tests must run, not be described",
 "assay":"provenance and audit labels; a false fact here poisons every passport"}
RESEARCH=[
 {"date":"2026-11-13","url":"https://opencontroller.lyzr.com/blog/validate-ai-agent-output-before-it-acts",
  "ingredient":"schema, then rules, then groundedness, then risk gate; deterministic checks first, clear error back"},
 {"date":"2026-11-26 checked","url":"https://fuzzypoint.uk/llm-output-guardrails-validation-patterns",
  "ingredient":"model output is untrusted input; allowlists, citation checks, defined failure path, record the decision"},
 {"date":"2026-08-10","url":"https://www.skillcharged.net/tutorials/loop-engineering-crash-course/05-verifier-subagents",
  "ingredient":"generator never evaluates its own deliverables; independent verifier with a rubric"},
 {"date":"2026-12-14","url":"https://feedsmonitor.com/article/you-can-t-validate-your-way-to-a-compliant-agent-132ed60d56",
  "ingredient":"schema makes output well-formed, not true; deterministic gates and authority stay in code"}]
REQUIRED=["Target_User","Core_Pain_Point","Deliverable_Format","Step_by_Step_Mechanism","Verification_Source"]
FORMATS={"MD","CSV","HTML","JSON","ZIP","CSV+JSON","MD+CSV","MD+JSON","MD+CSV+HTML+JSON+ZIP"}
VAGUE=["helps businesses grow","grow your business","boost productivity","game changer","revolutionary",
       "seamless solution","unlock potential","supercharge","cutting-edge","world-class","effortlessly"]
FABRICATED=[r"\b\d+(\.\d+)?%\s+(of|more|faster|better|increase)",r"\bstudies show\b",r"\bguaranteed\b",
            r"\bproven to (sell|earn|double)\b",r"\$\d+\s*(per|/)\s*(month|mo)\b"]
def h(x): return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
def load(n): return json.loads((FAC/n).read_text())

def safe_formula(expr):
    """Deterministic sandbox: arithmetic AST only. No names, calls, imports."""
    tree=ast.parse(str(expr),mode="eval")
    def ev(n):
        if isinstance(n,ast.Expression): return ev(n.body)
        if isinstance(n,ast.Constant) and isinstance(n.value,(int,float)): return n.value
        if isinstance(n,ast.BinOp) and type(n.op) in (ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Mod):
            a,b=ev(n.left),ev(n.right)
            return {ast.Add:a+b,ast.Sub:a-b,ast.Mult:a*b,
                    ast.Div:(a/b if b else (_ for _ in ()).throw(ZeroDivisionError("#DIV/0!"))),
                    ast.Mod:(a%b if b else (_ for _ in ()).throw(ZeroDivisionError("#DIV/0!")))}[type(n.op)]
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): return -ev(n.operand)
        raise ValueError(f"unsafe formula node {type(n).__name__} refused")
    return ev(tree)

def validate(p,planet):
    """Five gates in fixed order. Returns verdict, exact errors, reroute."""
    errors=[]; gates={}
    # 1 structural grounding
    e=[]
    for k in REQUIRED:
        if not p.get(k): e.append(f"missing {k}")
    extra=set(p)-set(REQUIRED)-{"title","planet","maker","checker","realityManifest","claims",
                               "formula","csv","promisedSections","sections","materialIds","audience"}
    if extra: e.append("unknown fields "+",".join(sorted(extra)))
    if p.get("Deliverable_Format") not in FORMATS: e.append(f"format {p.get('Deliverable_Format')} not in allowlist")
    steps=p.get("Step_by_Step_Mechanism") or []
    if not isinstance(steps,list) or len(steps)<3: e.append("mechanism needs at least 3 named steps")
    text=json.dumps(p).lower()
    for v in VAGUE:
        if v in text: e.append(f"vague phrase rejected: {v}")
    if len(str(p.get("Core_Pain_Point","")).split())<6: e.append("Core_Pain_Point too vague: name the exact job")
    gates["structural"]="PASS" if not e else "FAIL"; errors+=e
    # 2 input grounding
    e=[]; src=p.get("Verification_Source") or {}
    if not (isinstance(src,dict) and src.get("materialId") and str(src.get("url","")).startswith("http")):
        e.append("Verification_Source needs a recorded materialId and URL pointer")
    if src.get("complaintQuote"): e.append("complaint quote refused: no sourced human complaint on record, [OPEN_SLOT]")
    rm=p.get("realityManifest") or {}
    if rm.get("pricingTier")!="UNKNOWN": e.append("pricing tier must stay UNKNOWN: AI never locks price")
    if not rm.get("maxFileBytes") or not rm.get("audience"): e.append("reality manifest needs audience and maxFileBytes")
    gates["inputGrounding"]="PASS" if not e else "FAIL"; errors+=e
    # 3 role isolation and factual
    e=[]
    if p.get("maker")==p.get("checker"): e.append("maker checks own work: Dreamer and Inspector must differ")
    for pat in FABRICATED:
        if re.search(pat,text): e.append(f"unverified claim pattern stripped: {pat}")
    if planet=="market" and re.search(r"\b(demand is|market size|best.?seller|will sell)\b",text):
        e.append("market READINESS ONLY: no market claim without current sourced evidence")
    gates["factual"]="PASS" if not e else "FAIL"; errors+=e
    # 4 deterministic sandbox and completeness
    e=[]; ran={}
    if p.get("formula"):
        try: ran["formula"]=safe_formula(p["formula"])
        except Exception as x: e.append(f"formula sandbox halt: {x}")
    if p.get("csv"):
        rows=list(csv.reader(io.StringIO(p["csv"])))
        ran["csvRows"]=len(rows)
        if len(rows)<2 or len({len(r) for r in rows})!=1: e.append("CSV ragged or header-only")
    if p.get("promisedSections") is not None and len(p.get("sections") or [])!=p["promisedSections"]:
        e.append(f"completeness: promised {p['promisedSections']} sections, counted {len(p.get('sections') or [])}")
    gates["sandbox"]="PASS" if not e else "FAIL"; errors+=e
    # 5 pre-flight rubric
    e=[]
    if steps and not all(isinstance(s,str) and len(s.split())>=4 for s in steps):
        e.append("logical cohesion: every step names an action and its input or output")
    if not p.get("sections"): e.append("actionability: no concrete sections or templates named")
    if p.get("audience") and rm.get("audience") and p["audience"]!=rm["audience"]:
        e.append("scope: audience drifted from the reality manifest")
    gates["preflight"]="PASS" if not e else "FAIL"; errors+=e
    ok=all(v=="PASS" for v in gates.values())
    return {"planet":planet,"verdict":"PASS internal gated validation only" if ok else "FAIL",
      "gates":gates,"errors":errors,"ran":ran,
      "failAction":None if ok else REROUTE[planet],
      "universalGates":"cap 79, rights UNKNOWN, human rehearsal, owner tap - PASS never melts them",
      "hash":h(p)}
REROUTE={
 "market":"reroute to assay for evidence check, then ebook or social creative lane; market stays readiness only",
 "rnd":"reroute dream to Scrap Heap and proving sandbox; clean spec only comes back",
 "m2m":"reroute schema to command contract desk, then hollow retrieval lane",
 "proving":"reroute failing test to rnd experiment lane and farreach route check",
 "assay":"reroute unverified claim to hollow search and market evidence shelf; passport held"}

def build(write=True):
    ing=load("ingredient_specs.json")["planets"]; state=load("state.json")
    planets={}; proof=[]
    for planet,why in FIVE.items():
        v=ing[planet]; web=[s for s in v["ingredients"] if s["kind"]=="web-reference"]
        design=[s for s in v["ingredients"] if s["kind"]=="design"][0]
        payload={"title":design["title"],"planet":planet,"maker":v["organizers"][0],
         "checker":"VERA Threshold","audience":design["what"].split(" using")[0][:80],
         "Target_User":design["what"],
         "Core_Pain_Point":"recorded buyer job with no checked packet: "+design["what"],
         "Deliverable_Format":"MD+CSV+HTML+JSON+ZIP",
         "Step_by_Step_Mechanism":["Lease exact ingredient IDs from the material desk",
           "Maker builds the named files from the locked canon slice",
           "Separate checker runs schema, sandbox and completeness gates",
           "VERA grades pass or fail without rewriting the draft",
           "Package checked files with manifest and provenance receipt"],
         "Verification_Source":{"materialId":web[0]["id"],"url":web[0]["source"],
           "date":web[0]["date"],"taint":"untrusted-web pointer, summaries never copied",
           "humanComplaint":"[OPEN_SLOT] no sourced complaint on record"},
         "realityManifest":{"audience":design["what"].split(" using")[0][:80],
           "maxFileBytes":5000000,"formats":sorted(FORMATS),"pricingTier":"UNKNOWN",
           "temperature":"UNKNOWN deterministic local code"},
         "materialIds":[design["id"]]+[s["id"] for s in web[:3]],
         "formula":"(68-42)+10","csv":"step,owner,gate\nlease,Organizers,schema\ncheck,VERA,preflight\n",
         "promisedSections":4,"sections":["how to use","template","worked example","checklist"],
         "claims":["internal draft, capped 79, rights UNKNOWN"]}
        good=validate(payload,planet); proof.append({"case":planet+" recorded design","result":good})
        planets[planet]={"name":v["name"],"why":why,"organizers":v["organizers"],
         "roles":{"dreamer":v["organizers"][0]+" plus planet maker seats, divergence in sandbox only",
           "groundingInspector":v["organizers"][1]+" plus Echo, recorded pointers only",
           "logicInspector":"VERA Threshold, pass or fail, never rewrites",
           "temperature":"UNKNOWN deterministic local code, no model call"},
         "gates":["structural","inputGrounding","factual","sandbox","preflight"],
         "reroute":REROUTE[planet],"seedPayload":payload,"seedVerdict":good}
    base=copy.deepcopy(planets["m2m"]["seedPayload"])
    cases={}
    x=copy.deepcopy(base); x["Core_Pain_Point"]="helps businesses grow"; cases["vague"]=validate(x,"m2m")
    x=copy.deepcopy(base); del x["Verification_Source"]; cases["missingSource"]=validate(x,"m2m")
    x=copy.deepcopy(base); x["claims"]=["studies show 40% more sales, guaranteed"]; cases["fabricated"]=validate(x,"m2m")
    x=copy.deepcopy(base); x["formula"]="1/0"; cases["badFormula"]=validate(x,"proving")
    x=copy.deepcopy(base); x["formula"]="__import__('os')"; cases["unsafeCode"]=validate(x,"proving")
    x=copy.deepcopy(base); x["sections"]=x["sections"][:2]; cases["incomplete"]=validate(x,"assay")
    x=copy.deepcopy(base); x["checker"]=x["maker"]; cases["selfCheck"]=validate(x,"rnd")
    x=copy.deepcopy(planets["market"]["seedPayload"]); x["claims"]=["demand is huge and it will sell"]
    cases["marketClaim"]=validate(x,"market")
    x=copy.deepcopy(base); x["realityManifest"]["pricingTier"]="locked"; cases["lockedPrice"]=validate(x,"m2m")
    others=sorted(set(ing)-set(FIVE))
    out={"schema":"oc-gated-validation-five-planets-v1","at":"2026-12-16 11:56 PST",
     "ownerExact":"five planets that may need this not all planets you gotta have room for rerouting",
     "research":RESEARCH,
     "redTeam":["no invented complaints, quotes, demand or statistics; human complaint [OPEN_SLOT]",
       "pricing tier UNKNOWN, AI never locks price","temperature UNKNOWN, deterministic code",
       "sandbox arithmetic and CSV only, arbitrary code refused",
       "schema well-formed is not true; factual and pre-flight gates stay separate",
       "full pipeline on five planets only; eleven keep creative and rerouting room",
       "hard sale gates universal: cap 79, rights, rehearsal, owner tap"],
     "requiredFields":REQUIRED,"formats":sorted(FORMATS),
     "preflightRubric":{"factualAccuracy":"every claim recorded or stripped",
       "logicalCohesion":"step A leads to step B, no missing instructions",
       "actionability":"concrete templates and examples, no guessing",
       "scopeAlignment":"exact format and audience from the reality manifest"},
     "planets":planets,"reroutingRoom":{p:{"lane":"creative and reroute lane, full pipeline not applied",
       "universalGates":"cap 79, rights UNKNOWN, human rehearsal, owner tap"} for p in others},
     "proof":{"pass":proof,"failCases":cases,
       "counts":{"gatedPlanets":5,"reroutingPlanets":len(others),"dropworld":"sealed",
         "seedPass":sum(r["result"]["verdict"].startswith("PASS") for r in proof),
         "failCaught":sum(r["verdict"]=="FAIL" for r in cases.values())}},
     "factory":{"run":state["runs"],"warehouse":len(state["warehouse"]),"capped":79,
       "rights":"UNKNOWN","buyerReady":0,"sales":0},
     "honest":"deterministic local gates on recorded material; web pointers untrusted, no live models, no finished or buyer-ready claim"}
    if write:
        (FAC/"gated_validation.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
        lines=["# OC Gated Validation Pipeline — five planets, room to reroute","",
         "Full pipeline only where it is needed most. The other eleven active planets keep creative and rerouting room. Hard sale gates stay universal: cap 79, rights UNKNOWN, human rehearsal, owner tap. Dropworld sealed.","",
         "Gates in fixed order: structural JSON schema, input grounding, factual and role isolation, deterministic sandbox and completeness, pre-flight rubric (factual, logical, actionable, scope). Dreamer never checks own work. Vague phrases auto-reject. Pricing UNKNOWN. Temperature UNKNOWN. Sandbox arithmetic and CSV only.",""]
        for p,v in planets.items():
            lines+=[f"## {v['name']} ({p})",f"Why: {v['why']}.",
             f"Dreamer {v['roles']['dreamer']}; grounding {v['roles']['groundingInspector']}; logic {v['roles']['logicInspector']}.",
             f"Seed: {v['seedPayload']['title']} — {v['seedVerdict']['verdict']}, gates {v['seedVerdict']['gates']}.",
             f"Fail path: {v['reroute']}.",""]
        lines+=[f"Rerouting room: {', '.join(others)}.","",
         f"Proof: {out['proof']['counts']}. Fail cases caught: "+", ".join(cases)+".","",
         out["honest"]+". 0 buyer-ready, 0 sales."]
        (FAC/"GATED-VALIDATION.md").write_text("\n".join(lines)+"\n")
    return out
if __name__=="__main__":
    print(build()["proof"]["counts"])
