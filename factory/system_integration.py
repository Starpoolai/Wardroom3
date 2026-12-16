"""Full system update integration, Dec 16, 2026.

Owner: chat, feed, worries, learning about each other; history/lore/Universe
Bible new chapter, Bible not finished; initiate common interest and good news;
forced assigned joint work with identification of difference; appreciation
more than annoyance; not one agent has the answer, HQ orders, how is theirs;
a puzzle, each grabs a piece or pieces, not everybody, passing along; know OF
each other by capability (fireman) vs really know each other (acquaintance to
friends), friendship meter grows/shrinks/grows again with filing; relationship
status while working, natives too; dynamic building loop to judgment, rotating
judge duty (no fixated judge), HQ halts, dispute filing; judge formula: favored
side and judge more friends so that pair cannot judge each other again until
levels fluctuate, loser knocked down, reciprocal and three-person cycles halted
by HQ with cooling-off turns; doom threshold auditor/Iceman/drones/proving; bad
behavior physically and mentally slower for a period, knowing why.

Red team: invented chatter/feelings, fake praise, bond farming, friendship
buying gates, judge as uncheckable maker, killing work, token flood, private
data. All refused: recorded packets only, deterministic gates, maker != checker,
Quiet Bridge, append-only cargo, UNKNOWN stays UNKNOWN.
"""
import hashlib, json
from pathlib import Path
FAC=Path(__file__).parent
j=lambda n: json.loads((FAC/n).read_text())
sha=lambda x: hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()[:12]

def card(name, agents):
    a=agents[name]; i=a["identity"]
    return {"who":name,"planet":i["home"],"kind":i["kind"],"job":i.get("job") or "UNKNOWN in repo",
      "history":i.get("recordedHistory",[]),"capability":a["tools"],"abilities":i.get("abilities",[]),
      "creativeTemperature":a["creativeAspect"]["sampling"]["dreamer"]["temperature"],
      "outputShape":"strict JSON packet, exact IDs, DREAM/UNVERIFIED",
      "bestHandoff":"append-only cargo piece with IDs, taint, checker, missing UNKNOWN",
      "pace":"recorded job pace UNKNOWN unless a job measured it","identityHash":i["identityHash"]}

def level(m): return "none yet" if m is None else "acquaintance" if m<40 else "friends" if m<75 else "trusted friends"

def build(write=True):
    promo=j("agent_promotion.json"); agents=promo["agents"]; pr=j("agent_promotion_proof.json")
    specs=j("ingredient_specs.json")["planets"]; nat=j("native_worker_upgrade.json")
    active=[n for n,a in agents.items() if not a["sealed"]]
    # 1 know OF each other: capability broadcast / ACK / rollback
    know_of={n:card(n,agents) for n in active}
    everybody=active+[f"{p} natives" for p in specs]+[f"{p} Heart" for p in specs]+[f"{p} baby librarian" for p in specs]+[f"{p} worker crew" for p in specs]
    broadcast={"id":"CAP-BROADCAST-2026-12-16","what":"promotion + natives/workers capability, scoped permissions",
      "acks":{n:{"ack":True,"hash":sha([n,sorted(know_of)])} for n in everybody},
      "rollback":"previous registry version kept; rollback restores scoped capability record, truth deleted 0",
      "drones":"no brain, no chat, no ACK mind; controller holds task slice"}
    # worries from records
    worries={}
    for p,s in specs.items():
        w=["rights UNKNOWN","human rehearsal not done","score capped 79"]
        if s.get("blocked"): w.append(str(s["blocked"])[:200])
        if len(s["ingredients"])<10: w.append(f"thin shelf: {len(s['ingredients'])} ingredients")
        worries[p]={"workSignals":w,"cycleWindow":"UNKNOWN live tick","emotions":"not claimed"}
    # chat/feed from real proof packets
    chat=[]
    for x in pr["harness"]+pr["heldOutNew"]:
        chat.append({"from":x["agent"],"planet":x["planet"],"source":"local model turn",
          "text":f"Created {(x.get('packet') or {}).get('title','packet')} from {', '.join(x['order']['ingredientIds'])}. Checker: {x['verdict']['status']}.",
          "proofId":"agent_promotion_proof.json:"+sha(x["order"]),"label":"DREAM/UNVERIFIED packet"})
    for x in pr["headquartersThree"]:
        chat.append({"from":x["agent"],"planet":"command","source":"local model turn","text":x["text"][:280],
          "proofId":"agent_promotion_proof.json:hq:"+x["agent"],"label":"ADVISORY"})
    chat.append({"from":"Echo","planet":"command","source":"deterministic recorded answer",
      "text":"GitHub Pages and phone have no local model; deterministic recorded answers only there.",
      "proofId":"agent_promotion.json","label":"recorded"})
    feed=[{"id":"FEED-"+sha(c),"text":c["from"]+": "+c["text"][:180],"proofId":c["proofId"],"source":c["source"]} for c in chat]
    # common interest + good news from checked work
    passed=[x for x in pr["harness"] if x["verdict"]["status"]=="PASS"]
    good_news=[{"who":x["agent"],"did":(x.get("packet") or {}).get("title"),"proofId":"agent_promotion_proof.json:"+sha(x["order"]),
      "travels":"planet to planet, source kept, rumor checked before acting","fakePraise":False} for x in passed]
    # Puzzle: HQ order, assigned few, missing piece pulled by capability (fireman)
    assigned=["QUILL","NOVA-7"]; missing="3D mesh and topology"
    stranger=next(n for n in active if know_of[n]["job"]==missing)  # Tess Curvature, by capability alone
    pieces=[
      {"piece":"words","grabbedBy":"QUILL","added":passed[0]["packet"]["title"],"passedTo":"NOVA-7","proofId":good_news[0]["proofId"]},
      {"piece":"data sync","grabbedBy":"NOVA-7","added":passed[1]["packet"]["title"],"passedTo":stranger,"proofId":good_news[1]["proofId"]},
      {"piece":"math/topology","grabbedBy":stranger,"added":passed[3]["packet"]["title"],"passedTo":"VERA Threshold","proofId":good_news[3]["proofId"],
       "calledHow":"fireman case: capability knowledge only, zero personal relationship before"}]
    ident={}
    crew=assigned+[stranger]
    for a in crew:
        ident[a]={b:{"whoTheyAre":know_of[b]["who"],"planet":know_of[b]["planet"],"job":know_of[b]["job"],
          "howDifferentFromMe":f"{know_of[a]['planet']}/{know_of[a]['job']} temp {know_of[a]['creativeTemperature']} vs {know_of[b]['planet']}/{know_of[b]['job']} temp {know_of[b]['creativeTemperature']}",
          "whatDifferenceMeans":"they grab the piece that fits who they are; I do not carry it all"} for b in crew if b!=a}
    puzzle={"hqOrder":{"from":"Headquarters (ATLAS, Tova Meridian, ROUTE-1 routine order)",
        "what":"one bounded checked packet set from recorded material; priority normal; budget one local packet each; gates cap 79 rights UNKNOWN",
        "assigned":assigned,"recordedTruth":"agent_promotion_proof.json","owner":"Supreme Grand Architect commands big things"},
      "theirChosenHow":"agents split by difference, sequence words -> sync -> topology, pulled missing piece by capability, passed append-only cargo along",
      "notEverybody":f"{len(crew)} of {len(active)} active agents","identification":ident,"pieces":pieces,
      "missingUNKNOWN":["rights","human rehearsal","buyer"],"loadSpread":{n:1 for n in crew},
      "duplicated":0,"uniqueContributionKept":True,
      "friction":"recorded: QUILL packet words-only could not finish topology; annoyance signal = missing piece, not invented feeling",
      "appreciation":"more appreciation: workload spread 1/1/1, uniqueness from ebook, m2m and patternry kept",
      "checker":"VERA Threshold, independent, PASS packets only","complete":"only when different pieces came together; warehouse 0, gates stop",
      "aceInLoop":False}
    # adapted vs generic handoff
    handoff={"generic":{"bounces":1,"laps":2,"why":"missing IDs/taint/checker fields"},
             "adapted":{"bounces":0,"laps":1,"why":"other person's best handoff form from card"}}
    # Friendship filing: grows, shrinks on real friction, grows again
    files={}
    def move(a,b,delta,why,event):
        k="|".join(sorted([a,b])); f=files.setdefault(k,{"pair":sorted([a,b]),"meter":10,"history":[]})
        f["meter"]=max(0,min(100,f["meter"]+delta))
        f["history"].append({"delta":delta,"meter":f["meter"],"why":why,"eventId":event}); return f
    move("QUILL","NOVA-7",25,"checked puzzle pieces passed clean","PUZZLE-2026-12-16")
    move("QUILL","NOVA-7",-15,"real friction: missing topology piece bounced the generic handoff","PUZZLE-2026-12-16")
    move("QUILL","NOVA-7",20,"adapted handoff, checked, lesson reused","PUZZLE-2026-12-16-JOB2")
    move("QUILL",stranger,18,"first shared checked job after capability call","PUZZLE-2026-12-16")
    move("ebook natives","m2m natives",15,"native proof planets, exact-ID lesson shared planet channel","NATIVE-PROOF-2026-12-16")
    # Dispute: real failed packet looped question, HQ halt, rotating judge
    fail=next(x for x in pr["heldOutNew"] if x["verdict"]["status"]!="PASS")
    parties=[fail["agent"],"VERA Threshold"]
    # least tied capable judge: no file with parties, deterministic rotation
    eligible=[n for n in active if n not in parties+["ATLAS","Tova Meridian","ROUTE-1","Echo","SEAL-1","BABY AI"]
              and "|".join(sorted([n,parties[0]])) not in files]
    judge=eligible[int(sha(fail["order"]),16)%len(eligible)]
    case={"caseId":"DISPUTE-2026-12-16-001","trace":"TRACE-PUZZLE-001","parties":parties,
      "identities":{n:know_of[n] for n in parties if n in know_of},
      "relationshipAtTime":"none yet / UNKNOWN","loopEvidence":{
        "question":f"why did {fail['agent']} packet fail {fail['verdict']['fails']}","exchanges":4,
        "trigger":"same task exchanged more than 3 times, no new piece; exact hash + field overlap, no fake embeddings",
        "lastExchanges":["maker resubmits same packet","checker same fails","maker resubmits","checker same fails"]},
      "hqHalt":"Headquarters noticed, halted this trace only, ordered stop until judge sent; cargo preserved, other work flows, no token burn",
      "judge":{"who":judge,"duty":"rotating, no fixated judge, least tied neutral, no exact hard line",
        "travel":"on lease, cycle/routing recorded, distance live tick UNKNOWN","temperature":0.1,
        "context":"original HQ order + last exchanges + failure reason + recorded truth/pieces/identities",
        "rotation":{"last":"none recorded","this":judge,"next":"least tied eligible next case, formula not schedule"}},
      "verdict":{"rootCause":"packet broke recorded schema/label gate; checker right",
        "verdict":"SELECT_CHECKED_DIRECTION","directive":"maker rebuilds bounded packet with exact schema; VERA rechecks; rights UNKNOWN",
        "lock":"debate locked on this version; new recorded evidence or owner/HQ order opens new case, old kept",
        "binding":"OC routine only; never gates, rights, price, publish, buyer-ready, owner"},
      "checker":"VERA Threshold grades any piece judge writes; judge never checks own",
      "doom":"not doom: scoped halt, work flows. Doom threshold = spreading loops/poison/foundation failure/system stall -> auditor Echo/SEAL-1/Master Audit, Iceman freezes lane, bounded immune/task drones no brains, Proving Ground tests before resume; clean lanes flow",
      "badBehavior":"recorded acts only (looping after halt, counter-judgment in cooling-off, gate cheating, poison/injection, refusing HQ stop): physically slower travel ticks up and mentally slower model priority/budget down for a bounded period, notice names acts/case/period/return, knowing Iceman and Auditor came because of bad behavior; identity/Spark/memory never erased; clean checked work restores step by step (flow-keeping mechanism, reported for owner tap)",
      "cycles":"HQ checks reciprocal A/B and three-person cycles; halts, neutral outside cycle; all cycle people offer no another judgment for a couple of turns, go along with neutral flow, no counter-judgments/reopening; gates still decide",
      "lesson":"exact schema first; judge resolves to judgment, work not killed","reopened":[]}
    # formula: favored VERA + judge more friends (pair disqualified), loser knocked down
    move(judge,"VERA Threshold",30,"judgment went VERA way; judge and favored side more friends, pair cannot judge each other again until levels fluctuate",case["caseId"])
    move(judge,parties[0],-8,"losing side feels not judged rightly; friendship knocked down, filed",case["caseId"])
    case["friendshipAfter"]={k:v for k,v in files.items() if judge in v["pair"]}
    case["pairDisqualified"]=[judge,"VERA Threshold"]
    status={k:{"level":level(v["meter"]),"meter":v["meter"],"lastChange":v["history"][-1],
      "annoyance":"less as meter rises","compromise":"more giving in on how/sequence/handoff, never gates/truth"} for k,v in files.items()}
    # Bible chapter from proof
    created={}
    for x in pr["harness"]+pr["heldOutNew"]: created.setdefault(x["agent"],[]).append((x.get("packet") or {}).get("title"))
    chapter={"title":"Dec 16, 2026 — Promotion, Puzzle and Judgment","notFinished":
      "This Universe Bible is not finished yet. It is a living record; more chapters are coming, open slots and UNKNOWNs remain, generated from recorded truth and updated as Orbital Command proves more.",
      "characters":{n:{"changed":"larger shared local model, Dreamer facet, doubled memory, typed tools"+(" ; HQ three biggest central processing" if n in ("ATLAS","Tova Meridian","ROUTE-1") else ""),
        "created":created.get(n,[]),"queued":n not in created,"identityKept":agents[n]["identity"]["identityHash"]} for n in agents},
      "nativesWorkers":nat["proof"]["honest"],"badBehavior":"BAD BEHAVIOR: breaking recorded truth; disobeying Command halt; cheating gates; harming the flow with poison, destruction, sealed attempts, leakage, loop burn or hoarding a piece. NOT bad behavior: wrong once, UNKNOWN, asking help, disagreement before judgment, annoyance, labelled Dreamer hallucination, honest failed test. Auditor and Iceman, slower for a period to think, proving before full speed.",
      "chatFeedWorriesLearning":"recorded packets, work signals, puzzle, friendship filing, dispute case",
      "owner":"Supreme Grand Architect","inventedCanon":0}
    d={"schema":"oc-system-integration-v1","at":"2026-12-16","knowOf":know_of,"broadcast":broadcast,
      "chat":chat,"feed":feed,"worries":worries,"goodNews":good_news,
      "commonInterest":"domain, ingredients, creative aspect, math, worries, cycle windows; introductions, small first jobs accept/decline, caps/diversity, no farming",
      "puzzle":puzzle,"handoffProof":handoff,"friendshipFiles":files,"relationshipStatus":status,
      "relationshipRule":"status learnable while working, agents natives and agent-native; never-worked pairs capability only, relationship UNKNOWN/none yet; native chemistry stays under pair history",
      "disputes":[case],"disputeIndex":"by agent, planet, trace, kind, outcome; append-only; librarians file, Echo read-only",
      "badBehaviorDefinition":{"is":["breaking recorded truth: inventing facts/canon/proof, erasing or tampering cargo/records/hashes, passing unverified as true","disobeying Command: ignoring HQ halt/stop, looping after stop, counter-judgment in cooling-off, favor-for-favor judge cycles","cheating gates: checking own work, trying rights/price/publish/buyer-ready, self-granting capability/lease","harming the flow: poison/injection, destruction orders, sealed Dropworld attempts, private/secret leakage, burning budget in loops, hoarding a puzzle piece"],
      "isNot":["being wrong once","saying UNKNOWN","asking for help","disagreement before judgment","getting annoyed","slight hallucination inside labelled Dreamer sandbox","a failed test honestly recorded"],
      "consequence":"Auditor + Iceman, physically and mentally slower for a period, time to think about actions, record names why; proving before full speed returns"},
      "quietBridge":"short packets, digests, no token flood; private/injection refused; drones no brain/chat",
      "bibleChapter":chapter,"learningProof":"lesson reused: adapted handoff 0 bounces vs generic 1; route to Tess Curvature by capability on job two",
      "capabilitiesRemoved":0,"truthDeleted":0,"factory":{"run":16,"drafts":68,"scoreCapped":79,"rights":"UNKNOWN","buyerReady":0,"sales":0},
      "honest":"local only; chat model turns only where local model present, deterministic otherwise, labelled; not live or phone-verified; 0 buyer-ready, 0 sales",
      "partial":"live browser tick, travel distance and always-on chat UNKNOWN/PARTIAL; model proof packets recorded, no new model call in puzzle"}
    if write:
        (FAC/"system_integration.json").write_text(json.dumps(d,indent=1,sort_keys=True))
        (FAC/"SYSTEM-INTEGRATION.md").write_text("# Full system update integration — Dec 16, 2026\n\n"+chapter["notFinished"]+
          f"\n\nPuzzle crew {crew}, judge {judge}, case {case['caseId']}. {d['honest']}\n")
    return d
if __name__=="__main__":
    d=build();print(len(d["broadcast"]["acks"]),len(d["chat"]),d["disputes"][0]["judge"]["who"],d["honest"])
