# OC Memory Shop — full schematic, simple

Dec 16, 2026 8:29-8:34 AM PST. Local only; same interface; phone untested.
Visual: `factory/oc-memory-shop-schematic.png`.

## Five steps for everybody
1. DO checked work. 2. EARN ORB + trust. 3. PICK memory.
4. CHECKER approves (LEDGER shopkeeper, Echo/GUARD-1 checker).
5. MEMORY GROWS by sealed cargo packet to the library.

## Economy
ORB ◉ is internal simulation only, never dollars. Existing conserved
budget earmarked as a 25,000 ORB treasury float, once and on record.
Treasury pays checked work; buys and rent return ORB to treasury.
Total always 25,000. No mint after float, debt, interest, duplicate pay,
or sale bonus before a real sale. Small 4, standard 10, good 15, master 20,
teaching 6, accepted find 12, cargo 8, duplicate/false/unchecked 0.
Trust +2 per checked job, cap 100. Trust, rights, gates, sealed access,
another head and intelligence are never for sale.

## Buyers
- Agents: M0 64 records/256 KiB free; M1 96/384 for 120; M2 128/512
  for +240; M3 192/768 for +480; M4 256/1 MiB for +800. Context rent
  +2,048 for 12/7 days or +6,144 for 30; pattern 256/1,024; baby/HQ shelves.
- Natives: N0 Home 16/32 KiB free, own planet; N1 Dock 30; N2 Traveler
  +70 can leave one planet with Heart + ROUTE-1 lease and return ticket;
  N3 Courier +150; N4 Ambassador +280. Native card, not agent mini.
- Workers: planet crews W0 free, W1 20, W2 +50, W3 +120, W4 +240.
- HQ: separate operating account; Pattern Observatory 200, Central Index
  500, Deep Archive +1,000, Universe Archive +2,000, context rent.
- Drones, two kinds: regular drones have no account and really do not buy;
  drone leaders/supervisors L0 8 records free, L1 16 for 8, L2 24 for +20,
  L3 32 max for +40. Fixed bounded coordination, no Spark or decisions.
  Share Memory Timer Gate: one read-only task slice, max 4 regular drones,
  8 KiB, 15 minutes; then the gate closes and regular drones keep nothing.

Sequential tiers, checked-job/trust gates, 40% use or recorded need,
hard caps, free floor forever, emergency shelf, 7-day grace, overflow
files up link+hash, unused-tier 80% refund inside 7 days. Truth deleted 0.
Memory is records/context/shelves/patterns, never model size.

## How long — labelled scenarios
Steady agent: 2 standard + 1 small/day = 24 ORB, 6 upkeep, save 18.
M1 7 days, M2 20, M3 47, M4 92 days. Strong agent save 38/day:
4, 10, 23, 44 days. Slow save 7/day: 18, 52, 120, 235 days.
Steady native save 9/day: dock 4, leave planet 12, courier 28,
ambassador 59 days. Exact math in `memory_shop.json`; not recorded speed.

## Real local proof
Opening audit paid recorded checked work once. SEAL-1 used 39/64 mini
records, bought M1 for 120 ORB, DB cap now 96 records/384 KiB, rented
context. Assay workers bought W1, HQ Pattern Observatory, Assay drone
leader L1 and shared a task slice through the 15-minute timer gate;
expired read refused. N0 native cannot leave yet. Total conserved 25,000.
36 drafts capped 79, rights UNKNOWN, rehearsal not done, 0 sales/$0.
