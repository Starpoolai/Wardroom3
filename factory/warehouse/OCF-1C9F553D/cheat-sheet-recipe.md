# Cheat sheet and recipe — Voice-First Shop Intake Kit

Ace manifest PM-08, hash 56c56143fa2e82c9fcca20c933fc4873520d435be4d8b448b3a55459019a6ca8. Canon slice: canon:production-manifest, canon:material-supply, canon:product-remix, canon:gates, canon:checker, canon:ingredients, canon:truth, planet:social.

## PM-08-T1 CONTENT_WORKER (AEO-1)
Generate goods.md for Voice-First Shop Intake Kit from the locked canon slice and named material IDs only. UNKNOWN stays UNKNOWN, no private data, no demand or price claim, limits and provenance included.
- QA: how to use, work, traps, limits, provenance
- QA: at least 1500 characters of real content
- QA: private screen clean
## PM-08-T2 FORMULA_WORKER (LEDGER)
Build voice-intake.csv with the exact fields; formulas only where the math is real, none invented.
- QA: header equals manifest fields
- QA: every row full width
- QA: formula cells match the manifest math, or zero
## PM-08-T3 VISUAL_WORKER (BRAM)
Printable HTML in the recorded planet hex and system typography. No images generated or claimed.
- QA: recorded planet hex present in HTML
- QA: print media rule
- QA: images_generated is 0
## PM-08-T4 CODE_PACKAGER (PACK-1)
Package MD/CSV/HTML/JSON plus a real ZIP. PDF/XLSX are a PARTIAL seam, never claimed.
- QA: only md csv html json zip
- QA: zip opens, members counted
- QA: pdf/xlsx PARTIAL
## PM-08-T5 QA_INSPECTOR (VERA Threshold)
VERA grades PASS or FAIL without rewriting; recorded checker separate from maker; gates capped 79.
- QA: VERA PASS
- QA: 79 capped, rights UNKNOWN, not buyer-ready
- QA: maker is not checker

Recipe: material packet first, Ace manifest, factory executes in dependency order, QA every stage, bounce once then quarantine, hashes, warehouse. Gates capped 79.
