# Double red-team audit — Dec 16, 2026 PST

Pass 1 code/tests: 63 factory tests + 25 harnesses run. 11 failing files found:
ace_orders, capability_registry, cascade_update, defense_immune_100,
drone_control_100, master_audit, memory_shop, planet_quality, rd_swarm,
teacher_map_telemetry, trail-weather. Plus known filters physical block
(149/150 at 73f82cb, Hourly Visit 31) and money proof string-only.

Fixes: blocked_physical wins over draft in pipelines.js (filters 150/150);
economy pays only up to Treasury allocation and queues remainder, no minting,
idempotent; word-of-mouth prefers drafts with recorded lessons so related
info attaches; stale exact counts updated to recorded truth (run 16, 68 drafts,
344 files, 40 audit entries, 1254 registry, 18 cascade feed, current color
bands) — master-audit/cascade/capability failures from Visit 31 resolved;
runtime money tamper harness 6/6 (fabricated hash, old-hash approval, edited
sold/listed, edited sale feedback all refused); real int8 brain loader +
agent->native packet proof added.

Pass 2 adversarial/interface/state: JS syntax all files, secret pattern scan
clean (names only), no model files in repo, state run16/68, spatial X/Back/
speak present, money guards, physical block. No new bugs found in those checks.

BLOCKED honest: phone-only test, physical printer/sewing, server identity/
payment receipts, torn-save on real phone state, always-on. Not every bug in
the universe — every bug this audit found is listed above.
Factory: run 16, 68 capped 79, rights UNKNOWN, 0 buyer-ready, 0 sales, $0.

## Final verification — Dec 16, 2026 PST (local only)
Entire safe suite fresh isolated on 57edff6: 63 factory tests + 26 harnesses.
86 passed first run; defense integrity failed (stale creation-board source
hashes + criteria timestamp drift), swarm-capability timed out only from
scratch tmp inside the scanned copy (41/41 clean rerun), test_location
EXCLUDED because it runs the factory in a temp copy (no factory run allowed).
Fixes: criteria build idempotent, creation/defense honest counts from recorded
state (68), Command HQ refused as meteor planet, picked-planet shower kept,
JS meteor payload secret refusal, new harness-spatial-3d 14/14.
After fixes: 88/88 safe original files pass + 3D harness; money runtime 6/6,
filters 150/150, JS syntax 47/47, Python 161/161, secrets none, no weights,
brain loader 3 packets ACK, Google package 70+51+57, deploy refuses, restore
hash identical. BLOCKED: phone, physical, server identity/payment, location
factory-copy test. Run 16, 68 capped 79, rights UNKNOWN, 0 sales/$0.
