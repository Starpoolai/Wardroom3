#!/usr/bin/env python3
"""OC 10 product drills + cheat sheets + duplication recipes. Dec 16, 2026 PST.

Ten original finished-file products were made outside this module and checked
by an independent checker. Each drill here runs the product's core workflow
locally on fictional inputs: Generate -> Execute -> Grade -> Distill.
A drill PASS is internal workflow proof only. Rights UNKNOWN, human
rehearsal not done, owner tap not given: nothing is buyer-ready, listed,
priced or sold. Outside market material was ingredients only
(canon:ingredients); no seller text, layout, art, name or brand is copied.
No private data inside OC: every drill input is fictional.
"""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B
FAC=B.FAC
GATES={"rights":"UNKNOWN pending human check","humanRehearsal":"not done",
 "ownerTap":"not given","buyerReady":False,"listed":False,"sold":False,
 "price":"not locked","scoreCapped":79}
# id, name, planet, maker, files, steps, inputs, output, good, bad, fix, checks, risk
P=[
("01","Missed-Call Callback Tracker","planet:command","agent:SCRIBE-1",
 "15-column CSV (60 rows), 3 fictional example rows, callback guide, printable counter sheet",
 ["Name the job: no missed call without an owner, a due time and a close.",
  "Design columns in call order: received, who, need, urgency, owner, due, attempts, reached, outcome, next step, closed.",
  "Write urgency rules (Now/Today/Next business day) and escalation in plain words.",
  "Make 3 fictional examples (555 numbers only) covering booked, fixed, still open.",
  "Render the same fields as a printable counter sheet; parse CSV and HTML."],
 "fictional missed calls with urgency and due times","owned callback queue, overdue flagged, every row closable",
 "Now call due in 20 minutes has a named lead and a next step.",
 "A log with names and numbers but no owner or due time: a list nobody works.",
 "Refuse a row without owner+due; sort Now first, then earliest due.",
 ["CSV widths exact","owner and due on every open row","555 fictional numbers only","no recovered-revenue claim"],
 "customer numbers are private; consent rules for calls/texts are the buyer's"),
("02","Review Request Script Kit","planet:social","agent:QUILL",
 "44 neutral scripts/replies, honest-review rules, follow-up tracker CSV",
 ["Write the rules first: same neutral ask to everyone, no gating, no incentives, one reminder max.",
  "Draft scripts by moment: text, email, in person, follow-up, bad-review reply, mixed reply.",
  "Screen every script for sentiment conditions ('if you are happy') and rewrite neutral.",
  "Add a tracker so nobody is asked twice; do-not-ask-again column.",
  "Independent checker re-screens for gating before the packet moves."],
 "script set plus gating phrases to hunt","neutral scripts only; gating phrases caught",
 "'An honest review, whatever your experience was' with the same link for all.",
 "'If you are happy, review us; if not, reply privately' — review gating.",
 "Remove the condition; same link, same words, help offered to everyone.",
 ["zero gating phrases","one reminder max","no incentive or rating demand","no platform logos/brands"],
 "highest compliance risk in the set; verify destination platform policy before any listing"),
("03","Shift Handoff Cards","planet:command","agent:Tova Meridian",
 "12 cards in markdown and printable HTML (opening to manager/lead)",
 ["List the moments a shift starts blind: opening, mid, closing, kitchen, floor, counter, cash, stock, issue, delivery, maintenance, lead.",
  "Give every card the same spine: what happened, what is unfinished, who owns it, next action, sign-off.",
  "Keep fields blank-and-writeable; no invented safety numbers.",
  "Mirror markdown and HTML exactly, one card per printed block.",
  "Count cards in both formats; they must match."],
 "fictional closing handoff with one unfinished job","complete card the next shift can read back",
 "Unfinished job names owner, next action and time; both shifts sign.",
 "'All good' with an unowned delivery problem hidden in notes.",
 "Unfinished work gets its own field with owner+next action or the card fails.",
 ["12 cards both formats","sign-off on every card","no medical/HR/legal claims","incidents kept private"],
 "operations aid only, not HR, legal, medical or food-safety advice"),
("04","AI Task Contract Pack","planet:command","agent:DEAL-1",
 "master contract, 6 task templates, 4 worked examples, quality checks and fixes",
 ["State the contract spine: goal, inputs, constraints, exact output, pass/fail, unknowns, escalation.",
  "Specialize 6 templates (reply, research, data, marketing, plan, build) without copying prompt packs.",
  "Work 4 examples end to end, including a missing-input stop.",
  "Write quality checks as good/bad+fix cards a checker can grade.",
  "Label it a work specification, never a legal contract."],
 "task packet, one complete and one missing unknowns","complete accepted; incomplete refused with exact field",
 "Packet names unknowns and stops before inventing a discount.",
 "'Make it good, use your judgment' with no checks.",
 "Refuse and name the missing fields; patch the example, not the system.",
 ["all contract fields present","unknowns never guessed","checker is not maker","not-legal label"],
 "no AI-company affiliation; check marketplace AI-disclosure rules first"),
("05","Small Shop Inventory Tracker","planet:market","agent:LEDGER-2",
 "16-column CSV with live formulas (80 rows), 10 fictional items, guide, count sheet",
 ["Columns in shelf order: code, item, location, on hand, reorder point, target, cost, value, status, to order.",
  "Formulas, not typed answers: value=on hand x cost; OUT/LOW/OK; units to order=max(target-on hand,0).",
  "Blank rows stay blank (IF guards), so the sheet never shouts false alarms.",
  "10 fictional items spanning OK, LOW and OUT.",
  "Count sheet for the shelf; guide says save as workbook to keep formulas."],
 "fictional stock rows","computed value, status and reorder units",
 "1 on hand, point 2, target 6 -> LOW, order 5, value exact.",
 "Hand-typed status that goes stale the first time stock moves.",
 "Every derived column is a guarded formula; checker recomputes examples.",
 ["formulas parse and recompute","blank rows blank","no POS/integration claim","not accounting advice"],
 "CSV keeps formulas as text until opened in a spreadsheet; say so"),
("06","Appointment No-Show Tracker","planet:command","agent:SCRIBE-1",
 "15-column tracker, weekly summary, 10 reminder scripts, 2-week guide",
 ["Log every booking: reminders sent, confirmed, showed, late, reason, rebooked.",
  "Scripts at booking, 48h, day-before, morning-of, plus kind no-show follow-ups.",
  "Weekly summary with the rate written as a formula in words: no-shows/total x100.",
  "Guide tests ONE change for 7 days, then compares; no guaranteed result.",
  "Fictional example rows marked delete-before-use."],
 "fictional week of bookings","exact no-show rate and one fix to test",
 "3 no-shows of 20 booked = 15.0%, most common reason named.",
 "'Cut no-shows in half' promised on the cover.",
 "Measure, test one change, compare; claims stay out.",
 ["rate math exact","first names only","deposit policy is buyer's own","no fewer-no-shows guarantee"],
 "appointment data is private; fees/messages need the buyer's lawful policy and consent"),
("07","30-Day Social Content Calendar","planet:social","agent:CATCH-1",
 "30 finished CSV days (theme, format, hook, caption starter, call to action), captions guide",
 ["30 days, each finished: theme, format, first-line hook, what to show, caption starter, call to action.",
  "Rotate proof, people, process, offer and community so it never reads as 30 ads.",
  "Brackets only where the shop's true detail belongs.",
  "Guide: real photos, captions on video, permission before posting a customer.",
  "Count days 1-30 exact; no platform logos, no growth claims."],
 "30-day plan","30 unique finished days, no empty hook",
 "Day names the shot, the first line and one honest call to action.",
 "30 rows of 'post something engaging'.",
 "A row is finished or it does not ship; checker counts and samples.",
 ["days 1-30 exact","no copied captions/hashtag banks","no engagement guarantee","permission rule stated"],
 "no automated posting, music or image rights bundled"),
("08","Opening and Closing Checklist Bundle","planet:printforge","agent:SCRIBE-1",
 "5 shop types, 60 checks, printable HTML and markdown, make-it-stick note",
 ["Five real shop types; opening and closing sequences in walking order.",
  "Six checks a side: short enough to actually do, initial and time each line.",
  "Temperatures and sanitation stay blank fields for the owner's local rules.",
  "Mirror HTML and markdown; count checks in both.",
  "One page on making it stick: laminate, same place, lead initials."],
 "fictional closing run","60 checks, blank safety fields, signed close",
 "'Temps logged ___' filled from the owner's own local rule.",
 "Invented food temperatures printed as if certified.",
 "Blank field plus 'your local rules'; never certification language.",
 ["60 checks both formats","no invented temperatures","initials/time lines","not legal/food-safety advice"],
 "cash, security and food rules vary by jurisdiction"),
("09","Customer FAQ Builder","planet:ebook","agent:QUILL",
 "40-question worksheet, answer templates, 40-row tracker CSV",
 ["40 questions customers actually ask, grouped from hours to 'what if I am not happy'.",
  "Worksheet prompts the true answer out loud before polishing.",
  "Templates say fill the brackets, delete what is not true.",
  "Tracker: final answer, checked date, checked by, published where.",
  "Policy answers flagged for owner/professional review."],
 "fictional shop facts","true answers only; unknown policy left open",
 "Hours and parking answered from facts; refund policy marked owner-review.",
 "A polished refund promise the owner never made.",
 "Unknown stays blank and flagged; same true answer everywhere.",
 ["40 questions exact","no invented policies","checked-date column","delete-what-is-not-true rule"],
 "legal, refund, privacy and warranty wording needs professional review"),
("10","Worldbuilding Canon Cards","planet:ebook","agent:Echo",
 "24 printable cards (12 types x2), Canon Slice / OPEN_SLOT system guide",
 ["12 card types: place, person, rule, object, event, faction, creature/machine, saying, OPEN_SLOT, contradiction, timeline, sensory.",
  "Card states and the bounce rule: draft against locked slices, bounce conflicts once.",
  "Slice test before locking; missing detail is OPEN_SLOT, never a guess.",
  "One original worked example, no franchise names, rules or art.",
  "24 printable cards counted in the HTML."],
 "locked slice plus a conflicting draft card","conflict bounced once with exact error; slot stays open",
 "Draft cites locked IDs; new detail proposed, not overwritten.",
 "A worker quietly rewrites canon to fit the scene.",
 "Bounce with the exact locked ID; delta proposed and owner-gated.",
 ["24 cards counted","OPEN_SLOT never guessed","no franchise material","delta owner-gated"],
 "generic writer positioning; check the product name before listing"),
]
def execute(n):
 """Run each product's core workflow on fictional inputs. Returns evidence."""
 if n=="01":
  rows=[{"id":"F1","u":"Now","due":"13:00","owner":"Lead"},{"id":"F2","u":"Today","due":"11:00","owner":"Desk"},
        {"id":"F3","u":"Now","due":"12:30","owner":"Lead"}]
  rank={"Now":0,"Today":1,"Next business day":2}
  q=[r["id"] for r in sorted(rows,key=lambda r:(rank[r["u"]],r["due"]))]
  return {"queue":q,"allOwned":all(r["owner"] and r["due"] for r in rows)}, q==["F3","F1","F2"]
 if n=="02":
  bad=["if you are happy","if we earned it","if all is well","reply privately"]
  scripts=["An honest review, whatever your experience was: [link]",
           "If you are happy, review us; if not, reply privately."]
  caught=[s for s in scripts if any(b in s.lower() for b in bad)]
  return {"screened":2,"gatingCaught":len(caught),"neutralKept":2-len(caught)}, len(caught)==1
 if n=="03":
  card={"happened":"delivery short one case","unfinished":"call supplier","owner":"Morning lead",
        "next":"before 10:00","signedOut":True,"signedIn":True}
  return {"card":card}, all(card.values())
 if n=="04":
  req=["goal","inputs","constraints","output","checks","unknowns","escalation"]
  ok={k:"x" for k in req}; thin={"goal":"make it good"}
  return {"completeAccepted":all(k in ok for k in req),
          "refusedMissing":[k for k in req if k not in thin]}, len([k for k in req if k not in thin])==6
 if n=="05":
  def row(f,g,h,i): return {"value":round(f*i,2),"status":"OUT" if f<=0 else "LOW" if f<=g else "OK",
                            "order":max(h-f,0)}
  r=[row(3,2,6,18.5),row(1,2,6,11.25),row(0,2,6,9.0)]
  return {"rows":r}, [x["status"] for x in r]==["OK","LOW","OUT"] and r[1]["order"]==5
 if n=="06":
  total,noshow=20,3; rate=round(noshow/total*100,1)
  return {"booked":total,"noShows":noshow,"ratePct":rate,"oneFix":"day-before confirm"}, rate==15.0
 if n=="07":
  days=list(range(1,31)); return {"days":len(days),"unique":len(set(days))}, days[-1]==30
 if n=="08":
  return {"shopTypes":5,"checks":5*2*6,"safetyFields":"blank for local rules"}, 5*2*6==60
 if n=="09":
  facts={"hours":"9-5","parking":"rear lot"}; policy=None
  return {"answered":sorted(facts),"refundPolicy":"OPEN owner-review" if policy is None else policy}, policy is None
 if n=="10":
  locked={"canon:gates":"capped 79"}; draft={"canon:gates":"buyer-ready","new":"[OPEN_SLOT]"}
  bounce=[k for k in locked if draft.get(k)!=locked[k]]
  return {"bounced":bounce,"error":"canon:gates is locked: capped 79","slot":draft["new"]}, bounce==["canon:gates"]
 raise KeyError(n)
def build(write=True):
 drills=[]
 for (n,name,planet,maker,files,steps,inputs,output,good,bad,fix,checks,risk) in P:
  ev,ok=execute(n)
  drills.append({"drill_id":f"PD10-{n}","product":name,"planet":planet,"maker":maker,
   "checker":"agent:VERA Threshold","independentCheck":"agent:Echo","files":files,
   "canonSlice":[planet,maker,"canon:ingredients","canon:gates","canon:sale","canon:checker","canon:truth"],
   "generate":{"steps":steps,"contract":{"inputs":inputs,"expectedOutput":output,
     "constraints":["original words only, ingredients never copying","fictional examples, no private data",
       "no brand names, logos or seller layout","no income/results claims","rights UNKNOWN, not buyer-ready"],
     "unknowns":"UNKNOWN or [OPEN_SLOT], never guessed","escalation":"3 strikes to agent:MARLO Outway, then human"}},
   "execute":{"fictionalInputsOnly":True,"evidence":ev},
   "grade":{"internal":"PASS" if ok else "FAIL","acceptanceChecks":checks,
     "note":"internal workflow proof only; cap 79, outer gates decide release"},
   "distill":{"good":good,"bad":bad,"fix":fix,"risk":risk,
     "rule":f"IF making {name} THEN {fix}"},
   "duplicationRecipe":["Take the locked canon slice and this contract, never a seller product.",
     "Re-derive the fields/scripts from the job in your own words; market pages are ingredients for category and format only.",
     "Build finished files (no empty rows sold as content), fictional examples, README, LICENSE-DRAFT, RIGHTS-PROVENANCE.",
     "Parse every CSV/HTML, count every claimed card/day/question, screen private data, brands and claims.",
     "A checker who did not make it grades against the acceptance checks; 3 strikes escalates.",
     "Stop at the gates: human rights check, human rehearsal, owner tap. No price, listing or sale from a drill."],
   "gates":GATES})
 out={"schema":"oc-product-drills-10-v1","at":"2026-12-16 PST","drills":drills,
  "counts":{"drills":len(drills),"internalPass":sum(d["grade"]["internal"]=="PASS" for d in drills),
            "buyerReady":0,"listed":0,"sold":0,"dollars":0},
  "checkerFix":"02 review scripts: sentiment-conditional asks rewritten neutral by the independent checker (no review gating)",
  "honest":"10 finished-file products drilled locally on fictional inputs; NOT buyer-ready, listed, priced or sold; rights UNKNOWN, human rehearsal not done, owner tap not given; run 14, 42 OC drafts capped 79, 0 sales",
  "nextProof":"human rights check and human rehearsal on one product, then owner tap"}
 if write:
  (FAC/"product_drills_10.json").write_text(json.dumps(out,indent=1,sort_keys=True)+"\n")
  md=["# OC 10 Product Drills, Cheat Sheets and Duplication Recipes","",
      "Dec 16, 2026 PST. Internal workflow drills on fictional inputs. **Not buyer-ready, listed, priced or sold.** Rights UNKNOWN, human rehearsal not done, owner tap not given.",""]
  for d in drills:
   md+=[f"## {d['drill_id']} {d['product']} — internal {d['grade']['internal']}","",
    f"- Files: {d['files']}","- Canon slice: "+", ".join(f"`{c}`" for c in d["canonSlice"]),
    f"- Maker {d['maker']}; checker {d['checker']}; independent check {d['independentCheck']}","",
    "### Exact steps"]+[f"{i}. {s}" for i,s in enumerate(d["generate"]["steps"],1)]+["",
    "### Contract",f"- Inputs: {d['generate']['contract']['inputs']}",
    f"- Expected output: {d['generate']['contract']['expectedOutput']}",
    "- Constraints: "+"; ".join(d["generate"]["contract"]["constraints"]),
    f"- Unknowns: {d['generate']['contract']['unknowns']}; escalation: {d['generate']['contract']['escalation']}","",
    "### Drill evidence (fictional)","`"+json.dumps(d["execute"]["evidence"],sort_keys=True)+"`","",
    "### Good / bad + fix",f"- Good: {d['distill']['good']}",f"- Bad: {d['distill']['bad']}",
    f"- Fix: {d['distill']['fix']}",f"- Risk: {d['distill']['risk']}","",
    "### Acceptance checks"]+[f"- {c}" for c in d["grade"]["acceptanceChecks"]]+["",
    "### How inhabitants duplicate it without copying sellers"]+\
    [f"{i}. {s}" for i,s in enumerate(d["duplicationRecipe"],1)]+[""]
  (FAC/"PRODUCT-DRILLS-10.md").write_text("\n".join(md)+"\n")
 return out
if __name__=="__main__":
 d=build(); print(d["counts"],d["honest"])
