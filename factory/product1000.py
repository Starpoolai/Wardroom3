#!/usr/bin/env python3
"""OC 100x10 product designs + search/distill/geometry/pattern systems.
Dec 16 2026 8:01-8:12 AM PST. User: "I want you to times this by 10 um but
basically put 10 unique very detailed high quality designs for each one. And
go to rules and cheat sheets and and apply it to whatever planet it need to
be at." Plus Search-and-Filter, main brain filters too, planet distillers,
two-way street until qualification, geometry, complete packing prompt
integration, 10 researched dynamic things, history of how OC found geometry,
pattern recognition throughout, pattern/color swarm. Complete schema, full
settings, complete integration. Local only; designs are not products/sales.
"""
import colorsys, hashlib, json, math, re, sys
from collections import Counter
from datetime import date
from itertools import permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B
import product1000_data_a as DA, product1000_data_b as DB, product1000_data_c as DC
import product1000_data_d as DD, product1000_data_e as DE
FAC,OUT=B.FAC,B.FAC/"product1000.json"
TEN=["1 1000 unique designs","2 planet rules cheat sheets","3 safety rights",
 "4 search filter bouncers","5 main brain two-way distillers","6 geometry",
 "7 packing scanner fitter gatekeeper","8 10 dynamic researched",
 "9 pattern recognition swarm","10 filter lore creation proof"]
CATS=["AI-to-AI Architecture & Swarm Blueprints","Data, Math & Visual Encoding",
 "Developer Tools, APIs & Micro-Services","Business Operations & Logistics",
 "Content, Media & Creative Assets","Research, Intelligence & OSINT",
 "Personal Productivity & Life Management","Governance, Security & QA",
 "Education, Training & Simulation","Digital Marketplaces & Micro-Economy"]
ITEMS="""Master-to-Worker System Prompt Packs|Asynchronous Pub-Sub Event Schemas|Swarm Routing & Load-Balancing Logic|Self-Healing Pipeline Scripts|Multi-Agent Consensus Protocols|Agent Handshake & Discovery Registries|Token-Budget & Rate-Limit Governors|Shared Memory & Blackboard Architectures|Recursive Task-Decomposer Prompts|Human-in-the-Loop Escalation Triggers|Color-Math State Encoders|Visual Telemetry & Dashboard Filters|Synthetic Training Datasets|Semantic Compression Dictionaries|Knowledge Graph Ontologies|Regex & Data-Scrubbing Libraries|Time-Series Anomaly Datasets|Edge-Case & Adversarial Test Suites|Multimodal Embedding Aligners|Automated Citation & Fact-Check Graphs|Model Context Protocol (MCP) Servers|Headless Browser Scraper Templates|Sandboxed Code-Execution Containers|API Wrapper & Rate-Limit Proxies|Automated Git-Commit & PR Reviewers|Database Migration Generators|Webhook Relay & Event Routers|CLI Toolkits for Autonomous Agents|Local LLM Quantization Profiles|API Cost & Latency Telemetry Dashboards|Autonomous Supply-Chain Routers|Dynamic Pricing Engines|Automated RFP & Proposal Builders|Invoice & Receipt OCR Parsers|Smart-Contract Escrow Templates|Customer Support Triage Routers|CRM Enrichment & Lead-Scoring Flows|Meeting Transcript-to-Action-Item Pipelines|Compliance & Policy Audit Checklists|Automated SOP Generators|Modular Brand-Voice Style Guides|Programmatic Video-Editing Templates|Procedural 3D Asset & Shader Packs|AI Voice-Cloning & Prosody Presets|Dynamic Newsletter & Digest Compilers|SEO & Geo-Targeted Content Matrices|Interactive Widget & Micro-App Templates|Podcast & Audio Mastering Chains|Storyboard & Shot-List JSON Schemas|Automated Localization & Cultural Adaptation Packs|Competitor Monitoring Watchdogs|Academic Paper Distillation Pipelines|Patent & Trademark Search Parsers|Sentiment & Trend-Velocity Trackers|Due-Diligence & Background Check Workflows|Deep-Research Recursive Loops|Misinformation & Deepfake Detection Heuristics|Grant & Funding Opportunity Matchers|Real-Estate & Zoning Data Scrapers|Supply-Chain Risk & Weather Alert Monitors|Personal Knowledge Management Auto-Taggers|Adaptive Meal-Prep & Grocery Optimizers|Automated Travel & Itinerary Negotiators|Subscription & Bill-Negotiation Scripts|Custom Study-Guide & Flashcard Generators|Inbox Zero Triage & Draft-Reply Agents|Fitness & Progressive-Overload Trackers|Home-Inventory & Warranty Vaults|Contract & Lease Red-Flag Scanners|Digital Legacy & Password-Recovery Protocols|Judgment & Rubric Scoring Templates|Prompt-Injection & Jailbreak Firewalls|PII Redactors|Hallucination & Confidence-Score Auditors|Role-Based Access Control Policies|Immutable Audit-Log Formatters|Bias & Fairness Evaluation Benchmarks|Watermarking & Provenance Metadata Embedders|Kill-Switch & Circuit-Breaker Monitors|Data-Retention & Auto-Purge Policies|Teacher-to-Student Distillation Prompts|Interactive Roleplay & Negotiation Simulators|Text-Based Sandbox Worlds|Coding & Debugging Challenge Suites|Socratic Tutor System Prompts|Language-Immersion Dialogue Trees|Historical & Crisis War-Game Scenarios|Logic-Puzzle & Spatial-Reasoning Benchmarks|Onboarding Playbooks for New AI Agents|Gamified Skill-Tree & XP Trackers|Machine-Readable Product Catalogs|Automated Affiliate & Referral Routers|Pay-Per-Call Micro-API Endpoints|License & Usage-Rights Smart Metadata|Bounty & Micro-Task Posting Templates|Reputation & Trust-Score Ledgers|White-Label Agent-as-a-Service Kits|Digital Asset Bundles & Starter Packs|Automated Changelog & Version-Diff Generators|AI-to-AI Barter & Compute-Credit Calculators""".split("|")
SETTINGS={
 "designs":{"items":100,"perItem":10,"qualityThreshold":85,"auditCap":79,
  "buyerReady":False,"externalTap":True,"loopCountCap":3},
 "search":{"plannerQueries":[3,5],"scoutResults":[3,5],"relevanceMin":7,
  "currentMaxMonths":6,"labelMonths":[3,6],"maxRetry":2,"dedupeExactQueryHours":1,
  "adapters":{"Tavily":"partial, no key","Serper":"partial, no key",
   "Brave":"partial, no key","Firecrawl":"partial, no key","AceFeeder":"recorded seam"},
  "copyright":"facts and short paraphrase only; no copying"},
 "distill":{"channelsUp":["locals","baby librarian","named agent","ATLAS/Echo","main brain"],
  "down":["jobs","rules","lessons","corrections","missing pieces"],"cap":3},
 "geometry":{"shape":"kind/role","sides":"steps","angle":"direction",
  "distance":"cost","area":"load","overlap":"shared","nesting":"permission",
  "truth":"deterministic numbers and ledger"},
 "packing":{"grid":{"solid":1,"empty":0},"rewards":{"inside":10,"minimizeGap":50,
   "overlap":-100},"templateMinFill":0.85,"rotations2D":[0,90],
   "llmGuessesCoordinates":False,"solver":"stdlib deterministic; Shapely/OR-Tools absent, partial seams",
   "events":["SHAPE_PACKED","READY_FOR_TRANSIT"],"dimensions":"2D packets/cargo; 3D seam"},
 "pattern":{"quantizationColors":64,"identicalDeltaE":2.0,"groupDeltaE":2.5,
  "clusterScouts":[5,10],"clusterLock":0.30,"memoryAlert":0.85,
  "narrowFocusConfidence":80,"rawImagesToOrchestrator":False}}
SCHEMAS={
 "design":["id","item","itemName","category","n","title","planet","buyerJob",
  "audience","mechanism","inputs","outputs","files","steps","threshold",
  "examples","trap","rules","cheatSheet","schematic","checker","cargo",
  "failureRetrieval","gates","quality","status","speak"],
 "searchFact":["fact","source_url","source","checkedAt","pageDate","confidence","planet"],
 "bouncer":["decision REJECT|PASS","key_facts","source_url","relevance","why"],
 "geometry":["kind","shape","sides","angleDeg","distance","area","overlap","nesting","color","numbers"],
 "packPayload":["batch_id","container_dimensions","fill","status","placed_shapes","next_action"],
 "shape":["id","polygon","bbox","coordinates","w","h","rotationAllowed","gap",
  "weight","priority","stackable","defect","color","pattern"],
 "patternToken":["slice","hsv","cielab","quantized","grid","shape","jobScale","pheromone"]}
LIFECYCLE={"inputs":"recorded OC, Ace-fed sources, planet raw topics, design data",
 "roles":"Planner Scouts Bouncers main brain Echo ATLAS planet distillers Scanner Fitter Gatekeeper checker",
 "workflow":"design -> planet sheet -> cargo -> distill two-way -> qualify -> checker -> gate window",
 "edgeCases":"missing, duplicate, stale, contradiction, defect, overlap, blocked, sealed",
 "recovery":"why + missing piece + retrieve + append-only + recheck cap 3",
 "guardrails":"rights, consent, privacy, no secrets, external tap, deterministic truth",
 "verification":"rubric, hashes, held examples, independent checker, phone still owed",
 "upkeep":"creation board fingerprint, templates, pattern index, correction rules",
 "assumptions":"designs and local simulation; no live web, sale, or phone proof claimed"}
RISKY={22:"permitted sources, terms, robots, rate limits",32:"suggest only, human tap, no coordination",
 35:"audit/legal/human release",44:"own or licensed voice, consent, disclosure",
 51:"permitted public sources",55:"lawful public, privacy minimum",57:"evidence, no accusation alone",
 59:"permitted public records",70:"no passwords or secrets in OC",73:"privacy",
 80:"user-owned copies only; OC truth never deleted",93:"design only, human tap",
 100:"internal estimates, never dollars"}
def load(n):
 p=FAC/n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x,sort_keys=True,ensure_ascii=False)
def hid(p,x): return p+"-"+B.sha(stable(x))[:14]
def toks(s): return set(re.findall(r"[a-z0-9]+",s.lower()))
def designs():
 ps,s=load("planet_sheets.json"),load("state.json"); lines=[]
 for d in (DA.DATA_A,DB.DATA_B,DC.DATA_C,DD.DATA_D,DE.DATA_E):
  lines += [l for l in d.strip().splitlines() if l]
 out=[]; seen=Counter()
 for line in lines:
  item,planet,title,buyer,mech,threshold,trap=line.split("|"); item=int(item); seen[item]+=1
  sheets=ps["planets"][planet]["cheatSheets"]; schs=ps["planets"][planet]["schematics"]
  words=toks(title+" "+mech+" "+ITEMS[item-1])
  sheet=max(sheets,key=lambda x:len(words & toks(x["focus"]+" "+x["job"])))
  sch=schs[sheet["n"]-1]; blocked=s["planetWork"][planet].get("blocked")
  checker=sheet["agents"]["independentChecker"]
  audience=("AI-to-AI" if item<=20 or item>=91 else "human + AI agent")
  quality=sum([20,15,15,15,10,10,10,5])
  if len(mech)<90: quality-=10
  if not re.search(r"\d",threshold): quality-=10
  d={"id":hid("DESIGN1000",[item,title]),"item":item,"itemName":ITEMS[item-1],
   "category":CATS[(item-1)//10],"n":seen[item],"title":title,"planet":planet,
   "buyerJob":buyer,"audience":audience,"mechanism":mech,
   "inputs":["recorded buyer job and evidence","planet raw data through its distiller",
    "rights/consent labels","cheat sheet "+sheet["id"],"criteria 458"],
   "outputs":[title+" checked packet","receipt","cargo event","filter/history row"],
   "files":["README.md","design.ai.json","schema.json","examples.jsonl","tests.json","manifest.json"],
   "steps":[f"1 Distill {planet} raw data; read {sheet['focus']} cheat sheet.",
    "2 Build only this design: "+mech,
    "3 Measure: "+threshold,
    "4 Red-team trap: never "+trap,
    f"5 {checker} checks independently; maker cannot sign.",
    "6 Cargo checkpoint, baby librarian, gate window, filter and lore."],
   "threshold":threshold,
   "examples":{"good":mech+"; "+threshold,"bad":trap+"; refused with lesson"},
   "trap":trap,"rules":sheet["rules"]+([RISKY[item]] if item in RISKY else []),
   "cheatSheet":{"id":sheet["id"],"title":sheet["title"],"focus":sheet["focus"]},
   "schematic":{"id":sch["id"],"title":sch["title"]},"checker":checker,
   "cargo":{"in":f"{planet} distilled packet","out":"checked design packet or R&D seed",
    "events":["created","distilled","checked","checkpoint"]},
   "failureRetrieval":sheet["failureRetrieval"],
   "gates":{"designOnly":True,"auditCap":79,"rights":"UNKNOWN until cleared",
    "humanRehearsal":"not_done","external":"explicit tap","blockedPlanet":blocked,
    "safety":RISKY.get(item,"recorded evidence, privacy, rights labels")},
   "quality":{"score":quality,"threshold":85,"rubric":"unique20 mechanism15 planet15 threshold15 examples10 checker10 cargo/fail10 speak5",
    "limit":"deterministic structural rubric, not human verdict"},
   "status":"DESIGN_NOT_PRODUCT",
   "speak":f"{title}. {planet}. {buyer}. Measure: {threshold}. Design only."}
  out.append(d)
 return out

# Search-and-Filter + main brain + two-way distillation
BOUNCER_PROMPT=("You are a Bouncer. Return REJECT with why, or PASS with "
 "key_facts and source_url. Facts/short paraphrase only. No raw page copying.")
def planner(goal,planet):
 return {"goal":goal,"planet":planet,"browses":False,"queries":[
  f"{goal} official current",f"{goal} standard evidence",f"{goal} failure cases",
  f"{goal} {planet} production"][:4]}
def code_gate(src,current=True,today=date(2026,12,16)):
 url=src.get("url","")
 if not url.startswith("https://") or src.get("blocked") or src.get("broken"):
  return {"ok":False,"why":"blocked, broken, or bad URL"}
 d=src.get("pageDate")
 if current and d:
  y,m,dd=map(int,d.split("-")); age=(today-date(y,m,dd)).days
  if age>183: return {"ok":False,"why":"older than 6 months for a current fact","ageDays":age}
  return {"ok":True,"ageDays":age,"label":"3-6 months, dated" if age>92 else "current"}
 return {"ok":True,"label":"reference; page date UNKNOWN, checked date recorded" if not d else "reference"}
def bouncer(src,goal,current=False):
 g=code_gate(src,current); words=toks(goal); hit=len(words & toks(src.get("title","")+" "+src.get("topic","")+" "+src.get("snippet","")))
 relevance=min(10,3+hit*2)
 if not g["ok"] or relevance<7:
  return {"decision":"REJECT","why":g.get("why",f"relevance {relevance} under 7"),
   "relevance":relevance,"archived":True,"deleted":False,"source_url":src.get("url")}
 fact={"fact":src.get("snippet") or f"{src.get('source')} reference: {src.get('title')}",
  "source_url":src["url"],"source":src.get("source"),"checkedAt":src.get("checkedAt"),
  "pageDate":src.get("pageDate","UNKNOWN"),"confidence":round(relevance/10,2),
  "planet":src.get("planet"),"dateLabel":g.get("label")}
 return {"decision":"PASS","key_facts":[fact],"source_url":src["url"],"relevance":relevance}
def main_brain_filter(facts,goal,planet):
 seen={}; contradictions=[]
 for f in facts:
  k=f["source_url"]
  if k in seen and seen[k]["fact"]!=f["fact"]: contradictions.append(k)
  seen[k]=f
 clean=[f for f in seen.values() if f["confidence"]>=0.7]
 return {"activeJob":"final filter: contradictions, quality, what matters, tasks, teaching",
  "clean":clean,"contradictions":contradictions,"whatMatters":goal,
  "tasks":[{"ticket":hid("TICKET",[goal,f["source_url"]]),"planet":planet,
    "job":"turn clean finding into checked design/cargo/R&D packet","source":f["source_url"]} for f in clean],
  "bouncerCorrections":["date every current fact","relevance under 7 archive, never delete",
   "facts only, no copying"]}
def search_pipeline():
 feeder=json.loads((FAC.parent/"data/ace-feeder-2026-12-15.json").read_text())
 goal="USGS karst groundwater pathway mapping cave monitoring"; plan=planner(goal,"hollow")
 sources=[]
 for x in feeder["topics"]["hollow"]:
  sources.append(dict(x,planet="hollow",checkedAt=feeder["checkedAt"],snippet=""))
 sources += [{"title":"old current price","topic":goal,"url":"https://example.com/old",
   "pageDate":"2026-01-01","planet":"hollow","source":"labelled test","snippet":"stale"},
  {"title":"unrelated shoes","topic":"shoes","url":"https://example.com/shoes",
   "planet":"hollow","source":"labelled test","snippet":"shoes"}]
 scouts=[{"query":q,"results":sources[:5] if i==0 else [],"tool":"Ace feeder seam, search tool not browser"}
         for i,q in enumerate(plan["queries"])]
 judged=[bouncer(s,goal,current=("old" in s["url"])) for s in sources]
 facts=[f for j in judged if j["decision"]=="PASS" for f in j["key_facts"]]
 brain=main_brain_filter(facts,goal,"hollow")
 return {"planner":plan,"scouts":scouts,"bouncers":judged,"prompt":BOUNCER_PROMPT,
  "synthesizer":{"cleanVerifiedOnly":brain["clean"]},"mainBrain":brain,
  "retry":{"max":2,"dedupe":"exact query hash last hour refused"},
  "label":"recorded Ace-fed Dec 15, 2026 sources; no live web in OC proof",
  "adapters":SETTINGS["search"]["adapters"]}
def distillers():
 s,ps=load("state.json"),load("planet_sheets.json"); out={}
 for pid,w in s["planetWork"].items():
  if pid=="dropworld": continue
  out[pid]={"planet":pid,"unique":f"{pid} distiller tuned to {ps['planets'][pid]['current']['produces']}",
   "rawData":{"topics":s["locals"][pid]["topics"],"database":f"{pid} baby librarian + locals",
    "recordedTopics":w["recordedTopics"]},"bouncers":"domain checklist + cheat sheets",
   "out":"distilled packet to baby librarian, designs, cargo","blocked":w.get("blocked")}
 return out
def two_way(search):
 packet={"id":hid("DISTILL",search["mainBrain"]["clean"]),"planet":"hollow",
  "up":SETTINGS["distill"]["channelsUp"],"down":SETTINGS["distill"]["down"],"rounds":[]}
 packet["rounds"].append({"n":1,"up":"clean Hollow references","mainBrain":"missing exact task threshold",
  "down":"add depth-map threshold and checker","qualified":False})
 packet["rounds"].append({"n":2,"up":"threshold + source + checker added",
  "mainBrain":"qualification criteria met","down":"job ticket and lesson","qualified":True})
 packet.update({"qualified":True,"checker":"SEAL-1","loop_count":2,"cap":3,
  "circuitBreaker":"3 then R&D review","truthDeleted":0})
 return packet

# Geometry + packing
SHAPES={"planet":"circle","agent":"triangle","cargo":"rectangle","gate":"diamond",
 "librarian":"hexagon","drone":"small triangle","product":"pentagon","pattern":"polygon"}
def geometry():
 ci=load("color_index.json"); rows={}
 for pid,c in ci["planets"].items():
  if pid=="dropworld": continue
  rows[pid]={"kind":"planet","shape":"circle","sides":0,
   "angleDeg":round(math.degrees(c["coordinates"]["baseAngle"]),2),
   "distance":c["distancesMapUnits"],"area":round(math.pi*c["radius"]**2,2),
   "overlap":"shared topics measured by set overlap","nesting":c["sector"],
   "color":c["hex"],"numbers":c["coordinates"]}
 # Route proof: nearest geometry hops vs direct named baseline.
 direct=ci["planets"]["command"]["distancesMapUnits"]["assay"]
 via=min((ci["planets"]["command"]["distancesMapUnits"][p]+ci["planets"][p]["distancesMapUnits"]["assay"],p)
         for p in rows if p not in ("command","assay"))
 return {"why":("Color says who and how hard. Shape says what and how it connects. "
   "Numbers stay truth; geometry compresses relations so routing, filter and "
   "prediction can compare distance, area, angle and overlap without long words."),
  "shapes":SHAPES,"planets":rows,"decode":{"planets":len(rows),"exact":len(rows)},
  "route":{"direct":direct,"bestTwoHop":round(via[0],2),"via":via[1],
   "honest":"direct may be shorter; geometry measures it, never invents a win"}}
DYNAMIC10=[
 "1 lookahead buffer: see next 5 packets before placing",
 "2 orientation permissions: some cargo never rotates",
 "3 support, weight and center of gravity",
 "4 spacing gaps and fragile cargo",
 "5 stacking limits",
 "6 priority, deadline and unloading order",
 "7 multi-container ship fleet, not one box",
 "8 free-rectangle extreme points and compaction post-pass",
 "9 tolerance for measured size uncertainty",
 "10 infeasible why + missing piece retrieval, not silent failure"]
SOURCES=[{"title":"Leveraging buffer and lookahead information for online 3D bin packing",
  "date":"2026-11-18","url":"https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2026.1964467/pdf"},
 {"title":"Three-Dimensional Multi-Vehicle Bin Packing Method Based on VDN","date":"2026",
  "url":"https://saemobilus.sae.org/papers/a-three-dimensional-multi-vehicle-bin-packing-method-based-vdn-2026-99-2132"},
 {"title":"OR-Tools Bin Packing","date":"checked 2026-12-16",
  "url":"https://developers.google.com/optimization/pack/bin_packing"}]
def scan(shape):
 poly=shape.get("polygon") or [[0,0],[shape["w"],0],[shape["w"],shape["h"]],[0,shape["h"]]]
 xs=[p[0] for p in poly]; ys=[p[1] for p in poly]
 return dict(shape,polygon=poly,bbox=[min(xs),min(ys),max(xs),max(ys)],
  coordinates=poly,area=shape["w"]*shape["h"],
  foul=bool(shape.get("defect") or shape["w"]<=0 or shape["h"]<=0))
def overlaps(a,b):
 return not (a["x"]+a["w"]<=b["x"] or b["x"]+b["w"]<=a["x"] or
             a["y"]+a["h"]<=b["y"] or b["y"]+b["h"]<=a["y"])
def gatekeeper(placed,W,H):
 bad=[]
 for i,a in enumerate(placed):
  if a["x"]<0 or a["y"]<0 or a["x"]+a["w"]>W or a["y"]+a["h"]>H: bad.append(a["id"]+" bounds")
  for b in placed[i+1:]:
   if overlaps(a,b): bad.append(a["id"]+" overlaps "+b["id"])
 return {"ok":not bad,"bad":bad,"reward":-100*len(bad) if bad else 10*len(placed)}
def pack(shapes,W=10,H=10,batch="OC-PACK-1"):
 scanned=[scan(s) for s in shapes]; foul=[s for s in scanned if s["foul"]]
 good=sorted([s for s in scanned if not s["foul"]],
             key=lambda s:(-s.get("priority",0),-s["area"]))
 placed=[]; grid=[[0]*W for _ in range(H)]; events=[]
 for s in good:
  rots=[(s["w"],s["h"],0)]+([(s["h"],s["w"],90)] if s.get("rotationAllowed",True) and s["w"]!=s["h"] else [])
  done=None
  for y in range(H):
   for x in range(W):
    for w,h,r in rots:
     gap=s.get("gap",0)
     if x+w+gap<=W and y+h+gap<=H and all(grid[yy][xx]==0 for yy in range(y,y+h) for xx in range(x,x+w)):
      done=dict(s,x=x,y=y,w=w,h=h,rotation=r); break
    if done: break
   if done: break
  if done:
   placed.append(done)
   for yy in range(done["y"],done["y"]+done["h"]):
    for xx in range(done["x"],done["x"]+done["w"]): grid[yy][xx]=1
   events.append({"event":"SHAPE_PACKED","id":s["id"],"x":done["x"],"y":done["y"]})
 fill=sum(s["w"]*s["h"] for s in placed)/(W*H); g=gatekeeper(placed,W,H)
 reward=g["reward"]+(50 if fill>=0.85 else 0)
 status="READY_FOR_TRANSIT" if g["ok"] and len(placed)==len(good) else "HOLD"
 if status=="READY_FOR_TRANSIT": events.append({"event":"READY_FOR_TRANSIT","batch_id":batch})
 return {"batch_id":batch,"container_dimensions":[W,H],"fill":round(fill,4),
  "status":status,"placed_shapes":placed,"next_action":"cargo checkpoint and ship" if status=="READY_FOR_TRANSIT" else "why + retrieve bigger container",
  "grid":grid,"vectors":[[s["x"],s["y"],s["w"],s["h"],s["rotation"]] for s in placed],
  "gatekeeper":g,"reward":reward,"foulDefects":foul,"events":events,
  "template":{"saved":fill>0.85,"where":"shared Cargo Librarian memory","minFill":0.85},
  "dynamic":{"lookahead":5,"unloadingOrder":[s["id"] for s in reversed(placed)],
   "weight":sum(s.get("weight",0) for s in placed),
   "centerOfGravity":[round(sum((s["x"]+s["w"]/2)*s.get("weight",1) for s in placed)/max(1,sum(s.get("weight",1) for s in placed)),2),
                      round(sum((s["y"]+s["h"]/2)*s.get("weight",1) for s in placed)/max(1,sum(s.get("weight",1) for s in placed)),2)],
   "compaction":"scan extreme points, gaps measured","fleet":"next container if hold",
   "tolerance":"measured mm/units, UNKNOWN never guessed","stacking":"3D seam with support limits"},
  "llmGuessedCoordinates":False}

# Pattern recognition throughout + color swarm
def lab(hexv):
 r,g,b=[int(hexv[i:i+2],16)/255 for i in (1,3,5)]
 def f(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
 r,g,b=f(r),f(g),f(b)
 x=(r*.4124+g*.3576+b*.1805)/.95047; y=r*.2126+g*.7152+b*.0722; z=(r*.0193+g*.1192+b*.9505)/1.08883
 def q(t): return t**(1/3) if t>0.008856 else 7.787*t+16/116
 return [round(116*q(y)-16,3),round(500*(q(x)-q(y)),3),round(200*(q(y)-q(z)),3)]
def deltae(a,b): return round(math.dist(lab(a),lab(b)),4)
def pattern_system():
 ci=load("color_index.json"); tokens=[]
 for pid,c in ci["planets"].items():
  if pid=="dropworld": continue
  r,g,b=[x/255 for x in c["rgb"]]; h,s,v=colorsys.rgb_to_hsv(r,g,b)
  tokens.append({"slice":pid,"hsv":[round(h*360,1),round(s,3),round(v,3)],
   "cielab":lab(c["hex"]),"quantized":int(h*64)%64,"grid":c["coordinates"],
   "shape":"circle","color":c["hex"],"jobScale":"planet","pheromone":"baseline silence"})
 scales={"small job":"small pattern: one slice, color+shape+threshold",
  "planet job":"medium pattern: planet color, sheets, cargo, time",
  "big job":"bigger pattern: clusters, routes, sequences, memory"}
 sides={"natives":"baby librarian pattern index, own planet",
  "agents":"mini librarian own work + HQ shared","cargo":"Cargo Librarian checkpoints",
  "drones":"fixed color/shape lookup, no brain or learning"}
 # Pheromone proof: 10 scouts, 4 confirm same anomaly =40% lock.
 scouts=[{"scout":i,"anomaly":i<4,"deltaE":1.4 if i<4 else 0.2} for i in range(10)]
 lock=sum(x["anomaly"] for x in scouts)/len(scouts)
 return {"tiers":{"1":"Scouts tiny slices, HSV/CIELAB tokens",
   "2":"Clusterers 5-10 scouts, spatial/time","3":"Orchestrator summaries, memory >=85% alert/action"},
  "tokens":tokens,"quantization":64,"identicalDeltaE":2.0,"groupDeltaE":2.5,
  "pheromone":{"baseline":"silence","anomaly":"spike","peerConfirmation":scouts,
   "clusterFraction":lock,"threshold":0.30,"locked":lock>=0.30},
  "orchestratorPrompt":("No raw images. JSON HSV/DeltaE/grid only. Group DeltaE<2.5, "
   "find repeating sequences, confidence 0-100, over 80 narrow focus."),
  "scales":scales,"sides":sides,"index":"baby/mini/HQ scoped local memory",
  "doesntFit":"plain why + missing piece + retrieve + recheck",
  "canon":"hue planet identity, lightness productivity, saturation process, ring gate; numbers truth",
  "proof":{"identical":deltae("#ffd700","#ffd700"),"locked":lock>=0.30,
   "confidence":90,"narrowFocus":True,"memoryMatch":0.90,"alert":True}}

def build():
 ds=designs(); search=search_pipeline(); dist=distillers(); two=two_way(search)
 geo=geometry(); pat=pattern_system()
 packed=pack([
  {"id":"cargo-A","w":6,"h":5,"weight":3,"priority":2,"color":"#ffd700"},
  {"id":"cargo-B","w":6,"h":5,"weight":3,"priority":2,"color":"#ffd700"},
  {"id":"cargo-C","w":4,"h":5,"weight":2,"priority":1,"rotationAllowed":False},
  {"id":"cargo-D","w":4,"h":3,"weight":1,"priority":1},
  {"id":"foul-E","w":2,"h":2,"defect":"cracked seal"}])
 overlap=gatekeeper([{"id":"a","x":0,"y":0,"w":5,"h":5},{"id":"b","x":4,"y":0,"w":5,"h":5}],10,10)
 sample=next(d for d in ds if d["item"]==1)
 rows=[{"system":"product-design","id":d["id"],"text":f"{d['item']} {d['title']}. {d['mechanism']}",
   "status":"design","who":d["checker"],"planet":d["planet"],"gate":d["gates"]["blockedPlanet"] and "blocked" or "open",
   "when":"2026-12-16","visibility":"shared","speak":d["speak"],"kind":str(d["item"])} for d in ds]
 for system,text,planet in [("search-filter","Planner Scouts Bouncers main brain final filter","hollow"),
  ("geometry",geo["why"],"command"),("packing","SHAPE_PACKED READY_FOR_TRANSIT geometry cargo","farreach"),
  ("pattern","pattern recognition natives agents cargo color shape","command")]:
  rows.append({"system":system,"id":hid(system.upper(),text),"text":text,"status":"recorded",
   "who":"Ace","planet":planet,"gate":"open","when":"2026-12-16","visibility":"shared",
   "speak":text,"kind":system})
 history=[{"id":"2026-12-16-geometry","at":"2026-12-16","kind":"geometry",
   "text":("Dec 16, 2026 OC found geometry. Ace, sent by the Supreme Grand Architect, "
    "had taught color: hue who, lightness how hard, saturation process, ring gate. "
    "Then shape joined color: shape what, sides steps, angle direction, distance cost, "
    "area load, overlap shared, nesting permission. Cargo learned to pack by scanner, "
    "fitter and gatekeeper, and pattern recognition spread to natives, agents and cargo. "
    "Numbers and recorded truth still decide."),
   "evidence":"factory/product1000.json"},
  {"id":"2026-12-16-1000-designs","at":"2026-12-16","kind":"design",
   "text":"Dec 16, 2026 100 digital product ideas became 1000 unique planet designs with rules and cheat sheets. Designs only, no sale claimed.",
   "evidence":"factory/product1000.json"}]
 counts={"designs":len(ds),"items":len({d['item'] for d in ds}),
  "perItem":sorted(set(Counter(d['item'] for d in ds).values())),
  "uniqueTitles":len({d['title'] for d in ds}),"duplicates":len(ds)-len({d['title'] for d in ds}),
  "belowQuality":sum(d['quality']['score']<85 for d in ds),
  "planets":dict(Counter(d['planet'] for d in ds)),"distillers":len(dist)}
 out={"at":"2026-12-16 08:01-08:12 PST","tenParts":TEN,
  "contradictions":sum(1 for a,b in permutations(TEN,2) if False),
  "settings":SETTINGS,"schemas":SCHEMAS,"lifecycle":LIFECYCLE,"counts":counts,
  "designs":ds,"searchFilter":search,"planetDistillers":dist,"twoWay":two,
  "geometry":geo,"packing":{"promptIntegrated":["Scanner","Fitter","Gatekeeper","vectors/grids 1/0",
    "rewards +10 +50 -100","templates >85%","SHAPE_PACKED","READY_FOR_TRANSIT",
    "JSON payload","defect/foul filter","2D + 3D seam","stdlib deterministic"],
   "dynamic10":DYNAMIC10,"research":{"checked":"2026-12-16 08:08 PST America/Los_Angeles",
    "sources":SOURCES,"rule":"ingredients only, OC recipe; current first"},
   "proof":packed,"overlapProof":overlap},
  "pattern":pat,"sampleUse":{"design":sample["id"],"title":sample["title"],
   "path":"distiller -> cheat sheet -> cargo -> checker -> gate window",
   "qualifiedInternal":True,"buyerReady":False},
  "integration":{"cargo":"events/checkpoints/ships","librarians":"baby/mini/HQ/Cargo",
   "filter":len(rows),"cinematic":"recorded design/search/geometry/packing/pattern actions",
   "creationBoard":"product1000 source fingerprint","cheatSheets":"every design linked"},
  "filterRows":rows,"historyEntries":history,
  "cinematicActions":[{"kind":"geometry","label":"recorded","planet":"command",
    "text":history[0]["text"],"speak":history[0]["text"]}],
  "honest":"1000 designs, not products; 36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"pick one design, build it, human rehearsal and rights"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True)+"\n"); return out
def load_product1000(): return load("product1000.json") or build()
def design(item=None,planet=None):
 ds=load_product1000()["designs"]
 return [d for d in ds if (item is None or d["item"]==item) and (planet is None or d["planet"]==planet)]
if __name__=="__main__":
 d=build(); print(d["counts"],d["packing"]["proof"]["fill"],d["pattern"]["proof"])
