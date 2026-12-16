"""Everything plays a physical part of the factory (owner, Dec 15 2026).
Every Purpose Ledger category maps to a station/action/input/output each run.
No physical job that run = standby with reason. Never fake motion."""
def receipts(state, designs, topics, made, planets):
    R=[]; run=state["runs"]
    def add(cat,name,station,action,inp,out,active,why=""):
        R.append({"run":run,"category":cat,"name":name,"station":station,"action":action,
                  "input":inp,"output":out if active else None,
                  "status":"active" if active else "standby","reason":why if not active else ""})
    made_by={}
    for m in made: made_by.setdefault(m["planet"],[]).append(m["sku"])
    for pid,r in planets.items():
        working=str(r.get("status","")).startswith("working")
        add("planet",pid,pid+" works","named job","recorded data",str(r.get("output",{}))[:120],working,str(r.get("blocked") or "no job this run"))
        add("mini-planet",pid,pid+" mini HQ/factory","local council+factory","planet data","mini state",working,"planet blocked/standby")
        add("natives",pid,pid+" locals desk","file topics","web-ingest",f"{len(topics.get(pid,[]))} topics",bool(topics.get(pid)),"no recorded data filed")
        add("heart",pid,pid+" Planet Heart","coordinate natives/drones","locals","plan",working,"planet standby")
        add("drones",pid,pid+" drone station","carry/scan/escort","packets","deliveries",pid in made_by,"no cargo this run")
        add("ships",pid,pid+" spaceport","cargo to Proving Ground","checked drafts",",".join(made_by.get(pid,[])),pid in made_by,"no draft shipped this run")
        for kind in ("data","goods","learning"):
            act = bool(topics.get(pid)) if kind=="data" else pid in made_by if kind=="goods" else bool(made)
            add("pipeline",f"{pid}-{kind}",f"{pid} {kind} pipeline","move "+kind,kind,kind+" delivered",act,"nothing to move this run")
        add("trail",pid,pid+" trail weather","scent/stone sensing","recorded work","trail advice (gates decide)",True)
        add("warehouse",pid,pid+" warehouse","store drafts","drafts",",".join(made_by.get(pid,[])),pid in made_by,"no new draft")
    agents=sorted({d.get("maker") for d in designs}|{d.get("checker") for d in designs})
    busy={m["maker"] for m in made}|{m["checker"] for m in made}
    for a in agents:
        if a: add("agent",a,a+" bench","make/check","design+schema","draft/check",a in busy,"not assigned this run")
    # Universal factory: many factories, not one central template.
    # 17 planet factories + mini factories above + one specialty factory per design lane.
    made_designs={m["design"]:m["sku"] for m in made}
    for d in designs:
        pid=d["planet"]; dis=bool(d.get("goodsDisabled"))
        add("specialty-factory",d["designId"],pid+" "+d["designId"]+" factory",
            "make "+d["name"]+" with its own schema","design schema+planet data",
            made_designs.get(d["designId"]), d["designId"] in made_designs,
            "physical/disabled lane" if dis else "lane not assigned this run; shared pipelines/trails/economy")
    add("tiny-brains","TBs","TB dock","uncovered-planet help","need","help",False,"none deployed in headless factory; phone tap deploys")
    add("treasury","Orbitals","treasury","energy commons quota","burn/renewal","runway",True)
    add("audit","Echo+Iceman","audit desk","pre/post audit, freeze","state+hashes","AUDIT.md",True)
    add("edge","edge","edge box/PWA","offline run","cached OC","offline state",False,"headless GitHub run; edge standby")
    add("factory","factory","factory coordinator (not a template)","wake planet/specialty factories, check receipts","schemas+data",",".join(m["sku"] for m in made),bool(made),"nothing made")
    add("shell","Architect Shell","command","owner direction","orders","direction",False,"owner not in this headless run; unaffected")
    return R
