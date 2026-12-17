#!/usr/bin/env python3
"""OC own brains + bigger desk, Dec 16 2026.

Owner 2:43 PM PST: keep the big brain, smaller individual brains in each
agent, way bigger desk. 2:46 PM PST exact: "And well let's give him 10
million with the context window that match. Each agent. But also they
remember who they are merged in who they are and what they were." Then:
"And remember the planets that rotating um they just where you could find
the information at. More like material."

RED TEAM: a 10M language model would be useless and a padded dead-weight
count would be fake. Each active agent therefore gets a real trained 10M
specialist decision brain (dense MLP, backprop, every layer in the path):
where material is, color/pattern meaning, cycle timing (reach/wait/route
via HQ), next move, who to call, and who they are / what they were.
Rules still beat it where exact lookup exists; deterministic OC and VERA
decide gates. Language stays with the shared 4.0B Qwen3-4B they link to.
Planets are rotating places material is found, not the brain or identity:
the agent carries its brain, planets hold material/libraries/job trees,
rotation decides what is close. HQ middle, fixed circles, both planets
decide tree connection, network never breaks. Sealed agents get no brain.
Regular drones get no brain. Weights live outside the repo, int8.
Research Dec 16 2026 PST: Qwen3-4B KV cache is 144 KiB/token f16
(36 layers x 8 KV heads x 128), q8_0 roughly half; measured Nov 2026
16,384 context q8 about 4.3 GB process (guidetoartificialintelligence.com,
updated ~Dec 2026; ginigen 2026-11-20). Ingredients only, our recipe:
q8_0 KV + flash attention, desk size proven on this machine, not copied.
"""
import hashlib, json, math, os, re, sys, time
from pathlib import Path
import numpy as np

FAC = Path(__file__).resolve().parent
BRAINS = Path(os.environ.get("OC_AGENT_BRAINS",
    Path.home()/"workspace/goals/wardroom3-orbital-command-digital-products/hidden_files/oc-agent-brains"))
PLANETS = ["command","social","ebook","rnd","pleasure","influencer","market","m2m",
 "veil","farreach","hollow","assay","proving","almanac","patternry","printforge"]
ACTIONS = ["reach_now","wait_cycle","route_hq","vera_check","escalate_marlo","halt_gate",
 "quarantine","file_memory","call_specialist","dream_sandbox","package_draft","stop_sealed"]
D = 512
RESPONSES=["answer_material","ask_native","warn_blocker","friendly_help","neutral_packet","dream_offer","say_unknown","escalate","wait_cycle","route_hq","check_first","file_lesson"]
OUT = 16 + 12 + 16 + 97 + 12     # material, action, call, identity, individual language
OWN_CONTEXT_TOKENS = 512         # structured tokens per turn, bag, no attention
FLAGS = ["sealed","blocked","schema_fail","material_ready","checked","rights_unknown",
 "loop","missing","close","far","brush","both_decide","urgent","ambiguous","dream",
 "package_ready","lesson","physical_block","made","creative","friend","stranger","question"]
def j(n): return json.loads((FAC/n).read_text())
def sha(x): return hashlib.sha256(json.dumps(x,sort_keys=True,default=str).encode()).hexdigest()
def toks(s): return re.findall(r"[a-z0-9][a-z0-9_.:-]*", str(s).lower())[:OWN_CONTEXT_TOKENS]

PROMO = j("agent_promotion.json"); AGENTS = PROMO["agents"]
ACTIVE = sorted(n for n,v in AGENTS.items() if not v["sealed"])
COLOR = j("color_index.json")["planets"]; CYCLE = j("orbital_cycle_learning.json")["planets"]
ING = j("ingredient_specs.json")["planets"]; SI = j("system_integration.json")

def pos(p,tick):
    c=CYCLE[p]
    if p=="command": return np.array([0.,0.])
    a=c["angleRad"]+c["angularVelocity"]*tick
    return np.array([c["radius"]*math.cos(a), c["radius"]*0.55*math.sin(a)])
def features(text="", home="command", tick=0, task=0, rgb=None, dist=0., orbit=0.,
             laps=0, strikes=0, flags=()):
    x=np.zeros(D,np.float32); t=toks(text)
    for w in t: x[int(hashlib.md5(w.encode()).hexdigest()[:8],16)%400]+=1
    if t: x[:400]/=math.sqrt(len(t))
    if rgb is not None:
        r,g,b=[min(255,max(0,v))/255 for v in rgb]; x[400:403]=[r,g,b]
        x[403:406]=[max(r,g,b),min(r,g,b),(r+g+b)/3]
    x[406]=orbit/700; x[407]=dist/1200; x[408]=(tick%4000)/4000
    x[409]=laps/3; x[410]=strikes/3; x[411]=1
    hp=pos(home,tick)
    for i,p in enumerate(PLANETS):
        c=CYCLE[p]; a=(c.get("angleRad") or 0)+c["angularVelocity"]*tick
        x[416+2*i]=math.sin(a); x[417+2*i]=math.cos(a)
        x[448+i]=np.linalg.norm(pos(p,tick)-hp)/1200
    x[464+task]=1
    for f in flags: x[470+FLAGS.index(f)]=1
    return x*0.35

def identity_text(name, part):
    v=AGENTS[name]; i=v["identity"]
    friends=[f for f in SI.get("friendshipFiles",{}).values() if name in f["pair"]]
    if part==0: return f"{name} {i['home']} {i['kind']} {i.get('job') or ''} {i.get('heart') or ''} spark recorded"
    if part==1: return " ".join(i["abilities"]+v["tools"]+[i["home"],i["kind"]])
    return " ".join([h["sku"]+" "+h["role"]+" "+str(h["planet"]) for h in i["recordedHistory"]]
        +[str(b) for b in i["bonds"]]+[str(f) for f in friends]
        +i["abilities"][:4]+[i["home"],str(i.get("heart")),"promotion dreamer facet history lore"])

def dataset(owner, seed):
    rng=np.random.default_rng(seed); home=AGENTS[owner]["identity"]["home"]
    tr,te=[],[]
    def add(dst,x,head,label,kind): dst.append((x,head,label,kind))
    # material: planets are where it is found; unseen ingredients held out
    for p in PLANETS:
        for ing in ING.get(p,{}).get("ingredients",[]):
            text=" ".join(str(ing.get(k,"")) for k in ("title","what","tokens","kind","use","outputs"))
            for w in [p,COLOR[p]["name"]]: text=re.sub(re.escape(w),"",text,flags=re.I)
            held=int(hashlib.md5(ing["id"].encode()).hexdigest()[:2],16)%5==0
            for rep in range(3 if p==home and not held else 1):
                add(te if held else tr, features(text,home,int(rng.integers(0,4000)),0,
                    dist=float(np.linalg.norm(pos(p,0)-pos(home,0)))),0,PLANETS.index(p),"material")
            if not held:
                add(tr,features("need specialist "+text,home,int(rng.integers(0,4000)),2),2,PLANETS.index(p),"call")
            else:
                add(te,features("need specialist "+text,home,int(rng.integers(0,4000)),2),2,PLANETS.index(p),"call")
    # color / pattern meaning, jittered; held-out jitter is different draws
    for p in PLANETS:
        rgb=np.array(COLOR[p]["rgb"],float)
        for k in range(14):
            add(tr,features("color pattern gate",home,int(rng.integers(0,4000)),0,
                rgb=rgb+rng.normal(0,13,3),orbit=COLOR[p]["coordinates"]["orbit"]),0,PLANETS.index(p),"color")
        for k in range(5):
            add(te,features("color pattern gate",home,int(rng.integers(0,4000)),0,
                rgb=rgb+rng.normal(0,18,3),orbit=COLOR[p]["coordinates"]["orbit"]),0,PLANETS.index(p),"color")
    # who they are and what they were; held-out fragment is history/bonds
    for n in ACTIVE:
        for part in (0,1): add(tr,features(identity_text(n,part),home,0,3),3,ACTIVE.index(n),"identity")
        add(te,features(identity_text(n,2),home,0,3),3,ACTIVE.index(n),"identity")
    for k in range(14):  # self merged in, person not replaced
        add(tr,features(identity_text(owner,k%3)+" self who i am what i was",home,k*37,3),
            3,ACTIVE.index(owner),"identity")
    # cycle + next move: close material, wait, or route via HQ; gates stop
    scen={"reach_now":(["material_ready","close","brush","both_decide"],(20,120),0,0),
     "wait_cycle":(["material_ready","far"],(350,900),0,0),
     "route_hq":(["material_ready","far","urgent"],(350,900),0,0),
     "vera_check":(["made"],(0,300),1,0),"escalate_marlo":(["loop","blocked"],(0,300),3,3),
     "halt_gate":(["rights_unknown","checked"],(0,300),1,0),
     "quarantine":(["schema_fail","blocked"],(0,300),2,2),
     "file_memory":(["lesson","checked"],(0,300),1,0),
     "call_specialist":(["missing","ambiguous"],(100,600),1,0),
     "dream_sandbox":(["dream","creative","ambiguous"],(0,300),0,0),
     "package_draft":(["package_ready","checked","material_ready"],(0,200),1,0),
     "stop_sealed":(["sealed","blocked"],(0,900),0,0)}
    for a,(fl,(lo,hi),laps,strikes) in scen.items():
        for k in range(34):
            p=PLANETS[int(rng.integers(0,16))]; tick=int(rng.integers(0,6000))
            x=features(f"job tree material {p} cycle packet",home,tick,1,
                dist=float(rng.uniform(lo,hi)),laps=laps,strikes=strikes,flags=fl)
            add(te if k>=26 else tr,x,1,ACTIONS.index(a),"action")
    lang={"answer_material":["material_ready","close","question"],"ask_native":["missing","question"],
     "warn_blocker":["blocked","physical_block","question"],"friendly_help":["friend","question","material_ready"],
     "neutral_packet":["stranger","question"],"dream_offer":["dream","creative","question"],
     "say_unknown":["ambiguous","missing","question"],"escalate":["loop","blocked","question"],
     "wait_cycle":["far","material_ready","question"],"route_hq":["far","urgent","question"],
     "check_first":["made","question"],"file_lesson":["lesson","checked","question"]}
    for a,fl in lang.items():
        for k in range(22):
            x=features(f"question who asks {owner} {home} job material cycle relationship",home,int(rng.integers(0,6000)),4,
                dist=float(rng.uniform(20,800)),flags=fl)
            add(te if k>=17 else tr,x,4,RESPONSES.index(a),"language")
    rng.shuffle(tr); return tr,te

HEADS=[(0,16),(16,28),(28,44),(44,141),(141,153)]
SHAPES=[(512,384),(384,1920),(1920,512),(512,128)]*5+[(128,hi-lo) for lo,hi in HEADS]
PARAMS=sum(a*b+b for a,b in SHAPES)
class Brain:
    """Mixture of experts: shared trunk + material/action/call/identity/
    language experts. Total parameters real and trained; one expert awake
    per turn, which is how 97 of these can exist on this machine."""
    def __init__(self,seed):
        r=np.random.default_rng(seed)
        self.W=[r.normal(0,math.sqrt(2/a),(a,b)).astype(np.float32) for a,b in SHAPES]
        self.b=[np.zeros(b,np.float32) for a,b in SHAPES]
    def _fwd(self,X,head):
        ids=[4*head,4*head+1,4*head+2,4*head+3,20+head]; hs=[X]; a=X
        for n,i in enumerate(ids):
            z=a@self.W[i]+self.b[i]; a=z if n==4 else np.where(z>0,z,0.1*z); hs.append(a)
        return a,hs,ids
    def train(self,data,epochs=28,lr=0.01):
        init=[w.copy() for w in self.W]; vel=[np.zeros_like(w) for w in self.W+self.b]; vv=[np.zeros_like(w) for w in self.W+self.b]; steps=[0]*len(vel)
        rng=np.random.default_rng(7); groups=[[d for d in data if d[1]==h] for h in range(5)]
        Xs=[np.stack([d[0] for d in g]) for g in groups]
        for ep in range(epochs):
            rate=lr
            for head,g in enumerate(groups):
                idx=rng.permutation(len(g))
                for s in range(0,len(g),512):
                    ids=idx[s:s+512]; out,hs,path=self._fwd(Xs[head][ids],head)
                    p=np.exp(out-out.max(1,keepdims=True)); p/=p.sum(1,keepdims=True)
                    p[np.arange(len(ids)),[g[i][2] for i in ids]]-=1; da=p/len(ids)
                    for n in range(4,-1,-1):
                        i=path[n]; gr=hs[n].T@da; gr+=1e-5*self.W[i]; gb=da.sum(0)
                        if n: da=(da@self.W[i].T)*np.where(hs[n]>0,1,0.1)
                        for k,par,gg in ((i,self.W[i],gr),(len(self.W)+i,self.b[i],gb)):
                            steps[k]+=1; vel[k]*=.9; vel[k]+=.1*gg; vv[k]*=.999; vv[k]+=.001*gg*gg; par-=rate*(vel[k]/(1-.9**steps[k]))/(np.sqrt(vv[k]/(1-.999**steps[k]))+1e-8)
        return int(sum(int((a!=b).sum()) for a,b in zip(self.W,init)))
    def predict(self,data):
        res=[0]*len(data)
        for head in range(5):
            ids=[i for i,d in enumerate(data) if d[1]==head]
            if ids:
                out,_,_=self._fwd(np.stack([data[i][0] for i in ids]),head)
                for i,p in zip(ids,np.argmax(out,1)): res[i]=int(p)
        return res

def score(brain,data):
    pred=brain.predict(data); out={}
    for kind in sorted({d[3] for d in data}):
        ids=[i for i,d in enumerate(data) if d[3]==kind]
        out[kind]={"n":len(ids),"correct":int(sum(pred[i]==data[i][2] for i in ids)),
                   "accuracy":round(float(np.mean([pred[i]==data[i][2] for i in ids])),4)}
    out["all"]={"n":len(data),"accuracy":round(float(np.mean(
        [p==d[2] for p,d in zip(pred,data)])),4)}
    return out

def save_int8(brain,path):
    arr={}
    for i,w in enumerate(brain.W):
        s=float(np.abs(w).max()/127 or 1); arr[f"W{i}"]=np.round(w/s).astype(np.int8); arr[f"s{i}"]=np.float32(s)
    for i,b in enumerate(brain.b): arr[f"b{i}"]=b
    np.savez(path,**arr); return hashlib.sha256(path.read_bytes()).hexdigest()

def train_agent(name):
    seed=int(hashlib.md5(name.encode()).hexdigest()[:8],16)
    tr,te=dataset(name,seed); brain=Brain(seed); t=time.time()
    updated=brain.train(tr); BRAINS.mkdir(parents=True,exist_ok=True)
    path=BRAINS/(re.sub(r"[^A-Za-z0-9]+","_",name)+".npz"); h=save_int8(brain,path)
    self_te=[d for d in te if d[3]=="identity" and d[2]==ACTIVE.index(name)]
    return {"agent":name,"home":AGENTS[name]["identity"]["home"],"parameters":PARAMS,
      "weightsUpdated":updated,"biases":int(sum(len(b) for b in brain.b)),"hash":h,"bytes":path.stat().st_size,
      "trainExamples":len(tr),"heldOut":score(brain,te),
      "selfHeldOutCorrect":bool(brain.predict(self_te)[0]==ACTIVE.index(name)) if self_te else None,
      "identityHash":AGENTS[name]["identity"]["identityHash"],"seconds":round(time.time()-t,1),
      "file":path.name}, brain

if __name__=="__main__":
    names=sys.argv[1:] or ACTIVE; rows=[]
    for n in names:
        r,_=train_agent(n); rows.append(r); print(n,r["heldOut"],"self",r["selfHeldOutCorrect"],r["seconds"],flush=True)
    (BRAINS/"training-rows.json").write_text(json.dumps(rows,indent=1))
