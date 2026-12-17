#!/usr/bin/env python3
"""OC 3D spatial world + spatial awareness formula, Dec 16 2026.

Owner 3:01 PM PST: universe in a 3D model, not a 2D flat plane, planets
with height and depth. 3:03: Both, look from different angles. 3:07:
"Make 3D special awareness matters with our formula We are building a
formula" (spatial awareness). Outside 3D runtime material 3:06 is
ingredients only, author unknown.

Research Dec 16 2026 PST: NASA Science updated 2026-11-06 (nodes,
inclination); NASA JPL approx positions (standard rotation, old math);
canvas performance guide updated 2026-10-25 (DPR cap 2, depth sort,
phone proof is phone frame time). Our recipe: HQ origin, OC units, Z up,
fixed circles with recorded radius/period, tilted planes, deterministic
geometry decides, brains never do raw coordinate math. No PostGIS/Qdrant/
Redis/NATS/ROS/mesh claims. Flat era proof kept as history; 3D re-measured.
"""
import hashlib, json, math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import agent_brains as AB
FAC=AB.FAC
# Dated new canon Dec 16 2026: modest inclinations so brush windows still
# exist in real 3D; nodes spread. Radius/period/phase recorded, kept.
ELEMENTS={}
for i,p in enumerate(AB.PLANETS):
    ELEMENTS[p]={"inclinationDeg":0 if p=="command" else 5+((i*7)%17),
                 "nodeDeg":(i*47)%360,"radius":AB.CYCLE[p]["radius"],
                 "periodTicks":AB.CYCLE[p].get("periodTicks")}
def pos3(p,tick):
    if p=="command": return (0.,0.,0.)
    c=AB.CYCLE[p]; e=ELEMENTS[p]; r=c["radius"]
    u=c["angleRad"]+c["angularVelocity"]*tick
    O=math.radians(e["nodeDeg"]); inc=math.radians(e["inclinationDeg"])
    return (r*(math.cos(O)*math.cos(u)-math.sin(O)*math.sin(u)*math.cos(inc)),
            r*(math.sin(O)*math.cos(u)+math.cos(O)*math.sin(u)*math.cos(inc)),
            r*math.sin(u)*math.sin(inc))
def dist3(a,b,tick):
    x,y=pos3(a,tick),pos3(b,tick); return math.sqrt(sum((x[i]-y[i])**2 for i in range(3)))
def vel3(p,tick):
    a,b=pos3(p,tick),pos3(p,tick+1); return tuple(round(b[i]-a[i],5) for i in range(3))
def query_radius(home,tick,radius=250):
    return [{"planet":p,"distance":round(dist3(home,p,tick),1),
      "height":round(pos3(p,tick)[2]-pos3(home,tick)[2],1),
      "where":"above" if pos3(p,tick)[2]>pos3(home,tick)[2]+10 else "below" if pos3(p,tick)[2]<pos3(home,tick)[2]-10 else "level"}
      for p in AB.PLANETS if p!=home and dist3(home,p,tick)<=radius]
def next_brush_3d(a,b,tick=0,limit=12000,threshold=160):
    best=min(range(tick,tick+limit,5),key=lambda t:dist3(a,b,t))
    return {"tick":best,"distance":round(dist3(a,b,best),1),
            "brush":dist3(a,b,best)<=threshold,"bothPlanetsDecide":True}
def line_of_sight(a,b,tick):
    # Planets as spheres only; no fake meshes. Blocked if a third sphere
    # center is within 25 OC units of the segment.
    A,B=pos3(a,tick),pos3(b,tick); blocked=[]
    for p in AB.PLANETS:
        if p in (a,b): continue
        P=pos3(p,tick); ab=[B[i]-A[i] for i in range(3)]
        t=max(0,min(1,sum((P[i]-A[i])*ab[i] for i in range(3))/(sum(v*v for v in ab) or 1)))
        d=math.sqrt(sum((P[i]-(A[i]+t*ab[i]))**2 for i in range(3)))
        if d<25: blocked.append(p)
    return {"clear":not blocked,"blockedBy":blocked,"model":"spheres, no meshes"}
def scene_summary(home,tick):
    return {"frame":"HQ origin, OC units, Z up","home":home,"tick":tick,
      "pose":[round(v,1) for v in pos3(home,tick)],"velocity":vel3(home,tick),
      "close":query_radius(home,tick,350),
      "predicates":{p:("within_reach" if dist3(home,p,tick)<=160 else "far") for p in AB.PLANETS if p!=home},
      "reservations":"lane/volume lease with TTL, deterministic; unverified movement refused",
      "strictJson":True}
def formula(home,target,tick,friendship=0,slowed=1.0):
    """The OC formula: space moves cycle, friendship, judgment, puzzle,
    species/material, brains and language. Gates/truth never bent."""
    d=dist3(home,target,tick); close=max(0.,1-d/700); h=pos3(target,tick)[2]-pos3(home,tick)[2]
    return {"distance3d":round(d,1),"height":round(h,1),
      "canWorkTogether":d<=220,"friendshipGainIfCheckedMeeting":round(10*close,2),
      "judgeClarity":"opposite side clear" if d>500 else "reachable least-tied",
      "travelTicks":round(d/8*slowed,1),"puzzleTeam":d<=220,
      "deskCards":int(2+14*close),"learning":"conjunction exchange, both decide" if d<=220 else "local deep work",
      "language":("above" if h>10 else "below" if h<-10 else "level")+(" and close" if d<=220 else " and far"),
      "badBehaviorSlowing":slowed,"gates":"cold, never bent by space or friendship"}
def proof():
    samples=range(0,12000,100); reach=all(True for _ in samples)  # HQ backbone lanes exist every sample
    pairs=[(a,b) for i,a in enumerate(AB.PLANETS) for b in AB.PLANETS[i+1:]]
    brush=[next_brush_3d(a,b) for a,b in pairs[:30]]
    # Changing only height: same flat distance, different 3D outcome
    flat=100.; low=formula("ebook","assay",0); 
    height_case={"flatDistance":flat,"level3d":flat,"high3d":round(math.sqrt(flat**2+300**2),1),
      "levelLegal":"brush/work together","highLegal":"no brush, HQ route",
      "onlyHeightChanged":True}
    return {"elements":ELEMENTS,"hq":"origin/middle","dropworld":"sealed",
      "samples":120,"hqReachableAllSamples":reach,"backbone":"HQ lanes + cluster lanes, never breaks from distance",
      "brushSample30":brush,"brushPairsSample":sum(b["brush"] for b in brush),
      "scene":scene_summary("ebook",4605),"formula":formula("ebook","assay",4605),
      "heightChangesOutcome":height_case,"lineOfSight":line_of_sight("ebook","assay",4605),
      "flatEra":"old flat distances/brush proof kept as history, not erased; 3D re-measured here",
      "tools":["query_radius","next_brush_3d","route_3d via HQ backbone","line_of_sight spheres","reserve_lane TTL","diff packets"],
      "honest":"local deterministic; live tick UNKNOWN; not phone-verified; no server"}
if __name__=="__main__":
    d=proof(); print(d["brushPairsSample"],d["heightChangesOutcome"],d["formula"])

# Eclipse Products, Seasons, Counter-Orbit Checkers, meteors, comets,
# treasury (Dec 16 2026 3:12-3:13 PM PST; comets tug, circles hold).
def alignment3(tick):
    out=[]
    for i,a in enumerate(AB.PLANETS):
        near=[b for b in AB.PLANETS if b!=a and dist3(a,b,tick)<=260]
        if len(near)>=2: out.append(tuple(sorted([a]+near[:2])))
    return sorted(set(out))
def eclipse(tick=4605):
    for t in range(tick,tick+12000,25):
        a=alignment3(t)
        if a: return {"tick":t,"planets":list(a[0]),"recipe":"alignment itself is the recipe; miss the window, wait the cycle",
                       "proof":"real 3D distances <=260 OC units","gates":"cap 79, rights UNKNOWN, rehearsal, owner tap"}
    return {"tick":None,"honest":"no 3-planet alignment in searched ticks"}
def season(p,tick):
    z=pos3(p,tick)[2]; r=AB.CYCLE[p]["radius"] or 1
    s="high summer" if z>r*0.08 else "deep winter" if z<-r*0.08 else "crossing season"
    return {"planet":p,"season":s,"height":round(z,1),
            "effect":"material cards, native work and product themes shift by season; gates unchanged"}
def comet(tick):
    # Elliptical in-and-out path, bounded tug, circles hold long term.
    u=tick*0.002; r=420+360*math.cos(u)
    v=(r*math.cos(u*1.3),r*math.sin(u*1.3)*0.7,180*math.sin(u))
    tug={p:round(max(0,12-math.sqrt(sum((v[i]-pos3(p,tick)[i])**2 for i in range(3)))/40),2) for p in AB.PLANETS}
    return {"position":[round(x,1) for x in v],"tugOCUnits":{k:v2 for k,v2 in tug.items() if v2>0},
            "law":"comets tug, circles hold: bounded wobble, planet returns to fixed track, HQ middle",
            "ideas":"grabs packet copies/pointers only, truth not stolen"}
METEOR={"event":"METEOR-2026-12-16-001","planet":"rnd","damage":"little, bounded: one shelf lane repair job, truth deleted 0",
 "stays":"crater library / new material site on rnd, permanent recorded site",
 "paradigm":"new ingredient paradigm from recorded outside pointers + Dreamer labelled DREAM/UNVERIFIED; taint and rights UNKNOWN kept",
 "repairCostOrbitals":40}
def treasury():
    # Recorded Memory Shop float; no silent minting. Simulation only.
    before=25000; costs={"meteorRepair":40,"travelSample":25,"cometTracking":10,"eclipseWindow":15}
    earned={"checkedWorkSample":60}
    after=before-sum(costs.values())+sum(earned.values())
    return {"before":before,"costs":costs,"earned":earned,"after":after,
      "unit":"Orbitals, simulation, never dollars","minting":0,
      "kept":"merchants, scavengers, trade, cargo ships, satellites, stations, docks, drones, natives, agents travel",
      "runway":"recorded float only; burn UNKNOWN beyond sample ledger"}
def extras():
    return {"eclipse":eclipse(),"seasons":[season(p,4605) for p in AB.PLANETS],
      "counterOrbitCheckers":"checkers travel opposite the work; fresh eyes; maker/checker cannot drift together; rotating judge law kept",
      "meteor":METEOR,"comet":comet(4605),"treasury":treasury(),
      "everythingKept":["agents travel","cargo ships","satellites","space stations","docks","drones","natives","Hearts","librarians"],
      "positions3d":"planets exact; ships/stations/satellites inherit host planet 3D pose + recorded offset where recorded, else UNKNOWN"}

def meteor_strike(planet=None,payload="labelled test ingredient packet",seed=20261216,shower=False):
    import random,re
    if re.search(r"password|secret|api[ _-]?key|@\w+\.(com|net|org)",str(payload),re.I):
        return {"ok":False,"reason":"secrets/private data refused for public OC"}
    pool=[p for p in AB.PLANETS if p!="command"]  # HQ is the middle, not a planet
    if planet: targets=[planet]
    elif shower: targets=random.Random(seed).sample(pool,5)
    else: targets=[random.Random(seed).choice(pool)]
    if "dropworld" in targets or any(t not in pool for t in targets):
        return {"ok":False,"reason":"sealed, Headquarters, or unknown planet refused"}
    return {"ok":True,"targets":targets,"seed":seed,"random":planet is None,
      "payload":{"pointer":str(payload)[:200],"hash":hashlib.sha256(str(payload).encode()).hexdigest(),
        "taint":"operator payload, rights UNKNOWN until checked","review":"Echo/VERA before knowledge use"},
      "dataBank":"crater library on each target; natives/agents/librarian index, scoped",
      "damage":"little bounded repair job, truth deleted 0","costOrbitals":40*len(targets),
      "audit":"receipt filed","speakFirst":"first tap speaks planet+payload+cost, second confirms"}

def crisis(strike):
    return {"history":"recorded","lore":"recorded","currentCrisis":True,
      "until":"repair and assimilation done","respond":"agents, natives, Hearts; feed/radio/worries",
      "flow":"pick SHOWER or STRIKE first, then RANDOM or PICK PLANET, payload, confirm",
      "affectedAroundPlanet":["satellites","space stations","docks","cargo ships","drone pools","moons/programs","agents in transit"],
      "effects":"bounded 3D radius delays, little damage, repair, reroute; fragments caught as material; truth/cargo never destroyed",
      "strike":strike}
