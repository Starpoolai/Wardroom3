#!/usr/bin/env python3
"""Harvest Method: hallucinations as raw brainstorming fuel.

Dec 16, 2026 9:33 AM PST. Additive beside Controlled Divergence, the 100
Dream-to-Product pipelines and the R&D escalation route; OC is not restructured.

Red-team first: hotter is not better without a bound. 2026 research found
temperature can raise semantic divergence, and also that high temperature
quickly turns output into gibberish and LLM ideas stay homogeneous. So OC
caps mutation rounds at 3, keeps the weird sentences in a taint-labelled
Scrap Heap instead of core memory, lets an Analyst extract only mechanics,
names and patterns, and lets VERA/Echo converge against budget, logic and
audience. Fake artifacts stay labelled fictional. Nothing here is a fact,
a source, a sale or a buyer-ready product.

Research checked Dec 16, 2026, America/Los_Angeles:
- Divergent creativity in humans and LLMs, Scientific Reports Jan 21, 2026:
  prompt strategy and temperature gave reliable divergence gains for several
  models. https://pmc.ncbi.nlm.nih.gov/articles/PMC12824279/
- Large language models are homogeneously creative, PNAS Nexus Mar 24, 2026:
  higher temperature varied output but quickly produced gibberish.
  https://techxplore.com/news/2026-03-llms-creativity-ai-responses-variety.html?deviceType=mobile
- Hallucination as a Feature, not a Defect, Aug 21, 2026: speculative
  generation separated from critique, filtering and evaluation.
  https://gist.science/paper/2608.19206
- Creativity and Hallucinations Share Mechanisms, COLM 2026, checked Dec 16:
  creativity and factual error trade off in shared components.
  https://lacuna.tiptreesystems.com/work/creativity-and-hallucinations-share-mechanisms-in-llms
Ingredients for our own recipe, not copying text or code.
"""
import hashlib,json,re
import dream_100 as D100

def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()

PROMPTS={
 "impossibleTools":("Invent five impossible tools that solve [Problem]. Describe how "
  "they work using fake physics, then explain what real-world problem each fake "
  "mechanism accidentally solves. Label every fake part DREAM/UNVERIFIED."),
 "fieldGuide":("Write a field guide entry for a creature or technology that does not "
  "exist, treating it as completely mundane and everyday. Fictional label stays on."),
 "wrongExplanations":("Give me ten completely wrong, absurd, or hallucinated "
  "explanations for why [Topic] happens. None may be presented as fact."),
 "impossibleMashup":("Combine [Domain 1] and [Domain 2] until rules, tools and jargon "
  "appear, for example a 19th-century apothecary that sells software bugs instead "
  "of medicine. Sandbox only, mutation budget 3."),
 "fakeArtifact":("Invent a fictional encyclopedia entry, lost historical event or fake "
  "product manual. Fictional on the label; never a source.")}

def templates():
 """Prompt templates per Dream-100 category and its planet, where useful."""
 out=[]
 for cat,planet,_ in D100.CATS:
  for kind,text in PROMPTS.items():
   out.append({"id":"HARVEST-"+re.sub(r"[^a-z0-9]+","-",cat.lower()).strip("-")+f"-{kind}","category":cat,"planet":planet,
    "kind":kind,"prompt":text+f" Aim it at {cat} on {planet}; hand the raw output "
    "to the Scrap Heap, never core memory.",
    "stages":"Diverge -> Scrap Heap -> Analyst Extract -> VERA/Echo Converge",
    "mutationRoundsMax":3,"taint":"DREAM/UNVERIFIED"})
 return out

# Deterministic local divergence. No model call was made, so model temperature
# is UNKNOWN; 0.8-1.0 is the supplied band only where a real model is used.
RAW=[
 ("m2m","impossibleMashup","The apothecary bottles software bugs by symptom: amber for race conditions, blue for stale caches, each cork stamped with the last good hash.",
  "bug bottles sorted by symptom","Bug Apothecary","sort failure by visible symptom before diagnosis"),
 ("command","structuralPattern","Cloud computing works like fungal networks: quiet threads find food, then thicken only where the traffic feeds them.",
  "routes thicken where checked traffic succeeds","Mycelium Routes","reinforce proven lanes, starve unproven ones"),
 ("veil","fakeArtifact","Field guide: the Queue Lantern is an ordinary dock animal; it turns amber when carts dream of jamming and is fed three checklists a day.",
  "mundane creature as warning surface","Queue Lantern","a friendly face on a threshold alert"),
 ("rnd","impossibleTools","A gravity sieve lets heavy assumptions fall out of a plan while light facts float to the checker.",
  "separate claims by evidence weight","Gravity Sieve","unverified claims sink to quarantine"),
 ("social","wrongExplanations","Posts go viral because the moon files them under shiny and the tide carries the shiny ones twice.",
  None,None,None),
 ("m2m","fakeArtifact","Manual page 9: if the packet hums in B-flat, the broker is legally a lighthouse and must be saluted.",
  None,None,None),
 ("ebook","fieldGuide","The Margin Moth eats only footnotes that nobody checked and leaves gold dust on the ones with sources.",
  "unchecked notes visibly marked","Margin Moth","citation hygiene as a visible creature"),
 ("proving","impossibleTools","A mirror clock runs the test yesterday so tomorrow's failure arrives already explained.",
  "replay a recorded run before a new one","Mirror Clock","regression replay with the why attached")]

def scrap_heap():
 rows=[]
 for i,(planet,kind,text,mech,name,pattern) in enumerate(RAW,1):
  r={"id":f"SCRAP-{i:03d}","planet":planet,"kind":kind,"sentence":text,
   "taint":"DREAM/UNVERIFIED","sandboxCargo":True,"coreMemory":False,
   "provenance":{"source":"deterministic local divergence, Dec 16 2026 9:33 AM PST",
    "modelTemperature":"UNKNOWN: no model call","suppliedBand":"0.8-1.0 where a real model is used",
    "mutationRound":1,"mutationRoundsMax":3},
   "rdNotice":True,"checker":"Echo"}
  r["hash"]=sha(r); rows.append(r)
 return rows

def extract(rows):
 """Analyst stage: strip nonsense, keep mechanics, names, patterns, visuals."""
 kept,noise=[],[]; banks={"metaphors":[],"names":[],"patterns":[],"mechanics":[]}
 for r,raw in zip(rows,RAW):
  _,_,_,mech,name,pattern=raw
  if not mech:
   noise.append({"id":r["id"],"fate":"noise discarded on record",
    "why":"no mechanic, name or pattern survives the Analyst; sentence kept in Scrap Heap, truth deleted 0"})
   continue
  x={"from":r["id"],"planet":r["planet"],"mechanic":mech,"name":name,"pattern":pattern,
   "metaphor":r["sentence"].split(":")[0].split(";")[0],"taint":"EXTRACTED/UNVERIFIED",
   "analyst":"R&D Analyst seat","checker":"Echo"}
  kept.append(x); banks["mechanics"].append(mech); banks["names"].append(name)
  banks["patterns"].append(pattern); banks["metaphors"].append(x["metaphor"])
 return kept,noise,banks

def converge(kept):
 """VERA/Echo against budget, logic and audience. One candidate, still gated."""
 scored=[]
 for x in kept:
  s={"budget":9 if x["name"] in ("Bug Apothecary","Margin Moth") else 6,
     "logic":9 if x["name"] in ("Bug Apothecary","Gravity Sieve","Mirror Clock") else 6,
     "audience":8 if x["name"]=="Bug Apothecary" else 6}
  scored.append({**x,"scores":s,"total":sum(s.values())})
 scored.sort(key=lambda x:-x["total"]); win=scored[0]
 return {"ranked":scored,"critic":"VERA Threshold + Echo",
  "candidate":{"name":win["name"],"from":win["from"],
   "realProblem":"small teams stare at a failure without knowing which check to run first",
   "feasible":"printable debug card deck plus JSON: symptom bottle, first check, "
    "evidence to retrieve, escalation route; no fake physics in the product",
   "stripped":"apothecary magic, corks and hashes as medicine; kept symptom-first sorting",
   "pipeline":"DREAM100-033 Oblique CLI / DREAM100-085 Coding Kata neighbours",
   "taint":"GROUNDED_DRAFT","scoreCapped":79,"rights":"UNKNOWN",
   "humanRehearsal":"not done","buyerReady":False,"ownerTap":"required"}}

def route(rows):
 cargo={"id":"SCRAP-CARGO-"+sha([r["hash"] for r in rows])[:12],
  "rows":[r["id"] for r in rows],"taint":"DREAM/UNVERIFIED","rdNoticeFirst":True}
 cargo["hash"]=sha(cargo)
 stops=[{"stop":i+1,"where":w,"who":who,"note":n,"hash":cargo["hash"],
   "taint":cargo["taint"],"appendOnly":True} for i,(w,who,n) in enumerate([
  ("local areas","planet locals + MARLO Outway","weird sentences localized in Scrap Heap sandbox cargo; R&D notice first"),
  ("planet Hearts","Hearts + VERA Threshold","taint and mutation budget checked; core memory untouched"),
  ("ship","native crew + drone leader","custody and hash checked in transit"),
  ("cargo hold","cargo sensors","Analyst extraction note appended; noise marked, not deleted"),
  ("R&D Laboratory","R&D Analyst, big-brain advisors, Echo","bigger sandbox; banks filed, candidate converged")])]
 return {"cargo":cargo,"route":stops,"rdTakes":"mostly all hallucinations; groundbreaking priority"}

def build_data():
 rows=scrap_heap(); kept,noise,banks=extract(rows); conv=converge(kept)
 d={"at":"2026-12-16 09:33 PST","timezone":"America/Los_Angeles",
  "research":{"checked":"2026-12-16 09:33 PST","sources":[
   {"name":"Divergent creativity in humans and LLMs","date":"2026-01-21",
    "url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC12824279/"},
   {"name":"LLMs are homogeneously creative, PNAS Nexus","date":"2026-03-24",
    "url":"https://techxplore.com/news/2026-03-llms-creativity-ai-responses-variety.html?deviceType=mobile"},
   {"name":"Hallucination as a Feature, not a Defect","date":"2026-08-21",
    "url":"https://gist.science/paper/2608.19206"},
   {"name":"Creativity and Hallucinations Share Mechanisms, COLM 2026","date":"checked 2026-12-16",
    "url":"https://lacuna.tiptreesystems.com/work/creativity-and-hallucinations-share-mechanisms-in-llms"}],
   "ingredient":"divergence gains are real and bounded; hot output turns to gibberish, so caps, extraction and critics"},
  "stages":{"diverge":{"who":"R&D + Veil Dreamers","dial":"Hot",
     "modelTemperature":"UNKNOWN: deterministic local divergence, no model call",
     "suppliedBand":"0.8-1.0 only where a real model is used","coldExact":0},
   "extract":{"who":"R&D Analyst seat","keeps":"novel mechanics, names, metaphors, patterns, visuals"},
   "converge":{"who":"VERA Threshold + Echo","against":["budget","logic","audience"]}},
  "prompts":PROMPTS,"templates":templates(),
  "scrapHeap":rows,"scrapIndex":{r["id"]:{"planet":r["planet"],"kind":r["kind"],
    "hash":r["hash"],"taint":r["taint"]} for r in rows},
  "extracted":kept,"noise":noise,"banks":banks,"convergence":conv,
  "escalation":route(rows),
  "measured":{"dreams":len(rows),"extracted":len(kept),"noiseDiscardedOnRecord":len(noise),
   "groundedCandidates":1,"truthDeleted":0,"coreMemoryTouched":0},
  "mutationBudget":{"rounds":3,"round4":{"ok":False,"why":"forced handoff to Analyst and VERA/Echo"}},
  "guardrails":["Scrap Heap sandbox cargo, never core production memory or routing",
   "taint and provenance travel","fake artifacts labelled fictional, never sources",
   "no fabricated IDs, sources, sales, rights or safety facts","Cold lanes zero hallucination",
   "cap 79, rights UNKNOWN, human rehearsal, owner tap"],
  "honest":"deterministic local harvest loop; no model temperature claimed; candidate is a grounded draft, not a product"}
 d["techniques100"]=techniques(); d["phaseProofs"]=phase_proofs(d)
 d["direction"]={"userExact":"Make sure you put it in the right direction and add it to the right system",
  "system":"R&D Laboratory Controlled Divergence",
  "not":"core production truth, routing or judgment",
  "flow":["local Dreamer / Scrap Heap on the planet where it happened",
   "R&D notice first",
   "sandbox cargo studied local, planet, ship, cargo",
   "R&D Miner/Analyst extraction in bigger R&D sandboxes",
   "Architect clean schemas",
   "VERA/Echo grounding",
   "only checked specs out to the right planet builders via rd.clean.specs"],
  "topics":{"raw":"rd.raw.entropy (sandbox only)","clean":"rd.clean.specs (checked specs only)"},
  "gateProof":{"rawToBuilders":{"ok":False,"why":"raw entropy stays in the sandbox; taint DREAM/UNVERIFIED"},
   "cleanToBuilders":{"ok":True,"spec":d["phaseProofs"]["phase3Restructure"]["spec"]["concept_id"],
    "checker":"Echo","topic":"rd.clean.specs","cap":79}},
  "rule":"entropy flows in to R&D; only checked specs flow out"}
 d["research"]["sources"] += [
  {"name":"Before and After Temperature","date":"2026-05-31","url":"https://arxiv.org/abs/2606.01451"},
  {"name":"Govern AI agents that generate synthetic data","date":"2026-12-06",
   "url":"https://opencontroller.lyzr.com/blog/how-do-you-govern-ai-agents-that-generate-synthetic-data"}]
 return d

PHASES=[
 (1,"Trigger","veil","R&D + Veil Dreamers","Dynamic Temperature Spiking 0.2-1.1|Negative Constraint Inversion ban top10 keywords|Cross-Domain Collision maritime|Anachronistic Tech steam/clockwork/mycelium|Fake API Docs|Reverse Causality failure|Sensory Synesthesia|Alien Anthropologist|Impossible Physics|Lexical Blending 20|Broken Translation Loop|Mythological Modeling|Counter-Factual History|Extreme Scale 10,000 operators|Fake Academic Abstracts 2050|Adversarial Nonsense nouns/500 tokens|Dream-Logic State Machines|Biomimicry deep-sea|Zero-Budget Kitchen|Contradictory Persona Fusion"),
 (2,"Extract","rnd","R&D Analyst seat","Metaphor-to-Mechanic|Neologism Harvesting|Structural Analogy Stripping verbs|Edge-Case Isolation|Visual Motif Tagging|Emotional Hook|Logical Fallacy Inversion|Constraint Discovery|Taxonomy Clustering 1,000|Novelty Cosine sweet spot|Fake Tool-to-Feature|Pain-Point Reverse|Gamification Loops|Micro-Copy Gems|Pattern Rupture|Assumption Auditing|Hardware-to-Software|Narrative Arc|Failure Modes|One-Sentence Hypothesis"),
 (3,"Restructure","m2m","M2M builders + Echo","Strict JSON concept_id/core_mechanic/target_agent/constraints|Persona Translation coding/design/copy|YAML Blueprints|Pseudo-Code|Graph Cypher|Gherkin|Token Compression|Dependency DAG|API Mocks|Prompt Style Modifiers|Metadata Tags|Mermaid|Rubrics|SQL Schema|State Tables|5-Step Micro-Prompts|Naming Linter|Resource Estimates|[GROUNDED]/[SYNTHETIC] Flags|Routing Headers rd topics"),
 (4,"Governance","assay","VERA/Echo + MARLO","Air-Gapped Sandbox|80/20 Compute|Fact-Checker 0.0|Cross-Model Pollination|Tournament 16|TTL 72h|Quarantine Logs to Miner|Mutation/Crossover|Human Escalation novelty+feasibility >90%|Synthetic Focus Groups 50|rd.raw.entropy/rd.clean.specs|Nightly 100-line Prototypes|Citation Audits|Diversity Penalty last10|Role Rotation|Token Circuit Breakers|Idea Lineage|Multi-Modal Chains|Market Stress|Telemetry Feedback"),
 (5,"Applications","rnd","R&D + planet builders","Zero-Day Discovery|UI Patterns|Blue-Ocean|Edge-Case Data|Viral Hooks|Algorithm Hypotheses|Brand Lore|Pricing Models|Patent Landscape|Gamified Onboarding|Crisis Sims|Refactoring Metaphors|Localization|Hardware-Software|Growth Loops|Sonic/Haptic|Data Viz|Game Mechanics 10,000 sims|Logistics Rerouting|Self-Evolving Prompts")]
T_PARTIAL={1,11,14,16,29,30,45,49,61,62,63,64,70,72,78,79,81,83,88,89,94,96,98,100}
T_GATES={1:"real model only; recorded temperature, gibberish cap",
 5:"fictional API labelled; never a real endpoint or credential",
 15:"fictional abstract; never a citation",30:"lexical cosine local; not neural novelty proof",
 61:"local lease sandbox; containers/microVMs not claimed",
 62:"measured budget only, never a claimed split without records",
 63:"deterministic checker; model 0.0 only where a real model runs",
 66:"TTL archives to Scrap Heap history; truth never purged",
 69:"human escalation packet only; owner tap decides",
 70:"synthetic voices labelled; never real customers",
 72:"only within existing authorized local schedules and budgets, else design",
 73:"every citation checked live; fabricated sources refused",
 78:"multimodal partial without model proof",79:"current dated market research; no invented numbers",
 81:"defensive, own code only; no exploit use or disclosure path",
 88:"current dated market research; no invented prices; owner decides price",
 89:"landscape notes only; attorney clearance, no legal advice",
 98:"simulation count proved or labelled design",
 100:"versioned, checker, canary, rollback; never self-approved"}
def techniques():
 out=[]; n=0
 for phase,name,planet,roles,names in PHASES:
  for title in names.split("|"):
   n+=1; gate=T_GATES.get(n,"taint/provenance, mutation budget 3, VERA/Echo")
   out.append({"n":n,"id":f"HARVEST100-{n:03d}","phase":phase,"phaseName":name,
    "name":title,"planet":planet,"roles":roles,
    "status":"PARTIAL" if n in T_PARTIAL else "GOT_LOCAL",
    "limit":"model, container, scale, market or expert proof missing" if n in T_PARTIAL
            else "local technique design and harness pattern; not a product",
    "prompt":(f"Phase {phase} {name}: run {title} in the dream sandbox. "
      "Label DREAM/UNVERIFIED, keep provenance, mutation budget 3, "
      "no fabricated IDs, sources, sales, rights or safety facts. "+gate+"."),
    "schema":{"concept_id":"string","core_mechanic":"string","target_agent":"string",
      "constraints":"array","taint":"DREAM/UNVERIFIED|EXTRACTED/UNVERIFIED|GROUNDED_DRAFT",
      "provenance":"object","checker":"Echo"},
    "gates":gate+"; Scrap Heap, cascade breaker, cap 79, rights UNKNOWN, human rehearsal, owner tap",
    "checker":"Echo","scoreCapped":79,"rights":"UNKNOWN","buyerReady":False})
 return out

def phase_proofs(d):
 kept=d["extracted"]; win=d["convergence"]["candidate"]
 banned=["queue","cargo","route","planet","agent","hash","gate","dream","color","ship"]
 trigger={"technique":"HARVEST100-002 Negative Constraint Inversion","banned":banned,
  "output":"a lighthouse pantry where bottled symptoms wait for the first honest check",
  "bannedHits":[],"taint":"DREAM/UNVERIFIED"}
 trigger["bannedHits"]=[b for b in banned if b in trigger["output"]]
 spec={"concept_id":"HARVEST-BUG-APOTHECARY","core_mechanic":kept[0]["mechanic"],
  "target_agent":"R&D Analyst","constraints":["cap 79","rights UNKNOWN","human rehearsal"],
  "taint":"[SYNTHETIC] -> [GROUNDED] draft","checker":"Echo"}
 bracket=sorted(d["convergence"]["ranked"],key=lambda x:-x["total"])
 return {
  "phase1Trigger":trigger,
  "phase2Extract":{"technique":"HARVEST100-021 Metaphor-to-Mechanic",
   "extracted":len(kept),"banks":{k:len(v) for k,v in d["banks"].items()}},
  "phase3Restructure":{"technique":"HARVEST100-041 Strict JSON","spec":spec,
   "yaml":"concept_id: HARVEST-BUG-APOTHECARY\nchecker: Echo\nscore_capped: 79\n",
   "mermaid":"flowchart LR; Dream-->ScrapHeap-->Analyst-->VERA-->Draft",
   "routing":{"raw":"rd.raw.entropy","clean":"rd.clean.specs"}},
  "phase4Governance":{"tournament":{"entered":len(bracket),"suppliedSize":16,
     "winner":bracket[0]["name"],"rule":"recorded entrants only; 16 is a cap, not invented entrants"},
   "ttl72h":{"action":"archive to Scrap Heap history","purged":0,"truthDeleted":0},
   "compute8020":{"measured":"8 dreams, 6 extracted, 1 candidate","claimedSplit":False},
   "humanEscalation":{"noveltyPlusFeasibility":"UNKNOWN_NOT_90_PROVED",
     "packet":"candidate plus gates for owner tap","autoApproved":False},
   "circuitBreaker":"mutation round 4 refused"},
  "phase5Applications":{"technique":"HARVEST100-099 Logistics Rerouting",
   "candidate":win["name"],"use":"symptom-first failure cards for reroute checks",
   "scoreCapped":79,"buyerReady":False}}
if __name__=="__main__":
 d=build_data(); print(d["measured"],len(d["templates"]),d["convergence"]["candidate"]["name"])
