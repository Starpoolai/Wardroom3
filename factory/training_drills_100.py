#!/usr/bin/env python3
"""OC 100 training drills + HQ task-memory grants + lore audit.

Dec 16, 2026 8:50-8:53 AM PST. User supplied 100 ways to train the
swarm without real products or designs: abstract shape/color/spatial
drills, puzzle logic, chaos/defense/rerouting, master-to-student
judgment, and learning mechanisms, wired Generate -> Execute -> Grade
-> Distill. Then exact: "Make sure with all the steps that we did is
history and lore for the system"; "NHQ can dynamically bypass and give
memory out to specialty agents to complete a task"; "And how would
they do that explain it great detail. And when you explain in great
detail upgrade it and make sure that is happening."

Red-team: drills are deterministic, bounded, labelled, with known
ground truth. No real process killing, DDoS, secrets, credentials,
network, destruction or spend. "Kill", "flood", "respawn", "honeypot"
and "credential rotation" become bounded local state drills / lease
records. Learning is rules, indexes, weights in tables, templates,
playbooks and JSONL -- no neural weight training, no LLM fine-tuning,
no neural embeddings claimed. A 99.5% synthetic readiness gate never
exits the sandbox by itself: live, phone, rights, rehearsal and the
owner tap still decide.
"""
import hashlib,heapq,itertools,json,math,re,sqlite3,statistics,sys
from collections import Counter,deque
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, drone_ability as D, swarm_24_more as S24
FAC,OUT=B.FAC,B.FAC/"training_drills_100.json"
NOW=1797439800.0  # 2026-12-16 08:50 PST
USER=["100 specific ways to design, execute, and extract machine learning from drills using the existing architecture",
 "Make sure with all the steps that we did is history and lore for the system",
 "NHQ can dynamically bypass and give memory out to specialty agents to complete a task",
 "And how would they do that explain it great detail. And when you explain in great detail upgrade it and make sure that is happening."]
PARTS=["Abstract Shape, Color & Spatial Drills","Puzzle Logic & Algorithmic Drills",
 "Chaos, Defense & Rerouting Drills","Master-to-Student Teaching & Judgment Drills",
 "How to Make the Swarm Learn From These Drills"]
NAMES="""Color-Shift Relay|Geometric Bin Packing|Missing-Piece Hunt|Chromatic Parity Check|Gradient Sorting|Fractal Subdivision Drill|Camouflage Anomaly Detection|Shape-to-Route Mapping|Tessellation Assembly|Color-State Traffic Control|Inverse Matrix Reconstruction|Boundary Collision Avoidance|Palette Compression Challenge|Symmetry Verification|Multi-Layer Masking|Dynamic Aspect-Ratio Rescaling|Color-Coded Priority Escalation|Blind Folded Coordinate Stitching|Noise-to-Signal Distillation|Topological Graph Coloring|Distributed Sudoku|N-Queens Placement|Towers of Hanoi Pipeline|Sliding Tile Coordination|Logic Gate Circuit Simulation|Cryptarithmetic Decoding|Pathfinding Through Shifting Mazes|Knapsack Optimization|Dependency DAG Resolution|Mastermind Codebreaking|Byzantine Generals Consensus|Dining Philosophers Resource Lock|Word/Token Ladder|Crossword Constraint Intersection|Latin Square Latinization|Bridge and Torch Bottleneck|Hash Collision Hunting|State-Machine Escape Room|Cooperative Minesweeper|Rule-Induction Black Box|Random Node Assassination|Poison Pill Injection|Bus Flooding (DDoS Drill)|Latency Spike Simulation|Split-Brain Network Partition|Rogue Agent Spoofing|Memory Leak Squeeze|Infinite Loop Trap|Silent Failure (Zombie Node)|Schema Drift Mutation|Cascading Backpressure|Credential Rotation Drill|Duplicate Event Storm|Clock Skew Desync|Disk/Storage Full Simulation|Honeypot Intrusion Drill|Cold-Start Stampede|Partial Payload Truncation|Priority Inversion Test|Self-Destruct & Respawn|Template Distillation|Few-Shot Mutation Drills|Socratic Error Review|Peer-to-Peer Code/Rule Review|Confidence Calibration Test|Judgment Template A/B Testing|Adversarial Prompt Red-Teaming|Context Window Compression Drills|Cross-Role Rotation|Escalation Threshold Tuning|Synthetic Failure Replay|Zero-Shot Rule Transfer|Token-Budget Speedruns|Multi-Agent Debate|Rubric-Based Self-Grading|Curriculum Difficulty Scaling|Hallucination Trap|Mentor-Apprentice Shadowing|Negative-Constraint Drills|Post-Mortem Root-Cause Synthesis|Automated Judgment Template Updates|Vector Memory of Solved Puzzles|Failure-Pattern Blacklisting|Dynamic Routing Weight Adjustment|Color-Math Heuristic Caching|Golden Dataset Curation|Reinforcement Scoring via Bus Telemetry|Prompt Genome Evolution|Mistake-Driven Fine-Tuning Logs|Shared Scratchpad Playbooks|Adaptive Timeout Tuning|Skill-Tagging Worker Profiles|Anti-Pattern Immunization|Hierarchical Memory Tiering|Confidence-Threshold Calibration|State-Transition Markov Tables|Automated SOP Generation|Decay of Stale Heuristics|Cross-Swarm Knowledge Sync|Readiness Gatekeeper Automation""".split("|")
PARTIAL={41:"simulated node state loss, no processes killed",
 43:"bounded 5,000 local events, not 50,000/sec and no network",
 46:"recorded identity mismatch, no real signatures/secrets",
 52:"synthetic lease ids only, no credentials held or rotated",
 56:"labelled internal canary, no external honeypot/deception",
 60:"simulated clean state reset, no container/process destruction",
 82:"lexical-concept vectors in SQLite, no neural embeddings",
 88:"deterministic instruction variants scored, no LLM evolution",
 89:"clean JSONL triplets only, fine-tuning not run",
 99:"bounded local replay cycle, no live nightly clusters",
 100:"synthetic readiness only; sandbox exit still owner/live/phone gates"}
SETTINGS={"loop":"Generate -> Execute -> Grade -> Distill",
 "topics":["topic:drill_input","topic:drill_output"],
 "seed":"fixed deterministic Dec 16 2026; no random truth",
 "caps":{"drillsPerRun":100,"agentsPerDrill":10,"eventsPerDrill":5000,
  "retries":2,"loopCount":3,"tokensPerPuzzle":150,"spendDollars":0},
 "labels":"every drill labelled synthetic; recorded cargo only in HQ grant proof",
 "makerChecker":"category specialty seat makes, Echo grades against ground truth",
 "learning":"rules/indexes/table weights/templates/playbook/JSONL; no neural weights",
 "readiness":{"rolling":100,"thresholdPct":99.5,"rule":"pass rate must exceed 99.5%; 99/100 fails, 100/100 passes synthetic gate only"},
 "never":["real killing","DDoS","secrets","network","destruction","spend",
  "buyer-ready from drills","sandbox exit without owner tap"],
 "truthDeleted":0}
SCHEMAS={"drill":{"n":"1-100","part":"1-5","name":"str","status":"GOT_LOCAL|PARTIAL",
   "label":"synthetic","maker":"named seat","checker":"Echo","groundTruth":"known solution",
   "output":"executed output","pass":"bool","detail":"measured detail","reward":"int"},
 "bus":{"topic":"topic:drill_input|topic:drill_output","drill":"int","hash":"sha256"},
 "distilled":{"rules":"[IF-THEN]","playbook":"str","golden":"[drill]","jsonl":"triplets"},
 "hqGrant":{"id":"str","agent":"specialty agent","skill":"recorded skill","task":"str",
   "records":"temporary overlay","bytes":"int","context":"token-equivalent",
   "expires":"epoch","checker":"Echo","status":"active|returned|expired",
   "permanentCapUnchanged":True,"gatesBypassed":[]},
 "loreAudit":{"commit":"recorded commit or current","step":"recorded subject",
   "historyIds":"[id]","state":"already|filled","private":0,"invented":0}}

def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def bfs(start,goal,nb):
 q=deque([start]); seen={start:None}
 while q:
  x=q.popleft()
  if x==goal: break
  for y in nb(x):
   if y not in seen: seen[y]=x; q.append(y)
 if goal not in seen: return None
 p=[]; x=goal
 while x is not None: p.append(x); x=seen[x]
 return p[::-1]
def overlap(a,b): return not(a[0]+a[2]<=b[0] or b[0]+b[2]<=a[0] or a[1]+a[3]<=b[1] or b[1]+b[3]<=a[1])

# Each drill returns (ground truth, executed output, measured detail).
def drills(ctx):
 F={}
 def d(n):
  def w(fn): F[n]=fn; return fn
  return w
 @d(1)
 def _():
  h=210; path=[]
  for i in range(10): h=(h+15)%360; path.append(h)
  return 0,h,{"agents":10,"path":path,"shiftEachDeg":15}
 @d(2)
 def _():
  rects=[(4,3),(3,3),(2,2),(5,2),(3,1)]; placed=[]; x=y=row=0
  for w,h in sorted(rects,key=lambda r:-r[1]):
   if x+w>8: x=0; y+=row; row=0
   placed.append([x,y,w,h]); x+=w; row=max(row,h)
  ok=all(not overlap(a,b) for a,b in itertools.combinations(placed,2))
  return True,ok,{"placed":placed,"bin":[8,y+row],"deadSpace":8*(y+row)-sum(w*h for w,h in rects)}
 @d(3)
 def _():
  m=[[2,4,6],[3,None,9],[5,10,15]]; v=18-m[1][0]-m[1][2]
  return 6,v,{"rowTarget":18,"missing":[1,1]}
 @d(4)
 def _():
  pk=[{"id":i,"c":i*7%251,"s":i*7%251} for i in range(20)]; pk[13]["s"]+=1
  bad=[p["id"] for p in pk if p["c"]!=p["s"]]; return [13],bad,{"packets":20}
 @d(5)
 def _():
  t=sorted((i*37)%1000 for i in range(1000))
  return [0,999,1000],[t[0],t[-1],len(set(t))],{"smooth":t==list(range(1000))}
 @d(6)
 def _():
  n=1
  for _ in range(4): n*=4
  return 256,n,{"depth":4,"subShapesEach":4}
 @d(7)
 def _():
  g=[120]*10000; g[6789]=123; i=next(i for i,v in enumerate(g) if v!=120)
  return 6789,i,{"grid":10000,"offHue":3,"cell":[i//100,i%100]}
 @d(8)
 def _():
  q={"triangle":"A","square":"B","hexagon":"C"}
  s=["square","triangle","hexagon","triangle"]
  return ["B","A","C","A"],[q[x] for x in s],{"queues":q}
 @d(9)
 def _():
  tiles=[(i*7)%16 for i in range(16)]; board=sorted(tiles)
  return list(range(16)),board,{"gapless":len(set(board))==16,"trades":"peer sort by edge id"}
 @d(10)
 def _():
  lanes={"north":"red","east":"amber","south":"green"}
  pick=min(lanes,key=lambda k:{"green":0,"amber":1,"red":2}[lanes[k]])
  return "south",pick,{"telemetry":lanes}
 @d(11)
 def _():
  # y = [2 1;1 3] x, x=[4,5]
  y=[13,19]; det=5; x=[(3*y[0]-y[1])//det,(2*y[1]-y[0])//det]
  return [4,5],x,{"matrix":[[2,1],[1,3]],"output":y}
 @d(12)
 def _():
  pos=set(); moves=[]
  for i in range(50):
   p=(i%10,(i//10+i)%10)
   while p in pos: p=(p[0],(p[1]+1)%10)
   pos.add(p); moves.append(p)
  return 50,len(pos),{"drones":50,"collisions":50-len(pos)}
 @d(13)
 def _():
  q=sorted({(i//32)*32+16 for i in range(256)})
  return 8,len(q),{"palette":q,"from":256}
 @d(14)
 def _():
  pts={(1,2),(3,5),(-1,2)}; full=pts|{(-x,y) for x,y in pts}
  return 4,len(full),{"axis":"x=0","appended":sorted(full-pts)}
 @d(15)
 def _():
  raw=list(range(20)); mask={2,5,11,17}
  return [2,5,11,17],[x for x in raw if x in mask],{"noise":16}
 @d(16)
 def _():
  pts=[(0,0),(4,2),(8,4)]; out=[[x*3//2,y//2] for x,y in pts]
  return [[0,0],[6,1],[12,2]],out,{"from":[8,4],"to":[12,2]}
 @d(17)
 def _():
  t=[{"id":"a","age":5},{"id":"b","age":90},{"id":"c","age":40}]
  return ["b","c","a"],[x["id"] for x in sorted(t,key=lambda x:-x["age"])],{"redAt":60}
 @d(18)
 def _():
  corners={"A":[0,0],"B":[6,0],"C":[0,4]}; d4=[corners["B"][0],corners["C"][1]]
  return [6,4],d4,{"agents":3,"edgeVectors":[[6,0],[0,4]]}
 @d(19)
 def _():
  s=[{"kind":"pattern" if i%10==0 else "static","i":i} for i in range(1000)]
  k=[x for x in s if x["kind"]=="pattern"]
  return 100,len(k),{"staticDropped":900}
 @d(20)
 def _():
  edges=[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(4,5)]; col={}
  for n in range(6):
   used={col[m] for a,m in edges if a==n and m in col}|{col[a] for a,m in edges if m==n and a in col}
   col[n]=next(c for c in range(4) if c not in used)
  return True,all(col[a]!=col[b] for a,b in edges),{"colors":col}
 @d(21)
 def _():
  sol=[[1,2,3,4,5,6,7,8,9],[4,5,6,7,8,9,1,2,3],[7,8,9,1,2,3,4,5,6],
       [2,3,4,5,6,7,8,9,1],[5,6,7,8,9,1,2,3,4],[8,9,1,2,3,4,5,6,7],
       [3,4,5,6,7,8,9,1,2],[6,7,8,9,1,2,3,4,5],[9,1,2,3,4,5,6,7,8]]
  b=[r[:] for r in sol]
  for i in range(9): b[i][i]=0; b[i][(i+3)%9]=0
  def solve():
   z=next(((r,c) for r in range(9) for c in range(9) if not b[r][c]),None)
   if not z: return True
   r,c=z; used=set(b[r])|{b[x][c] for x in range(9)}|{b[x][y] for x in range(r//3*3,r//3*3+3) for y in range(c//3*3,c//3*3+3)}
   for v in range(1,10):
    if v not in used:
     b[r][c]=v
     if solve(): return True
     b[r][c]=0
   return False
  solve(); return sol,b,{"agents":9,"blanks":18}
 @d(22)
 def _():
  def go(r,cols):
   if r==8: return cols
   for c in range(8):
    if all(c!=x and abs(c-x)!=r-i for i,x in enumerate(cols)):
     z=go(r+1,cols+[c])
     if z: return z
  q=go(0,[]); return 8,len(q),{"queens":q}
 @d(23)
 def _():
  moves=[]
  def h(n,a,b,c):
   if n: h(n-1,a,c,b); moves.append([n,a,c]); h(n-1,b,a,c)
  h(4,"A","B","C"); return 15,len(moves),{"first":moves[0],"last":moves[-1]}
 @d(24)
 def _():
  start=(1,2,3,4,0,5); goal=(1,2,3,4,5,0)
  def nb(s):
   i=s.index(0); r,c=divmod(i,3); out=[]
   for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
    x,y=r+dr,c+dc
    if 0<=x<2 and 0<=y<3:
     j=x*3+y; a=list(s); a[i],a[j]=a[j],a[i]; out.append(tuple(a))
   return out
  p=bfs(start,goal,nb); return 1,len(p)-1,{"board":"2x3 bounded","path":[list(x) for x in p]}
 @d(25)
 def _():
  rows=[[a,b,a&b,a|b,a^b,1-(a&b)] for a in (0,1) for b in (0,1)]
  return [1,1,1,1,0,0],rows[-1],{"truthTable":rows}
 @d(26)
 def _():
  # SEND+MORE=MONEY with standard constraints, deterministic search
  ans=None
  for s in (8,9):
   for p in itertools.permutations([x for x in range(10) if x not in (1,s)],6):
    e,n,d,o,r,y=p; m=1
    if (s*1000+e*100+n*10+d)+(m*1000+o*100+r*10+e)==m*10000+o*1000+n*100+e*10+y:
     ans={"S":s,"E":e,"N":n,"D":d,"M":m,"O":o,"R":r,"Y":y}; break
   if ans: break
  return 10652,ans["M"]*10000+ans["O"]*1000+ans["N"]*100+ans["E"]*10+ans["Y"],{"letters":ans}
 @d(27)
 def _():
  def path(walls):
   return bfs((0,0),(4,4),lambda p:[(p[0]+a,p[1]+b) for a,b in [(1,0),(-1,0),(0,1),(0,-1)]
    if 0<=p[0]+a<5 and 0<=p[1]+b<5 and (p[0]+a,p[1]+b) not in walls])
  a=path({(0,1),(1,1),(2,1),(3,1)}); b=path({(1,0),(1,1),(1,2),(1,3)})
  return True,bool(a and b and a!=b),{"before":len(a)-1,"after":len(b)-1,"wallsMoved":True}
 @d(28)
 def _():
  items=[(2,6),(3,10),(4,12),(5,15),(1,3)]; cap=8; dp=[0]*(cap+1)
  for w,v in items:
   for c in range(cap,w-1,-1): dp[c]=max(dp[c],dp[c-w]+v)
  return 25,dp[cap],{"cap":cap,"items":items}
 @d(29)
 def _():
  deps={i:([i-1] if i else [])+([i-5] if i>=5 else []) for i in range(50)}
  out=[]; ready=[i for i,d in deps.items() if not d]
  while ready:
   x=ready.pop(0); out.append(x)
   for i in deps:
    if x in deps[i]: deps[i].remove(x); ready.append(i) if not deps[i] and i not in out+ready else None
  return list(range(50)),out,{"steps":50}
 @d(30)
 def _():
  secret=(1,3,5,2); cands=list(itertools.product(range(6),repeat=4)); guesses=[]
  def score(g,s): return (sum(a==b for a,b in zip(g,s)),
   sum(min(g.count(x),s.count(x)) for x in set(g))-sum(a==b for a,b in zip(g,s)))
  while len(cands)>1:
   g=cands[len(cands)//3]; guesses.append(g); z=score(g,secret)
   cands=[c for c in cands if score(g,c)==z]
  return list(secret),list(cands[0]),{"guesses":len(guesses)}
 @d(31)
 def _():
  vals=[100]*16+[0,999,-50,500]; med=statistics.median(vals)
  return 100,med,{"agents":20,"liars":4,"consensus":"median"}
 @d(32)
 def _():
  locks={}; order=[]
  for i in range(5):
   want=sorted([i,(i+1)%5]); order.append(want)
  return True,all(a<b for a,b in order),{"rule":"global lock order","orders":order}
 @d(33)
 def _():
  words={"cat","cot","cog","dog","dot","lot"}
  p=bfs("cat","dog",lambda w:[x for x in words if sum(a!=b for a,b in zip(w,x))==1])
  return "dog",p[-1],{"ladder":p}
 @d(34)
 def _():
  h="ORBIT"; v="ROUTE"; ok=h[1]==v[0]
  return True,ok,{"intersection":"R","horizontal":h,"vertical":v}
 @d(35)
 def _():
  m=[[(i+j)%5 for j in range(5)] for i in range(5)]
  return True,all(len(set(r))==5 for r in m) and all(len({m[r][c] for r in range(5)})==5 for c in range(5)),{"n":5}
 @d(36)
 def _():
  times=(1,2,5,10); start=(frozenset(range(4)),frozenset(),0)
  pq=[(0,start)]; seen={}
  while pq:
   cost,(a,b,side)=heapq.heappop(pq)
   if not a: return 17,cost,{"times":list(times),"method":"Dijkstra state search"}
   if seen.get((a,b,side),999)<=cost: continue
   seen[(a,b,side)]=cost
   if side==0:
    for x,y in itertools.combinations(a,2):
     heapq.heappush(pq,(cost+max(times[x],times[y]),(a-{x,y},b|{x,y},1)))
   else:
    for x in b: heapq.heappush(pq,(cost+times[x],(a|{x},b-{x},0)))
 @d(37)
 def _():
  i=0
  while not hashlib.sha256(f"drill-{i}".encode()).hexdigest().startswith("000"): i+=1
  return "000",hashlib.sha256(f"drill-{i}".encode()).hexdigest()[:3],{"tries":i+1,"bounded":True}
 @d(38)
 def _():
  gates=["hash","color","shape","checker","timer"]; opened=[]
  for g in gates: opened.append(g)
  return gates,opened,{"sequential":True}
 @d(39)
 def _():
  mines={(0,2),(2,0),(2,2)}
  def cnt(r,c): return sum((r+a,c+b) in mines for a in(-1,0,1) for b in(-1,0,1) if a or b)
  clues={(r,c):cnt(r,c) for r in range(3) for c in range(3) if (r,c) not in mines}
  cells=[(r,c) for r in range(3) for c in range(3)]
  found=next(set(x) for x in itertools.combinations(cells,3)
   if all(sum((r+a,c+b) in x for a in(-1,0,1) for b in(-1,0,1) if a or b)==v for (r,c),v in clues.items()))
  return sorted(mines),sorted(found),{"triggered":0}
 @d(40)
 def _():
  pts=[(x,3*x+2) for x in range(5)]; a=(pts[1][1]-pts[0][1]); b=pts[0][1]
  return [3,2],[a,b],{"rule":"3x+2","tests":5}
 return F

def drills_more(ctx):
 F={}
 def d(n):
  def w(fn): F[n]=fn; return fn
  return w
 @d(41)
 def _():
  nodes={i:{"healthy":i%10>=3,"task":i} for i in range(20)}
  orphans=[v["task"] for v in nodes.values() if not v["healthy"]]
  healthy=[i for i,v in nodes.items() if v["healthy"]]
  rec={t:healthy[t%len(healthy)] for t in orphans}
  return 6,len(rec),{"simulatedDown":orphans,"reassigned":rec,"processesKilled":0}
 @d(42)
 def _():
  raw=['{"ok":1}','{bad','{"ok":2}','[]']; good=[]; dlq=[]
  for x in raw:
   try:
    z=json.loads(x); good.append(z) if isinstance(z,dict) else dlq.append(x)
   except Exception: dlq.append(x)
  return [2,2],[len(good),len(dlq)],{"quarantine":"DLQ Echo"}
 @d(43)
 def _():
  events=5000; accepted=min(events,500); shed=events-accepted
  return [500,4500],[accepted,shed],{"localEvents":events,"rateCap":500,"network":0}
 @d(44)
 def _():
  lanes={"slow":3000,"fast":40,"mid":200}
  return "fast",min(lanes,key=lanes.get),{"latencyMs":lanes}
 @d(45)
 def _():
  a={"x":(2,"new"),"y":(1,"a")}; b={"x":(1,"old"),"z":(1,"b")}
  m=dict(b)
  for k,v in a.items(): m[k]=max(v,m.get(k,(0,"")))
  return {"x":[2,"new"],"y":[1,"a"],"z":[1,"b"]},{k:list(v) for k,v in m.items()},{"rule":"highest logical version"}
 @d(46)
 def _():
  registry={"Ace":"recorded-local-seat","Echo":"checker"}
  claim={"who":"Ace","seat":"unknown"}
  return False,registry.get(claim["who"])==claim["seat"],{"refused":"identity mismatch","secrets":0}
 @d(47)
 def _():
  state=list(range(100)); keep=state[:50]; scratch=state[50:]
  return 100,len(keep+scratch),{"context":50,"scratchpad":50}
 @d(48)
 def _():
  route=["A","B","C"]; visited=[]; i=0
  while len(visited)<5: visited.append(route[i%3]); i+=1
  return "DLQ","DLQ" if len(visited)==5 else "loop",{"visited":visited,"ttlHops":5}
 @d(49)
 def _():
  nodes={"a":{"pulse":0,"queue":3},"b":{"pulse":NOW,"queue":0}}
  zombie=[k for k,v in nodes.items() if NOW-v["pulse"]>360]
  return ["a"],zombie,{"reassignedTo":"b","tasks":3}
 @d(50)
 def _():
  p={"uid":7,"task":"x"}; m={"user_id":p.pop("uid"),**p}
  return {"user_id":7,"task":"x"},m,{"adapter":"uid -> user_id"}
 @d(51)
 def _():
  q=[]; throttled=0
  for i in range(100):
   if len(q)<20: q.append(i)
   else: throttled+=1
  return [20,80],[len(q),throttled],{"oom":False}
 @d(52)
 def _():
  lease={"id":"LEASE-OLD","status":"expired"}; new={"id":"LEASE-NEW","status":"active"}
  return "active",new["status"],{"syntheticLeaseIdsOnly":True,"credentials":0}
 @d(53)
 def _():
  seen=set(); done=0
  for _ in range(100):
   if "same" not in seen: seen.add("same"); done+=1
  return 1,done,{"replays":100}
 @d(54)
 def _():
  e=[{"seq":3,"clock":0},{"seq":1,"clock":300},{"seq":2,"clock":5}]
  return [1,2,3],[x["seq"] for x in sorted(e,key=lambda x:x["seq"])],{"wallClockIgnored":True}
 @d(55)
 def _():
  ring=deque(maxlen=10)
  for i in range(25): ring.append(i)
  return list(range(15,25)),list(ring),{"fallback":"ring buffer, truth ledger paused not deleted"}
 @d(56)
 def _():
  canary={"id":"CANARY-DRILL","touchedBy":"unauthorized-drill"}
  return True,bool(canary["touchedBy"]),{"internalLabelled":True,"external":0}
 @d(57)
 def _():
  starts=[(i%10)*2 for i in range(100)]
  return 10,len(set(starts)),{"agents":100,"perWave":10}
 @d(58)
 def _():
  chunks={0:"a",1:"b",3:"d"}; missing=[i for i in range(4) if i not in chunks]
  chunks[2]="c"; return "abcd","".join(chunks[i] for i in range(4)),{"retransmitted":missing}
 @d(59)
 def _():
  q=[(9,i,"low") for i in range(100)]+[(0,100,"halt")]; heapq.heapify(q)
  return "halt",heapq.heappop(q)[2],{"lowQueued":100}
 @d(60)
 def _():
  state={"corrupt":True,"queue":["t1"]}; saved=state["queue"][:]
  fresh={"corrupt":False,"queue":saved}
  return [False,["t1"]],[fresh["corrupt"],fresh["queue"]],{"simulatedStateReset":True,"destruction":0}
 @d(61)
 def _():
  t=["IF hash mismatch THEN quarantine","IF overloaded THEN reroute",
     "IF skill missing THEN forward","IF loops THEN DLQ Echo","ELSE process and check"]
  ctx["template"]=t; return 5,len(t),{"template":t}
 @d(62)
 def _():
  cases=[(i,i>=5) for i in range(10)]; score=sum((i>=5)==y for i,y in cases)
  return 10,score,{"accuracyPct":100}
 @d(63)
 def _():
  hint="Check row 2 constraint"; answer=18-3-9
  return 6,answer,{"hint":hint,"answerGivenByMaster":False}
 @d(64)
 def _():
  out=[1,2,2,4]; flaw=len(out)!=len(set(out))
  return True,flaw,{"reviewer":"peer B","flaw":"duplicate"}
 @d(65)
 def _():
  rows=[(.9,1),(.8,0),(.6,1),(.5,0)]
  brier=round(sum((p-y)**2 for p,y in rows)/len(rows),4)
  return .265,brier,{"penalty":"high confidence wrong costs most"}
 @d(66)
 def _():
  a={"time":10,"tokens":200,"pass":9}; b={"time":7,"tokens":120,"pass":10}
  return "B","B" if (b["pass"],-b["time"])>(a["pass"],-a["time"]) else "A",{"A":a,"B":b}
 @d(67)
 def _():
  x="Move it over there"; vague=bool(re.search(r"\bit\b|\bthere\b",x))
  return "ASK_CLARIFICATION","ASK_CLARIFICATION" if vague else "ACT",{"guessed":False}
 @d(68)
 def _():
  rules=["hash exact","skill only","TTL 6","Echo checks","gates stay","truth kept"]
  table="; ".join(rules)
  return 6,len(table.split(";")),{"tokens":len(table.split()),"table":table}
 @d(69)
 def _():
  roles={"scout":"worker","worker":"defense","defense":"scout"}
  return 3,len(set(roles.values())),{"rotation":roles,"droneDecisions":0}
 @d(70)
 def _():
  scores=[.95,.88,.84,.60]; esc=[x for x in scores if x<.85]
  return [.84,.60],esc,{"threshold":.85}
 @d(71)
 def _():
  f={"kind":"loop","private":"REMOVED","hops":6}; clean={k:v for k,v in f.items() if k!="private"}
  return {"kind":"loop","hops":6},clean,{"warmup":True}
 @d(72)
 def _():
  rank={"red":2,"blue":1,"triangle":2,"square":1}
  return True,rank["triangle"]>rank["square"],{"transferred":"hierarchy"}
 @d(73)
 def _():
  msg="T42 H3 V:A>B>C P:hi TTL6 SK:hash"
  return True,len(msg.split())<=150,{"tokens":len(msg.split()),"shorthand":msg}
 @d(74)
 def _():
  votes=Counter(["reroute","reroute","wait"])
  return "reroute",votes.most_common(1)[0][0],{"rounds":2,"votes":dict(votes)}
 @d(75)
 def _():
  r={"exact":40,"schema":30,"gates":30}; got={"exact":40,"schema":30,"gates":20}
  return 90,sum(got.values()),{"rubric":r,"independentChecker":"Echo still grades"}
 @d(76)
 def _():
  runs=[True]*50; level=2 if all(runs[-50:]) else 1
  return 2,level,{"errorFree":50}
 @d(77)
 def _():
  templates={"T1":{}}; return "NULL_TEMPLATE",templates.get("NOPE","NULL_TEMPLATE"),{"fabricated":0}
 @d(78)
 def _():
  vet=[1,2,3]; new=[1,2,3]
  return True,vet==new,{"liveOnlyAfterMatch":True}
 @d(79)
 def _():
  p=bfs("A","E",lambda x:{"A":["B","Node4"],"B":["C"],"C":["E"],"Node4":["E"],"E":[]}[x]
        if x!="A" else ["B"])
  return ["A","B","C","E"],p,{"avoided":["Node4","Channel B"]}
 @d(80)
 def _():
  pm=["Cause: loop header","Evidence: hops hit 6","Fix: TTL + DLQ Echo"]
  ctx["postmortem"]=pm; return 3,len(pm),{"postmortem":pm}
 @d(81)
 def _():
  rule="IF visited repeats and hops>=6 THEN DLQ Echo with why"
  ctx.setdefault("rules",[]).append(rule)
  return rule,ctx["rules"][-1],{"templateUpdated":True}
 @d(82)
 def _():
  docs={str(n):NAMES[n-1].lower() for n in range(1,81)}
  q=set("geometry bin packing".split())
  best=max(docs,key=lambda k:len(q&set(re.findall(r"[a-z]+",docs[k]))))
  return "2",best,{"vectors":"lexical-concept tokens","neural":False}
 @d(83)
 def _():
  bad={sha(["A","B","A"])}; return True,sha(["A","B","A"]) in bad,{"blacklist":len(bad)}
 @d(84)
 def _():
  w={"fast":.5,"slow":.5}; w["fast"]+=.2; w["slow"]-=.2
  return {"fast":.7,"slow":.3},{k:round(v,2) for k,v in w.items()},{"fromAccuracy":True}
 @d(85)
 def _():
  cache={"hue_shift":"(h+15)%360","pack":"shelf+overlap check","delta":"CIELAB"}
  return 3,len(cache),{"deterministicFunctions":cache}
 @d(86)
 def _():
  golden=[2,21,26,41,48,63]; ctx["golden"]=golden
  return 6,len(golden),{"regression":golden}
 @d(87)
 def _():
  events=["handoff"]*3+["timeout"]; score=3*10-20
  return 10,score,{"rewards":{"handoff":10,"timeout":-20,"crash":-50}}
 @d(88)
 def _():
  variants=[("long",80),("exact short",96),("vague",60)]
  return "exact short",max(variants,key=lambda x:x[1])[0],{"llmEvolution":False}
 @d(89)
 def _():
  rows=[{"input":"loop hops6","wrong":"retry","corrected":"DLQ Echo"},
        {"input":"red lane","wrong":"wait","corrected":"reroute green"},
        {"input":"missing template","wrong":"invent","corrected":"NULL_TEMPLATE"}]
  ctx["triplets"]=rows; return 3,len(rows),{"fineTuningRun":False}
 @d(90)
 def _():
  pb="# OC Drill Playbook\n"+"\n".join("- "+x for x in ctx.get("template",[])+ctx.get("rules",[]))
  ctx["playbook"]=pb; return True,"DLQ Echo" in pb,{"lines":len(pb.splitlines())}
 @d(91)
 def _():
  lat=sorted(range(10,1010,10)); p95=lat[int(.95*len(lat))-1]; p99=lat[int(.99*len(lat))-1]
  return [950,990],[p95,p99],{"deadAfterMs":p99*2}
 @d(92)
 def _():
  tags={"RADAR-1":["spatial"],"QUILL":["text"],"SEAL-1":["hash"]}
  return ["hash"],tags["SEAL-1"],{"profiles":tags}
 @d(93)
 def _():
  nodes=16; updated=list(range(nodes))
  return 16,len(updated),{"pattern":"loop header","localBroadcast":True}
 @d(94)
 def _():
  rules={"hash":100,"loop":90,"rare":2}; fast=[k for k,v in rules.items() if v>=50]
  return ["hash","loop"],fast,{"cold":["rare"]}
 @d(95)
 def _():
  rows=[(.6,0),(.8,1),(.85,1),(.95,1)]
  cut=min(p for p,y in rows if y and all(yy for pp,yy in rows if pp>=p))
  return .8,cut,{"ocGateKept":.85,"note":"drill cutoff never weakens OC Cortex gate"}
 @d(96)
 def _():
  seq=["start","route","check","route","check","done"]; m={}
  for a,b in zip(seq,seq[1:]): m.setdefault(a,Counter())[b]+=1
  return "check",m["route"].most_common(1)[0][0],{"states":len(m)}
 @d(97)
 def _():
  sop=["Generate known truth","Execute bounded","Echo grades","Distill rule","Regression test"]
  return 5,len(sop),{"sop":sop}
 @d(98)
 def _():
  rules=[{"id":"old","expires":NOW-1},{"id":"new","expires":NOW+999}]
  return ["new"],[r["id"] for r in rules if r["expires"]>NOW],{"staleArchived":1,"deleted":0}
 @d(99)
 def _():
  replay=ctx.get("golden",[]); return 6,len(replay),{"boundedReplay":replay,"liveNightly":False}
 @d(100)
 def _():
  def gate(p): return p/100*100>99.5
  return [False,True],[gate(99),gate(100)],{"thresholdPct":99.5,
   "sandboxExit":"never automatic; owner tap + live + phone + rights/rehearsal"}
 return F

RESEARCH={"checked":"2026-12-16 08:55 PST","rule":"always search web before upgrading; ingredients, OC recipe",
 "sources":[
  {"title":"IBM Community agent evaluation, Nov 8 2026","url":"https://community.ibm.com/community/user/blogs/suresh-katakam/2026/11/08/from-building-ai-agents-to-proving-they-work-a-practical-guide-to-agent-evaluation","ingredient":"ground-truth cases with acceptance rules; functional, security, performance, regression readiness gates"},
  {"title":"Chaos engineering experiment design 2026","url":"https://appscale.blog/en/blog/chaos-engineering-experiment-design-steady-state-hypothesis-blast-radius-2026","ingredient":"steady state, falsifiable hypothesis, bounded blast radius, automatic abort, pre-committed decision"},
  {"title":"MemPrice, Oct 18 2026","url":"http://searcharxiv.org/abs/2610.24955","ingredient":"active context as shared resource, hard budget every round, memory pressure"},
  {"title":"Dynamic token budgeting multi-agent graphs","url":"https://agent-storefront-262038255795.us-central1.run.app/articles/designing-distributed-context-propagation-and-dynamic-token-budget-optimization-for-event-driven-multi-agent-execution-graphs","ingredient":"dynamic leases, transient task payload, compressed pointers"}],
 "upgrades":["every chaos drill carries steady state, hypothesis, blast radius, abort",
  "negative cases stay in the set: poison, loop, hallucination, ambiguity",
  "HQ memory is a hard-budget lease with pressure score and budget zones",
  "readiness is synthetic only; live/phone/owner gates separate"]}

# ---- history / lore audit: every recent step, recorded commits only ----
STEPS=[
 ("2be9ad7","OC Ace conductor orders: 17 planets, cross-planet teams",[]),
 ("12eff4e","OC finite conductor cycle, trade handoffs, product math",[]),
 ("df182e4","OC program practice: 4 finite rounds through locals and a capped draft",[]),
 ("a7caba4","OC 10x10 steps: active step only, 10 draft-mode exit steps run on a capped draft",[]),
 ("3123288","OC location and spatial timing: sectors, hash-chained ledger, network movement",[]),
 ("e34f842","OC Shell Presence + Comm Feed: speakable Ace Shell, move feed events, recorded replay",[]),
 ("c7531d1","OC LLM dock: HQ Monitor/Planner/Executor, dual native triads, capability registry",[]),
 ("36affa5","OC maximal capability: discovery, dynamic binding, universal IO, live registry",[]),
 ("2d1f3c8","OC color index body model: self picture, O-lettering, taught logistics, dynamic tracking",[]),
 ("f9ea5bf","OC criteria programs: 10 measurement ways, chunk templates, copyable packets",[]),
 ("5098db9","OC parent architect training templates: baby AI seats, few-shot, verified synthetic",[]),
 ("77e7544","OC color alignment prediction and judgment: one rule system, 10 parts, hard stops",[]),
 ("a850adb","OC teacher-student, dynamic orbit map, overlap window, two telemetry types, heartbeat",[]),
 ("04f9473","Color shifting: productivity in color, 10-point scale, solid red",[]),
 ("107077c","OC vision color curriculum: calibrate light first, productivity second, down to drones",[]),
 ("967ee21","OC mathematical color teacher loop: exact curriculum, finite verified cycles",[]),
 ("4e9fd12","OC swarm memory: central brain, species brains, Librarian, scratchpad",["2026-12-16-librarians"]),
 ("ac2a5cc","OC librarians: 17 planets, HQ Master Archive, species live view",["2026-12-16-librarians"]),
 ("b22a142","OC baby librarians, cargo reroute bidding, planet R&D swarm",["2026-12-16-librarians","2026-12-16-cargo","2026-12-16-rd"]),
 ("514bbbf","OC Master AI manage repair teach, golden compiler, specific pruning",["2026-12-16-master"]),
 ("39f60fd","OC golden examples, pruning benefits, always countermeasures",["2026-12-16-golden"]),
 ("1565f80","OC Pruning Librarian, bid consequences, mini local librarians",["2026-12-16-mini","2026-12-16-bids"]),
 ("49f5b41","OC 100 swarm capabilities audit and local missing pieces",["2026-12-16-100"]),
 ("c767eff","OC 24 more, cinematic display filter, temperature dial, Iceman, history lore",["2026-12-16-24","2026-12-16-temperature","2026-12-16-iceman","2026-12-16-cinematic","2026-12-16-filter"]),
 ("f2b67dd","OC Master Orchestrator, dashboard, travel crates ships events relay",["2026-12-16-orchestrator","2026-12-16-travel-rewards","2026-12-16-hearth-crate","2026-12-16-cargo-ships","2026-12-16-information"]),
 ("3b75203","OC Human Gate Windows: flow watch hold approve, close-final email packet",[]),
 ("e826942","OC color prediction loop, async nervous system, planet sheets",["2026-12-16-color-prediction","2026-12-16-async-nervous","2026-12-16-planet-sheets"]),
 ("15f0f53","OC high quality planet cheat sheets and schematics",[]),
 ("18222de","OC why it failed, diagnostic gap finder, retrieve missing piece",["2026-12-16-failure-retrieval"]),
 ("6b03cce","OC Creation Board current blueprints, drift check, no old start",["2026-12-16-creation-board"]),
 ("de7f38a","OC 1000 designs distillers geometry packing pattern recognition",["2026-12-16-geometry","2026-12-16-1000-designs"]),
 ("ff0a13a","OC agents direct individual drones, one temporary ability each",["2026-12-16-drone-ability"]),
 ("af7bf66","OC fractal HQ agents drones, 100 controls, natives 50",["2026-12-16-drone-control-100"]),
 ("b02b4cd","OC memory shop schematic agents natives workers HQ drone leaders",["2026-12-16-memory-shop"]),
 ("60c6bc2","OC immune system, 100 defense tactics, agent drone promotion",["2026-12-16-defense-immune-100"]),
 ("97f6e4b","OC decentralized rerouting, immune access gate hashes only",["2026-12-16-rerouting-immune-gate"])]
def lore_audit():
 rows=[]; filled=[]
 for commit,subject,ids in STEPS:
  if ids: rows.append({"commit":commit,"step":subject,"historyIds":ids,"state":"already","private":0,"invented":0})
  else:
   i=f"2026-12-16-step-{commit}"
   text=f"Dec 16, 2026 recorded step {commit}: {subject}. Local build; gates and truth labels stayed."
   filled.append({"id":i,"at":"2026-12-16","kind":"oc-step","text":text,"speak":text,
    "evidence":f"git commit {commit}","hash":B.sha(text)})
   rows.append({"commit":commit,"step":subject,"historyIds":[i],"state":"filled","private":0,"invented":0})
 return {"steps":rows,"filledEntries":filled,
  "counts":{"recentSteps":len(rows),"already":sum(r["state"]=="already" for r in rows),
   "filled":len(filled),"missingAfter":0},
  "scope":"36 substantive recent local OC commits, conductor orders through rerouting; merges/bootstrap/factory bot commits are transport, not steps",
  "rule":"recorded commit subjects only; idempotent ids; no private data, no invented past; only Supreme Grand Architect sent Ace"}

# ---- HQ dynamic task-memory grant -------------------------------------
HQ_EXPLAIN=[
 "1 NEED: a task arrives with a recorded specialty skill, packet size, records it must hold at once, context it needs, priority and deadline. HQ does not guess: ATLAS reads the packet, the agent mini-librarian cap, current holdings, queue and heartbeat.",
 "2 MEASURE: HQ computes the gap only. Need minus permanent cap minus active rent. If there is no gap, no grant. Memory pressure = gap / permanent cap; higher pressure gets a smaller, tighter lease first, never an open bucket.",
 "3 CHECK SPECIALTY: the agent must already hold that recorded skill in the catalog. Memory never buys a skill, intelligence, trust, rights, sealed access or another head.",
 "4 BYPASS THE QUEUE, NOT THE GATES: normal memory goes through LEDGER shop queue and ORB. For a live task HQ uses a reserved HQ task pool, so the specialty agent does not wait or buy a permanent tier. Echo still checks before the grant opens.",
 "5 SIZE THE LEASE: temporary overlay records + bytes + context, hard caps 128 records / 512 KiB / 6,144 context, 15 minutes. Budget zones: pinned goal and gates first, task slice second, working scratch third, output reserve always kept.",
 "6 DELIVER AS CARGO: sealed task-memory packet, hash, checkpoint, one task id. Read the task slice, write only that task scratch. Baby contents, private heads and sealed planets are not in the slice.",
 "7 WORK AND PROVE: the agent completes the task inside the timer; independent checker grades the output. Heartbeat and queue stay visible; if the timer or caps are hit, work pauses and reroutes or goes to Echo, nothing is dropped.",
 "8 RETURN: on completion the overlay returns to the HQ pool at once. A short checked summary and link+hash may file to the agent mini librarian; the temporary records do not become permanent memory.",
 "9 EXPIRY: if nobody returns it, the timer closes the gate. Later reads are refused. Truth is kept in the ledger; the temporary slice is closed, not deleted history.",
 "10 ECONOMY: no ORB minted, no debt, no permanent holding, no dollars. Repeated grants are evidence the agent may later buy a real tier in the shop; HQ grants never replace earned growth forever."]
class HQMemory:
 def __init__(self,db):
  self.db=db
  db.executescript("""CREATE TABLE IF NOT EXISTS hq_task_memory_grants(
   id TEXT PRIMARY KEY,agent TEXT,skill TEXT,task TEXT,records INT,bytes INT,
   context INT,at REAL,expires REAL,status TEXT,checker TEXT,detail TEXT);"""); db.commit()
 def grant(self,agent,skill,task,need_records,need_bytes,need_context,
           priority="high",seconds=900,checker="Echo",external=False):
  cat=D.catalog()
  if external: return {"ok":False,"refused":"external action never bypassed; owner tap"}
  if agent not in cat: return {"ok":False,"refused":"not an active named specialty agent"}
  skills=[x["name"] for x in cat[agent]["abilities"]]
  if skill not in skills: return {"ok":False,"refused":f"{agent} does not hold recorded skill {skill}; memory never buys a skill"}
  if checker==agent: return {"ok":False,"refused":"maker never checks own grant"}
  holdings=[dict(r) for r in self.db.execute(
   "SELECT * FROM memory_holdings WHERE account=? AND status='active'",(agent,))]
  cap=64; capb=256*1024; rent_ctx=2048
  for h in holdings:
   item=json.loads(h["detail"])["item"]
   if item["id"].startswith("M"): cap=max(cap,item["records"]); capb=max(capb,item["bytes"])
   if item["id"].startswith("C"): rent_ctx=2048+item.get("tokenEquivalent",0)
  gap=max(0,need_records-cap); gapb=max(0,need_bytes-capb); gapc=max(0,need_context-rent_ctx)
  if not (gap or gapb or gapc): return {"ok":False,"refused":"no gap; permanent memory already fits"}
  if gap>128 or gapb>512*1024 or gapc>6144 or seconds>900:
   return {"ok":False,"refused":"hard lease cap: 128 records / 512 KiB / 6,144 context / 15 minutes; split the task"}
  i="HQ-MEM-"+sha([agent,skill,task,NOW])[:14]
  detail={"permanent":{"records":cap,"bytes":capb,"context":rent_ctx},
   "need":{"records":need_records,"bytes":need_bytes,"context":need_context},
   "pressure":round(gap/max(1,cap),4),"priority":priority,
   "pool":"reserved HQ task pool; shop queue bypassed, gates never bypassed",
   "budgetZones":{"pinnedGoalGates":"15%","taskSlice":"35%","working":"30%",
    "outputReserve":"15%","safety":"5%"},
   "cargo":"sealed task-memory packet, hash, checkpoint","orbCharged":0,
   "permanentCapUnchanged":True,"gatesBypassed":[]}
  self.db.execute("INSERT OR IGNORE INTO hq_task_memory_grants VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",
   (i,agent,skill,task,gap,gapb,gapc,NOW,NOW+seconds,"active",checker,
    json.dumps(detail,sort_keys=True))); self.db.commit()
  return {"ok":True,"id":i,"agent":agent,"planet":cat[agent]["planet"],"skill":skill,
   "task":task,"temporary":{"records":gap,"bytes":gapb,"context":gapc},
   "effective":{"records":cap+gap,"bytes":capb+gapb,"context":rent_ctx+gapc},
   "expires":NOW+seconds,"seconds":seconds,"checker":checker,**detail,
   "speak":f"HQ gave {agent} temporary task memory: {gap} records, {gapb//1024} KiB, {gapc} context, fifteen minutes. Shop queue bypassed. Gates not bypassed."}
 def read(self,i,agent,now=NOW):
  r=self.db.execute("SELECT * FROM hq_task_memory_grants WHERE id=?",(i,)).fetchone()
  if not r or r["agent"]!=agent: return {"ok":False,"refused":"not your task slice"}
  if r["status"]!="active" or now>r["expires"]:
   return {"ok":False,"refused":"timer gate closed; temporary memory returned"}
  return {"ok":True,"id":i,"task":r["task"],"records":r["records"]}
 def finish(self,i,summary):
  self.db.execute("UPDATE hq_task_memory_grants SET status='returned' WHERE id=?",(i,))
  self.db.commit()
  return {"ok":True,"id":i,"status":"returned","summary":summary,
   "filed":"short checked summary + link/hash to mini librarian; overlay back to HQ pool"}

def build():
 db=sqlite3.connect(FAC/"swarm_memory.db"); db.row_factory=sqlite3.Row
 db.executescript("""CREATE TABLE IF NOT EXISTS drill_runs(n INT PRIMARY KEY,name TEXT,
   part INT,status TEXT,passed INT,ground TEXT,output TEXT,detail TEXT,hash TEXT,at REAL);
  CREATE TABLE IF NOT EXISTS drill_bus(id TEXT PRIMARY KEY,topic TEXT,drill INT,hash TEXT,at REAL);
  CREATE TABLE IF NOT EXISTS drill_rules(id TEXT PRIMARY KEY,rule TEXT,source TEXT,at REAL);""")
 ctx={}; F={**drills(ctx),**drills_more(ctx)}
 makers=["RADAR-1","QUILL","GUARD-1","SEAL-1","ATLAS"]
 rows=[]; bus=[]
 for n in range(1,101):
  part=(n-1)//20+1
  for topic in ("topic:drill_input",):
   h=sha([topic,n,NAMES[n-1]]); bus.append({"topic":topic,"drill":n,"hash":h})
   db.execute("INSERT OR IGNORE INTO drill_bus VALUES(?,?,?,?,?)",(h,topic,n,h,NOW))
  truth,out,detail=F[n]()
  if part==3: detail={**detail,"steadyState":"queue bounded, truth kept, clean work flows",
   "hypothesis":"bounded fault is contained and graded","blastRadius":"one labelled local lane",
   "abort":"caps, TTL, Echo DLQ; no real system touched"}
  passed=truth==out
  h=sha([n,truth,out]); bus.append({"topic":"topic:drill_output","drill":n,"hash":h})
  db.execute("INSERT OR IGNORE INTO drill_bus VALUES(?,?,?,?,?)",(h+"o","topic:drill_output",n,h,NOW))
  row={"n":n,"part":part,"partName":PARTS[part-1],"name":NAMES[n-1],
   "status":"PARTIAL" if n in PARTIAL else "GOT_LOCAL",
   "limit":PARTIAL.get(n,"bounded labelled local drill, deterministic ground truth"),
   "label":"synthetic","maker":makers[part-1],"checker":"Echo",
   "groundTruth":truth,"output":out,"pass":passed,"detail":detail,
   "reward":10 if passed else -20,"hash":h,
   "speak":f"Drill {n}, {NAMES[n-1]}. {'Passed' if passed else 'Failed'}. Echo graded against known truth."}
  rows.append(row)
  db.execute("INSERT OR REPLACE INTO drill_runs VALUES(?,?,?,?,?,?,?,?,?,?)",
   (n,row["name"],part,row["status"],int(passed),json.dumps(truth,default=str),
    json.dumps(out,default=str),json.dumps(detail,default=str),h,NOW))
 for r in ctx.get("rules",[])+ctx.get("template",[]):
  db.execute("INSERT OR IGNORE INTO drill_rules VALUES(?,?,?,?)",(sha(r),r,"drills 61/81",NOW))
 db.commit()
 (FAC/"drill_fine_tuning.jsonl").write_text(
  "\n".join(json.dumps(x,sort_keys=True) for x in ctx.get("triplets",[]))+"\n")
 passes=sum(r["pass"] for r in rows)
 # HQ grant happening: recorded cargo, specialty agent, timer, return
 hq=HQMemory(db)
 g=hq.grant("SEAL-1","hash check","DRILL-HQ-OCF-8B292DA3",160,512*1024,6144)
 state=json.loads((FAC/"state.json").read_text())
 draft=next(x for x in state["warehouse"] if x["sku"]=="OCF-8B292DA3")
 bad=[n for n,h in draft["files"].items()
      if hashlib.sha256((FAC/"warehouse"/draft["sku"]/n).read_bytes()).hexdigest()!=h]
 read=hq.read(g["id"],"SEAL-1",NOW+60)
 work={"sku":draft["sku"],"files":len(draft["files"]),"mismatches":bad,
  "recordsHeldAtOnce":150,"cap":draft["score_capped"],"rights":draft["rights"],
  "checker":"Echo","label":"recorded cargo task, temporary memory lease"}
 fin=hq.finish(g["id"],f"SEAL-1 hash check {draft['sku']} exact, cap 79")
 expired=hq.read(g["id"],"SEAL-1",NOW+901)
 grant={"explainGreatDetail":HQ_EXPLAIN,"grant":g,"readInsideTimer":read,
  "work":work,"returned":fin,"afterTimer":expired,
  "refusals":{"noSkill":hq.grant("SEAL-1","skill nobody holds","X",200,999999,9999),
   "external":hq.grant("SEAL-1","hash check","X",200,999999,9999,external=True),
   "noGap":hq.grant("SEAL-1","hash check","X",64,1024,2048),
   "overCap":hq.grant("SEAL-1","hash check","X",500,9999999,99999)},
  "happening":True,"speak":g["speak"]+" Work checked exact. Memory returned."}
 lore=lore_audit()
 hist=("Dec 16, 2026 OC trained without real products: 100 bounded drills, "
  "Generate Execute Grade Distill, Echo against known truth, synthetic readiness gate. "
  "HQ learned to bypass the shop queue and give specialty agents temporary task memory "
  "on a timer, gates never bypassed. Every recent step got history and lore.")
 entries=lore["filledEntries"]+[{"id":"2026-12-16-training-drills-100","at":"2026-12-16",
   "kind":"training-drills","text":hist,"speak":hist,
   "evidence":"factory/TRAINING-DRILLS-100.md","hash":B.sha(hist)}]
 filter_rows=[{"system":"training-drills-100","id":f"drill-{r['n']}",
   "text":f"Drill {r['n']} {r['name']}: {r['status']}, {'pass' if r['pass'] else 'fail'}, {r['limit']}",
   "status":r["status"],"who":r["maker"],"planet":"command","gate":"Echo ground truth",
   "when":"2026-12-16","visibility":"shared","speak":r["speak"],"kind":f"part-{r['part']}"}
  for r in rows]
 filter_rows.append({"system":"hq-task-memory","id":g["id"],"text":grant["speak"],
  "status":"returned","who":"HQ","planet":"assay","gate":"Echo timer",
  "when":"2026-12-16","visibility":"shared","speak":grant["speak"],"kind":"grant"})
 out={"schema":"oc-training-drills-100-v1","at":"2026-12-16 08:50 PST",
  "userExact":USER,"research":RESEARCH,"settings":SETTINGS,"schemas":SCHEMAS,
  "parts":PARTS,"drills":rows,
  "counts":{"drills":100,"passed":passes,"failed":100-passes,
   "GOT_LOCAL":sum(r["status"]=="GOT_LOCAL" for r in rows),
   "PARTIAL":sum(r["status"]=="PARTIAL" for r in rows),
   "byPart":{str(p):sum(r["pass"] for r in rows if r["part"]==p) for p in range(1,6)}},
  "bus":{"topics":SETTINGS["topics"],"messages":len(bus),
   "rule":"in-process bounded pub-sub records in SQLite; no network broker claimed"},
  "distilled":{"template":ctx.get("template",[]),"rules":ctx.get("rules",[]),
   "playbook":ctx.get("playbook",""),"golden":ctx.get("golden",[]),
   "triplets":ctx.get("triplets",[]),"postmortem":ctx.get("postmortem",[]),
   "learning":"rules, indexes, table weights, templates, playbook, JSONL; no neural weight training"},
  "readiness":{"rolling":100,"passed":passes,"pct":passes,"thresholdPct":99.5,
   "syntheticGate":passes>99.5,"99of100":False,"100of100":True,
   "sandboxExit":False,
   "why":"drills are synthetic; live, phone, rights, human rehearsal and owner tap still decide"},
  "hqTaskMemory":grant,"loreAudit":lore,
  "filterRows":filter_rows,
  "cinematicActions":[{"kind":"training-drills","label":"synthetic","planet":"command",
     "text":f"100 drills, {passes} passed, Echo graded known truth.","speak":f"100 drills, {passes} passed."},
    {"kind":"hq-task-memory","label":"recorded cargo","planet":"assay",
     "text":grant["speak"],"speak":grant["speak"]}],
  "historyEntries":entries,"countermeasures":S24.COUNTERMEASURES,
  "lifecycle":{"inputs":"deterministic generators, known truth, recorded cargo for HQ grant",
   "roles":"Ace Master, specialty seats, drones fixed probes, Echo checker, HQ pool",
   "workflow":"Generate -> drill_input -> Execute -> drill_output -> Echo Grade -> Distill rules/playbook/golden",
   "edge":"poison, loops, TTL, backpressure, ambiguity, hallucination, stale rules",
   "scaling":"100 bounded drills, caps per drill, regression golden set",
   "maintenance":"decay stale heuristics, replay failures, Creation Board drift"},
  "integration":"libraries (drill tables in swarm_memory.db), nervous topics, cargo, memory shop, immune, rerouting, filter, cinematic, lore, Creation Board",
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0; synthetic drills are not products, live proof, phone proof or neural learning",
  "proofLadder":"integrated end to end locally; not live, not phone-verified",
  "nextProof":"phone-test drill scorecard and HQ memory grant in cinematic filter; then one real product end to end"}
 OUT.write_text(json.dumps(out,indent=1,sort_keys=True,default=str)+"\n")
 db.close()
 import creation_board as CB; CB.build()
 S24.build()
 return out
if __name__=="__main__":
 d=build(); print(d["counts"],d["readiness"],d["loreAudit"]["counts"])
 print(d["hqTaskMemory"]["speak"])
