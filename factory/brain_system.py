#!/usr/bin/env python3
"""OC brain system: natives, packet language, dynamic orbital flow.

Owner Dec 16 2026: natives baby brains to communicate and work well with
agents (2:49 PM PST); dynamic individual language (2:51); upgrade the
system so brains are used to fullest capability (2:53); truly unique
upgrades using orbital solar system flow motion (2:58), more dynamic
(2:59); agents are a species different from natives, every agent from a
planet, a lot from Headquarters, HQ its own society (3:05).

Natives: 16 active planets x Monitor/Planner/Executor = 48 seats.
Planner about 2M, Monitor/Executor about 1M, individual trained weights.
Communication is the shared Quiet Bridge packet (who/where/need/proof/
next, exact IDs, color codes, ACK), not free language. Regular drones no
brain forever; crews hands; baby librarians exact-ID retrieval first.
Motion does work: orbital scheduler, gravity desk, conjunction learning,
slingshot escalation, phase memory, dynamic budgets/heat/routes/teams.
Nothing fixed except circles, HQ middle and gates. Deterministic OC and
VERA decide; brains advise/rank; 4B link-up only for new fluent words.
"""
import hashlib, json, math, re, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent))
import agent_brains as AB

FAC=AB.FAC; ROLES=["monitor","planner","executor"]
def shapes(role):
    return [(512,1792),(1792,640),(640,40)] if role=="planner" else [(512,1024),(1024,384),(384,40)]
def params(role): return sum(a*b+b for a,b in shapes(role))
HEADS=[(0,16),(16,28),(28,40)]  # material/color, action, packet response

class Baby:
    def __init__(self,role,seed):
        r=np.random.default_rng(seed); self.sh=shapes(role)
        self.W=[r.normal(0,math.sqrt(2/a),(a,b)).astype(np.float32) for a,b in self.sh]
        self.b=[np.zeros(b,np.float32) for a,b in self.sh]
    def fwd(self,X):
        hs=[X]; a=X
        for i in range(3):
            z=a@self.W[i]+self.b[i]; a=z if i==2 else np.where(z>0,z,0.1*z); hs.append(a)
        return a,hs
    def train(self,data,epochs=30,lr=0.01):
        X=np.stack([d[0] for d in data]); init=[w.copy() for w in self.W]
        m=[np.zeros_like(w) for w in self.W+self.b]; v=[np.zeros_like(w) for w in self.W+self.b]
        rng=np.random.default_rng(3)
        for ep in range(1,epochs+1):
            idx=rng.permutation(len(data))
            for s in range(0,len(data),384):
                ids=idx[s:s+384]; out,hs=self.fwd(X[ids]); g=np.zeros_like(out)
                for row,i in enumerate(ids):
                    lo,hi=HEADS[data[i][1]]; z=out[row,lo:hi]; p=np.exp(z-z.max()); p/=p.sum()
                    p[data[i][2]]-=1; g[row,lo:hi]=p/len(ids)
                da=g
                for i in (2,1,0):
                    gr=hs[i].T@da+1e-5*self.W[i]; gb=da.sum(0)
                    if i: da=(da@self.W[i].T)*np.where(hs[i]>0,1,0.1)
                    for k,par,gg in ((i,self.W[i],gr),(3+i,self.b[i],gb)):
                        m[k]*=.9; m[k]+=.1*gg; v[k]*=.999; v[k]+=.001*gg*gg
                        par-=lr*(m[k]/(1-.9**ep))/(np.sqrt(v[k]/(1-.999**ep))+1e-8)
        return int(sum(int((a!=b).sum()) for a,b in zip(self.W,init)))
    def predict(self,data):
        out,_=self.fwd(np.stack([d[0] for d in data]))
        return [int(np.argmax(out[i,HEADS[d[1]][0]:HEADS[d[1]][1]])) for i,d in enumerate(data)]

def native_dataset(planet,role,seed):
    # Same packet vocabulary and feature slots as agent brains.
    rep=next(n for n in AB.ACTIVE if AB.AGENTS[n]["identity"]["home"]==planet)
    tr,te=AB.dataset(rep,seed); keep={0:0,1:1,4:2}
    f=lambda rows:[(x,keep[h],y,k) for x,h,y,k in rows if h in keep]
    tr,te=f(tr),f(te)
    for k in range(16):  # own species/heritage/planet job tree, planet-bound
        tr.append((AB.features(f"native species {planet} {role} heritage job tree baby librarian packet ack",
            planet,k*41,4,flags=["question","material_ready","close"]),2,0,"packet"))
    return tr,te

def train_natives():
    rows=[]; out=AB.BRAINS/"natives"; out.mkdir(parents=True,exist_ok=True)
    for p in AB.PLANETS:
        for role in ROLES:
            name=f"{p}-{role}"; seed=int(hashlib.md5(name.encode()).hexdigest()[:8],16)
            tr,te=native_dataset(p,role,seed); b=Baby(role,seed); t=time.time(); upd=b.train(tr)
            path=out/(name+".npz"); h=AB.save_int8(b,path)
            pred=b.predict(te); acc={}
            for kind in sorted({d[3] for d in te}):
                ids=[i for i,d in enumerate(te) if d[3]==kind]
                acc[kind]=round(float(np.mean([pred[i]==te[i][2] for i in ids])),4)
            rows.append({"native":name,"planet":p,"role":role,"species":"native",
                "parameters":params(role),"weightsUpdated":upd,"hash":h,"bytes":path.stat().st_size,
                "context":"256 structured packet tokens + 112 numeric; one job packet + planet material cards",
                "heldOut":acc,"seconds":round(time.time()-t,1),"file":path.name})
            print(name,params(role),acc,flush=True)
    (out/"training-rows.json").write_text(json.dumps(rows,indent=1)); return rows

# ---------- dynamic orbital flow: motion does real work ----------
def state(home,target,tick,friendship=0,blockers=0,load=0.0):
    d=float(np.linalg.norm(AB.pos(target,tick)-AB.pos(home,tick)))
    d2=float(np.linalg.norm(AB.pos(target,tick+40)-AB.pos(home,tick+40)))
    vel=(d2-d)/40; close=max(0.,1-d/700)
    phase="brush" if d<=120 else "approaching" if vel<-0.05 else "separating" if vel>0.05 and d<350 else "far"
    return {"home":home,"target":target,"tick":tick,"distance":round(d,1),"velocity":round(vel,3),
      "phase":phase,"deskCards":int(2+14*close),"deskMode":"full cards" if d<250 else "summary pointers",
      "brainWake":"preload agent+native" if d<300 or vel<-0.2 else "sleep, deterministic only",
      "route":"direct brush, both planets decide" if d<=120 else "HQ backbone" if d>450 else "relay",
      "jobTreeNodes":int(4+8*close),"budget":round(0.5+close-blockers*0.05-load*0.2,3),
      "dreamerHeat":round(min(1.0,0.55+0.3*close+friendship/300),3),
      "learningRate":round(0.004+0.008*close,5),"packetSize":"deep" if abs(vel)<0.15 else "small fast-pass",
      "memory":"full" if d<250 else "compressed summary+hash",
      "gates":"cold, unchanged","circles":"fixed, HQ middle"}
def alignments(tick):
    ps=AB.PLANETS; teams=[]
    for i,a in enumerate(ps):
        near=[b for b in ps if b!=a and np.linalg.norm(AB.pos(a,tick)-AB.pos(b,tick))<=180]
        if len(near)>=2: teams.append(sorted([a]+near))
    return sorted({tuple(t) for t in teams})
def opposition_checker(home,tick):
    return max(AB.PLANETS,key=lambda p:float(np.linalg.norm(AB.pos(p,tick)-AB.pos(home,tick))) if p!=home else -1)
def dynamic_proof():
    jobs=[]
    for tick in range(0,6000,250):
        s=state("ebook","assay",tick)
        jobs.append(s)
    # Flat baseline polls every tick and loads full desk; orbital wakes only near window.
    flat={"polls":6000,"deskCardsLoaded":6000*16}
    wakes=sum(1 for t in range(6000) if np.linalg.norm(AB.pos("assay",t)-AB.pos("ebook",t))<300)
    cards=sum(state("ebook","assay",t)["deskCards"] for t in range(0,6000,10))*10
    return {"sameJobDifferentPhases":jobs,"phasesSeen":sorted({j["phase"] for j in jobs}),
      "routesSeen":sorted({j["route"] for j in jobs}),
      "alignmentsSample":[list(t) for t in alignments(4605)[:5]],
      "oppositionChecker":opposition_checker("ebook",4605),
      "flatBaseline":flat,"orbital":{"wakeTicks":int(wakes),"deskCardsLoadedApprox":int(cards),
        "pollReduction":round(1-wakes/6000,4)},
      "upgrades":["Orbital Brain Scheduler","Gravity Desk","Conjunction Learning",
        "Slingshot Escalation","Phase Memory","Eccentric Burst/Cool","Alignment Teams",
        "Opposition Checker","Velocity Packets"],
      "feedback":"checked outcomes tune thresholds within recorded bounds, rollback kept; gates never melt",
      "honest":"local recorded ticks; live browser tick UNKNOWN; not phone-verified"}

RUNTIME={"loader":"int8 weights outside repo, manifest+hash in repo, few awake (3 agent + 3 native), LRU cache, RAM budget per brain",
 "scheduler":"orbital phase/brush preload, HQ three first for 4B, leases, queues",
 "loop":"sense inbox -> own brain ranks -> typed tool -> packet -> VERA -> lesson; stop at gates",
 "tools":"material, libraries, job trees, cycle, color/pattern, packets, VERA/MARLO, disputes, feed/chat, audit, registry, lent drone abilities, natives (typed, from agent_promotion tools)",
 "contextAssembly":"identity+species+origin+history+relationship+gravity-desk material cards; summary+hash when over desk",
 "learning":"checked lessons only -> versioned retrain, held-out gate, rollback; poison/unchecked never trains",
 "observability":"trace span per brain turn: agent, expert, phase, distance, packet hash, checker",
 "security":"outside prompts: leases, least privilege, untrusted packets, sealed refused, kill switch",
 "fallback":"deterministic OC when brain/model absent; phone/Pages deterministic, PARTIAL",
 "blocked":"always-on server, phone brains, live tick"}

if __name__=="__main__":
    if "natives" in sys.argv: train_natives()
    else: print(json.dumps(dynamic_proof(),indent=1)[:2000])
