# Color-Shape Routing Board

For teams routing work between many agents, lanes or rooms. Job: color says who and how hard, shape says what and how it connects; the ledger and gates still decide.

New, OC-native and towards the future: built from recorded Orbital Command systems, not a generic template and not a copy of anybody's product.

## How to use it
1. Color routes first; the recorded ledger always decides.
2. One color per owner, one shape per kind of work.
3. A recolor is a state change and needs checker proof.
4. Color-blind safe: shape and label carry the same meaning.
5. No route exists until it is recorded with a fallback.

## The work
- **Owner swatch** — who, hex, code, named seat.
- **Shape key** — packet, gate, library, sandbox, warehouse.
- **Heat ring** — how hard the lane is working, measured not vibes.
- **Gate diamond** — checker, criteria, bounce and quarantine.
- **Cargo arrow** — sender, receiver, receipt owed.
- **Dark area** — no echo came back, named not hidden.
- **Freeze frame** — scoped hold, who may unfreeze.
- **Fallback lane** — reroute that never drops cargo.
- **Legend card** — a stranger can read the board in one minute.
- **Replay card** — routes from the ledger, not from memory.

## The sheet
`routing-board.csv` fields, in order: lane, color_hex, shape, means, gate, ledger_check, fallback, owner. No formulas in this kit; nothing here needs math, so none was invented. CSV keeps formulas as text until opened in a spreadsheet; save as a workbook to keep them live.

## Material it came from
- MAT-fd551342a3 · FHWA Office of Operations - Coordinating Military Deployments on Roads and Highways - Chapter 3. Typical Military Deployment Movements on Public Roads · https://ops.fhwa.dot.gov/publications/fhwahop05029/chapter_3.htm · untrusted-web-reference-titles-urls-only
- MAT-6db24d7950 · FHWA Office of Operations - Coordinating Military Deployments on Roads and Highways - Appendix B. Military Convoy Movement Facts · https://ops.fhwa.dot.gov/publications/fhwahop05029/appendix_b.htm · untrusted-web-reference-titles-urls-only
- Internal recorded systems: factory/color_index.py, factory/diagnostic_pulses.py.
- Organizers: CATO Routes, ISLA Cargo cleaned, deduped and tainted the packet; Echo checked it, VERA graded it, the libraries indexed the pointers.

## Traps this kit prevents
- color as decoration with no ledger
- meaning carried by color alone
- a recolor without proof
- motion on a board sold as production

## Limits
Draft from the OC factory, run 16. Human rehearsal not done. Rights UNKNOWN. Not buyer-ready, not priced, not published, not sold. No market demand claim. It records and guides work; it does not decide money, safety, medical or legal questions. No private data.

Provenance: Ace production manifest PM-10 (canon:production-manifest), material supply line (canon:material-supply), planet farreach, locked canon slice canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:farreach. Ace authored the manifest and template in factory/production_manifest.py; deterministic OC factory code executed, checked and packaged these files in run 16. No live smaller model ran. Web summaries were not copied.
