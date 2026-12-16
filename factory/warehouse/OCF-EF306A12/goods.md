# Agent Handoff Passport

For teams handing work between AI agents and people. Job: one passport per handoff so the receiver knows the task, state, sources, limits and what must stay behind.

New, OC-native and towards the future: built from recorded Orbital Command systems, not a generic template and not a copy of anybody's product.

## How to use it
1. Fill the passport before the handoff, never from memory after it.
2. Name what is known, what is UNKNOWN and what must stay behind.
3. The receiver receipts it or refuses it with the exact missing field.
4. Authority never travels by implication: approvals are named or absent.
5. Close only with an outcome hash or a named next step.

## The work
- **Task stamp** — one sentence the receiver can act on without the whole history.
- **State stamp** — done, not done, UNKNOWN, in three separate lines.
- **Source stamp** — evidence IDs the receiver may rely on, taint included.
- **Constraint stamp** — budget, deadline, forbidden actions, stop rule.
- **Withheld stamp** — private or irrelevant context deliberately not sent.
- **Authority stamp** — who approved what, or NO APPROVAL in plain words.
- **Receipt stamp** — received, refused with why, or quarantined.
- **Freshness stamp** — how old the input data is and when it expires.
- **Rejection stamp** — bounce once with the exact error, then quarantine.
- **Close stamp** — outcome, hash, next owner, lessons filed.

## The sheet
`handoff-passports.csv` fields, in order: passport, task, sender, receiver, state, sources_allowed, constraints, withheld, sent_at, receipt_received, days_open, next_step. `days_open` is a live formula, never a hand-typed answer. CSV keeps formulas as text until opened in a spreadsheet; save as a workbook to keep them live.

## Material it came from
- MAT-b2ea018899 · Incident management · https://en.wikipedia.org/wiki/Incident_management · untrusted-web-reference-titles-urls-only
- MAT-32f11b5499 · Escalation · https://en.wikipedia.org/wiki/Escalation · untrusted-web-reference-titles-urls-only
- MAT-ba57a7a3f3 · Service-level agreement · https://en.wikipedia.org/wiki/Service-level_agreement · untrusted-web-reference-titles-urls-only
- MAT-9e2fd894d1 · Decision table · https://en.wikipedia.org/wiki/Decision_table · untrusted-web-reference-titles-urls-only
- MAT-b7dc9f4d54 · SI Risk Management Framework | NIST · https://www.nist.gov/itl/ai-risk-management-framework · untrusted-web-reference-titles-urls-only
- MAT-f01a69c6c3 · OWASP Top 10 for Large Language Model Applications | OWASP Foundation · https://owasp.org/www-project-top-10-for-large-language-model-applications/ · untrusted-web-reference-titles-urls-only
- Internal recorded systems: factory/rerouting.py, factory/location.py.
- Organizers: TESSA Intake, NOOR Rollup cleaned, deduped and tainted the packet; Echo checked it, VERA graded it, the libraries indexed the pointers.

## Traps this kit prevents
- a chat transcript dumped as a handoff
- UNKNOWN quietly filled with a guess
- authority implied by tone
- private context travelling because nobody cut it

## Limits
Draft from the OC factory, run 16. Human rehearsal not done. Rights UNKNOWN. Not buyer-ready, not priced, not published, not sold. No market demand claim. It records and guides work; it does not decide money, safety, medical or legal questions. No private data.

Provenance: Ace production manifest PM-01 (canon:production-manifest), material supply line (canon:material-supply), planet command, locked canon slice canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:command. Ace authored the manifest and template in factory/production_manifest.py; deterministic OC factory code executed, checked and packaged these files in run 16. No live smaller model ran. Web summaries were not copied.
