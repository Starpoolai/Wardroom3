"""Ace conductor orders, 2026-12-15. Supreme Grand Architect sets vision
and tempo; Ace cues planets down there. Deterministic selection, gates decide.
Ingredients from dated public sources; our recipe, no wording/products copied.
"""
CHECKED="2026-12-15 7:47 PM PST"
SOURCES=[
 {"name":"Census BTOS reading, updated 2026-12-04; collection 2026-11-16 to 2026-11-29",
  "url":"https://pearset.com/blog/census-ai-use-small-business-2026.html",
  "fact":"24.6% of US businesses used AI in prior two weeks; 23.2% with 1-4 employees; 28.3% expected use within six months",
  "use":"small firms need plain first steps, human oversight, not giant systems"},
 {"name":"SBA SCORE Utah, 2026-12-03",
  "url":"https://legacy.sba.gov/event/91120",
  "fact":"current small-business training: follow-ups, quotes, social scheduling, customer inquiries, privacy, safeguards, 30-day plan",
  "use":"intake, rules, scenarios, content and rehearsal before decoration"},
 {"name":"Etsy Seller Trend Report Fall/Winter 2026, 2026-10-14; data as of 2026-09-14",
  "url":"https://www.etsy.com/seller-handbook/article/1521255894814",
  "fact":"DIY activities +8,500% and beginner sewing patterns +125% in Etsy search/sales comparison",
  "use":"creative/physical lanes prepare original beginner kits, but physical proof and rights still gate them"},
 {"name":"Census AI supplement working paper 2026",
  "url":"https://www.census.gov/library/working-papers/2026/adrm/CES-WP-26-25.html",
  "fact":"most adopting firms use AI in three or fewer functions; sales/marketing and strategy lead",
  "use":"one job, one buyer, few functions, measurable rehearsal"}]
# Product score: audience movements, designs in cue order.
AUDIENCES=["a solo owner","a two-person shop","a busy dispatcher","a field crew",
 "a market stall","a new hire","a night-shift lead","a small clinic desk"]
PRIORITY=["intake_kit","rules_template","scenario_pack","handoff_cards",
 "aeo_skeleton","listing_readiness","rehearsal_report","content_calendar",
 "shot_list","provenance_passport","standup_decision_log","evidence_dossier"]
HOLD={"symbol_cards","story_prompt_deck","route_planner","depth_map_sheet",
 "expedition_checklist","forecast_seal_log","capsule_custody_log","sealed_index",
 "guide_workbook","hash_ledger","journey_log","weekly_count"}
PLANETS={
 "command":"cue owners, handoffs, decisions; stop work with no owner/next step",
 "social":"approved facts into AEO/content drafts; replies only under Social Moon gates",
 "ebook":"turn proved kits into short accessible guides; no blank workbook first",
 "rnd":"one hypothesis, measurement, keep/kill; prototype only from recorded need",
 "pleasure":"rest, load and recovery; no medical claims",
 "influencer":"shot lists and consistency for real offers; draft only, never post",
 "market":"dated competitor/evidence rows only; no invented demand, price or sales",
 "m2m":"intake schemas, helper rules, JSON; private data stays out",
 "veil":"original creative ingredients for a named product; no orphan decks",
 "farreach":"routes, dispatch and delivery handoffs tied to field work",
 "hollow":"depth, risk and expedition checks tied to a real job",
 "assay":"provenance, hashes, rights UNKNOWN until proved",
 "proving":"scenarios, rehearsal forms, failure drills; checker independent",
 "almanac":"counts and timing from recorded data; forecasts sealed and scored",
 "patternry":"beginner pattern preparation; blocked until physical test",
 "printforge":"print packets and test logs; blocked until physical test",
 "dropworld":"sealed custody only; no recorded data, no new shallow blanks"}
TEAMS=[
 {"name":"Trust Desk Core","planets":["m2m","proving","command","assay"],
  "product":"intake + rules + scenarios + handoff + provenance",
  "handoff":"M2M schema -> Proving attacks it -> Command names owner -> Assay seals hashes"},
 {"name":"Storefront","planets":["social","market","influencer","ebook"],
  "product":"AEO skeleton + dated evidence + shot list + short guide",
  "handoff":"Market evidence -> Social facts -> Influencer shots -> E-Book guide"},
 {"name":"Daily Operations","planets":["command","almanac","farreach","pleasure"],
  "product":"standup, counts, dispatch handoffs, recovery load",
  "handoff":"Almanac counts -> Far Reach route -> Command owner -> Pleasure load check"},
 {"name":"Creative Originals","planets":["veil","hollow","influencer","rnd"],
  "product":"original creative kit tied to one buyer and one use",
  "handoff":"R&D hypothesis -> Veil/Hollow form -> Influencer presentation -> Proving gate"},
 {"name":"Physical Proof","planets":["patternry","printforge","rnd","proving"],
  "product":"beginner pattern/print packet, template only until made",
  "handoff":"Patternry/Print Forge -> R&D measurement -> Proving physical rehearsal"},
 {"name":"Sealed Trust","planets":["dropworld","assay","m2m","command"],
  "product":"custody and provenance with no private contents",
  "handoff":"Dropworld seal -> M2M schema -> Assay hash -> Command custody owner"}]
QUALITY=["one buyer, one job, one measurable finish","design-specific fields, steps, labelled fictional example, traps",
 "no duplicate/shallow blank","maker != checker; similarity and hash gates stay",
 "79 capped until human rehearsal, rights clear, owner approval",
 "no price, sale, publish, post, medical/legal/money decision by factory",
 "debrief and peer teach-back every run; off-key work stops, fixes, never lowers checker"]

def ordered_combos(by_combo,done):
    return [f"{d}|{a}" for a in AUDIENCES for d in PRIORITY
            if f"{d}|{a}" in by_combo and f"{d}|{a}" not in done]

def conductor(state,made):
    made_planets={m["planet"] for m in made}
    receipts=[]
    for t in TEAMS:
        active=sorted(made_planets & set(t["planets"]))
        receipts.append({**t,"status":"active" if active else "standby",
          "entered":active,"skus":[m["sku"] for m in made if m["planet"] in t["planets"]],
          "reason":"cued by this run" if active else "waiting for its movement; no fake motion"})
    return {"schema":"oc-ace-conductor/1","checked":CHECKED,
      "score":"Supreme Grand Architect sets vision and tempo; Ace is conductor down there",
      "cue":"Ace orders choose the product; Climate Chip chooses combination; gates decide",
      "priority":PRIORITY,"hold":sorted(HOLD),"planets":PLANETS,
      "crossPlanetTeams":receipts,"quality":QUALITY,"sources":SOURCES,
      "stopFix":"off-key, duplicate, shallow, private or unproved work stops for repair",
      "cycle":cycle(state,made),"secrecy":"inside OC only Supreme Grand Architect; no personal details"}

CYCLE=["cue","make","check","trade/handoff to another planet","improve/package","audit","rest/report","stop"]
PRODUCT_MATH={
 "designsTotal":34,"designsEnabled":29,"audiences":8,"priorityDesigns":12,
 "individualEnabled":"29 x 8 = 232","individualPriority":"12 x 8 = 96",
 "crossBundles":"6 teams x 8 audiences = 48",
 "meaningfulEnabled":"232 + 48 = 280","meaningfulPriority":"96 + 48 = 144",
 "tradeRoutes":"17 x 16 = 272 directed planet routes",
 "agents":"22 named makers, 4 named checkers in designs.json; maker/checker are assigned, not free multipliers",
 "climate":"3 characters x 7 skins x 7 tones x 7 voices x 70 temperatures = 72,030",
 "math":"10 primary x 9 secondary = 90",
 "theoreticalStyled":"232 x 72,030 x 90 = 1,503,986,400 combinations",
 "honest":"Climate/math change combination and routing, not yet the goods text, so 1.5 billion is not 1.5 billion products. Meaningful now: 280 enabled targets, 144 priority."}
def cycle(state,made):
    trades=[]
    for m in made:
        team=next((t for t in TEAMS if m["planet"] in t["planets"]),TEAMS[0])
        i=team["planets"].index(m["planet"]); to=team["planets"][(i+1)%len(team["planets"])]
        trades.append({"sku":m["sku"],"from":m["planet"],"to":to,"team":team["name"],
          "cargo":"checked draft + manifest + hashes","nextJob":PLANETS[to],
          "orbitals":"internal receipt only, no dollars, no sale"})
    return {"steps":CYCLE,"trades":trades,"finite":True,
      "repeat":"only a new owner/Ace conductor cue or one scheduled factory cycle; no infinite loop",
      "maxDraftsPerCycle":3,"productMath":PRODUCT_MATH}
