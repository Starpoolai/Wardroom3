# Cheat sheet and recipe — Digital Product Provenance Passport

Ace manifest PM-02, hash 13f5a7c6fc02b3f1941eb18e4dbb23b64040d40bb73c4e82eb1ab73bd462cfdc. Canon slice: canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:assay.

## PM-02-T1 CONTENT_WORKER (SEAL-1)
Generate goods.md for Digital Product Provenance Passport from the locked canon slice and named material IDs only. UNKNOWN stays UNKNOWN, no private data, no demand or price claim, limits and provenance included.
- QA: how to use, work, traps, limits, provenance
- QA: at least 1500 characters of real content
- QA: private screen clean
## PM-02-T2 FORMULA_WORKER (LEDGER)
Build provenance-passports.csv with the exact fields; formulas only where the math is real, none invented.
- QA: header equals manifest fields
- QA: every row full width
- QA: formula cells match the manifest math, or zero
## PM-02-T3 VISUAL_WORKER (BRAM)
Printable HTML in the recorded planet hex and system typography. No images generated or claimed.
- QA: recorded planet hex present in HTML
- QA: print media rule
- QA: images_generated is 0
## PM-02-T4 CODE_PACKAGER (PACK-1)
Package MD/CSV/HTML/JSON plus a real ZIP. PDF/XLSX are a PARTIAL seam, never claimed.
- QA: only md csv html json zip
- QA: zip opens, members counted
- QA: pdf/xlsx PARTIAL
## PM-02-T5 QA_INSPECTOR (VERA Threshold)
VERA grades PASS or FAIL without rewriting; recorded checker separate from maker; gates capped 79.
- QA: VERA PASS
- QA: 79 capped, rights UNKNOWN, not buyer-ready
- QA: maker is not checker

Recipe: material packet first, Ace manifest, factory executes in dependency order, QA every stage, bounce once then quarantine, hashes, warehouse. Gates capped 79.
