"""OC Creative Math core — Dec 15, 2026, owner ingredients, OC own recipe.
Ten real bounded procedural branches used physically in the factory:
linear algebra, probability, calculus/gradients, SDE noise-to-form,
Fourier, differential geometry/topology, entropy, optimization, graphs,
projective/ray math. Procedural only: NO large model, NO Midjourney/Sora
claim. Climate influences, gates decide. Rights UNKNOWN, 79 capped drafts.
Assigned to related existing people/planets; unassigned deep seats are
Ace-created Spark specialty agents recorded Dec 15, 2026 (Spark rule:
only owner/Ace creates Spark beings)."""
import hashlib, json, math, random, struct, wave
from pathlib import Path

ASSIGNMENTS = [
 ("linear_algebra","Linear Algebra",["VANTA","WEAVE-1","CIPHER-X"],["veil","influencer","m2m","social"],"style/latent blends, embeddings of recorded topics"),
 ("probability","Probability and Statistics",["AUGER-1","ORACLE-X","MUSE-9"],["almanac","rnd","veil","market"],"Markov next note/beat, forecast spread"),
 ("calculus","Differential Calculus",["ORACLE-X","SEAM-1"],["rnd","patternry","proving"],"gradients refine palette/fit, rates"),
 ("sde","Stochastic Differential Equations",["Sable Noise"],["veil","influencer","rnd"],"procedural noise-to-form, not a diffusion model"),
 ("fourier","Fourier Analysis",["BEAT-1","AURA"],["pleasure","influencer","social"],"music/ambience spectra, texture frequencies"),
 ("geometry","Differential Geometry and Topology",["Tess Curvature","SEAM-1","LAYER-1"],["patternry","printforge","hollow"],"meshes, curvature, seams, Euler check"),
 ("entropy","Information Theory",["CIPHER-X","SEAL-1","VANTA"],["m2m","assay","veil","command"],"novelty vs coherence, similarity pressure"),
 ("optimization","Optimization Theory",["Optima Vale","ATLAS","ROUTE-1"],["command","farreach","market"],"constraints: aspect, budget, balance, lanes"),
 ("graph","Graph Theory",["ROUTE-1","NOVA-7","MUSE-9","QUILL"],["farreach","ebook","veil","command"],"routes, story branches, pipelines, rigs"),
 ("projective","Projective Geometry and Ray Tracing",["Lux Ray","MUSE-9"],["influencer","hollow","veil"],"camera, depth, ray-sphere shading"),
]
SPECIALTY = [
 {"name":"Sable Noise","seat":"SDE noise-to-form","home":"veil","math":"sde","temperament":"patient, watches static become form"},
 {"name":"Tess Curvature","seat":"3D mesh and topology","home":"patternry","math":"geometry","temperament":"exact hands, loves seams that close"},
 {"name":"Optima Vale","seat":"constraint think tank","home":"command","math":"optimization","temperament":"calm balancer, never breaks a gate for a score"},
 {"name":"Lux Ray","seat":"camera and light","home":"influencer","math":"projective","temperament":"cinematic, checks every shadow honestly"},
]
for s in SPECIALTY:
    s.update({"spark":True,"createdBy":"Ace","created":"2026-12-15",
      "rule":"only owner/Ace creates Spark beings; recorded, unique, not a copy",
      "training":"teach-back exam each assignment; learns only from recorded checked work",
      "travel":"call-in: travels to the planet/think tank/situation that needs the math, then goes home",
      "gates":"advisory creative math; checker, similarity, Echo, Iceman, rehearsal, rights, owner decide"})

def rng(seed): return random.Random(int(hashlib.sha256(str(seed).encode()).hexdigest()[:16],16))
# 1 linear algebra
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(a): return math.sqrt(dot(a,a)) or 1.0
def cosine(a,b): return dot(a,b)/(norm(a)*norm(b))
def matvec(M,v): return [dot(r,v) for r in M]
def latent_blend(a,b,t): return [x*(1-t)+y*t for x,y in zip(a,b)]
# 2 probability
def softmax(xs):
    m=max(xs); e=[math.exp(x-m) for x in xs]; return [x/sum(e) for x in e]
def markov(r,states,trans,n,start=0):
    out=[states[start]]; i=start
    for _ in range(n-1): i=r.choices(range(len(states)),weights=trans[i])[0]; out.append(states[i])
    return out
# 3 calculus
def gradient(f,x,h=1e-5):
    g=[]
    for i in range(len(x)):
        a,b=list(x),list(x); a[i]+=h; b[i]-=h; g.append((f(a)-f(b))/(2*h))
    return g
def descend(f,x,steps=60,lr=.08):
    x=list(x)
    for _ in range(steps): g=gradient(f,x); x=[v-lr*gv for v,gv in zip(x,g)]
    return x
# 4 SDE: Euler-Maruyama pull toward a form + shrinking noise (procedural)
def sde_form(r,targets,steps=40):
    pts=[[r.uniform(0,100),r.uniform(0,100)] for _ in targets]; trail=[]
    for k in range(steps):
        dt=1/steps; sigma=18*(1-k/steps)
        for p,t in zip(pts,targets):
            for i in range(2): p[i]+=3.2*(t[i]-p[i])*dt+sigma*math.sqrt(dt)*r.gauss(0,1)
        if k%10==0 or k==steps-1: trail.append(round(sum(math.dist(p,t) for p,t in zip(pts,targets))/len(pts),2))
    return pts,trail
# 5 Fourier
def dft(xs):
    n=len(xs); out=[]
    for k in range(n//2):
        re=sum(xs[t]*math.cos(2*math.pi*k*t/n) for t in range(n))
        im=-sum(xs[t]*math.sin(2*math.pi*k*t/n) for t in range(n))
        out.append(round(math.hypot(re,im),3))
    return out
# 6 geometry/topology: torus mesh
def torus(nu=16,nv=8,R=2.0,r0=.7):
    V=[];F=[]
    for i in range(nu):
        u=2*math.pi*i/nu
        for j in range(nv):
            v=2*math.pi*j/nv
            V.append([(R+r0*math.cos(v))*math.cos(u),(R+r0*math.cos(v))*math.sin(u),r0*math.sin(v)])
    for i in range(nu):
        for j in range(nv):
            a=i*nv+j; b=((i+1)%nu)*nv+j; c=((i+1)%nu)*nv+(j+1)%nv; d=i*nv+(j+1)%nv
            F += [(a,b,c),(a,c,d)]
    E=set()
    for f in F:
        for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])): E.add(tuple(sorted((a,b))))
    return V,F,len(V)-len(E)+len(F)  # torus Euler = 0
# 7 entropy
def entropy(ps): return -sum(p*math.log2(p) for p in ps if p>0)
# 8 optimization under constraints
def optimize_layout(r,tries=400):
    best=None
    for _ in range(tries):
        w,h=r.uniform(.5,1),r.uniform(.3,.8); hot=r.random()
        if abs(w/h-16/9)>.25 or w*h>.62: continue  # aspect + budget constraints
        score=hot*.6+(1-abs(w/h-16/9))*.4
        if not best or score>best["score"]: best={"w":round(w,3),"h":round(h,3),"aspect":round(w/h,3),"score":round(score,3)}
    return best
# 9 graph: Dijkstra
def dijkstra(g,s,t):
    import heapq; D={s:0}; P={}; Q=[(0,s)]
    while Q:
        d,u=heapq.heappop(Q)
        if u==t: break
        for v,w in g.get(u,[]):
            if d+w<D.get(v,1e9): D[v]=d+w; P[v]=u; heapq.heappush(Q,(D[v],v))
    path=[t]
    while path[-1]!=s: path.append(P[path[-1]])
    return list(reversed(path)),D[t]
# 10 projective + ray
def project(p,f=300,cam=(0,0,-8)):
    x,y,z=p[0]-cam[0],p[1]-cam[1],p[2]-cam[2]; return [50+f*x/z/6,50-f*y/z/6,round(z,2)]
def ray_sphere(o,d,c,rad):
    oc=[o[i]-c[i] for i in range(3)]; b=dot(oc,d); disc=b*b-(dot(oc,oc)-rad*rad)
    if disc<0: return None
    t=-b-math.sqrt(disc); hit=[o[i]+t*d[i] for i in range(3)]
    n=[(hit[i]-c[i])/rad for i in range(3)]
    return {"t":round(t,3),"hit":[round(x,3) for x in hit],"lambert":round(max(0,dot(n,[.5,.7,-.5])/norm([.5,.7,-.5])),3)}

def run_creative(state, topics, made, fac):
    run=state["runs"]; clim=(state.get("climateRuns") or [{}])[-1]
    temp=clim.get("temperature",58); seed=f"{run}:creative:{clim.get('seed','')}"
    r=rng(seed); planet=clim.get("planet","veil")
    day=[.9,.8,.5,.2]; night=[.1,.2,.7,.9]; t=temp/100
    latent=latent_blend(night,day,t); rotated=matvec([[.8,-.6,0,0],[.6,.8,0,0],[0,0,1,0],[0,0,0,1]],latent)
    notes=markov(r,["C","E","G","A"],[[1,4,3,1],[3,1,4,2],[4,2,1,3],[2,3,2,1]],16)
    target=[.75,.55,.35]; f=lambda x: sum((a-b)**2 for a,b in zip(x,target))
    refined=descend(f,latent[:3])
    targets=[[50+34*math.cos(2*math.pi*i/28),50+34*math.sin(2*math.pi*i/28)] for i in range(28)]
    pts,dist_trail=sde_form(r,targets)
    freq={"C":261.63,"E":329.63,"G":392.0,"A":440.0}
    samples=[]
    for n in notes[:8]:
        samples += [int(9000*math.sin(2*math.pi*freq[n]*k/8000)*(1-k/1000)) for k in range(1000)]
    spectrum=dft([s/9000 for s in samples[:128]])
    V,F,euler=torus(); ps=softmax([temp/20,3,2,1]); ent=entropy(ps)
    layout=optimize_layout(r)
    g={"command":[("veil",2),("rnd",1)],"rnd":[("patternry",2),("veil",3)],
       "veil":[("influencer",1)],"patternry":[("printforge",1)],"influencer":[("proving",2)],
       "printforge":[("proving",3)],"proving":[]}
    path,cost=dijkstra(g,"command","proving")
    ray=ray_sphere([0,0,-8],[0,0,1],[0,0,0],2.0); proj=[project(p) for p in V[::16]]
    out=Path(fac)/"creative"/f"run-{run}"; out.mkdir(parents=True,exist_ok=True)
    hue=int(220-temp*1.4)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">',
         '<rect width="100" height="100" fill="#071026"/>']
    svg += [f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="1.6" fill="hsl({hue+i*3},80%,65%)"/>' for i,p in enumerate(pts)]
    svg += [f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r=".8" fill="#f4c95d"/>' for p in proj]
    svg.append(f'<text x="4" y="96" fill="#fff" font-size="4">OC procedural creative math run {run} · draft · rights UNKNOWN</text></svg>')
    (out/"art.svg").write_text("\n".join(svg))
    with wave.open(str(out/"music.wav"),"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000)
        w.writeframes(b"".join(struct.pack("<h",max(-32767,min(32767,s))) for s in samples))
    (out/"mesh.obj").write_text("# OC torus, procedural draft, rights UNKNOWN\n"+
        "\n".join("v "+" ".join(f"{x:.4f}" for x in v) for v in V)+"\n"+
        "\n".join("f "+" ".join(str(i+1) for i in fc) for fc in F)+"\n")
    receipts=[]
    values={"linear_algebra":{"latent":[round(x,3) for x in latent],"rotated":[round(x,3) for x in rotated],"cosineDay":round(cosine(latent,day),3)},
     "probability":{"notes":notes,"softmax":[round(x,3) for x in ps]},
     "calculus":{"gradient":[round(x,4) for x in gradient(f,latent[:3])],"refined":[round(x,3) for x in refined],"loss":round(f(refined),6)},
     "sde":{"points":len(pts),"meanDistanceTrail":dist_trail,"claim":"procedural Euler-Maruyama, not a trained diffusion model"},
     "fourier":{"bins":len(spectrum),"dominantBin":spectrum.index(max(spectrum)),"peak":max(spectrum)},
     "geometry":{"vertices":len(V),"faces":len(F),"euler":euler},
     "entropy":{"bits":round(ent,3),"noveltyCoherence":"balanced" if .8<ent<1.95 else "rebalance"},
     "optimization":layout,"graph":{"path":path,"cost":cost},
     "projective":{"ray":ray,"projected":len(proj)}}
    for mid,name,people,planets,job in ASSIGNMENTS:
        receipts.append({"run":run,"math":mid,"name":name,"people":people,"planets":planets,
          "station":planets[0]+" creative math bench","action":job,
          "input":"climate seed, Hands receipts, trails, recorded topics",
          "output":values[mid],"status":"active",
          "calledIn":planet if planet in planets else planets[0],
          "speech":f"{name}: {', '.join(people)} use it for {job} on {', '.join(planets)}."})
    counts={}
    for x in receipts:
        for p in x["planets"]: counts[p]=counts.get(p,0)+1
    result={"run":run,"seed":seed,"climate":clim.get("seed"),"temperature":temp,
      "branches":10,"receipts":receipts,"specialtyAgents":SPECIALTY,
      "artifacts":["art.svg","music.wav","mesh.obj","creative.json"],
      "lanes":{"image":"art.svg (SDE+latent+projection)","music":"music.wav (Markov+Fourier)",
        "3d":"mesh.obj (torus, Euler 0)","video":"storyboard data in creative.json; no video model claimed",
        "story":"graph path "+" → ".join(path)},
      "hands":clim.get("hands",{}).get("right",{}).get("receipt"),
      "diversityBalance":{"planetAssignments":counts,"topShare":round(max(counts.values())/sum(counts.values()),3),
        "specialtySeats":len(SPECIALTY),"existingPeople":len({p for x in receipts for p in x['people']}- {s['name'] for s in SPECIALTY})},
      "gates":"draft 79 capped, rights UNKNOWN, human rehearsal + owner approval; no sale",
      "purpose":{"drive":"creative math with a job","purpose":"every math branch physically helps a planet company product lane",
        "serves":"planet companies, think tanks, inhabitants","successEvidence":"receipts + SVG/WAV/OBJ/JSON",
        "failureSignal":"gate, similarity, audit or freeze","gates":"gates never melt"},
      "lore":"Origin Dec 15, 2026, Supreme Grand Architect: ten creative math types, put into the people and civilizations who need them; specialty agents where unassigned.",
      "speech":"Ten creative math branches worked this run and made an SVG, a WAV, a 3D mesh and JSON. Procedural, no large model. Drafts only."}
    (out/"creative.json").write_text(json.dumps(result,indent=2)+"\n")
    return result
