#!/usr/bin/env python3
"""OC Product-Remix Drill: the standing drill method, as factory code.

Supreme Grand Architect, Dec 16, 2026 11:30-11:31 AM PST (exact words on
record): "Okay duplicate that and make and make them in the OC factory do
that. Make each planet replicate that. now." / "And I want the product to
come from the OC factory" / "That's how you one of the ways you should
drill them that's how I want you to drill them. I want you to make products
give it to them and they can remix the products and make it come out of
that factory."

The method, reusable for any future seed product, not a one-off:
1. Ace makes a seed product and writes its cheat sheet and recipe.
2. The seed type is registered here as a template (fields, steps, checks).
3. Each active planet gets an assignment: remix the PROCESS in its own
   domain, from a locked Universe Bible canon slice. Not copies with a
   new label, not 160 slop duplicates, Dropworld sealed.
4. The product comes OUT of the factory: run_factory.py executes
   generation, independent checking, the VERA gate, drills, hashing and
   packaging into the warehouse with a state.json manifest.
5. Gates hold: capped 79, rights UNKNOWN, human rehearsal not done,
   buyerReady False, no price, listing or sale from a drill.

Honest split, recorded in every manifest: Ace authors the templates,
recipes and domain assignments in this file; deterministic OC factory
code generates, checks and packages the delivered files. Named maker and
checker are the recorded roles from designs.json. No live smaller models
ran and no inhabitant-alone authorship is claimed. Desk product files are
never copied into the warehouse. First run: the 10 seed products of
Dec 16, 2026 remixed by the 16 active planets (factory/product_drills_10.py
holds the seed drills, cheat sheets and duplication recipes).
"""
import csv, hashlib, html, io, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import product_drills_10 as DRILLS
import universe_bible as UB
import location as LOC

FAC = Path(__file__).resolve().parent
METHOD = {
 "id": "canon:product-remix", "name": "Product-Remix Drill",
 "standing": "one of the standing ways Ace drills OC; reusable for future seed products",
 "orderedBy": "Supreme Grand Architect, Dec 16, 2026 11:30-11:31 AM PST",
 "steps": ["Ace makes a seed product, cheat sheet and recipe",
   "register the seed type as a template in factory code",
   "assign each active planet a domain remix from a locked canon slice",
   "factory code generates, checks, VERA-gates, drills, hashes, packages",
   "warehouse manifest in state.json; gates capped 79, rights UNKNOWN"],
 "honestSplit": "Ace authors templates/recipes/assignments in code; deterministic "
   "OC factory code replicates, checks and packages. No live smaller models, "
   "no inhabitant-alone claim, no desk copies relabeled.",
 "never": ["copy desk files into the warehouse", "160 slop copies",
   "Dropworld work (sealed)", "price, list, sell or claim buyer-ready from a drill"],
 "firstRun": "10 Dec 16, 2026 seed products remixed by 16 active planets"}
PRIVATE = re.compile(r"\b\d{3}[- ]\d{3}[- ]\d{4}\b|password\s*[:=]|[\w.+-]+@[\w-]+\.[\w.]+", re.I)
GATING = ["if you are happy", "if we earned it", "if all is well", "reply privately",
          "five stars", "5 stars", "positive review"]

# Seed types: the 10 Ace seed products as reusable templates.
# type: (name, csv file, fields, steps, traps)
TYPES = {
 "01": ("missed-call callback tracker", "callback-tracker.csv",
  ["id","received_at","signal_kind","who","need","urgency","owner","due_at","attempts","reached","outcome","next_step","closed_at"],
  ["Log every unanswered signal the moment it is found; an unlogged signal has no owner.",
   "Mark urgency Now, Today or Next business day using the rules on this page.",
   "Name one owner and one due time before the row counts as queued.",
   "Work the queue Now first, then earliest due; record every attempt.",
   "Close only with an outcome and a next step, or the row stays open."],
  ["a list of names with no owner or due time", "urgency by who shouted loudest",
   "closed rows with no outcome", "private contact details in a shared file"]),
 "02": ("review request script kit", "review-follow-up-tracker.csv",
  ["id","moment","channel","asked_at","same_link_for_everyone","reminder_sent","review_seen","replied","do_not_ask_again"],
  ["Use the same neutral ask and the same link for everyone, every time.",
   "Ask once at the moment the work is finished; one reminder maximum.",
   "Never condition the ask on mood, rating or a private detour.",
   "Log every ask so nobody is asked twice.",
   "Reply to every review the same calm way; fix the real problem in the open."],
  ["review gating in friendly words", "incentives for a rating",
   "asking twice because nobody logged the first ask", "arguing with a reviewer"]),
 "03": ("shift handoff cards", "handoff-card-index.csv",
  ["card","what_happened","unfinished","owner","next_action","due","proof_attached","signed_out","signed_in"],
  ["Fill the card for your moment before you leave, not from memory later.",
   "Unfinished work gets its own line with an owner and a next action.",
   "Attach proof, or write UNKNOWN; never promise proof that is not there.",
   "Both sides sign; an unsigned card is a rumor.",
   "The incoming shift reads the card back before starting."],
  ["all good written over an unowned problem", "proof promised, not attached",
   "one signature", "incidents with private details left on the counter"]),
 "04": ("AI task contract pack", "task-contract-index.csv",
  ["template","goal","inputs","constraints","exact_output","pass_fail_checks","unknowns","escalation"],
  ["Write the contract before the work: goal, inputs, constraints, exact output.",
   "Name pass/fail checks a checker who did not make it can grade.",
   "Unknowns stay UNKNOWN or [OPEN_SLOT]; the worker stops instead of guessing.",
   "Include two worked examples, one good and one refused.",
   "Three strikes escalates the best version; the loop never runs forever."],
  ["make it good, use your judgment", "unknowns quietly invented",
   "maker checking own work", "a work specification sold as a legal contract"]),
 "05": ("inventory tracker formulas", "inventory-tracker.csv",
  ["code","item","shelf","on_hand","minimum","target","status","gap_to_target","source_date","checked_by","next_action"],
  ["One row per item, in shelf order, counted by hand before it is typed.",
   "Status and gap are formulas, never hand-typed answers that go stale.",
   "Blank rows stay blank; the sheet never shouts false alarms.",
   "Record the source date of every count; an undated count is a guess.",
   "Save as a workbook after opening so the formulas stay live."],
  ["hand-typed status", "undated counts", "invented demand or price columns",
   "a tracker claimed as accounting or a point-of-sale system"]),
 "06": ("appointment no-show tracker", "no-show-tracker.csv",
  ["id","booked_for","kind","reminder_48h","reminder_day_before","confirmed","showed","late_minutes","reason","rebooked","next_step"],
  ["Log every booking, not only the ones that went wrong.",
   "Send the reminder scripts on schedule; record that they were sent.",
   "Mark showed, late or no-show the same day, with the reason if known.",
   "Weekly rate is no-shows divided by booked, times 100. Show the math.",
   "Test one change for seven days, then compare. No guaranteed result."],
  ["counting only failures", "a rate with no denominator",
   "fees or messages without the owner's lawful policy and consent",
   "promising fewer no-shows on the cover"]),
 "07": ("30-day social calendar", "thirty-day-calendar.csv",
  ["day","theme","format","first_line_hook","what_to_show","caption_starter","call_to_action","permission_checked"],
  ["Thirty finished days: every row names the shot, the first line and one honest call to action.",
   "Rotate proof, people, process and community so it never reads as thirty ads.",
   "Brackets only where the true detail belongs; delete what is not true.",
   "Real photos, captions on video, permission before posting a person.",
   "Draft only. Nothing posts itself; a human taps publish."],
  ["thirty rows of post something engaging", "copied captions or hashtag banks",
   "engagement guarantees", "a customer posted without permission"]),
 "08": ("opening/closing checklists", "checklist-index.csv",
  ["side","n","check","done","initials","time","blocked_note"],
  ["Walk the list in walking order; do not check from memory at the door.",
   "Initial and time every line; an uninitialed line did not happen.",
   "Safety numbers stay blank fields for the owner's own local rules.",
   "A blocked check gets a note and an owner, never a quiet tick.",
   "Same place, same lead initials, every day, or the list dies in a week."],
  ["invented temperatures or certified language", "ticking the whole page at once",
   "blocked items hidden", "a checklist sold as legal or safety advice"]),
 "09": ("customer FAQ builder", "faq-tracker.csv",
  ["n","question","true_answer","checked_date","checked_by","published_where","owner_review_flag"],
  ["Say the true answer out loud before polishing a single word.",
   "Fill the brackets, delete what is not true, keep the same answer everywhere.",
   "Unknown policy stays blank and flagged for owner review.",
   "Record the checked date and who checked it; answers expire.",
   "Legal, refund, privacy and warranty wording gets professional review."],
  ["a polished promise the owner never made", "different answers in different places",
   "no checked date", "policy invented to fill a blank"]),
 "10": ("worldbuilding canon cards", "canon-card-index.csv",
  ["card","type","canon_id","locked_fact","state","open_slot","proposed_delta","checked_by"],
  ["One fact per card, with its exact canon ID.",
   "Draft against locked slices only; a conflict bounces once with the exact ID.",
   "Missing detail is [OPEN_SLOT], never a guess that hardens into canon.",
   "New detail is a proposed delta, owner-gated, never an overwrite.",
   "Run the slice test before locking: can a worker build from this card alone?"],
  ["a worker quietly rewriting canon to fit the scene", "franchise names or art",
   "guesses locked as facts", "a delta merged without the owner tap"]),
}

# First-run assignments: planet, seed type, title, job, readiness, domain items.
# Blocked planets stay honest: readiness/preflight/evidence only, no claims.
ASSIGNMENTS = [
 ("command","01","Command HQ Unanswered Signal Callback Queue",
  "no request to headquarters sits unanswered without an owner, a due time and a close", None, [
  "owner request with no named lead — capture the exact words and the time",
  "planet blocker raised in a run — planet, fault, smallest scope that holds it",
  "checker failure waiting on a fix — SKU, exact fails, who remakes it",
  "queue starved of recorded data — which planet, what Ace must bring",
  "freeze needing a clean audit — scope, target, fault, who may unfreeze",
  "handoff with no incoming signature — both names, the unfinished line",
  "drill failure quarantined — drill ID, exact error, example to patch",
  "human gate waiting — rights, rehearsal or owner tap, never decided by AI",
  "R&D candidate at screen — score, kill rule, next proof",
  "visitor question the page could not answer — the question, the true answer owed"]),
 ("social","02","Social Hub Honest Review Ask Scripts",
  "neutral review asks and calm replies a small shop can use without gating", None, [
  "job finished in person","delivery handed over","repair picked up",
  "first visit completed","repeat customer visit","class or session ended",
  "order ready at the counter","service call closed","event night finished",
  "one gentle reminder","a critical review to answer","a mixed review to answer"]),
 ("ebook","09","E-Book Nexus Reader Question Builder",
  "the twenty questions readers actually ask, answered true or flagged", None, [
  "What is this guide for, in one sentence?","Who is it not for?",
  "How long does the first pass take?","What do I need before page one?",
  "Is there a printable version?","Can I use it with my team?",
  "What format are the files?","Does it work on a phone?",
  "What if a link inside breaks?","How are corrections issued?",
  "Is the example real or fictional?","What does it not promise?",
  "Where do I start if I am behind?","Can I skip a chapter?",
  "What do I do when a step does not fit my shop?","Is there a checklist version?",
  "How do I know the answer is current?","What is the refund policy?",
  "Who checked this, and when?","What if I am not happy?"]),
 ("rnd","04","R&D Laboratory Experiment Task Contracts",
  "experiment work specified so a checker can grade it and a loop cannot run forever", None, [
  "hypothesis test — one claim, one measurement, keep or kill verdict",
  "error reproduction — exact steps, expected, actual, smallest failing case",
  "prototype build — spec ID, files owed, depth and limits sections",
  "chaos drill — bounded fault, blast radius, recovery time measured",
  "dream grounding — labelled unverified spark, reality check, mutation budget",
  "candidate screen — gap, recorded data, checker exists, kill rules"]),
 ("pleasure","06","Pleasure Planet Rest Session Attendance Tracker",
  "rest and recovery sessions booked, reminded and honestly counted", None, [
  "quiet room hour","guided stretch session","music listening session",
  "worker load check-in","recovery day planning","breathing practice",
  "shade and water break","slow morning start","evening wind-down",
  "weekly rest review"]),
 ("influencer","07","Influencer World Thirty-Day Shot Calendar",
  "thirty finished short-video days, drafted and never auto-posted", None, [
  "the lost handoff found","one page filled in on camera","proof attached, not promised",
  "the blocker raised early","a named owner for every open item",
  "yesterday checked before today starts","the queue worked Now first",
  "a card read back by the next shift","unknown stays UNKNOWN",
  "the close-out in five minutes"]),
 ("market","05","Consumer Market Evidence Shelf Inventory",
  "what evidence is actually on the shelf, dated and counted, before any claim",
  "READINESS ONLY: needs current sourced evidence; no market claims, prices or demand numbers", [
  "dated source page for the category","destination platform policy page",
  "rights check record","human rehearsal record","owner tap record",
  "listing readiness checklist","file hash manifest","checker report",
  "audience note from a real conversation","competitor format note, ingredients only"]),
 ("m2m","04","M2M Exchange Machine Task Contracts",
  "machine-to-machine work specified as schemas a validator can refuse", None, [
  "intake packet — exact fields, no extras, private data refused",
  "handoff envelope — sender, receiver, hash, receipt owed",
  "schema validation — bounce once with the exact error, then quarantine",
  "capability lookup — registry ID, version, permissions, checker",
  "cargo reroute — NACK never drops cargo, dead-letter medic named",
  "audit append — required fields, evidence hashes, hash chain"]),
 ("veil","10","Veil Symbol Canon Card Deck",
  "original symbols and story facts locked by exact ID, slots left open", None, [
  "place — the sealed door and who may stand before it",
  "person — the named keeper of one key","rule — proof attached, or the door stays shut",
  "object — a card that changes hands only on the record",
  "event — the night the queue went quiet","faction — [OPEN_SLOT] no new faction without the owner tap",
  "machine — a drone with fixed orders and no Spark","saying — motion is never production proof",
  "open slot — the keeper's price, never guessed","contradiction — a draft that rewrites a locked gate",
  "timeline — recorded runs only, no invented past","sensory — color says who, shape says what"]),
 ("farreach","01","Far Reach Missed Cargo Callback Log",
  "no missed cargo signal without a route, an owner and a due time", None, [
  "cargo packet with no receipt — sender, hash, route it should have taken",
  "NACK from a full lane — lane, load, reroute offered",
  "dead-letter item — why it stopped, medic named, next attempt",
  "planet starved of recorded data — what must travel there next",
  "handoff arrived late — depart, arrive, wait if measured",
  "route with no recorded congestion — UNKNOWN, never invented",
  "ship waiting on a lease — task, scope, expiry",
  "duplicate packet — linked, never deleted",
  "quarantined cargo — exact error, who studies it",
  "return trip empty — what checked cargo could ride back"]),
 ("hollow","08","Hollow Depth Sweep Start Finish Checklist",
  "the depth sweep run the same way every time, shallow goods named", None, [
  "open the warehouse record, count drafts","read the limits section of the newest draft",
  "measure characters per goods file","name the three shallowest SKUs",
  "check every draft has a worked example","check traps are product-specific, not filler",
  "flag template wording repeated across designs","record which planets are spec-only",
  "file the sweep with run number and date","hand shallow SKUs to their makers with exact fails",
  "confirm no draft was deleted, only rerouted","confirm cap 79 on every score",
  "confirm rights UNKNOWN everywhere","note what Ace must bring next visit",
  "sign the sweep","leave the Hollow as recorded, not as hoped"]),
 ("assay","03","Assay Provenance Handoff Cards",
  "proof handed from maker to checker to warehouse without a gap", None, [
  "maker to checker","checker to VERA gate","VERA pass to packaging",
  "packaging to warehouse","hash mismatch found","evidence hash changed since audit",
  "rights check owed","human rehearsal owed","owner tap owed",
  "quarantine intake","location ledger append","master audit evidence"]),
 ("proving","06","Proving Ground Rehearsal No-Show Tracker",
  "rehearsal sessions booked and counted, failures kept on the record", None, [
  "human rehearsal of one draft","phone test session","scenario pack run",
  "failure drill","checker calibration","chaos test, bounded",
  "poison-pill test","loop and deadlock test","handoff latency test",
  "recovery time test"]),
 ("almanac","07","Almanac Thirty-Day Count Seal Calendar",
  "thirty days of counts sealed before the answer is known, checked after", None, [
  "warehouse count sealed","shelves filed per planet","drafts capped 79, counted",
  "blockers named, not hidden","prior seal checked in the open",
  "queue length and cursor","hash mismatches, zero or named",
  "drills passed, internal only","human gates still owed","next seal written"]),
 ("patternry","08","Patternry Sewing Readiness Checklist",
  "what must be true before a pattern is claimed, nothing claimed yet",
  "READINESS ONLY: needs real measurements, materials and a sewn test", [
  "measurement fields named, values blank","tape and tools listed, not assumed",
  "material type recorded when it exists","seam allowance field blank for the maker",
  "size range [OPEN_SLOT]","safety topics recorded",
  "test garment plan written","checker named who did not draft it",
  "no physical pattern claimed tested","measurements owed, owner named",
  "materials owed, owner named","sewn test owed, owner named",
  "photos of the test owed","fit notes field blank",
  "sign readiness only","leave blocked said plainly"]),
 ("printforge","08","Print Forge Preflight Readiness Checklist",
  "preflight questions answered before a printer exists, no print claimed",
  "PREFLIGHT ONLY: needs printer, filament and a test print", [
  "file format named","units and scale field blank","wall thickness field blank",
  "overhang note written","support plan [OPEN_SLOT]","filament type owed",
  "printer model owed","test print plan written",
  "no test print claimed","calibration record owed","failed print log ready",
  "safety and ventilation note","checker named who did not model it",
  "hash of the source file recorded","sign preflight only",
  "leave blocked said plainly"]),
]


def _section(t, planet, title, job, items):
    """Domain content for one seed type. Returns (markdown, csv rows, count)."""
    name, _, fields, _, _ = TYPES[t]; rows = [fields]
    if t == "01":
        md = ["## Urgency rules",
          "- Now: work stops or a person is waiting. Due inside the hour, lead named.",
          "- Today: owed before close. Due time written, not implied.",
          "- Next business day: real, dated, and still owned. Never a bin.",
          "- Overdue Now rows escalate to the lead; the row is never quietly re-dated.",
          "", "## Signal kinds this queue catches"]
        md += [f"- {i}" for i in items]
        md += ["", "## Callback words (plain, honest)",
          "- Open: \"I found your signal from [time]. I own it now. Here is what happens next.\"",
          "- Blocked: \"This is blocked on [exact thing]. I will update you by [due time].\"",
          "- Close: \"Done: [outcome]. Proof is attached. Next step is [step], owned by [name].\""]
        for n, i in enumerate(items[:3], 1):
            rows.append([f"FICTIONAL-{n}", "2026-12-16 09:0%d" % n, i.split(" — ")[0],
              "fictional", "labelled example, delete before use", ["Now","Today","Next business day"][n-1],
              "Lead", "2026-12-16 10:00", "1", "yes" if n < 3 else "no",
              "answered" if n < 3 else "", "named next step", "2026-12-16 09:40" if n < 3 else ""])
        rows += [[""]*len(fields) for _ in range(30)]; return "\n".join(md), rows, len(items)
    if t == "02":
        md = ["## The rules, before any script",
          "- Same neutral ask, same link, everyone. No gating, no incentives, no rating demand.",
          "- One reminder maximum. Do-not-ask-again is honored forever.",
          "- Verify the destination platform policy before any use; policies change.",
          "", "## Scripts by moment"]
        for i in items:
            md += [f"### {i.title()}",
              f"- Text: \"Thanks for coming in. An honest review, whatever your experience was, helps the next person: [same link for everyone].\"",
              f"- In person: \"If you leave a review, say it straight, good or bad. The link is the same one we give everybody.\"",
              f"- If something went wrong: \"Tell us here so we can fix it, and the review link is still yours either way.\""]
        md += ["", "## Calm replies",
          "- Critical: \"You are right to call that out. Here is what we changed: [true change].\"",
          "- Mixed: \"Thanks for the straight answer. The part that missed is on our list: [item].\"",
          "- Kind: \"Thank you. We will keep doing [the specific thing they named].\""]
        rows += [[""]*len(fields) for _ in range(30)]; return "\n".join(md), rows, len(items)*3+3
    if t == "03":
        md = ["## The cards"]
        for n, i in enumerate(items, 1):
            md += [f"### Card {n}. {i.title()}",
              "- What happened: ____", "- Unfinished (its own line): ____",
              "- Owner: ____  Next action: ____  Due: ____",
              "- Proof attached (hash, file, or UNKNOWN): ____",
              "- Signed out: ____  Signed in: ____  Read back: yes / no"]
            rows.append([i] + [""]*(len(fields)-1))
        return "\n".join(md), rows, len(items)
    if t == "04":
        md = ["## The contract spine",
          "Goal. Inputs, exact. Constraints. Exact output. Pass/fail checks a separate "
          "checker can grade. Unknowns, UNKNOWN or [OPEN_SLOT]. Escalation at three strikes. "
          "This is a work specification, never a legal contract.", "", "## Templates"]
        for i in items:
            k, _, d = i.partition(" — ")
            md += [f"### {k.title()}", f"- Goal: {d}.",
              "- Inputs: recorded IDs and files only; missing input stops the job.",
              "- Constraints: no private data, no invented numbers, maker is not checker.",
              "- Exact output: the named files, hashes, and one honest limits section.",
              "- Pass/fail: schema exact, checks counted, gates capped 79.",
              "- Unknowns: listed, never guessed. Escalation: three strikes to a human."]
            rows.append([k, d, "recorded IDs only", "no private data; no invented numbers",
              "named files + hashes", "schema exact; counted; capped 79", "UNKNOWN listed",
              "3 strikes to human"])
        md += ["", "## Worked examples (fictional, labelled)",
          "- Good: packet names its unknowns and stops before inventing a number. PASS.",
          "- Refused: \"make it good, use your judgment\" with no checks. Refused, missing "
          "fields named: inputs, constraints, output, checks, unknowns, escalation."]
        return "\n".join(md), rows, len(items)
    if t == "05":
        md = ["## What is on the shelf, and what is not",
          "Counted by hand, dated, formula-driven. A missing item reads OUT in the open; "
          "nothing here invents a price, a demand number or a claim.", "",
          "## Items tracked"] + [f"- {i}" for i in items] + ["",
          "## Formulas (live in the CSV)",
          "- status: blank stays blank; 0 is OUT; at or under minimum is LOW; else OK.",
          "- gap_to_target: target minus on hand, never below zero.",
          "- CSV keeps formulas as text until opened in a spreadsheet; save as a workbook."]
        for n, i in enumerate(items, 1):
            r = n + 1
            rows.append([f"EV-{n:02d}", i, planet, "", "1", "1",
              f'=IF(D{r}="","",IF(D{r}<=0,"OUT",IF(D{r}<=E{r},"LOW","OK")))',
              f'=IF(D{r}="","",MAX(F{r}-D{r},0))', "", "", "bring current sourced evidence"])
        for n in range(len(items)+1, 31):
            r = n + 1
            rows.append(["", "", "", "", "", "",
              f'=IF(D{r}="","",IF(D{r}<=0,"OUT",IF(D{r}<=E{r},"LOW","OK")))',
              f'=IF(D{r}="","",MAX(F{r}-D{r},0))', "", "", ""])
        return "\n".join(md), rows, len(items)
    if t == "06":
        md = ["## Booking kinds tracked"] + [f"- {i}" for i in items] + ["",
          "## Reminder scripts (kind, plain, consent first)",
          "- At booking: \"You are booked for [time]. Reply here if that stops working.\"",
          "- 48 hours: \"Still good for [time]? One word back helps us plan.\"",
          "- Day before: \"Tomorrow at [time]. Bring [the one thing needed].\"",
          "- Morning of: \"Today at [time]. We are ready when you are.\"",
          "- After a no-show: \"We missed you. No lecture. Want a new time?\"",
          "- After a late start: \"Glad you made it. Earlier helps next time.\"",
          "", "## The weekly math",
          "Rate = no-shows / booked x 100. Fictional example, labelled: 3 / 20 x 100 = 15.0%. "
          "Test ONE change for seven days, compare, keep or drop it. Fees and messages need "
          "the owner's lawful policy and consent; this tracker decides neither."]
        for n, i in enumerate(items[:3], 1):
            rows.append([f"FICTIONAL-{n}", "2026-12-16 10:00", i, "yes", "yes",
              "yes" if n < 3 else "no", "yes" if n == 1 else "no", "10" if n == 2 else "0",
              "" if n == 1 else "labelled example", "yes" if n == 3 else "", "delete before use"])
        rows += [[""]*len(fields) for _ in range(30)]; return "\n".join(md), rows, len(items)
    if t == "07":
        angles = [("proof", "show the finished thing, close up", "See it done:"),
                  ("process", "hands doing the one step people skip", "The step nobody shows:"),
                  ("people", "the named owner saying it plain", "One owner, one next step:")]
        md = ["## Thirty finished days", ""]
        for day in range(1, 31):
            theme = items[(day-1) % len(items)]; a = angles[(day-1)//len(items) % 3]
            hook = f"{a[2]} {theme}"
            rows.append([str(day), theme, a[0] + " short video", hook, a[1],
              f"{theme.capitalize()} — [true detail only, delete what is not true]",
              "Tell us which step your shop skips", ""])
            md.append(f"- Day {day} ({a[0]}): {hook}. Show: {a[1]}.")
        md += ["", "Draft only, never auto-posted. Permission before posting a person, "
               "captions on video, no music or image rights bundled."]
        return "\n".join(md), rows, 30
    if t == "08":
        half = len(items)//2
        md = ["## Opening, in walking order"]
        for n, i in enumerate(items[:half], 1):
            md.append(f"{n}. [ ] {i}  Initials ____  Time ____")
            rows.append(["opening", str(n), i, "", "", "", ""])
        md += ["", "## Closing, in walking order"]
        for n, i in enumerate(items[half:], 1):
            md.append(f"{n}. [ ] {i}  Initials ____  Time ____")
            rows.append(["closing", str(n), i, "", "", "", ""])
        md += ["", "## Make it stick",
          "Laminate it, same place, lead initials. A blocked check gets a note and an "
          "owner. Temperatures and sanitation stay blank fields for the owner's local rules."]
        return "\n".join(md), rows, len(items)
    if t == "09":
        md = ["## The worksheet",
          "Say the true answer out loud first. Unknown policy stays blank and flagged.", ""]
        for n, q in enumerate(items, 1):
            flag = "owner-review" if any(w in q.lower() for w in ("refund", "not happy")) else ""
            md += [f"### {n}. {q}", "- True answer: ____",
                   f"- Checked date: ____  Checked by: ____{('  FLAG: ' + flag) if flag else ''}"]
            rows.append([str(n), q, "", "", "", "", flag])
        md += ["", "## Answer template",
          "\"[True fact]. [What it means for you]. [One next step].\" Fill the brackets, "
          "delete what is not true, same answer everywhere."]
        return "\n".join(md), rows, len(items)
    if t == "10":
        md = ["## The deck: twelve types, two cards each", ""]
        n = 0
        for i in items:
            kind, _, d = i.partition(" — ")
            for copy in ("locked slice", "draft against the slice"):
                n += 1
                md += [f"### Card {n}. {kind.title()} ({copy})",
                  f"- Fact or slot: {d}.",
                  "- Canon ID: ____  State: locked / draft / proposed delta",
                  "- [OPEN_SLOT] stays open; a conflict bounces once with the exact ID."]
                rows.append([str(n), kind, "", d, copy, "", "", ""])
        md += ["", "Original material only: no franchise names, rules or art. "
               "New detail is a proposed delta, owner-gated."]
        return "\n".join(md), rows, n
    raise KeyError(t)


def _csv_text(rows):
    buf = io.StringIO(); csv.writer(buf).writerows(rows); return buf.getvalue()

def canon_slice(state, planet):
    ids = ["canon:product-remix", "canon:gates", "canon:checker",
           "canon:ingredients", "canon:truth", f"planet:{planet}"]
    return ids, UB.slice_canon(UB.canon(state), ids)  # unknown ID refuses the job

def build_content(a, maker, checker, organizers, run, slice_ids):
    """All delivered file contents for one assignment. Deterministic."""
    planet, t, title, job, readiness, items = a
    name, csv_name, fields, steps, traps = TYPES[t]
    section, rows, count = _section(t, planet, title, job, items)
    drill = next(d for d in DRILLS.build(write=False)["drills"] if d["drill_id"] == f"PD10-{t}")
    ready = f"\n**{readiness}.**\n" if readiness else ""
    md = (f"# {title}\n\nJob: {job}. Product-Remix Drill, first run: the seed "
      f"\"{name}\" (PD10-{t}) remixed for {planet} in its own domain.{ready}\n"
      "## How to use it\n" + "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps))
      + f"\n\n{section}\n\n## Traps this page prevents\n"
      + "\n".join(f"- {x}" for x in traps)
      + "\n\n## Limits\nDraft from the OC factory, run " + str(run) + ". Human rehearsal "
        "not done. Rights UNKNOWN. Not buyer-ready, not priced, not published, not sold. "
        "It records and guides work; it does not decide money, safety, medical or legal "
        "questions. Fictional examples are labelled; no private data.\n"
      + f"\nProvenance: Product-Remix Drill (canon:product-remix), seed PD10-{t} {name}, "
        f"planet {planet}, locked canon slice {', '.join(slice_ids)}. Ace authored the "
        "template, recipe and assignment in factory/product_remix.py; deterministic OC "
        "factory code generated, checked and packaged these files in run " + str(run) +
        ". No desk file was copied. No live smaller model ran.\n")
    cheat = (f"# Cheat sheet and recipe — {title}\n\nSeed: PD10-{t} {name}. "
      f"Planet slice: {', '.join(slice_ids)}. Organizers on record: "
      f"{', '.join(organizers) or 'UNKNOWN'} (intake and rollup, hand in hand with the "
      "libraries, separate species). Checker is never the maker; VERA Threshold grades "
      "PASS or FAIL without rewriting, three strikes to a human.\n\n## Exact steps\n"
      + "\n".join(f"{i+1}. {s}" for i, s in enumerate(drill["generate"]["steps"]))
      + "\n\n## Acceptance checks\n"
      + "\n".join(f"- {c}" for c in drill["grade"]["acceptanceChecks"])
      + "\n\n## Remix recipe (reusable)\n"
      + "\n".join(f"{i+1}. {s}" for i, s in enumerate(drill["duplicationRecipe"]))
      + f"\n\nDomain rule for {planet}: remix the process in this planet's named job, "
        "never relabel the seed. Blocked inputs stay readiness-only and said plainly.\n")
    ai = {"schema": "oc-factory-goods/1", "title": title, "planet": planet,
      "design": f"product_remix_{t}", "seedType": t, "seedName": name,
      "drill": f"PD10-{t}", "method": "canon:product-remix", "firstRun": True,
      "fields": fields, "job": job, "steps": steps, "traps": traps,
      "contentCount": count, "csvFile": csv_name, "csvRows": len(rows) - 1,
      "canonSlice": slice_ids, "organizers": organizers,
      "libraries": "planet library + hq-master-archive pointers; Organizers separate",
      "readiness": readiness or "draft", "makerRole": maker, "checkerRole": checker,
      "vera": "VERA Threshold PASS/FAIL, no rewrite, 3 strikes to MARLO Outway or human",
      "honestSplit": METHOD["honestSplit"], "factoryRun": run,
      "state": "draft_needs_review", "humanRehearsal": "not_done",
      "rights": "UNKNOWN", "buyerReady": False, "price": "not locked", "sales": 0}
    files = {"goods.md": md, csv_name: _csv_text(rows), "cheat-sheet-recipe.md": cheat,
      "goods.html": "<!doctype html><meta charset=utf-8><title>" + html.escape(title)
        + "</title><style>body{font-family:system-ui;max-width:800px;margin:24px auto;"
          "line-height:1.55;padding:0 16px}@media print{body{margin:0}}</style>"
          "<pre style='white-space:pre-wrap;font:inherit'>" + html.escape(md) + "</pre>",
      "goods.ai.json": json.dumps(ai, indent=2) + "\n",
      "RIGHTS-PROVENANCE.md": f"# Rights and provenance — {title}\n\nOriginal procedural "
        "text generated by OC factory code from an Ace-authored template; outside material "
        "was ingredients only, no seller text, layout, art, name or brand copied. Rights "
        "UNKNOWN pending a human check. Human rehearsal not done. Owner tap not given. "
        "Not buyer-ready, listed, priced or sold.\n"}
    return files, ai

def check_product(out, hashes, ai, maker, checker, sha):
    """Independent checker: hashes, parse, counts, screens, gates."""
    fails = []
    if maker == checker: fails.append("maker_is_checker")
    for n, h in hashes.items():
        if not (out/n).exists() or sha((out/n).read_bytes()) != h: fails.append("hash:" + n)
    md = (out/"goods.md").read_text() if (out/"goods.md").exists() else ""
    for need in ("## How to use it", "## Limits", "Provenance:", "Not buyer-ready",
                 "canon:product-remix", "No desk file was copied"):
        if need not in md: fails.append("missing:" + need)
    if len(md) < 1500: fails.append("too_shallow")
    if PRIVATE.search(md): fails.append("private")
    if ai["readiness"] != "draft" and ai["readiness"] not in md: fails.append("readiness_unlabelled")
    try:
        rows = list(csv.reader(io.StringIO((out/ai["csvFile"]).read_text())))
        if rows[0] != ai["fields"]: fails.append("csv_header")
        if any(len(r) != len(ai["fields"]) for r in rows): fails.append("csv_widths")
        if len(rows) - 1 != ai["csvRows"]: fails.append("csv_count")
    except Exception: fails.append("csv_unparseable")
    try:
        back = json.loads((out/"goods.ai.json").read_text())
        if back["buyerReady"] is not False or back["rights"] != "UNKNOWN": fails.append("gates")
    except Exception: fails.append("bad_ai_json")
    if "<!doctype html>" not in (out/"goods.html").read_text()[:20]: fails.append("bad_html")
    if ai["seedType"] == "02" and any(g in md.lower() for g in GATING): fails.append("review_gating")
    if ai["seedType"] == "05" and "=IF(" not in (out/ai["csvFile"]).read_text(): fails.append("no_formulas")
    if ai["seedType"] == "07" and ai["contentCount"] != 30: fails.append("not_30_days")
    if ai["seedType"] == "10" and ai["contentCount"] != 24: fails.append("not_24_cards")
    return fails

def run_product_remix(state, designs, fac, ware, sha, cap=120, assignments=ASSIGNMENTS):
    """The factory lane. Idempotent by combo; Dropworld refused, cap held."""
    import audit_freeze as af
    run = state["runs"]; done = {x["combo"] for x in state["warehouse"]}
    first = {}
    for d in designs: first.setdefault(d["planet"], d)
    people = json.loads((fac/"information_organizers.json").read_text())["species"]["people"]
    seed = DRILLS.build(write=False)  # the 10 seed drills rerun inside the factory
    made, failures, skipped = [], [], []
    for a in assignments:
        planet, t, title = a[0], a[1], a[2]
        combo = f"product-remix|{planet}|PD10-{t}"
        if planet == "dropworld": skipped.append({"planet": planet, "why": "sealed"}); continue
        if combo in done: skipped.append({"planet": planet, "why": "already in warehouse"}); continue
        if af.is_frozen(state, "planet", planet) or af.is_frozen(state, "lane", "production"):
            skipped.append({"planet": planet, "why": "frozen by Iceman"}); continue
        if len(state["warehouse"]) >= cap:
            skipped.append({"planet": planet, "why": "warehouse cap"}); continue
        d = first[planet]; maker, checker = d["maker"], d["checker"]
        if maker == checker: checker = "SEAL-1" if maker != "SEAL-1" else "ATLAS"
        organizers = [p["name"] for p in people if p["planet"] == planet]
        slice_ids, _ = canon_slice(state, planet)
        sku = "OCF-" + sha(combo)[:8].upper(); out = ware / sku
        loc = LOC.Recorder(sku, "product-remix factory package", run=run)
        loc.event("remix_assignment", "Ace", "teacher", "command", "command works",
                  route="product-remix lane", note="Ace template and recipe; locked canon slice")
        contents, ai = build_content(a, maker, checker, organizers, run, slice_ids)
        out.mkdir(parents=True, exist_ok=True); hashes = {}
        for n, c in contents.items():
            (out/n).write_text(c); hashes[n] = sha((out/n).read_bytes())
        loc.event("make", maker, "maker role", planet, planet + " works",
                  route="product-remix lane", note="deterministic factory code generated the files")
        fails = check_product(out, hashes, ai, maker, checker, sha)
        evidence, drill_ok = DRILLS.execute(t)
        if not drill_ok: fails.append("seed_drill_failed")
        loc.event("check", checker, "checker role", "assay", "assay works",
                  route="verification pipeline", note="independent checker plus VERA gate")
        vera = "PASS" if not fails else "FAIL"
        if fails:
            failures.append({"sku": sku, "combo": combo, "fails": fails, "run": run})
            shutil.rmtree(out, ignore_errors=True); continue
        loc.event("package_warehouse", "PACK-1", "packager", planet, planet + " warehouse",
                  route="packaging pipeline")
        prior = [x for e in LOC.load_ledger()["entries"] for x in e["record"]["transitions"]]
        rec = loc.record(hashes, prior); assert not LOC.verify_record(rec)
        (out/"location.json").write_text(json.dumps(rec, indent=2) + "\n")
        manifest = {"sku": sku, "combo": combo, "title": title, "planet": planet,
          "design": f"product_remix_{t}", "maker": maker, "checker": checker,
          "locals": "locals:" + planet, "score_capped": 79,
          "state": "draft_needs_review", "buyerReady": False,
          "humanRehearsal": "not_done", "rights": "UNKNOWN", "files": hashes,
          "run": run, "location": {"recordHash": rec["recordHash"], "file": "location.json",
            "events": len(rec["events"]), "transitions": len(rec["transitions"])},
          "productRemix": {"method": "canon:product-remix", "firstRun": True,
            "seedType": t, "seedName": TYPES[t][0], "drill": f"PD10-{t}",
            "drillEvidence": evidence, "drillInternal": "PASS",
            "canonSlice": slice_ids, "organizers": organizers,
            "libraries": ai["libraries"], "vera": vera, "veraSeat": "VERA Threshold",
            "contentCount": ai["contentCount"], "readiness": ai["readiness"],
            "honestSplit": METHOD["honestSplit"],
            "cameFrom": f"OC factory run {run}, factory/product_remix.py lane in "
                        "factory/run_factory.py; no desk file copied"}}
        (out/"manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        LOC.append_ledger(rec); done.add(combo)
        state["warehouse"].append(manifest); made.append(manifest)
    record = {"run": run, "method": METHOD, "made": [m["sku"] for m in made],
      "planets": [m["planet"] for m in made],
      "seedTypesCovered": sorted({m["productRemix"]["seedType"] for m in
        state["warehouse"] if m.get("productRemix")}),
      "seedDrills": seed["counts"], "failures": failures, "skipped": skipped,
      "dropworld": "sealed, none", "buyerReady": 0, "sales": 0}
    block = state.setdefault("productRemix", {"method": METHOD, "runs": []})
    block["method"] = METHOD; block["runs"] = (block["runs"] + [record])[-20:]
    if made:
        (fac/"product_remix.json").write_text(json.dumps(
          {"schema": "oc-product-remix-v1", "method": METHOD, "lastRun": record,
           "warehouse": [{k: m[k] for k in ("sku","planet","title","maker","checker","run")}
                         | {"seedType": m["productRemix"]["seedType"],
                            "readiness": m["productRemix"]["readiness"],
                            "files": sorted(m["files"])}
                         for m in state["warehouse"] if m.get("productRemix")]},
          indent=1, sort_keys=True) + "\n")
        (fac/"PRODUCT-REMIX.md").write_text(
          "# Product-Remix Drill — standing method\n\n" + METHOD["honestSplit"] + "\n\n"
          + "\n".join(f"{i+1}. {s}" for i, s in enumerate(METHOD["steps"]))
          + f"\n\n## First run: factory run {run}\n\n"
          + "\n".join(f"- {m['sku']} · {m['planet']} · PD10-{m['productRemix']['seedType']} "
                      f"{m['title']} · {m['maker']} -> {m['checker']} · VERA "
                      f"{m['productRemix']['vera']} · 79 capped"
                      + (f" · {m['productRemix']['readiness']}"
                         if m['productRemix']['readiness'] != "draft" else "")
                      for m in state["warehouse"] if m.get("productRemix"))
          + "\n\nDropworld sealed, none. Rights UNKNOWN, human rehearsal not done, "
            "0 buyer-ready, 0 sales. No desk file copied; no live smaller model ran.\n")
    return made, record
