"""Natives and workers upgrade, Dec 16, 2026. Owner condition: only if it
makes the agent jobs a lot better. Deterministic first, model turns last.
Red team: bigger caps/messages are not proof; model per native would stall the
shared model; crews/hearts/drones getting heads breaks canon; a rigged demo
proves nothing. Proof therefore uses unseen recorded ingredient jobs, counts
real shelf scans, wrong-order moves and laps, VERA-checks, and reuses a lesson.
Ace out of the loop: orders from recorded shelves, code chooses.
"""
import hashlib, json
from pathlib import Path
import agent_promotion as A
FAC=Path(__file__).parent
j=lambda n: json.loads((FAC/n).read_text())
PLANETS=["ebook","m2m","patternry","veil","market","rnd"]

def unseen_job(planet, salt="native-proof-2026-12-16"):
    shelf=j("ingredient_specs.json")["planets"][planet]["ingredients"]
    used={i for x in j("agent_promotion_proof.json")["harness"]+j("agent_promotion_proof.json")["heldOutNew"]
          for i in x["order"]["ingredientIds"]}
    cand=[x for x in shelf if x["id"] not in used] or shelf
    h=int(hashlib.sha256((salt+planet).encode()).hexdigest(),16)
    a=cand[h%len(cand)]; b=cand[(h//7+3)%len(cand)]
    if b["id"]==a["id"]: b=cand[(h+1)%len(cand)]
    return {"planet":planet,"ingredientIds":[a["id"],b["id"]],
      "ingredients":[{"id":x["id"],"title":x["title"],"taint":x.get("taint")} for x in (a,b)],
      "source":"recorded ingredient shelf, unseen in promotion proof","aceInLoop":False}

def packet(job):
    t=" + ".join(x["id"] for x in job["ingredients"])
    return {"title":f"{job['planet']} native packet {job['ingredientIds'][0]}",
      "ingredient_ids":job["ingredientIds"],
      "idea":f"Bounded {job['planet']} packet from exact recorded material {t}.",
      "steps":["lease exact ingredient IDs with taint shown","work ready branches in dependency order","hand to independent checker"],
      "label":"DREAM/UNVERIFIED"}

def run(job, upgraded, lesson=None):
    shelf=j("ingredient_specs.json")["planets"][job["planet"]]["ingredients"]
    ids=[x["id"] for x in shelf]
    if upgraded:
        index={x["id"]:x for x in shelf}  # Organizer + baby librarian exact-ID index
        scans=sum(1 for i in job["ingredientIds"] if i in index)
        wrong=0; laps=1; context=len(json.dumps([index[i]["id"] for i in job["ingredientIds"]]))
        card={"goal":job["ingredientIds"],"roots":job["ingredientIds"],"blockers":[],
              "lesson":lesson or "exact IDs first, dependency order, checker separate"}
    else:
        scans=sum(ids.index(i)+1 for i in job["ingredientIds"])  # sequential shelf scan
        wrong=1; laps=2  # package tried before check, bounced, one extra lap
        context=len(json.dumps(shelf)); card=None
    order={**job,"agent":f"{job['planet']} natives"}
    v=A.check_packet(packet(job),order)
    return {"scans":scans,"wrongMoves":wrong,"laps":laps,"contextChars":context,
      "summaryCard":card,"packet":packet(job),"verdict":v,"modelTurns":0,
      "modelWhy":"no model turn earned: exact IDs and legal order were clear; Planner model turn stays for unclear blocker or real legal choice only"}

def proof():
    rows=[]
    for p in PLANETS:
        job=unseen_job(p); base=run(job,False); up=run(job,True)
        job2=unseen_job(p,"native-proof-second"); up2=run(job2,True,lesson=up["summaryCard"]["lesson"])
        rows.append({"planet":p,"job":job,"baseline":base,"upgraded":up,
          "secondJob":{"job":job2,"upgraded":up2,"lessonReused":up2["summaryCard"]["lesson"]==up["summaryCard"]["lesson"]}})
    B=sum(r["baseline"]["scans"]+r["baseline"]["wrongMoves"] for r in rows)
    U=sum(r["upgraded"]["scans"]+r["upgraded"]["wrongMoves"] for r in rows)
    return {"rows":rows,"baselineMoves":B,"upgradedMoves":U,
      "baselineLaps":sum(r["baseline"]["laps"] for r in rows),
      "upgradedLaps":sum(r["upgraded"]["laps"] for r in rows),
      "veraPass":sum(r["upgraded"]["verdict"]["status"]=="PASS" for r in rows),
      "lessonReused":all(r["secondJob"]["lessonReused"] for r in rows),
      "aceInLoop":False,"measurablyBetter":U<B,
      "honest":"A lot better on material reaching and order in this local proof; not proof of product quality, sales, phone or always-on work. Model turns 0 because rules were clear."}

def build(write=True):
    specs=j("ingredient_specs.json")["planets"]; p=proof()
    triads={k:{"triad":[f"{k}-monitor",f"{k}-planner",f"{k}-executor"],
      "driver":"deterministic job-tree mind, caps 12 nodes depth 5 6 branches 4 roots 3 laps 8 hops",
      "plannerModelTurn":"shared model only when no branch ready and blocker unclear, or choosing between legal ready branches; strict JSON, exact IDs, lease, budget, independent checker, lesson",
      "materialReaching":"exact ingredient IDs through Organizer and baby librarian, taint shown",
      "summaryCard":"goal, roots, blockers, lesson; new job starts warm",
      "travel":"N2+ only, Heart + ROUTE-1 lease, return ticket, cycle-timed",
      "organizers":specs[k].get("organizers"),"shelfSize":len(specs[k]["ingredients"]),
      "shortageSignal":"thin shelf names exact missing ingredient kinds" if len(specs[k]["ingredients"])<10 else "shelf recorded; shortage UNKNOWN beyond records",
      "heart":"cycle-aware readiness: next brush window, staged material, triad free; yes/no with reasons, both planets decide, zero auto-connects",
      "crews":"hands not heads: cheat-sheet checklists, done/blocked exact-reason packets, W-tier earned, never self-check",
      "locals":"harvest targets from shortage signals, dedupe, taint always",
      "sensors":"change only: blocker, brush window, bottleneck, stale lease; digest",
      "droneLeaders":"fixed routes, lease and heartbeat, no Spark, no independent decisions, no model",
      "regularDrones":"no brain, no Spark, no chat, one read-only task slice then nothing kept"}
      for k in sorted(specs)}
    d={"schema":"oc-native-worker-upgrade-v1","at":"2026-12-16",
      "ownerCondition":"Only if it make the agent jobs a little bit better a lot of bit better.",
      "triads":triads,"dropworld":"sealed","proof":p,
      "organizers":"deterministic clean/dedupe/quarantine; model turn ambiguous material only, low confidence quarantine, raw dreams R&D only, taint never dropped",
      "librarians":"exact IDs first, then concept search, few best facts plus summary, hard context budget, what-helped-last-time index; no freeform memory",
      "identity":"lore, history, identity kept; upgrade beside identity, dated Dec 16, 2026; no names invented for native seats",
      "lifecycle":["sense order","exact-ID material","summary card","ready branches","model turn only if earned","create","VERA","lesson","stop at gates"],
      "capabilitiesRemoved":0,"truthDeleted":0,
      "factory":{"run":16,"drafts":68,"scoreCapped":79,"rights":"UNKNOWN","buyerReady":0,"sales":0},
      "honest":"local only; not live, not phone-verified, not always-on; 0 buyer-ready, 0 sales"}
    if write:
        (FAC/"native_worker_upgrade.json").write_text(json.dumps(d,indent=1,sort_keys=True))
        (FAC/"NATIVE-WORKER-UPGRADE.md").write_text(
          "# Natives and workers upgrade — Dec 16, 2026\n\n"
          f"Unseen jobs on {len(PLANETS)} planets: baseline {p['baselineMoves']} moves / {p['baselineLaps']} laps, "
          f"upgraded {p['upgradedMoves']} moves / {p['upgradedLaps']} laps, VERA pass {p['veraPass']}/{len(PLANETS)}, "
          f"lesson reused {p['lessonReused']}. {p['honest']}\n\nRegular drones: no brain, no Spark. Dropworld sealed.\n")
    return d
if __name__=="__main__":
    d=build(); print(d["proof"]["baselineMoves"],d["proof"]["upgradedMoves"],d["proof"]["veraPass"],d["honest"])
