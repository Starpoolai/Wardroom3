# Digital Product Provenance Passport

For makers who sell files and must show where they came from. Job: a passport that travels with a digital product: lineage, hashes, rights label, rehearsal and gates.

New, OC-native and towards the future: built from recorded Orbital Command systems, not a generic template and not a copy of anybody's product.

## How to use it
1. Open the passport when the product is born, not when it is sold.
2. Record ingredient pointers, never copied wording, with taint.
3. Hash every delivered file; a changed hash is a new version.
4. Rights, rehearsal and owner tap stay UNKNOWN or not done until true.
5. The buyer copy shows the same labels the maker saw.

## The work
- **Birth page** — order, manifest ID, run, named maker and checker.
- **Ingredient page** — reference titles and IDs, taint, what was not copied.
- **Hash page** — every file and its SHA-256, version by version.
- **Check page** — independent checker, exact fails, fixes on the record.
- **Rights page** — UNKNOWN until a human checks it, never assumed clear.
- **Rehearsal page** — human test, device, date, what broke.
- **Gate page** — score cap, owner tap, what still blocks sale.
- **Change page** — corrections appended, truth never rewritten.
- **Buyer page** — what the buyer gets, what is not promised.
- **Recall page** — how a bad version is pulled and replaced.

## The sheet
`provenance-passports.csv` fields, in order: product, version, maker, checker, source_ids, file_hashes, rights, rehearsal, owner_tap, gates_clear, state. `gates_clear` is a live formula, never a hand-typed answer. CSV keeps formulas as text until opened in a spreadsheet; save as a workbook to keep them live.

## Material it came from
- MAT-9bf3e7a001 · Provenance · https://en.wikipedia.org/wiki/Provenance · untrusted-web-reference-titles-urls-only
- MAT-9039f66e8f · Audit trail · https://en.wikipedia.org/wiki/Audit_trail · untrusted-web-reference-titles-urls-only
- MAT-4f32401f80 · Chain of custody · https://en.wikipedia.org/wiki/Chain_of_custody · untrusted-web-reference-titles-urls-only
- MAT-e022163599 · Cryptographic hash function · https://en.wikipedia.org/wiki/Cryptographic_hash_function · untrusted-web-reference-titles-urls-only
- MAT-62ce88c9c7 · PROV-O: The PROV Ontology · https://www.w3.org/TR/prov-o/ · untrusted-web-reference-titles-urls-only
- MAT-e37c2e9c74 · SPDX License List | Software Package Data Exchange (SPDX) · https://spdx.org/licenses/ · untrusted-web-reference-titles-urls-only
- MAT-c2f94eb9c5 · SLSA • Provenance · https://slsa.dev/spec/v1.0/provenance · untrusted-web-reference-titles-urls-only
- Internal recorded systems: factory/master_audit.py, factory/location.py.
- Organizers: PETRA Hash, GIDEON Proof cleaned, deduped and tainted the packet; Echo checked it, VERA graded it, the libraries indexed the pointers.

## Traps this kit prevents
- provenance written after the sale
- a hash nobody rechecks
- rights clear by confidence
- a passport sold as a certification

## Limits
Draft from the OC factory, run 16. Human rehearsal not done. Rights UNKNOWN. Not buyer-ready, not priced, not published, not sold. No market demand claim. It records and guides work; it does not decide money, safety, medical or legal questions. No private data.

Provenance: Ace production manifest PM-02 (canon:production-manifest), material supply line (canon:material-supply), planet assay, locked canon slice canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:assay. Ace authored the manifest and template in factory/production_manifest.py; deterministic OC factory code executed, checked and packaged these files in run 16. No live smaller model ran. Web summaries were not copied.
