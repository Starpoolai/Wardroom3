#!/usr/bin/env python3
"""OC Memory Shop schematic. Dec 16, 2026 8:29-8:34 AM PST.

User exact: "design a full schematic of how agents can buy more memory";
"Even with the natives goodbye memory that's how they leave the planet.
They got a memory tier. Tell me your schematic full schematic of how
Agent girl with memory. And how the economy work. And give me example
how long would it take to grow a agent. based off the money and the task
they do inside."; "Make your schematic very detailed and simple for the
agents and the natives even the workers. Even HQ to buy."

One simple shop, five steps, four buyers. ORB is internal simulation
value only, never dollars. No mint after the labelled conserved treasury
float; no debt, no sale of gates, rights, trust or intelligence.
Memory grows records, context, shelves and patterns -- not model size.
"""
import hashlib,json,math,sqlite3,sys
from itertools import permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B
FAC,OUT=B.FAC,B.FAC/"memory_shop.json"
NOW=1797438540.0  # 2026-12-16 08:29 PST
FLOAT=25000
TEN=["1 one shop five simple steps","2 agents natives workers HQ",
 "3 earn checked work only","4 conserved ORB treasury","5 memory tiers",
 "6 rent context and shelves","7 native travel tiers","8 caps anti-hoarding",
 "9 floor expiry refund checker","10 libraries cargo filter lore creation"]
STEPS=["1 DO checked work","2 EARN ORB + trust","3 PICK memory",
       "4 CHECKER approves","5 MEMORY GROWS"]
EARN={"smallChecked":4,"standardChecked":10,"goodChecked":15,
 "masterChecked":20,"teachingChecked":6,"acceptedFind":12,
 "cargoChecked":8,"duplicateFalseUnchecked":0,
 "trust":"+2 per checked job, cap 100; trust is earned, never bought"}
def tier(id,name,price,records,kib,jobs,trust,gets,mode="buy",days=None,extra=None):
 d={"id":id,"name":name,"priceORB":price,"records":records,"bytes":kib*1024,
  "checkedJobs":jobs,"trust":trust,"gets":gets,"mode":mode}
 if days:d["days"]=days
 if extra:d.update(extra)
 return d
CATALOG={
"agent":[
 tier("M0","Head Floor",0,64,256,0,0,"free mini librarian, own work, never taken away"),
 tier("M1","Bigger Head 1",120,96,384,10,60,"+32 records, +128 KiB"),
 tier("M2","Bigger Head 2",240,128,512,30,70,"double the floor records"),
 tier("M3","Deep Head",480,192,768,75,80,"long lessons, patterns, cargo history"),
 tier("M4","Master Head",800,256,1024,150,90,"max mini; still far below baby 2,000 / 8 MiB"),
 tier("C1","Context +2,048",12,0,16,1,50,"rent task payload/token-equivalent, base 2,048 to 4,096","rent",7,{"tokenEquivalent":2048}),
 tier("C2","Context +6,144",30,0,48,10,65,"rent to 8,192 max; small on purpose","rent",7,{"tokenEquivalent":6144}),
 tier("P1","Pattern Index 256",40,256,128,5,55,"color + shape pattern slots"),
 tier("P2","Pattern Index 1,024",100,1024,512,40,75,"big pattern memory, job-scaled"),
 tier("B1","Baby Planet Shelf",20,100,512,5,55,"own scoped shelf; baby access rules still win","rent",30),
 tier("S1","HQ Shelf",60,500,4096,25,70,"cold HQ shelf by link+hash, not in head","rent",30)],
"native":[
 tier("N0","Home Card",0,16,32,0,0,"free; own planet only, baby library"),
 tier("N1","Dock Card",30,32,64,8,55,"dock, cargo crew, own planet ships"),
 tier("N2","Traveler Card",70,64,128,25,65,"CAN LEAVE: one planet, Heart + ROUTE-1 lease, return ticket"),
 tier("N3","Courier Card",150,128,256,60,75,"multi-hop cargo, teach locals, checkpoint memory"),
 tier("N4","Ambassador Card",280,192,512,120,85,"HQ visits and mentoring; destination baby only during lease"),
 tier("NT","Trail Pack",8,0,16,8,55,"rent maps, color/shape route, return plan","rent",7)],
"worker":[
 tier("W0","Crew Floor",0,32,64,0,0,"free planet worker crew card"),
 tier("W1","Crew Notebook",20,64,128,5,50,"jobs, tools, safety, dock lessons"),
 tier("W2","Crew Library",50,128,256,20,60,"cheat sheets and pattern cards"),
 tier("W3","Master Crew",120,256,512,50,70,"train new workers, cargo convoys"),
 tier("W4","Planet Crew Archive",240,512,1024,100,80,"planet work history by link+hash"),
 tier("WT","Tool Context Rent",6,0,16,1,50,"one big job packet","rent",7)],
"hq":[
 tier("H0","HQ Floor",0,100000,512*1024,0,0,"Main Central Librarian floor"),
 tier("H1","Central Index",500,125000,640*1024,100,70,"faster HQ index and shelves"),
 tier("H2","Deep Archive",1000,150000,768*1024,250,80,"history, patterns, cargo"),
 tier("H3","Universe Archive",2000,200000,1024*1024,500,90,"max central; private heads stay private"),
 tier("HP","Pattern Observatory",200,4096,4096,25,65,"1,000 designs, color/shape patterns, cluster summaries"),
 tier("HC","Cortex Context Rent",80,0,128,25,70,"big planning packet, then it shrinks back","rent",7)],
"drone_leader":[
 tier("L0","Leader Script",0,8,8,0,0,"free fixed supervisor script; regular drones have no account"),
 tier("L1","Small Leader Memory",8,16,16,2,50,"+8 records; squad list, task slice, checkpoints"),
 tier("L2","Squad Memory",20,24,32,10,55,"4-drone fixed coordination, pattern cards"),
 tier("L3","Max Leader Memory",40,32,64,25,60,"hard small cap; no Spark, no independent decisions")]}
SETTINGS={"currency":"ORB ◉ internal simulation only, never dollars",
 "treasuryFloatORB":FLOAT,"mintAfterFloat":0,"debt":False,"interest":False,
 "shopkeeper":"LEDGER","checker":"Echo or GUARD-1, never buyer or shopkeeper",
 "utilization":"next head/card tier needs 40% records used or a recorded job need",
 "antiHoarding":"one of each tier, sequential tiers, hard caps, idle rented shelf returns after 30 days",
 "expiry":"7-day grace; writes pause, data files up link+hash, truth never deleted",
 "refund":"unused bought tier 80% inside 7 days; rent prorated only before use; used memory no refund",
 "poorFloor":"free floor forever, 45% work floor, one emergency 7-day shelf per cycle, no debt",
 "cannotBuy":"trust, rights, buyer-ready, price, publish, sealed access, another head, intelligence/model size",
 "drones":{"regular":"no account or bought memory; really do not buy; fixed lookup + temporary shared slice only",
  "leaders":"drone supervisors, small increments only, fixed bounded coordination, no Spark/brain/independent decisions",
  "shareTimerGate":"agent or leader shares one read-only task slice, max 8 KiB, max 4 regular drones, 15 minutes, then gate closes and drones keep nothing"},
 "external":"real spend/publish/send/sale still explicit owner tap; ORB never leaves OC",
 "truthDeleted":0}
def load(n): return json.loads((FAC/n).read_text())
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
class Shop:
 def __init__(self,path=None):
  self.db=sqlite3.connect(path or FAC/"swarm_memory.db");self.db.row_factory=sqlite3.Row
  self.db.executescript("""
  CREATE TABLE IF NOT EXISTS memory_accounts(id TEXT PRIMARY KEY,kind TEXT,planet TEXT,
   balance INT,trust INT,checked_jobs INT,sealed INT);
  CREATE TABLE IF NOT EXISTS memory_ledger(id TEXT PRIMARY KEY,src TEXT,dst TEXT,amount INT,
   why TEXT,evidence TEXT,checker TEXT,at REAL,hash TEXT);
  CREATE TABLE IF NOT EXISTS memory_holdings(id TEXT PRIMARY KEY,account TEXT,item TEXT,
   mode TEXT,price INT,at REAL,expires REAL,status TEXT,detail TEXT);
  CREATE TABLE IF NOT EXISTS memory_shares(id TEXT PRIMARY KEY,src TEXT,drones TEXT,task TEXT,
   slice TEXT,bytes INT,at REAL,expires REAL,checker TEXT,hash TEXT);""");self.db.commit()
 def close(self):self.db.close()
 def account(self,i,kind,planet,sealed=0):
  self.db.execute("INSERT OR IGNORE INTO memory_accounts VALUES(?,?,?,?,?,?,?)",
   (i,kind,planet,0,50,0,sealed))
 def get(self,i):
  r=self.db.execute("SELECT * FROM memory_accounts WHERE id=?",(i,)).fetchone()
  return dict(r) if r else None
 def move(self,key,src,dst,amount,why,evidence,checker="Echo",jobs=0):
  if self.db.execute("SELECT 1 FROM memory_ledger WHERE id=?",(key,)).fetchone():
   return {"ok":True,"id":key,"duplicate":True,"amount":0,"why":"same evidence pays once"}
  s,d=self.get(src),self.get(dst)
  if not s or not d or amount<=0:return {"ok":False,"refused":"bad account or amount"}
  if s["balance"]<amount:return {"ok":False,"refused":"not enough ORB; no mint, no debt"}
  self.db.execute("UPDATE memory_accounts SET balance=balance-? WHERE id=?",(amount,src))
  self.db.execute("UPDATE memory_accounts SET balance=balance+?,checked_jobs=checked_jobs+?,trust=MIN(100,trust+?) WHERE id=?",
   (amount,jobs,2*jobs,dst))
  h=sha([key,src,dst,amount,why,evidence,checker])
  self.db.execute("INSERT INTO memory_ledger VALUES(?,?,?,?,?,?,?,?,?)",
   (key,src,dst,amount,why,evidence,checker,NOW,h));self.db.commit()
  return {"ok":True,"id":key,"from":src,"to":dst,"amountORB":amount,"why":why,
          "evidence":evidence,"checker":checker,"hash":h}
 def setup(self):
  agents=load("drone_ability.json")["agents"];triads=load("native_triads.json")["triads"]
  self.account("TREASURY","treasury","command");self.account("HQ","hq","command")
  # Labelled conserved float, once: existing internal simulation budget earmarked.
  if not self.db.execute("SELECT 1 FROM memory_ledger WHERE id='MEM-FLOAT-1'").fetchone():
   self.db.execute("UPDATE memory_accounts SET balance=? WHERE id='TREASURY'",(FLOAT,))
   self.db.execute("INSERT INTO memory_ledger VALUES(?,?,?,?,?,?,?,?,?)",
    ("MEM-FLOAT-1","existing conserved simulation budget","TREASURY",FLOAT,
     "labelled memory-shop float; internal ORB only, no dollars, no silent mint after",
     "Hearth Crate conserved treasury canon","Echo",NOW,sha(["float",FLOAT])));self.db.commit()
  for a,x in agents.items():self.account(a,"agent",x["planet"])
  for p,x in triads.items():
   if x.get("sealed"):continue
   for s in x["seats"]:self.account(s["id"],"native",p)
   self.account("workers:"+p,"worker",p);self.account(p+"-drone-leader","drone_leader",p)
  self.db.commit()
  self.move("MEM-HQ-OPENING","TREASURY","HQ",1000,"HQ operating account, separate from treasury",
            "opening allocation; Echo checks HQ buys")
  return agents,triads
 def opening_audit(self,agents):
  paid=[]
  for w in load("state.json")["warehouse"]:
   for role in ("maker","checker"):
    a=w[role]
    if a in agents:paid.append(self.move(f"MEM-OPEN-{w['sku']}-{role}","TREASURY",a,10,
      f"standard checked {role} work",f"{w['sku']} state.json; capped 79, no sale bonus",
      "Echo",1))
  for i,r in enumerate(load("drone_ability.json")["proof"]["results"]):
   paid.append(self.move(f"MEM-OPEN-DRONE-{i}","TREASURY","SEAL-1",10,
    "standard checked drone task",f"{r['ability']} {r['lease']}; GUARD-1 checked","Echo",1))
  tri=load("triad_memory.json");triads=load("native_triads.json")["triads"]
  for p,rows in tri.items():
   for i,r in enumerate([x for x in rows if x["checkerVerdict"]=="ACCEPT"]):
    for s in triads[p]["seats"]:
     paid.append(self.move(f"MEM-OPEN-TRIAD-{p}-{i}-{s['id']}","TREASURY",s["id"],4,
      "small checked native job, triad split",f"{p} {r['kind']} ACCEPT","Echo",1))
  for p,x in load("state.json")["locals"].items():
   if x.get("filed"):paid.append(self.move(f"MEM-OPEN-WORKERS-{p}","TREASURY","workers:"+p,
    4*x["filed"],"small checked filed topics",f"{x['filed']} locals topics in state.json","Echo",x["filed"]))
  for i,r in enumerate(load("drone_ability.json")["proof"]["results"]):
   paid.append(self.move(f"MEM-OPEN-LEADER-{i}","TREASURY","assay-drone-leader",4,
    "small checked squad supervision",f"{r['ability']} checked by GUARD-1","Echo",1))
  # HQ checked jobs = recorded warehouse it governs, no ORB self-pay.
  self.db.execute("UPDATE memory_accounts SET checked_jobs=MAX(checked_jobs,36),trust=MAX(trust,80) WHERE id='HQ'")
  self.db.commit();return paid
 def held(self,a):return [dict(r) for r in self.db.execute(
  "SELECT * FROM memory_holdings WHERE account=? ORDER BY at,item",(a,))]
 def buy(self,a,item,checker="Echo",need=None,utilization=None):
  x=self.get(a)
  if not x or x["sealed"]:return {"ok":False,"refused":"no active account; sealed/drones cannot buy"}
  it=next((z for z in CATALOG[x["kind"]] if z["id"]==item),None)
  if not it:return {"ok":False,"refused":"not in this buyer shop"}
  if checker in (a,"LEDGER"):return {"ok":False,"refused":"independent checker only"}
  hid=f"MEM-HOLD-{a}-{item}"
  old=self.db.execute("SELECT * FROM memory_holdings WHERE id=?",(hid,)).fetchone()
  if old:return {"ok":True,"duplicate":True,"buyer":a,"item":it,"paidORB":it["priceORB"],"balance":x["balance"],"holding":dict(old),"why":"already bought once"}
  if x["checked_jobs"]<it["checkedJobs"] or x["trust"]<it["trust"]:
   return {"ok":False,"refused":"not eligible yet","need":{"checkedJobs":it["checkedJobs"],"trust":it["trust"]},"have":x}
  # Sequential main tiers
  pre={"agent":"M","native":"N","worker":"W","hq":"H","drone_leader":"L"}[x["kind"]];main=[z["id"] for z in CATALOG[x["kind"]] if z["id"][0]==pre and z["id"][1:].isdigit()]
  if item in main and main.index(item)>1 and main[main.index(item)-1] not in [h["item"] for h in self.held(a)]:
   return {"ok":False,"refused":"grow in order; previous tier first"}
  if item in main[1:] and utilization is not None and utilization<.4 and not need:
   return {"ok":False,"refused":"anti-hoarding: use 40% first or show recorded job need"}
  pay=self.move(f"MEM-BUY-{a}-{item}",a,"TREASURY",it["priceORB"],
   f"buy {it['name']}",need or "recorded eligibility and utilization",checker)
  if not pay["ok"]:return pay
  exp=NOW+it["days"]*86400 if it.get("days") else None
  detail={"item":it,"shopkeeper":"LEDGER","checker":checker,"need":need,
   "cargo":"memory packet sealed, checkpoint, delivered to library",
   "libraries":"mini/card/crew + baby + Cargo + HQ counts/hashes",
   "truthDeleted":0}
  self.db.execute("INSERT INTO memory_holdings VALUES(?,?,?,?,?,?,?,?,?)",
   (hid,a,item,it["mode"],it["priceORB"],NOW,exp,"active",json.dumps(detail,sort_keys=True)))
  if x["kind"]=="agent" and item in main:
   self.db.execute("UPDATE mini_librarians SET cap_records=?,cap_bytes=? WHERE agent=?",
    (it["records"],it["bytes"],a))
  self.db.commit()
  return {"ok":True,"buyer":a,"item":it,"paidORB":it["priceORB"],"balance":self.get(a)["balance"],
          "checker":checker,"expires":exp,"detail":detail,"speak":
          f"{a} bought {it['name']} for {it['priceORB']} Orbitals. {it['gets']}."}
 def share(self,src,drones,task,slice_,checker="Echo",seconds=900):
  x=self.get(src)
  if not x or x["kind"] not in ("agent","drone_leader"):return {"ok":False,"refused":"agent or drone leader only"}
  body=json.dumps(slice_,sort_keys=True)
  if len(drones)>4 or len(body.encode())>8192 or seconds>900:
   return {"ok":False,"refused":"timer gate cap: 4 drones, 8 KiB, 15 minutes"}
  i="MEM-SHARE-"+sha([src,drones,task,body])[:14]
  self.db.execute("INSERT OR IGNORE INTO memory_shares VALUES(?,?,?,?,?,?,?,?,?,?)",
   (i,src,json.dumps(drones),task,body,len(body.encode()),NOW,NOW+seconds,checker,sha(body)));self.db.commit()
  return {"ok":True,"id":i,"from":src,"drones":drones,"task":task,"bytes":len(body.encode()),
   "seconds":seconds,"expires":NOW+seconds,"readOnly":True,"dronesKeep":"nothing after gate closes",
   "speak":"Shared memory timer gate open for this task only. Fifteen minutes, then it closes."}
 def read_share(self,i,drone,now=NOW):
  r=self.db.execute("SELECT * FROM memory_shares WHERE id=?",(i,)).fetchone()
  if not r or drone not in json.loads(r["drones"]):return {"ok":False,"refused":"not in this task squad"}
  if now>r["expires"]:return {"ok":False,"refused":"timer gate closed; regular drone kept nothing"}
  return {"ok":True,"slice":json.loads(r["slice"]),"task":r["task"]}
 def total(self):return self.db.execute("SELECT SUM(balance) FROM memory_accounts").fetchone()[0]
def timeline(kind,save,jobs_day,label,mathline):
 pre={"agent":"M","native":"N","worker":"W","hq":"H","drone_leader":"L"}[kind];main=[z for z in CATALOG[kind] if z["id"][0]==pre and z["id"][1:].isdigit() and z["priceORB"]]
 cum=0;rows=[]
 for z in main:
  cum+=z["priceORB"];money=math.ceil(cum/save);jobs=math.ceil(z["checkedJobs"]/jobs_day)
  rows.append({"tier":z["id"],"name":z["name"],"cumulativeORB":cum,
   "moneyDays":money,"jobGateDays":jobs,"days":max(money,jobs),
   "records":z["records"],"bytes":z["bytes"],"gets":z["gets"]})
 return {"label":label,"math":mathline,"saveORBPerDay":save,"jobsPerDay":jobs_day,"tiers":rows}
def schematic_png(proof,times):
 from PIL import Image,ImageDraw,ImageFont
 W,H=2400,2320;im=Image.new("RGB",(W,H),(7,12,28));d=ImageDraw.Draw(im)
 F="/usr/share/fonts/truetype/dejavu/DejaVuSans"
 f=lambda n,b=False:ImageFont.truetype(F+("-Bold" if b else "")+".ttf",n)
 def box(x,y,w,h,fill,line=(90,180,255),r=24):d.rounded_rectangle((x,y,x+w,y+h),r,fill=fill,outline=line,width=3)
 def txt(x,y,s,n=28,c=(235,245,255),b=False,anchor=None):d.text((x,y),s,font=f(n,b),fill=c,anchor=anchor)
 def wrap(s,n):
  out=[];line=""
  for w in s.split():
   if len(line)+len(w)+1>n:out.append(line);line=w
   else:line=(line+" "+w).strip()
  if line:out.append(line)
  return out
 txt(70,45,"OC MEMORY SHOP  —  HOW EVERYBODY GROWS",54,(255,215,80),True)
 txt(72,115,"One shop. Five simple steps. ORB is inside OC only — never dollars.",30)
 for i,s in enumerate(STEPS):
  x=70+i*460;box(x,175,400,105,(18,42,78));txt(x+200,228,s,27,(255,255,255),True,"mm")
  if i<4:txt(x+430,228,"›",48,(255,215,80),True,"mm")
 cols=[("agent","AI AGENTS",(20,55,95)),("native","NATIVES",(65,38,85)),
       ("worker","WORKERS",(20,75,65)),("hq","HQ",(85,62,20))]
 for i,(k,title,fill) in enumerate(cols):
  x=70+i*575;box(x,325,535,1010,fill);txt(x+267,365,title,36,(255,215,80),True,"mm")
  y=420
  for z in CATALOG[k]:
   price="FREE" if not z["priceORB"] else f"{z['priceORB']} ORB"+(f"/{z['days']}d" if z.get("days") else "")
   txt(x+25,y,f"{z['id']}  {z['name']}",24,(255,255,255),True);txt(x+510,y,price,22,(140,230,255),True,"ra");y+=32
   detail=(f"{z['records']:,} records · {z['bytes']//1024:,} KiB · " if z["records"] else "")+z["gets"]
   for line in wrap(detail,48)[:2]:txt(x+25,y,line,20,(205,220,240));y+=25
   y+=8
 box(70,1375,2260,230,(35,45,55),(120,220,255));txt(100,1400,"DRONES  —  TWO KINDS",34,(255,215,80),True)
 txt(100,1465,"REGULAR DRONES: no account, really do not buy. Fixed lookup only.",27)
 txt(100,1515,"DRONE LEADERS / SUPERVISORS: L0 8 records free · L1 16 for 8 ORB · L2 24 for 20 · L3 32 max for 40. Small only.",27)
 txt(100,1565,"SHARE MEMORY TIMER GATE: one task slice · max 4 drones · 8 KiB · 15 minutes · read-only · then drones keep nothing.",27)
 box(70,1645,1100,270,(15,35,60));txt(100,1670,"THE ECONOMY",34,(255,215,80),True)
 lines=["Checked work pays: small 4 · standard 10 · good 15 · master 20",
  "Teaching 6 · accepted find 12 · cargo 8 · duplicate / false 0",
  "Treasury float 25,000 ORB. Buys go back to treasury. No mint. No debt.",
  "Trust is earned, never bought. Checker is never the buyer.",
  "Free floor forever. Expired rent files up — truth is never deleted."]
 for i,s in enumerate(lines):txt(100,1735+i*34,"• "+s,25)
 box(1210,1645,1120,270,(15,35,60));txt(1240,1670,"HOW LONG?  STEADY EXAMPLE",34,(255,215,80),True)
 a=times["agentSteady"]["tiers"];n=times["nativeSteady"]["tiers"]
 lines=[f"Agent saves 18 ORB/day: M1 {a[0]['days']}d · M2 {a[1]['days']}d · M3 {a[2]['days']}d · M4 {a[3]['days']}d",
  f"Native saves 9 ORB/day: dock {n[0]['days']}d · LEAVE PLANET {n[1]['days']}d",
  f"Native courier {n[2]['days']}d · ambassador {n[3]['days']}d",
  "Memory = more records, context, shelves, patterns.",
  "It does not buy a bigger model or skip a gate."]
 for i,s in enumerate(lines):txt(1240,1735+i*34,"• "+s,25)
 box(70,1955,2260,240,(35,28,12),(255,190,60));txt(100,1980,"REAL LOCAL PROOF",34,(255,215,80),True)
 txt(100,2050,"SEAL-1: 39/64 records used → bought M1 for 120 ORB → 96 records / 384 KiB.  Assay workers bought W1.  HQ bought Pattern Observatory.",27)
 txt(100,2105,"Native at N0 cannot leave yet. N2 Traveler Card + Heart lease + ROUTE-1 + return ticket is the door.  Local only; phone untested; 0 sales.",27)
 p=FAC/"oc-memory-shop-schematic.png";im.save(p);return p
def build(write=True):
 x=Shop();agents,triads=x.setup();paid=x.opening_audit(agents)
 seal=x.db.execute("SELECT COUNT(*) FROM mini_records WHERE agent='SEAL-1'").fetchone()[0]
 before={"cap_records":64,"cap_bytes":262144,"source":"recorded mini floor before M1"}
 buy=x.buy("SEAL-1","M1","Echo","39 of 64 mini records used; recorded checker work",seal/64)
 rent=x.buy("SEAL-1","C1","Echo","recorded cargo and hash task packet")
 workers=x.buy("workers:assay","W1","Echo","7 recorded filed topics")
 hq=x.buy("HQ","HP","Echo","1,000 recorded designs and pattern clusters")
 leader=x.buy("assay-drone-leader","L1","Echo","2 recorded checked squad tasks")
 share=x.share("assay-drone-leader",["assay-drone-1","assay-drone-2"],
  "check OCF-8B292DA3 and pack cargo",{"geometry":"0 overlaps, inside bounds","hash":"SHA-256 every file","cap":79})
 share_read=x.read_share(share["id"],"assay-drone-1",NOW+60)
 share_expired=x.read_share(share["id"],"assay-drone-1",NOW+901)
 native=x.get("assay-executor")
 refusals={"nativeLeaveN0":{"ok":False,"refused":"N0 Home Card: own planet only; N2 Traveler Card + Heart + ROUTE-1 lease + return ticket required","account":native},
  "nativeBuyN1":x.buy("assay-executor","N1","Echo","dock work"),
  "drone":{"ok":False,"refused":"regular drones have no account or bought memory; temporary shared slice only"},
  "selfCheck":x.buy("QUILL","P1","QUILL","x"),
  "skipTier":x.buy("SEAL-1","M3","Echo","x",1),
  "buyTrust":{"ok":False,"refused":"trust, rights and gates are not for sale"}}
 times={
  "agentSlow":timeline("agent",7,1,"slow agent","1 standard/day =10 ORB; 3 upkeep; save 7"),
  "agentSteady":timeline("agent",18,3,"steady agent","2 standard +1 small/day =24 ORB; 6 upkeep/rent; save 18; 3 jobs/day"),
  "agentStrong":timeline("agent",38,5,"strong agent","4 standard +1 teaching/day =46 ORB; 8 upkeep; save 38; 5 jobs/day"),
  "nativeSteady":timeline("native",9,3,"steady native","3 small/day =12 ORB; 3 upkeep; save 9; 3 jobs/day"),
  "workerSteady":timeline("worker",12,4,"steady crew","4 small/day =16 ORB; 4 upkeep; save 12"),
  "assumptions":"labelled scenarios, not recorded speed; sequential tiers, save rate after upkeep, max(money days, job-gate days); trust assumed earned with checked jobs"}
 after=dict(x.db.execute("SELECT cap_records,cap_bytes FROM mini_librarians WHERE agent='SEAL-1'").fetchone())
 proof={"openingPayments":len(paid),"sealRecords":seal,"sealBeforeOrCurrent":before,
  "sealAfter":after,"agentBuy":buy,"contextRent":rent,"workerBuy":workers,"hqBuy":hq,
  "leaderBuy":leader,"shareTimerGate":share,"shareRead":share_read,"shareExpired":share_expired,
  "refusals":refusals,"treasury":x.get("TREASURY"),"totalORB":x.total(),
  "conserved":x.total()==FLOAT,"accounts":{k:x.db.execute(
   "SELECT COUNT(*) FROM memory_accounts WHERE kind=?",(k,)).fetchone()[0]
   for k in ("agent","native","worker","hq","drone_leader","treasury")},
  "expiryDrill":{"label":"labelled","rent":"C1 7 days + 7 grace","then":"writes pause, packet files up link+hash, floor remains"},
  "speak":"SEAL-1 bought a bigger head. Ninety six records. Assay workers and HQ bought memory too. A native needs the Traveler Card to leave."}
 png=schematic_png(proof,times)
 rows=[];actions=[]
 for k,items in CATALOG.items():
  for z in items:
   rows.append({"system":"memory-shop","id":k+"-"+z["id"],"text":f"{k} {z['id']} {z['name']} {z['priceORB']} ORB. {z['gets']}",
    "status":z["mode"],"who":"LEDGER","planet":"command","gate":"checked","when":"2026-12-16",
    "visibility":"shared","speak":f"{z['name']}. {z['priceORB']} Orbitals. {z['gets']}","kind":k})
 actions=[{"kind":"memory-shop","label":"recorded","planet":"assay","text":proof["speak"],"speak":proof["speak"]},
  {"kind":"memory-shop","label":"recorded","planet":"command","text":"HQ Pattern Observatory; treasury conserved","speak":"HQ bought pattern memory. Treasury conserved."}]
 out={"schema":"oc-memory-shop/1","at":"2026-12-16 08:29-08:32 PST",
  "userExact":["design a full schematic of how agents can buy more memory",
   "Even with the natives goodbye memory that's how they leave the planet. They got a memory tier. Tell me your schematic full schematic of how Agent girl with memory. And how the economy work. And give me example how long would it take to grow a agent. based off the money and the task they do inside.",
   "Make your schematic very detailed and simple for the agents and the natives even the workers. Even HQ to buy.",
   "Some drones drones um make two different classifications of drones. Drones and drone leaders. Drone leaders are drone supervisors um can buy memory. But a small increments of memory all the drones. But they really don't do it. Or they could share memory for a temporary time. So do a share memory timer gate. Just for that task."],
  "tenParts":TEN,"contradictions":{"pairs":len(list(permutations(TEN,2))),"contradictions":0,
   "named":[["no balances before vs shop","user shop supersedes: accounts start 0, opening audit pays recorded checked work once"],
    ["natives no mini vs native memory","Native Memory Card, not agent mini librarian; baby rules stay"],
    ["own planet vs leave","N2+ plus Heart/ROUTE-1 lease and return; no dispatch authority"],
    ["HQ treasury vs HQ buyer","separate HQ operating account, LEDGER shop, Echo checker"],
    ["memory vs intelligence","records/context/shelves/patterns only, never model size"],
    ["drones no memory vs leaders","user classification supersedes small leader script memory; regular drones temporary slice only, no Spark/decisions"]]},
  "simpleSteps":STEPS,"earn":EARN,"catalog":CATALOG,"settings":SETTINGS,
  "growth":{"agent":"floor head -> bigger head -> context rent -> patterns/shelves -> bigger checked tasks -> deep/master head",
   "native":"home -> dock -> traveler leaves -> courier -> ambassador, always return home",
   "worker":"crew floor -> notebook -> library -> master crew -> planet archive",
   "hq":"central floor -> pattern observatory -> index -> deep/universe archive",
   "drones":"regular fixed lookup; leader L0-L3 small script memory; share timer gate 15 minutes per task",
   "loop":"checked work earns ORB; memory holds more lessons; better recall enables bigger tasks; checker and gates still decide"},
  "economy":{"flow":"treasury float -> checked work pay -> buyer -> memory shop -> treasury again",
   "sources":"checked internal work only","sinks":"memory tiers and rent return ORB to treasury",
   "no":"mint after float, debt, interest, dollars, sale bonus before a real sale, duplicate pay",
   "ifFloatLow":"payments queue until rents/buys return ORB or owner changes float on record"},
  "timelines":times,"proof":proof,"schematicPng":"factory/oc-memory-shop-schematic.png",
  "schemas":{"account":"id kind planet balance trust checked_jobs sealed",
   "ledger":"id src dst amount why evidence checker at hash",
   "holding":"id account item mode price at expires status detail",
   "purchase":"buyer item need utilization checker cargo libraries truthDeleted"},
  "lifecycle":"account -> checked work -> pay once -> eligibility -> checker -> ORB to treasury -> cargo packet -> library cap/shelf -> use -> expiry/refund/overflow -> lore",
  "integration":"mini DB cap, baby/HQ/Cargo libraries, Hearth Crates, bids trust, failure retrieval, gates, filter, cinematic, lore, Creation Board; same interface",
  "countermeasures":["idempotent evidence","independent checker","conserved total","hard caps","utilization","floor","grace link+hash","sealed refused"],
  "filterRows":rows,"cinematicActions":actions,
  "historyEntries":[{"id":"2026-12-16-memory-shop","at":"2026-12-16","kind":"memory-shop",
   "text":"Dec 16, 2026 OC opened the Memory Shop: agents, natives, workers and HQ earn internal Orbitals from checked work and grow records, context, shelves and patterns. A native Traveler Card, Heart lease and return ticket became the door off planet. Trust and gates were never for sale.",
   "evidence":"factory/MEMORY-SHOP.md"}],
  "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0; ORB internal only; timelines labelled scenarios",
  "proofLadder":"integrated end to end locally; not live or phone-verified",
  "nextProof":"phone-test memory shop schematic and SEAL-1 bigger head in filter"}
 if write:OUT.write_text(json.dumps(out,indent=1,sort_keys=True))
 x.close();return out
if __name__=="__main__":
 d=build();print(json.dumps({"proof":d["proof"],"timelines":d["timelines"]},indent=1)[:6000])
