# Agent QA Bouncer Kit

For anyone whose AI drafts loop forever. Job: a bouncer that grades PASS or FAIL without rewriting, locks a pass, and escalates at three strikes.

New, OC-native and towards the future: built from recorded Orbital Command systems, not a generic template and not a copy of anybody's product.

## How to use it
1. Write the checklist before the draft, in checks a stranger can grade.
2. The bouncer grades only; rewriting is the maker's job.
3. PASS locks the version out of drafting.
4. Schema failure bounces once with the exact error, then quarantine.
5. Three content strikes escalate the best version to a supervisor or human.

## The work
- **Checklist card** — schema, sections, counts, screens, gates.
- **Verdict card** — PASS or FAIL, exact fails, no soft maybe.
- **Strike card** — attempt number, what changed since last time.
- **Lock card** — passed version hash, drafting closed.
- **Bounce card** — exact field path and error, one bounce only.
- **Quarantine card** — second failure, cargo kept, medic named.
- **Escalation card** — best version, strikes, human decision owed.
- **Confidence card** — a signal for internal routing, never proof.
- **Example card** — good, bad plus fix, and the check that catches it.
- **Loop card** — same failure twice means change one variable or stop.

## The sheet
`qa-bouncer.csv` fields, in order: job, maker, bouncer, checklist, verdict, exact_fails, strikes, route, locked_version. `route` is a live formula, never a hand-typed answer. CSV keeps formulas as text until opened in a spreadsheet; save as a workbook to keep them live.

## Material it came from
- MAT-8aa2831055 · Combinatorial testing for software: An adaptation of design of experiments · https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=910783 · untrusted-web-reference-titles-urls-only
- MAT-70f29a130c · Introduction to Combinatorial Testing · https://doczz.net/doc/7895104/introduction-to-combinatorial-testing · untrusted-web-reference-titles-urls-only
- Internal recorded systems: factory/quality_gate.py, factory/draft_exit.json.
- Organizers: BRAMME Drills, LOTTA Fails cleaned, deduped and tainted the packet; Echo checked it, VERA graded it, the libraries indexed the pointers.

## Traps this kit prevents
- the bouncer quietly fixing the work
- exhaustion degraded into a pass
- maker checking own work
- confidence sold as a quality score

## Limits
Draft from the OC factory, run 16. Human rehearsal not done. Rights UNKNOWN. Not buyer-ready, not priced, not published, not sold. No market demand claim. It records and guides work; it does not decide money, safety, medical or legal questions. No private data.

Provenance: Ace production manifest PM-05 (canon:production-manifest), material supply line (canon:material-supply), planet proving, locked canon slice canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:proving. Ace authored the manifest and template in factory/production_manifest.py; deterministic OC factory code executed, checked and packaged these files in run 16. No live smaller model ran. Web summaries were not copied.
