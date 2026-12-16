# OC program practice

2026-12-15 11:06 PM PST (America/Los_Angeles) · factory run 12 · 40/42 steps passed, 4 finite rounds, then stop.

Locals: 51 recorded topics, 16 planets (almanac, assay, command, ebook, farreach, hollow, influencer, m2m, market, patternry, pleasure, printforge, proving, rnd, social, veil). Empty shelf: dropworld. Blocked: market, patternry, printforge.
Draft: OCF-D664499A Provenance Passport — A Two-Person Shop Edition (SEAL-1 -> GUARD-1, 79 capped).

## Round 1 normal work — 13/15 in 3.1 ms

- PASS locals filing counted — 51 topics / 16 planets: almanac,assay,command,ebook,farreach,hollow,influencer,m2m,market,patternry,pleasure,printforge,proving,rnd,social,veil
- PASS locals -> agent sort, all 16 planets — almanac->AUGER-1:useful; assay->SEAL-1:useful; command->ATLAS:useful; ebook->QUILL:useful; farreach->NOVA-7:useful; hollow->VANTA:useful; influencer->MUSE-9:useful; m2m->CIPHER-X:useful; market->LEDGER:blocked; patternry->SEAM-1:blocked; pleasure->AURA:useful; printforge->LAYER-1:blocked; proving->STAGE-1:useful; rnd->ORACLE-X:useful; social->AEO-1:useful; veil->VANTA:useful
- PASS receipt back to locals, every packet — 16 receipts
- PASS quiet packet shape WHO WHERE NEED PROOF NEXT — 16/16 complete
- PASS blocked lanes stay blocked — market: external market evidence: Ace brings current sourced research; patternry: real measurements, materials and a sewn test: Ace/owner packet; printforge: printer, filament and a test print: Ace/owner packet
- PASS draft file exists, non-empty, hash matches: blank.csv — 271 bytes
- PASS draft file exists, non-empty, hash matches: goods.ai.json — 1735 bytes
- PASS draft file exists, non-empty, hash matches: goods.html — 1994 bytes
- PASS draft file exists, non-empty, hash matches: goods.md — 1735 bytes
- PASS instructions, labelled example, traps, limits present — 6 steps in goods.ai.json
- PASS CSV + AI JSON fields match design schema — entity_id,entity_name,activity,agent,started_at,ended_at,source_url,source_checked_at,input_hash,output_hash,rights_status,rehearsal_status
- PASS fictional fill in temp copy, checker passes it — labelled FICTIONAL-TEST-001; fails=[]
- PASS original draft untouched by fill — all recorded hashes still match
- FAIL draft tells buyer HOW to make the hash (sha256) — probe of goods.md
- FAIL draft tells buyer where to file the finished page — probe of goods.md

## Round 2 ugly cases — 15/15 in 0.1 ms

- PASS refused: dropworld / empty_shelf — error=empty_shelf
- PASS refused: no_such_planet / unknown_planet — error=unknown_planet
- PASS refused: assay / topic_not_recorded — error=topic_not_recorded
- PASS malformed packet refused (no who) — no receipt issued
- PASS malformed packet refused (no where) — no receipt issued
- PASS malformed packet refused (no need) — no receipt issued
- PASS malformed packet refused (no proof) — no receipt issued
- PASS malformed packet refused (no next) — no receipt issued
- PASS checker rejects fictional row: missing output_hash — missing:output_hash
- PASS checker rejects fictional row: hash not sha256 — hash_not_sha256:input_hash
- PASS checker rejects fictional row: ended before started — ended_before_started
- PASS checker rejects fictional row: rights assumed clear — rights_assumed_clear_without_evidence
- PASS checker rejects fictional row: program practice claimed as human rehearsal — program_practice_is_not_human_rehearsal
- PASS checker rejects fictional row: blank row — missing:entity_id,missing:entity_name,missing:activity,missing:agent,missing:started_at,missing:ended_at,missing:source_url,missing:source_checked_at,missing:input_hash,missing:output_hash,missing:rights_status,missing:rehearsal_status
- PASS UNKNOWN stays UNKNOWN and passes — no guessing required

## Round 3 cross-planet, tamper, gates — 8/8 in 38.6 ms

- PASS one finite conductor cycle, then stop — cue -> make -> check -> trade/handoff to another planet -> improve/package -> audit -> rest/report -> stop; repeat: only a new owner/Ace conductor cue or one scheduled factory cycle; no infinite loop
- PASS trade handoff to another planet — {"sku": "OCF-D664499A", "from": "assay", "to": "m2m", "team": "Trust Desk Core", "cargo": "checked draft + manifest + hashes", "nextJob": "intake schemas, helper rules, JSON; private data stays out", "orbitals": "internal receipt only, no dollars, no sale"}
- PASS duplicate packets deduped — dupes=2
- PASS ALL recorded topics route, none lost — 51 packets, {'useful': 40, 'blocked': 11, 'need': 0, 'refused': 0}
- PASS existing factory checker on recorded draft — fails=[] capped=79
- PASS tampered temp copy caught by hash — ['hash:goods.md']
- PASS maker checking own work refused — ['maker_is_checker', 'hash:goods.md']
- PASS gates unmoved: 79, not_done, UNKNOWN, not buyer-ready, 0 sales — 36 drafts, 0 buyer-ready

## Round 4 regression + fix — 4/4 in 22.4 ms

- PASS regression rerun of rounds 2+3 cases — 23/23
- PASS generator now tells future buyers HOW to hash (sha256) — Name the entity and give it a stable id Record the activity that made it and the agent responsible Start and end times, not just a date Source url with its checked_at, or UNKNOWN if there is none Hash each file with sha256 (any sha256 tool; paste the full 64 characters), rights and rehearsal stated, UNKNOWN never upgraded by hope File the finished page with the thing it describes, where the next person will actually look
- PASS generator now tells future buyers where to file it — design_content steps
- PASS recorded draft itself NOT rewritten — fix lands in future drafts; this draft keeps its hashes and cap

## Fixes

- design_content.py provenance_passport steps: sha256 how-to + where to file, future drafts only

## Remaining failures

- draft tells buyer HOW to make the hash (sha256)
- draft tells buyer where to file the finished page

## Honest

PROGRAM practice only. Deterministic programs, labelled fictional test data, temp copies. No human rehearsal done, 79 cap unmoved, rights UNKNOWN, 0 buyer-ready, 0 sales, $0. No inhabitants, replies or learning invented.
