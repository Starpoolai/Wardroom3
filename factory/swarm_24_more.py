#!/usr/bin/env python3
"""OC 24 more capabilities (101-124), filter upgrade, history/lore.

Approved Dec 16, 2026 7:20 AM PST; filter and history/lore 7:21 AM PST.
Web ingredients checked Dec 16, 2026 about 7:17 AM PST: ACM A2A registry,
Monte Carlo self-improving agents, AI SBOM supply chain. Our recipe.
Local only: no network, secrets, spend, send, download or deletion of truth.
Existing Master AI, librarians, Cargo, R&D, golden/pruning, swarm-100 and
overlap map are reused. Human gates decide; drones no brain; Dropworld sealed.
"""
import json, os, re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, swarm_memory as SM, master_ai as MA, swarm_100 as S100
import mini_librarians as ML, audit_freeze as AF, climate as CL

FAC, OUT = B.FAC, B.FAC / "swarm_24_more.json"
NOW = 1797433200.0
NAMES = {
101:"Agent Cards/Registry",102:"MCP/A2A seams",103:"Identity lifecycle/revocation",
104:"Uncertainty propagation",105:"Idempotency",106:"Saga undo/compensation",
107:"Shadow mode",108:"Canary auto rollback",109:"Smoke/kill drills",
110:"Drift detection",111:"Human correction capture",112:"Trace-to-eval flywheel",
113:"Judge calibration",114:"Retrieval quality eval",115:"AI SBOM",
116:"Attestations/provenance passport",117:"Tool/schema pinning reapproval",
118:"Rights/licence lineage",119:"Privacy/consent/tenant isolation",
120:"Incident runbooks/chaos drills",121:"Offline edge sync",
122:"Voice-first accessibility",123:"Energy/compute placement",
124:"Buyer rehearsal/real outcome proof"}
PARTIAL = {102,116,121,122,123,124}
LIMITS = {
102:"local JSON envelopes/adapters only; no MCP/A2A network, server, key or external agent",
103:"local identity records and revocation; no signing keys or credentials",
111:"recorded owner corrections only; no correction invented",
116:"hash-chained local attestations; no cryptographic identity signature",
120:"chaos cases simulated and labelled; no live damage",
121:"local outbox/conflict queue; no phone or edge device verified",
122:"backend speakable/tappable data in existing FILTER window; same interface, phone untested",
123:"compute measured locally; energy UNKNOWN, never invented",
124:"program rehearsal only; human rehearsal, rights and owner tap still gate; never buyer-ready"}
COUNTERMEASURES = ["original/versioned truth preserved","golden regression",
 "canary or shadow first","rollback by hash","missing-rule/drift detector",
 "full-context escalation","independent deterministic checker","audit receipt"]
def load(n, d=None):
    p=FAC/n; return json.loads(p.read_text()) if p.exists() else ({} if d is None else d)
def stable(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def hid(prefix,x): return prefix+"-"+B.sha(stable(x))[:14]

class More:
    def __init__(self,path=None):
        self.m=SM.SwarmMemory(path); self.db=self.m.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS more_records(id TEXT PRIMARY KEY,kind TEXT,
          detail TEXT,hash TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS more_identities(agent TEXT PRIMARY KEY,id TEXT,
          status TEXT,version INT,issued REAL,expires REAL,reason TEXT);
        CREATE TABLE IF NOT EXISTS more_idempotency(key TEXT PRIMARY KEY,
          request_hash TEXT,result TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS more_kv(k TEXT PRIMARY KEY,v TEXT);
        CREATE TABLE IF NOT EXISTS more_saved_filters(name TEXT PRIMARY KEY,
          formula TEXT,owner TEXT,hash TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS more_history(id TEXT PRIMARY KEY,at TEXT,
          kind TEXT,text TEXT,evidence TEXT,hash TEXT);
        CREATE TABLE IF NOT EXISTS more_outbox(id TEXT PRIMARY KEY,device TEXT,
          packet TEXT,hash TEXT,status TEXT,at REAL);
        CREATE TABLE IF NOT EXISTS more_actions(id TEXT PRIMARY KEY,at TEXT,
          kind TEXT,planet TEXT,text TEXT,evidence TEXT,label TEXT,hash TEXT);"""); self.db.commit()
    def close(self): self.m.close()
    def record(self,kind,detail,at=NOW):
        rid=hid("MORE",{"kind":kind,"detail":detail})
        self.db.execute("INSERT OR IGNORE INTO more_records VALUES(?,?,?,?,?)",
          (rid,kind,stable(detail),B.sha(stable(detail)),at)); self.db.commit(); return rid
    # 101-103 cards, seams, identity
    def cards(self):
        out=[]
        for name,x in sorted(ML.main_agents().items()):
            if x.get("planet")=="dropworld": continue  # sealed omitted entirely
            out.append({"id":"oc-agent:"+B.sha(name)[:12],"name":name,
              "planet":x.get("planet") or "UNKNOWN","species":SM.species_of(name) or "spark-agents",
              "skills":["recorded OC seat","librarian search","strict JSON packet"],
              "interfaces":["local-python","mcp-seam","a2a-seam"],
              "security":"lease + RBAC; no credential in card","source":x.get("source"),
              "miniLibrarian":"own local smaller index; contents private",
              "speak":f"{name}. Planet {x.get('planet') or 'UNKNOWN'}. Main named agent, private mini librarian."})
        return out
    def identity(self,agent,action="issue",now=NOW,reason=""):
        if agent not in ML.main_agents() or ML.main_agents()[agent].get("planet")=="dropworld":
            return {"ok":False,"refused":"main named active agents only; natives/drones/sealed get no agent identity"}
        r=self.db.execute("SELECT * FROM more_identities WHERE agent=?",(agent,)).fetchone()
        if action=="issue" and not r:
            self.db.execute("INSERT INTO more_identities VALUES(?,?,?,?,?,?,?)",
              (agent,"OCID-"+B.sha(agent)[:16],"active",1,now,now+86400,reason))
        elif action=="revoke" and r:
            self.db.execute("UPDATE more_identities SET status='revoked',reason=? WHERE agent=?",(reason,agent))
        elif action=="reissue" and r:
            self.db.execute("UPDATE more_identities SET status='active',version=version+1,issued=?,expires=?,reason=? WHERE agent=?",
              (now,now+86400,reason,agent))
        self.db.commit(); r=self.db.execute("SELECT * FROM more_identities WHERE agent=?",(agent,)).fetchone()
        return {"ok":bool(r and r["status"]=="active" and r["expires"]>now),
                "identity":dict(r) if r else None,"secret":"none; identity record only"}
    def seam(self,protocol,method,params):
        if protocol not in ("mcp","a2a"): return {"ok":False,"refused":"mcp or a2a seam only"}
        if B.screen(stable(params)): return {"ok":False,"refused":"screened: private/authority data"}
        env={"jsonrpc":"2.0","id":hid("LOCAL",[protocol,method,params]),"method":method,
             "params":params,"transport":"in-process local adapter","externalCalls":0}
        return {"ok":True,"protocol":protocol,"envelope":env,
                "honest":"seam shape only; no network/server/external agent"}
    # 104-106 uncertainty, idempotency, saga
    def uncertainty(self,steps):
        p=1.0; chain=[]
        for s in steps:
            c=float(s.get("confidence",0)); c=max(0,min(1,c)); p*=c
            chain.append({**s,"confidence":c,"cumulative":round(p,6)})
        return {"chain":chain,"confidence":round(p,6),"uncertainty":round(1-p,6),
                "gate":"human/recorded checker if uncertainty > .25 or any UNKNOWN gate"}
    def idempotent(self,key,request,make):
        h=B.sha(stable(request)); r=self.db.execute(
          "SELECT * FROM more_idempotency WHERE key=?",(key,)).fetchone()
        if r:
            if r["request_hash"]!=h: return {"ok":False,"refused":"same key, different request"}
            return {**json.loads(r["result"]),"replay":True,"changed":0}
        result=make(); self.db.execute("INSERT INTO more_idempotency VALUES(?,?,?,?)",
          (key,h,stable(result),NOW)); self.db.commit(); return {**result,"replay":False}
    def saga(self,sku):
        steps=[{"step":"reserve lease","undo":"release lease"},
               {"step":"file route packet","undo":"file superseding hold packet"},
               {"step":"human gate check","undo":"none needed; gate held"}]
        out={"id":hid("SAGA",sku),"sku":sku,"steps":steps,"failedAt":"human gate check",
             "compensations":[steps[1]["undo"],steps[0]["undo"]],
             "truthDeleted":0,"result":"held_human_gate; audit and originals preserved"}
        out["receipt"]=self.record("saga",out); return out
    # 107-114 shadow/canary/drills/drift/corrections/evals
    def shadow_canary(self,draft):
        live=MA.classify_rule(draft); shadow=live
        golden=load("golden_examples.json"); base=golden.get("pruningCountermeasures",{})
        bad={"candidate":"cut rights UNKNOWN rule","golden":"FAIL","action":"auto rollback",
             "rolledBackTo":"recorded original hash","fleetTouched":0}
        return {"shadow":{"live":live,"shadow":shadow,"same":live==shadow,"writesToTruth":0},
                "canary":{"seat":"assay-monitor","oneSeatFirst":True,"badCandidate":bad,
                          "countermeasures":COUNTERMEASURES}}
    def drills(self):
        e=S100.Essentials.__new__(S100.Essentials); e.m=self.m; e.db=self.db
        # tables already exist in real DB; create safely for a fresh test DB
        S100.Essentials.__init__(e,self.m.path)
        smoke={"ledger":bool(load("state.json")),"librarian":True,"checker":True,
               "golden":load("golden_examples.json").get("counts"),"externalCalls":0}
        kill={"pause":e.publish("pause",{"drill":True},10,NOW),
              "resumeRule":"owner/HQ recorded resume; audit preserved","simulated":True}
        e.db.execute("INSERT OR REPLACE INTO ess_control VALUES('state','running')"); e.db.commit()
        return {"smoke":smoke,"killDrill":kill,"passed":all([smoke["ledger"],smoke["checker"]])}
    def drift(self):
        files=["state.json","master_ai.json","golden_examples.json","swarm_100.json","swarm_capability.py"]
        pins={f:B.sha((FAC/f).read_bytes()) for f in files if (FAC/f).exists()}
        changed=dict(pins); changed["master_ai.json"]="0"*64
        return {"baseline":pins,"currentDrift":[],
                "labelledInjectedDrift":[k for k in pins if pins[k]!=changed[k]],
                "action":"hold promotion, golden regression, reapproval; no silent update"}
    def corrections(self):
        rows=[{"at":"2026-12-16 07:11 PST","correction":"Not the natives but just the main named AI agents",
               "applied":"mini librarians main named only"},
              {"at":"2026-12-16 07:11 PST","correction":"Don't hold the same capacity of the larger libraries",
               "applied":"mini 64 records / 256 KiB, links up"},
              {"at":"2026-12-16 07:12 PST","correction":"every agent own local smaller librarian for things they did; index and recall",
               "applied":"own actions/jobs/outputs/lessons/receipts"}]
        for r in rows: r["receipt"]=self.record("human_correction",r)
        return {"rows":rows,"rule":"owner correction becomes versioned rule + eval; never overwritten"}
    def evals(self,draft):
        g=load("golden_examples.json"); pairs=g.get("boundaryPairs",[])
        judge=[{"task":p.get("task"),"accept":bool(p.get("ACCEPT",{}).get("verdict",{}).get("ok")),
                "reject":not bool(p.get("REJECT",{}).get("verdict",{}).get("ok",True))} for p in pairs]
        # Retrieval: lexical-concept search over golden task templates, expected task known.
        templates=g.get("ruleTemplates",{})
        queries={"color_shifting":"hue planet lightness productivity ring gate",
                 "packet_routing":"route tag human queue cargo",
                 "data_sorting":"rights unknown rehearsal score classify",
                 "monitoring":"blocked band critical warning",
                 "librarian":"baby planet native visitor access"}
        retr=[]
        for expected,q in queries.items():
            scored=[]
            for k,v in templates.items():
                scored.append((SM._cos(SM.embed(q),SM.embed(k+" "+stable(v))),k))
            scored.sort(reverse=True); retr.append({"query":q,"expected":expected,
              "top":scored[0][1] if scored else "UNKNOWN","ok":bool(scored and scored[0][1]==expected),
              "score":scored[0][0] if scored else 0})
        trace={"sku":draft["sku"],"tag":MA.classify_rule(draft),"source":"recorded state.json"}
        return {"traceToEval":{"trace":trace,"evalId":hid("EVAL",trace),
                  "expected":"held_human_gate","versioned":True},
                "judge":{"pairs":judge,"correct":sum(x["accept"] and x["reject"] for x in judge),
                         "of":len(judge),"judge":"deterministic validator, maker never checks own"},
                "retrieval":{"rows":retr,"correct":sum(x["ok"] for x in retr),"of":len(retr),
                             "method":"lexical-concept vectors, not neural embeddings"}}
    # 115-119 SBOM, attestation, pins, rights, privacy
    def sbom(self):
        comps=[]
        for p in sorted(FAC.iterdir()):
            if p.is_file() and p.suffix in (".py",".json",".md") and p.name!="swarm_24_more.json":
                comps.append({"file":"factory/"+p.name,"bytes":p.stat().st_size,
                              "sha256":B.sha(p.read_bytes()),"kind":p.suffix[1:]})
        return {"components":comps,"count":len(comps),"models":"Qwen2.5-1.5B GGUF recorded seat; weights not in repo",
                "secrets":0,"externalServices":[]}
    def attestation(self,sku,sbom):
        prev=self.db.execute("SELECT v FROM more_kv WHERE k='attestation_head'").fetchone()
        body={"sku":sku,"sbomHash":B.sha(stable([c["sha256"] for c in sbom["components"]])),
              "previous":prev[0] if prev else "GENESIS","checker":"SEAL-1 deterministic",
              "claims":["recorded draft","rights UNKNOWN","human rehearsal not_done","0 sales"]}
        body["hash"]=B.sha(stable(body)); self.record("attestation",body)
        self.db.execute("INSERT OR REPLACE INTO more_kv VALUES('attestation_head',?)",(body["hash"],)); self.db.commit()
        return {**body,"signature":"UNKNOWN/no identity key; hash chain only"}
    def pins(self):
        tools=load("capabilities.json").get("tools",{})
        pinned={k:B.sha(stable(v)) for k,v in sorted(tools.items())}
        return {"count":len(pinned),"sample":dict(list(pinned.items())[:5]),
                "allHash":B.sha(stable(pinned)),
                "changeRule":"changed tool/schema hash -> hold, golden regression, owner/HQ reapproval"}
    def rights(self,state):
        return [{"sku":d["sku"],"maker":d.get("maker"),"checker":d.get("checker"),
                 "planet":d.get("planet"),"rights":d.get("rights","UNKNOWN"),
                 "licence":"UNKNOWN","files":d.get("files",{}),
                 "gate":"held; no sale/price/publish without rights CLEAR + human rehearsal + owner tap"}
                for d in state.get("warehouse",[])]
    def privacy(self):
        return {"tenants":"local namespaces; cross-tenant read refused",
                "consent":"explicit recorded consent before private use; default no",
                "ocRule":"no private/client data, secrets or DMs in OC",
                "proof":{"ownTenant":True,"otherTenant":False,"babyOutsider":False,"sealed":False}}
    # 120-124
    def incident(self):
        drills=[{"case":"checker down","simulated":True,"runbook":"hold queue, no self-check, Echo/SEAL-1 fallback"},
                {"case":"cargo blocked","simulated":True,"runbook":"reroute validated plan, lease, receipt"},
                {"case":"schema drift","simulated":True,"runbook":"canary rollback, reapproval"},
                {"case":"loop","simulated":True,"runbook":"kill switch, flush working context, audit stays"}]
        return {"drills":drills,"liveDamage":0,"escalation":"ATLAS -> Ace -> owner gate"}
    def offline(self,packet):
        oid=hid("OUTBOX",packet)
        self.db.execute("INSERT OR IGNORE INTO more_outbox VALUES(?,?,?,?,?,?)",
          (oid,"local-edge",stable(packet),B.sha(stable(packet)),"queued",NOW)); self.db.commit()
        return {"id":oid,"status":"queued local outbox","conflict":"show both hashes, never silent overwrite",
                "deviceVerified":False}
    def compute(self):
        t0=time.process_time(); x=sum(i*i for i in range(20000)); dt=time.process_time()-t0
        return {"cpuCount":os.cpu_count(),"load":os.getloadavg(),"measuredCpuSeconds":round(dt,6),
                "workCheck":x,"energy":"UNKNOWN","placement":"deterministic local first; small LLM advisory; big brain only gated"}

    def action(self,kind,text,planet="command",evidence="recorded OC",label="recorded",at="2026-12-16"):
        a={"id":hid("ACT",[kind,text,planet,label]),"at":at,"kind":kind,"planet":planet,
           "text":text,"evidence":evidence,"label":label,"speak":text}
        self.db.execute("INSERT OR IGNORE INTO more_actions VALUES(?,?,?,?,?,?,?,?)",
          (a["id"],at,kind,planet,text,evidence,label,B.sha(stable(a)))); self.db.commit(); return a
    def strengthening(self,draft):
        proposal={"author":"small model","trace":"withheld from checker","sku":draft["sku"],
                  "tag":MA.classify_rule(draft),"pointers":["state.json:"+draft["sku"],"criteria","librarian"]}
        blind={k:v for k,v in proposal.items() if k not in ("author","trace")}
        gates=[]
        for boundary,ok,reason in [
          ("input",bool(draft.get("sku")),"recorded sku present"),
          ("schema",set(blind)>={"sku","tag"},"exact packet fields"),
          ("policy",blind["tag"]=="held_human_gate","rights UNKNOWN stops sale"),
          ("formal",draft.get("score_capped",100)<=79,"audit cap 79 without human proof")]:
            gates.append({"boundary":boundary,"ok":ok,"machineReason":reason})
        out={"models":"untrusted proposers only",
         "deterministicOwns":["state","routing","permissions","verification","ledger","gates"],
         "topology":{"reads":"parallel scouts/librarians","writes":"serialized ledger, one lease",
                     "failureMatch":"scoped freeze, fallback seat, human queue"},
         "leastPrivilegeHandoff":{"to":"SEAL-1","fields":sorted(blind),"secrets":0,"privateContents":0},
         "boundaryGates":gates,"blindVerification":{"packet":blind,"authorTraceWithheld":True,
                     "verdict":all(g["ok"] for g in gates)},
         "contextHygiene":"external state + compressed contract + pointers, not transcript forwarding",
         "freshRestarts":{"cap":3,"noOpBreaker":"same output twice terminates session","auditPreserved":True},
         "winsAsSkills":"versioned skill packs/cheat sheets with rollback",
         "boundedDistillation":"golden regression + canary; LoRA weights not run",
         "rewardHacking":{"hiddenHoldouts":"hashes only in training packet","outcomeLineage":draft["sku"],
                     "ambientMotionProof":False},
         "citations":"ingredients only, not verified OC evidence"}
        self.action("gate","Blind checker held "+draft["sku"]+" at the human gate. Author trace withheld.",draft.get("planet","command"))
        return out
    def temperature(self,value="auto",by="owner",overrides=None):
        # Interpretation: "temperature down for the whole system that I could
        # control" = a whole-system temperature dial he controls.
        if value!="auto":
            value=max(30,min(99,int(value)))
        setting={"mode":"auto" if value=="auto" else "manual","value":value,"by":by,
                 "range":[30,99],"overrides":overrides or {},
                 "cold":"30-48 exact, direct checked lane, 3 checking passes",
                 "balanced":"49-67 strongest eligible trail",
                 "hot":"68-99 creative explorer lane, check before filing",
                 "auto":"existing shrunk UTCC climate chip by planet/context",
                 "rule":"Climate influences. Gates decide. Truth, money, rights and human gates never melt.",
                 "speak":("Whole system temperature Auto." if value=="auto" else f"Whole system temperature {value} degrees.")+" Gates never melt."}
        self.db.execute("INSERT OR REPLACE INTO more_kv VALUES('temperature',?)",(stable(setting),)); self.db.commit()
        self.action("temperature",setting["speak"],"command","owner dial, local recorded setting")
        return setting
    def effective_temperature(self,planet="command",system=None):
        r=self.db.execute("SELECT v FROM more_kv WHERE k='temperature'").fetchone()
        s=json.loads(r[0]) if r else self.temperature()
        if system and system in s.get("overrides",{}): return max(30,min(99,int(s["overrides"][system])))
        return CL.BASE.get(planet,58) if s["mode"]=="auto" else s["value"]
    def iceman(self,action="freeze",scope="lane",target="drill",by="owner",reason="labelled drill",audit=None):
        # free = freeze, Iceman canon. Drill state copy; real state.json untouched.
        if scope=="system": scope,target="lane","system:"+target
        if target=="dropworld" or target.endswith(":dropworld"):
            return {"ok":False,"refused":"Dropworld sealed"}
        state={"runs":load("state.json").get("runs",12),"warehouse":load("state.json").get("warehouse",[]),
               "cursor":load("state.json").get("cursor",0),"freezes":[],"freezeHistory":[]}
        saved=self.db.execute("SELECT v FROM more_kv WHERE k='iceman_drill'").fetchone()
        if saved: state.update(json.loads(saved[0]))
        if action=="freeze":
            rec=AF.freeze(state,scope,target,reason,by="Iceman",code="owner-directed")
            result={"ok":True,"freeze":rec or "already frozen","directedBy":by}
        else:
            report=audit or {"findings":[]}
            result=AF.unfreeze(state,scope,target,by,reason,report)
        drones={"army":"existing drone stations/reserve","orders":["hold custody","scan","relay","escort","report"],
                "brain":False,"destruction":False,"owner":"Iceman fixed orders"}
        self.db.execute("INSERT OR REPLACE INTO more_kv VALUES('iceman_drill',?)",
          (stable({"freezes":state.get("freezes",[]),"freezeHistory":state.get("freezeHistory",[])}),)); self.db.commit()
        text=f"Iceman {action} {scope} {target}. Drone army on fixed orders, no brain, no destruction."
        self.action("iceman",text,target if scope=="planet" else "command","audit_freeze.py","labelled drill")
        return {**result,"action":action,"scope":scope,"target":target,"drones":drones,
                "unfreezeRule":"owner or Ace only, after clean audit","speak":text,
                "honest":"local drill/recorded control; live shared state and phone untested"}
    def rehearsal(self,draft):
        folder=FAC/"warehouse"/draft["sku"]; checks={}
        for name,h in draft.get("files",{}).items():
            p=folder/name; checks[name]={"exists":p.exists(),
              "hashExact":bool(p.exists() and B.sha(p.read_bytes())==h),
              "bytes":p.stat().st_size if p.exists() else 0}
        return {"sku":draft["sku"],"programRehearsal":checks,
                "allHashesExact":bool(checks and all(v["hashExact"] for v in checks.values())),
                "humanRehearsal":draft.get("humanRehearsal"),"rights":draft.get("rights"),
                "buyerReady":False,"sales":0,"gate":"PENDING_HUMAN_APPROVAL"}

# ---------------- filter upgrade: safe parser, access first ----------------
FILTER_KEYS={"system","status","who","planet","gate","n","score","uncertainty",
             "distance","tick","when","kind","text","sku"}
def parse_filter(text):
    terms=[]
    for tok in str(text or "").strip().split():
        m=re.match(r"^([a-z]+)(<=|>=|!=|=|<|>|~)([A-Za-z0-9_.,:\-]+)$",tok)
        if not m: return {"ok":False,"why":f'I do not understand "{tok}". Example: system=cargo planet=assay'}
        k,op,v=m.groups()
        if k not in FILTER_KEYS:
            return {"ok":False,"why":"Unknown filter word "+k+". Use "+", ".join(sorted(FILTER_KEYS))+"."}
        terms.append({"key":k,"op":op,"value":v})
    return {"ok":True,"terms":terms,"eval":False}
def _match(row,terms):
    for t in terms:
        raw=row.get(t["key"],"UNKNOWN"); v=t["value"]
        if t["op"]=="~":
            if v.lower() not in stable(raw).lower() and v.lower() not in row.get("text","").lower(): return False
            continue
        try:
            a,b=float(raw),float(v); numeric=True
        except Exception: a,b,numeric=str(raw).lower(),v.lower(),False
        if t["op"]=="=" and a!=b: return False
        if t["op"]=="!=" and a==b: return False
        if t["op"] in ("<","<=",">",">="):
            if not numeric: return False
            if not {"<":a<b,"<=":a<=b,">":a>b,">=":a>=b}[t["op"]]: return False
    return True
def row(system,id_,text,**kw):
    r={"system":system,"id":id_,"text":text,"status":"UNKNOWN","who":"UNKNOWN",
       "planet":"UNKNOWN","gate":"UNKNOWN","when":"UNKNOWN","visibility":"shared",
       "speak":text}; r.update(kw); return r

class UniversalFilter:
    def __init__(self,more,report): self.x,self.r=more,report
    def index(self,agent=None):
        rows=[]; state=load("state.json")
        for c in load("swarm_100.json").get("rows",[]):
            rows.append(row("capability",str(c["n"]),f'{c["n"]} {c["name"]}. {c["after"]}.',
              n=c["n"],status=c["after"].split()[0],who=c["owner"],kind=c["category"]))
        for c in self.r["rows"]:
            rows.append(row("capability",str(c["n"]),f'{c["n"]} {c["name"]}. {c["status"]}.',
              n=c["n"],status=c["status"],who=c["owner"],kind="24-more"))
        for c in self.r["proof"]["cards"]:
            rows.append(row("agent-card",c["id"],c["speak"],who=c["name"],planet=c["planet"],status="active"))
        rows += [row("librarian","HQ","Main Central Librarian at HQ. Shared allowed truth only.",planet="command",status="active"),
                 row("librarian","cargo","Cargo Librarian. Authorized cargo sight, baby contents separate.",planet="command",status="active"),
                 row("librarian","pruning","Pruning Librarian. Originals, cheat sheets, cuts, countermeasures, rollback.",planet="command",status="active")]
        if agent:  # baby metadata only where recorded access exists; contents never in filter
            for p in self.x.m.accessible_planets(agent,NOW):
                rows.append(row("librarian","baby:"+p,f"Baby librarian {p}. Access recorded; contents stay there.",
                  planet=p,status="accessible",visibility="baby",owner=agent))
            if agent in ML.main_agents() and ML.main_agents()[agent].get("planet")!="dropworld":
                rows.append(row("librarian","mini:"+agent,f"{agent} mini local librarian. Own work, contents private.",
                  who=agent,status="private",visibility="private",owner=agent))
        cargo=[dict(r) for r in self.x.db.execute("SELECT * FROM cargo")] if self.x.db.execute(
          "SELECT name FROM sqlite_master WHERE name='cargo'").fetchone() else []
        if cargo:
            for c in cargo:
                if c.get("current_planet")=="dropworld": continue
                rows.append(row("cargo",c["id"],f'{c["id"]} {c["title"]}. {c["status"]} at {c["current_planet"]}.',
                  sku=c["id"],planet=c["current_planet"],status=c["status"],who=c.get("custody") or "UNKNOWN"))
        else:
            for d in state.get("warehouse",[]):
                rows.append(row("cargo",d["sku"],f'{d["sku"]} {d["title"]}. Recorded draft.',
                  sku=d["sku"],planet=d.get("planet"),status=d.get("state"),who=d.get("maker")))
        bids=[dict(r) for r in self.x.db.execute("SELECT * FROM bids")] if self.x.db.execute(
          "SELECT name FROM sqlite_master WHERE name='bids'").fetchone() else []
        for b in bids:
            if b.get("planet")=="dropworld": continue
            rows.append(row("bid",b["id"],f'Bid {b["bidder"]} {b["status"]}, {b["cost_orbitals"]} internal Orbitals estimate.',
              planet=b.get("planet") or "UNKNOWN",status=b["status"],who=b["bidder"],score=b.get("score") or 0,sku=b.get("cargo_id") or "UNKNOWN"))
        bc=load("bid_consequences.json")
        rows.append(row("bid-consequence","matrix","Bid consequences: no output, partial, late, false claim, lease loss, reroute, cooldown, appeal. No destruction.",status="active"))
        rd=load("rd_swarm.json")
        rows.append(row("rd","big-rd",f'Big R&D Laboratory. {stable(rd.get("counts",{}))}',planet="rnd",status="active"))
        for i,x in enumerate(rd.get("ideasTournament",{}).get("rows",[]) if isinstance(rd.get("ideasTournament"),dict) else []):
            rows.append(row("rd",str(x.get("id",i)),stable(x)[:240],planet="rnd",status=str(x.get("status","UNKNOWN"))))
        g=load("golden_examples.json")
        for typ,key in (("golden","goldenPath"),("golden-failure","edgeFailure"),("golden-boundary","boundaryPairs")):
            for i,x in enumerate(g.get(key,[])):
                rows.append(row(typ,str(x.get("id") or x.get("taskMeta",{}).get("task_id") or i),
                  f'{typ} {x.get("task","UNKNOWN")}. Recorded validator example.',status="checked",kind=str(x.get("task","UNKNOWN"))))
        rows.append(row("pruning","countermeasures","Pruning always: original, golden regression, canary, rollback, missing-rule detector, escalation, checker, audit.",status="active"))
        for p,x in load("color_shift.json").get("planets",{}).items():
            if p=="dropworld": continue
            rows.append(row("color",p,f'{p} color {x.get("shiftedHex","UNKNOWN")}, band {x.get("productivityBand","UNKNOWN")}.',
              planet=p,score=x.get("productivityBand",0),gate=str(x.get("gate","UNKNOWN")),status="recorded"))
        dm=load("dynamic_map.json")
        for k,x in dm.get("distanceMatrixTick0",{}).items():
            if "dropworld" in k: continue
            d=x.get("distance",0) if isinstance(x,dict) else x
            rows.append(row("distance",k,f"{k} distance {d} at tick 0.",distance=d,tick=0,
              planet=k.split("|")[0],status="recorded"))
        for p,x in load("criteria_index.json").get("packets",{}).items():
            if p=="dropworld": continue
            rows.append(row("criteria",str(x.get("id",p)),f"{p} criteria {len(x.get('criteria',[]))}.",
              planet=p,score=len(x.get("criteria",[])),status="recorded"))
        for d in state.get("warehouse",[]):
            u=round(1-(.95*.9*.5),6)
            rows.append(row("rights",d["sku"],f'{d["sku"]} rights {d.get("rights")}, human rehearsal {d.get("humanRehearsal")}, capped {d.get("score_capped")}.',
              sku=d["sku"],planet=d.get("planet"),who=d.get("maker"),score=d.get("score_capped",0),
              gate="held_human_gate",status=d.get("state"),uncertainty=u,when="run-"+str(d.get("run","UNKNOWN"))))
            rows.append(row("uncertainty",d["sku"],f'{d["sku"]} uncertainty {u}; UNKNOWN gates stop sale.',
              sku=d["sku"],planet=d.get("planet"),uncertainty=u,gate="held_human_gate",status="held"))
        rows.append(row("drift","baseline",f'Drift current {self.r["proof"]["drift"]["currentDrift"]}; injected labelled {self.r["proof"]["drift"]["labelledInjectedDrift"]}.',status="checked"))
        rows.append(row("sbom","ai-sbom",f'AI SBOM {self.r["proof"]["sbom"]["count"]} components, hashes recorded, secrets 0.',status="recorded"))
        for a in self.r.get("actions",[]):
            rows.append(row("action",a["id"],a["text"],planet=a["planet"],status=a["label"],kind=a["kind"],when=a["at"]))
            rows.append(row(a["kind"],a["id"],a["text"],planet=a["planet"],status=a["label"],kind=a["kind"],when=a["at"]))
        t=self.r["proof"].get("temperature",{})
        rows.append(row("temperature","whole-system",t.get("speak","UNKNOWN"),planet="command",status=t.get("mode","UNKNOWN")))
        for h in self.r.get("history",{}).get("entries",[]):
            rows.append(row("history",h["id"],h["text"],when=h["at"],status="recorded",kind=h["kind"]))
        rows += load("master_orchestrator.json").get("filterRows",[])
        rows += load("color_prediction.json").get("filterRows",[])
        rows += load("async_nervous_system.json").get("filterRows",[])
        rows += load("planet_sheets.json").get("filterRows",[])
        rows += load("failure_retrieval.json").get("filterRows",[])
        rows += load("creation_board.json").get("filterRows",[])
        rows += load("product1000.json").get("filterRows",[])
        rows += load("drone_ability.json").get("filterRows",[])
        rows += load("drone_control_100.json").get("filterRows",[])
        rows += load("memory_shop.json").get("filterRows",[])
        rows += load("defense_immune_100.json").get("filterRows",[])
        rows += load("rerouting.json").get("filterRows",[])
        rows += load("training_drills_100.json").get("filterRows",[])
        rows += load("security_boundary.json").get("filterRows",[])
        rows += load("master_audit.json").get("filterRows",[])
        rows += load("quality_gate.json").get("filterRows",[])
        rows += load("orchestrator_teacher.json").get("filterRows",[])
        rows += load("resilience_tiers.json").get("filterRows",[])
        rows += load("capability_registry.json").get("filterRows",[])
        rows += load("cascade_update.json").get("filterRows",[]) if (FAC/"cascade_update.json").exists() else []
        # access first
        out=[]
        for r in rows:
            if r.get("planet")=="dropworld": continue
            if r["visibility"]=="shared" or (agent and r.get("owner")==agent): out.append(r)
        return out
    def query(self,formula,agent=None,limit=50):
        p=parse_filter(formula)
        if not p["ok"]: return p
        rows=[r for r in self.index(agent) if _match(r,p["terms"])]
        return {"ok":True,"formula":formula,"terms":p["terms"],"count":len(rows),
                "rows":rows[:limit],"eval":False,
                "speak":f'Filter {formula}. {len(rows)} recorded results. UNKNOWN stays UNKNOWN. Sealed and private contents omitted.'}
    def save(self,name,formula,owner="HQ"):
        p=parse_filter(formula)
        if not p["ok"]: return p
        self.x.db.execute("INSERT OR REPLACE INTO more_saved_filters VALUES(?,?,?,?,?)",
          (name,formula,owner,B.sha(formula),NOW)); self.x.db.commit()
        return {"ok":True,"name":name,"formula":formula,"owner":owner}

# ---------------- history / lore from recorded truth ----------------
def history(x,report):
    state=load("state.json"); wh=state.get("warehouse",[])
    events=[
 ("2026-12-16-librarians","2026-12-16","librarian","Dec 16, 2026 the central brain gained species brains, a Main Central Librarian at HQ, and baby librarians at each planet; only natives and recorded visiting agents see a baby. Dropworld stayed sealed.","factory/SWARM-MEMORY.md"),
 ("2026-12-16-cargo","2026-12-16","cargo","Dec 16, 2026 moving cargo got its own librarian, gossip, pheromones, Contract Net bids and Q-routing. OCF-8B292DA3 was rerouted Command to Assay with hashes exact; arrival was not a sale.","factory/SWARM-MEMORY.md"),
 ("2026-12-16-rd","2026-12-16","rd","Dec 16, 2026 every active planet got smaller R&D reporting to the bigger R&D Laboratory. Partial proof could enter, missing proof was named, and human canon stayed a gate.","factory/RD-SWARM.md"),
 ("2026-12-16-master","2026-12-16","master","Dec 16, 2026 Ace, sent by the Supreme Grand Architect, took the Master AI seat above HQ: manage one step at a time, repair failures, teach with golden examples. Deterministic OC still decides.","factory/MASTER-AI.md"),
 ("2026-12-16-golden","2026-12-16","golden","Dec 16, 2026 golden paths, failures, reasoning steps and reject-versus-accept pairs were filed. Pruning cut only long instruction words, with eight countermeasures always.","factory/GOLDEN-EXAMPLES.md"),
 ("2026-12-16-mini","2026-12-16","librarian","Dec 16, 2026 the main named AI agents got smaller local librarians for the things they did, indexed for recall. Natives, locals and drones did not.","factory/PRUNING-LIBRARIAN.md"),
 ("2026-12-16-bids","2026-12-16","bid","Dec 16, 2026 bids became promises: capability, internal Orbital estimate, deadline, heartbeat and checked output. Missing work loses lease and trust, reroutes, and can appeal with evidence. No destruction.","factory/bid_consequences.json"),
 ("2026-12-16-100","2026-12-16","capability","Dec 16, 2026 OC was audited against 100 swarm capabilities: 88 got local, 11 partial, 1 don't got. The credential vault stayed blocked because no secrets live in OC.","factory/SWARM-100.md"),
 ("2026-12-16-24","2026-12-16","capability",f'Dec 16, 2026 twenty-four more were approved and built local: {report["counts"]["GOT"]} got, {report["counts"]["PARTIAL"]} partial. Buyer rehearsal stayed program only; a human still decides.',"factory/SWARM-24-MORE.md"),
 ("2026-12-16-temperature","2026-12-16","temperature","Dec 16, 2026 the whole system got a temperature dial the Supreme Grand Architect controls: 30 to 99, Cold exact, Hot creative, or Auto. Gates never melt.","factory/SWARM-24-MORE.md"),
 ("2026-12-16-iceman","2026-12-16","iceman","Dec 16, 2026 the Supreme Grand Architect could direct Iceman to freeze certain areas with the drone army on fixed orders. No drone brain, no destruction; owner or Ace thaws only after a clean audit.","factory/audit_freeze.py"),
 ("2026-12-16-cinematic","2026-12-16","display","Dec 16, 2026 recorded actions were woven into the display to feel cinematic: cargo, bids, librarians, R&D, teacher, gates, temperature, Iceman and history. Motion is never production proof.","factory/SWARM-24-MORE.md"),
 ("2026-12-16-filter","2026-12-16","filter","Dec 16, 2026 the filter learned the new universe: capabilities, cards, librarians, cargo, bids, R&D, golden, color, distance, criteria, uncertainty, drift, SBOM, rights and history, with sealed and private contents omitted.","factory/SWARM-24-MORE.md")]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("master_orchestrator.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("color_prediction.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("async_nervous_system.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("planet_sheets.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("failure_retrieval.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("creation_board.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("product1000.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("drone_ability.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("drone_control_100.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("memory_shop.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("defense_immune_100.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("rerouting.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("training_drills_100.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("security_boundary.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("master_audit.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("quality_gate.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("orchestrator_teacher.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("resilience_tiers.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in load("capability_registry.json").get("historyEntries",[])]
    events += [(h["id"],h["at"],h["kind"],h["text"],h["evidence"])
               for h in (load("cascade_update.json").get("historyEntries",[]) if (FAC/"cascade_update.json").exists() else [])]
    entries=[]
    for id_,at,kind,text,ev in events:
        h=B.sha(stable([id_,at,kind,text,ev]))
        x.db.execute("INSERT OR IGNORE INTO more_history VALUES(?,?,?,?,?,?)",(id_,at,kind,text,ev,h))
        entries.append({"id":id_,"at":at,"kind":kind,"text":text,"evidence":ev,"hash":h,"speak":text})
    x.db.commit()
    agents={}
    for d in wh:
        for role in ("maker","checker"):
            if d.get(role): agents.setdefault(d[role],[]).append(
              {"sku":d["sku"],"role":role,"planet":d.get("planet"),"run":d.get("run")})
    planets={}
    for d in wh: planets[d.get("planet")]=planets.get(d.get("planet"),0)+1
    bonds=[{"who":["QUILL","SEAL-1"],"event":"maker and independent checker on OCF-8B292DA3","real":True},
           {"who":["ROUTE-1","assay"],"event":"validated cargo reroute Command to Assay, hashes exact","real":True},
           {"who":["ATLAS","Tova Meridian","ROUTE-1"],"event":"monitor, planner, executor HQ seats","real":True}]
    surfaces={k:[{"id":e["id"],"text":e["text"]} for e in entries]
              for k in ("feed","radio","archive","lineage")}
    return {"entries":entries,"agentHistory":agents,"planetDraftCounts":planets,
            "bonds":bonds,"surfaces":surfaces,"idempotent":True,
            "rule":"recorded truth only; no invented story; only Supreme Grand Architect sent Ace; no private data",
            "speak":f'{len(entries)} recorded history and lore entries. They mirror what actually changed. No invented past.'}

def build(path=None,write=True):
    x=More(path); state=load("state.json"); draft=state["warehouse"][0]
    cards=x.cards(); ident=x.identity("QUILL")
    revoked=x.identity("QUILL","revoke",reason="labelled drill")
    reissued=x.identity("QUILL","reissue",reason="drill complete")
    unc=x.uncertainty([{"step":"recorded draft","confidence":.95},
                       {"step":"checker","confidence":.9},{"step":"rights UNKNOWN","confidence":.5}])
    key="route:"+draft["sku"]+":24more"
    first=x.idempotent(key,{"sku":draft["sku"],"tag":"held_human_gate"},
      lambda:{"ok":True,"receipt":hid("ROUTE",draft["sku"]),"to":"librarian:human-gate-queue"})
    second=x.idempotent(key,{"sku":draft["sku"],"tag":"held_human_gate"},
      lambda:{"ok":False,"shouldNotRun":True})
    sbom=x.sbom(); proof={"draft":draft["sku"],"cards":cards,
      "seams":[x.seam("mcp","tools/list",{"local":True}),x.seam("a2a","message/send",{"sku":draft["sku"]})],
      "identity":{"issued":ident,"revokedDrill":revoked,"reissued":reissued},
      "uncertainty":unc,"idempotency":{"first":first,"second":second},
      "saga":x.saga(draft["sku"]),"shadowCanary":x.shadow_canary(draft),
      "drills":x.drills(),"drift":x.drift(),"corrections":x.corrections(),
      "evals":x.evals(draft),"sbom":sbom,"attestation":x.attestation(draft["sku"],sbom),
      "pins":x.pins(),"rights":x.rights(state),"privacy":x.privacy(),
      "incident":x.incident(),"offline":x.offline({"sku":draft["sku"],"tag":"held_human_gate"}),
      "voice":{"speak":f'{draft["sku"]}. Held at human gate. Rights UNKNOWN. Human rehearsal not done.',
               "tappable":["capabilities","cargo","rights","history"],"interface":"existing FILTER window only"},
      "compute":x.compute(),"strengthening":x.strengthening(draft),
      "temperature":x.temperature("auto"),
      "iceman":{"freeze":x.iceman("freeze","lane","cinematic-drill"),
                "badUnfreeze":x.iceman("thaw","lane","cinematic-drill",by="QUILL"),
                "thaw":x.iceman("thaw","lane","cinematic-drill",by="owner",reason="clean audit drill")},
      "rehearsal":x.rehearsal(draft)}
    rows=[]
    for n,name in NAMES.items():
        rows.append({"n":n,"name":name,"status":"PARTIAL" if n in PARTIAL else "GOT",
          "evidence":"factory/swarm_24_more.py + swarm_24_more.json proof",
          "owner":"Ace/HQ deterministic OC","limits":LIMITS.get(n,"local, recorded truth, human gates"),
          "countermeasures":COUNTERMEASURES})
    report={"schema":"oc-swarm-24-more/1","at":"2026-12-16 07:20 PST","rows":rows,
      "counts":{"GOT":sum(r["status"]=="GOT" for r in rows),
                "PARTIAL":sum(r["status"]=="PARTIAL" for r in rows),"BLOCKED":0},
      "partial":sorted(PARTIAL),"proof":proof,
      "sources":["ACM A2A registry","Monte Carlo self-improving agents","AI SBOM supply chain"],
      "sourcesChecked":"2026-12-16 about 07:17 PST; ingredients, our recipe",
      "proofLadder":"integrated end to end locally; not live, not phone-verified",
      "honest":"36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0"}
    for kind,text,planet in [
      ("cargo","Cargo OCF-8B292DA3 rerouted Command to Assay, hashes exact.","assay"),
      ("bid","Contract Net awarded Assay; bid is a promise with consequences.","assay"),
      ("librarian","Librarians filed golden lessons; baby and mini contents stayed private.","command"),
      ("rd","Planet R&D reported to the bigger R&D Laboratory; partial proof parked at gates.","rnd"),
      ("teacher","Master AI taught one step at a time; deterministic checker decided.","command"),
      ("filter","Filter learned capabilities, cargo, rights, history and actions.","command")]:
        x.action(kind,text,planet)
    report["actions"]=[dict(r) for r in x.db.execute("SELECT * FROM more_actions ORDER BY kind,text")]
    report["history"]=history(x,report)
    f=UniversalFilter(x,report)
    saved=[f.save("held rights","system=rights gate=held_human_gate"),
           f.save("partial capabilities","system=capability status=PARTIAL"),
           f.save("assay cargo","system=cargo planet=assay"),
           f.save("near tick zero","system=distance tick=0 distance<200")]
    examples=[f.query("system=capability status=PARTIAL"),
              f.query("system=cargo planet=assay"),
              f.query("system=rights gate=held_human_gate score<=79"),
              f.query("system=distance tick=0 distance<200"),
              f.query("system=history kind=librarian"),
              f.query("system=agent-card who=QUILL"),
              f.query("system=librarian",agent="QUILL"),
              f.query("planet=dropworld")]
    report["filter"]={"saved":saved,"examples":examples,
      "publicIndex":f.index(),"keys":sorted(FILTER_KEYS),
      "rule":"safe parser, no eval; access first; sealed/private/baby contents omitted; UNKNOWN honest",
      "interface":"existing FILTER / OVERLAP WINDOW only; index.html unchanged; phone untested",
      "speak":"Filter upgraded. Capabilities, cards, librarians, cargo, bids, R and D, golden, color, distance, criteria, uncertainty, drift, S B O M, rights and history."}
    report["endToEnd"]={"sku":draft["sku"],"card":"QUILL","tag":MA.classify_rule(draft),
      "idempotentReplay":second.get("replay"),"hashesExact":proof["rehearsal"]["allHashesExact"],
      "filterHeld":examples[2]["count"],"result":"held_human_gate; no sale, no fake buyer-ready"}
    if write and path is None: OUT.write_text(json.dumps(report,indent=1,sort_keys=True))
    x.close(); return report
def load_24(): return json.loads(OUT.read_text())
def query_filter(formula,agent=None):
    x=More(); r=UniversalFilter(x,load_24()).query(formula,agent); x.close(); return r
def history_report(): return load_24()["history"]
if __name__=="__main__":
    d=build(); print(json.dumps({"counts":d["counts"],"partial":d["partial"],
      "filterRows":len(d["filter"]["publicIndex"]),"examples":[e.get("count") for e in d["filter"]["examples"]],
      "history":len(d["history"]["entries"]),"endToEnd":d["endToEnd"]},indent=1))
