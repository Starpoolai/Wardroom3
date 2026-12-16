"""OC Climate Chip in the factory (Dec 15, 2026, owner).
Every run: fresh seeded shrunk-UTCC combination, weighted by recorded
context/trails/energy, produces a physical draft lane. He does not have
to pick. Right Hand retrieves recorded first, Left Hand indexes/cues.
Climate influences, gates decide. UTCC remains its own product."""
import hashlib, random, re
CHARACTERS=[("Porter","Beginner"),("Klik","Experienced"),("Tailor","Seasoned Expert")]
SKINS=["Boss","Secretary","Pilot","Construction","Chef","DJ","Musician"]
TONES=["Professional","Uplifting","Expressive","Critical","Playful","Careful","Action"]
VOICES=["Natural","Deep","Bright","Warm","Radio","Robot","Whisper"]
BASE={"social":78,"influencer":82,"ebook":74,"pleasure":76,"veil":70,"rnd":68,"patternry":72,
 "printforge":66,"assay":36,"proving":38,"command":44,"almanac":40,"market":46,"m2m":42,
 "dropworld":32,"hollow":50,"farreach":54}
TOOLS={"Boss":["ledger","council table","seal"],"Secretary":["index","calendar","packet"],
 "Pilot":["route chart","manifest","radio"],"Construction":["schema","bench","checker"],
 "Chef":["ingredients","recipe","shelf"],"DJ":["signal board","feed","tempo"],
 "Musician":["score","voice","story"]}

MATH=[("linear_algebra","Linear Algebra"),("probability","Probability"),("calculus","Differential Calculus"),("sde","Noise-to-Form SDE"),("fourier","Fourier Analysis"),("geometry","Geometry and Topology"),("entropy","Information Entropy"),("optimization","Optimization"),("graph","Graph Theory"),("projective","Projective and Ray Math")]
MATH_PLANET={"veil":["linear_algebra","sde","entropy"],"influencer":["projective","fourier"],"rnd":["calculus","probability"],"patternry":["geometry","calculus"],"printforge":["geometry"],"pleasure":["fourier"],"almanac":["probability"],"command":["optimization","graph"],"farreach":["graph"],"ebook":["graph","entropy"],"m2m":["entropy"],"assay":["entropy"],"proving":["calculus"],"market":["optimization"],"social":["fourier"],"hollow":["geometry","projective"],"dropworld":["entropy"]}
def math_ability(r,planet,state):
    counts={}
    for c in state.get("climateRuns",[]):
        m=(c.get("mathAbility") or {}).get("primary",{}).get("id")
        if m: counts[m]=counts.get(m,0)+1
    fav=MATH_PLANET.get(planet,[])
    w=[(5 if m[0] in fav else 1)/(1+counts.get(m[0],0)) for m in MATH]
    primary=r.choices(MATH,weights=w)[0]
    rest=[m for m in MATH if m[0]!=primary[0]]
    secondary=r.choices(rest,weights=[1/(1+counts.get(m[0],0)) for m in rest])[0]
    return {"primary":{"id":primary[0],"name":primary[1],"level":1,"XP":0,
      "training":"teach-back + recorded checked work only","physicalEffect":"routed first to matching creative-math jobs; gates decide"},
     "secondary":{"id":secondary[0],"name":secondary[1],"level":0},
     "diversity":"seeded, planet-weighted, crowded abilities weighted down"}
def generate(run, designs, topics, state, seed_extra="run"):
    seed=f"{run}:{seed_extra}"
    r=random.Random(int(hashlib.sha256(seed.encode()).hexdigest()[:16],16))
    # weighted lane: recorded data (trail scent proxy) + fewer drafts + energy runway
    made={}
    for w in state.get("warehouse",[]): made[w["planet"]]=made.get(w["planet"],0)+1
    lessons=state.get("climateLessons",[])
    bad={x.get("lane") for x in lessons if x.get("failed")}
    weights=[]
    for d in designs:
        w=1+len(topics.get(d["planet"],[]))*1.5+max(0,4-made.get(d["planet"],0))
        if d["designId"] in bad: w*=0.3  # learned, never banned forever
        weights.append(w)
    lane=r.choices(designs,weights=weights)[0] if designs else None
    planet=(lane or {}).get("planet","command"); base=BASE.get(planet,58)
    base+=min(10,len(topics.get(planet,[]))*2)
    rejected=[]; combo=None
    for attempt in range(16):
        ch=r.choices(CHARACTERS,weights=[2,6,4])[0]
        skin=r.choices(SKINS,weights=[2,3,2,7,2,1,1])[0]
        tone=r.choices(TONES,weights=[5,2,2,3,1,6,3])[0]
        temp=max(30,min(99,round(base+r.uniform(-12,12))))
        why=[]
        if planet in ("assay","proving") and temp>72: why.append("audit planet too hot")
        if tone=="Playful" and planet in ("assay","proving"): why.append("playful audit")
        if why: rejected.append({"attempt":attempt,"combo":f"{ch[0]}/{skin}/{tone}/{temp}","why":why}); continue
        combo=(ch,skin,tone,r.choice(VOICES),temp); break
    if not combo: combo=(CHARACTERS[1],"Construction","Careful","Natural",40)
    ch,skin,tone,voice,temp=combo
    recorded=[t.get("topic") or t.get("title") for t in topics.get(planet,[])][:8]
    public=[{"title":t.get("title"),"url":t.get("url")} for t in topics.get(planet,[]) if t.get("url")][:4]
    index={}
    for i,x in enumerate(recorded+[p["title"] or p["url"] for p in public]):
        for w in re.findall(r"[a-z0-9]{4,}",str(x).lower()): index.setdefault(w,[]).append(i)
    return {"chip":"OC Climate Chip (shrunk UTCC)","seed":seed,
      "seedHash":hashlib.sha256(seed.encode()).hexdigest()[:8],"reproducible":True,
      "auto":True,"mustPick":False,"character":{"name":ch[0],"level":ch[1]},
      "skin":skin,"tone":tone,"voice":voice,"temperature":temp,
      "task":"produce checked drafts","tools":TOOLS[skin],"planet":planet,
      "lane":(lane or {}).get("designId"),
      "physical":{"routing":"direct checked lane" if temp<=48 else "explorer lane with trail advice" if temp>=68 else "strongest eligible trail",
        "speed":0.85 if temp<=48 else 1.15 if temp>=68 else 1.0,
        "checkingPasses":3 if temp<=48 else 2,
        "job":{"station":planet+" specialty factory","lane":(lane or {}).get("designId"),
               "input":"recorded context, trails and energy","output":"checked draft or honest standby"}},
      "hands":{"right":{"hand":"Right Hand","job":"retrieve only",
          "order":["recorded OC/private library first","approved public data"],
          "recordedFound":recorded,"publicFound":public,
          "receipt":{"recorded":len(recorded),"public":len(public),
                     "honest":"only listed records retrieved" if recorded or public else "nothing retrieved; none invented"}},
        "left":{"hand":"Left Hand","job":"index and cue only","index":index,
          "cues":{"persona":f"{ch[0]} {ch[1]}, {skin}, {tone}",
                  "timing":"check first, move exact" if temp<=48 else "explore first, check before filing" if temp>=68 else "make, check, teach",
                  "trails":f"{len(topics.get(planet,[]))} recorded topics on {planet} trails",
                  "tools":TOOLS[skin]},
          "receipt":{"indexed":len(recorded)+len(public),"terms":len(index)}}},
      "mathAbility":math_ability(r,planet,state),"rejectedCombos":rejected,
      "gates":"recorded truth, independent checker, similarity, Echo audit, Iceman freeze, human rehearsal, rights, owner",
      "rule":"Climate influences. Gates decide. Gates never melt.",
      "lore":"Dec 15, 2026, Supreme Grand Architect: every tap a UTCC combination, nobody has to pick, randomized generative and it just produces."}
