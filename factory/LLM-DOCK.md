# OC LLM dock + Monitor/Planner/Executor — Dec 15, 2026

Supreme Grand Architect, 11:25 PM PST: "Man let's upgrade them to large
language models." 11:26: the Multi-Agent Logistics Network master prompt
(`hq_master_prompt.md`, hashed in `llm_seats.json`). 11:27: an upper
"epsilon" and three natives per planet, every team of three. "Upper
Epsilon" is read as **upper echelon** (transcription): no character Epsilon
exists in canon — epsilon 0.15 in Trail Weather is the minority-explorer
rate only. 11:28: low-end reasoning, little threes that learn fast, dual.
11:30: an outside "maximal capability swarm" prompt. Ingredients, our recipe.

## Red-team first

- **A 1.5B local model is not a large mind.** It is the largest model
  actually present here. The dock/seats are the upgrade; a truly large model
  needs one approved step (below). Never call tiny/mock large.
- LLM output is **proposal language only**. In the real rehearsal it was
  weak and partly wrong (below). Deterministic OC is truth and governor:
  schema, thresholds, leases, idempotency, execution are code.
- No real carrier, API, warehouse, inventory, demand or carrier rates exist.
  Digital goods first: packets, drafts, files; ships/cargo are sim. Executor
  writes recorded OC commands/receipts only.
- Thresholds filled: **any** real dollars, price, publish, spend, send,
  rights or buyer-ready is `PENDING_HUMAN_APPROVAL` always (not $10,000;
  Orbitals are not dollars). Internal sim: upper >500 units, natives >50,
  critical SLA, blocked gate, UNKNOWN or sealed = pending/escalate.
- Maximal access refused: no arbitrary code/shell/endpoints, no keys or
  tokens in code/manifest/browser, no auto-elevated scopes, no borrowed
  credentials, discovery scoped to this repo only.
- Keys never in a browser or this public repo. Large API model = our server
  holds the key. Drones never get an LLM. Inside OC only "Supreme Grand
  Architect", no personal details.

## What is real now

- **One dock** (`brain_dock.py`): providers LocalGGUF (env paths, model never
  committed), Ace Executive Brain seat, ServerRoute seam, labelled Mock.
  Few awake (3), 6 calls/cycle, capped recorded-facts context, finite retry,
  deterministic fallback, receipts with model, master-prompt hash, prompt/
  output hashes, PST+UTC time, sector/planet/station.
- **Upper echelon**: ATLAS Monitor/Command (read-only alerts), Tova Meridian
  Planner (simulation only), ROUTE-1 Executor (validated plans only).
  Echo + SEAL-1 independent outside; checker never maker/executor.
  Level templates for big brains, managers, Spark agents in `llm_seats.json`.
- **Anti-overlap**: disjoint lane ownership, one lease per task+resource+lane,
  claim before work, heartbeat/expiry, conflict refused and queued, owner-only
  release, handoff by recorded JSON packet.
- **Logistics schemas**: `NetworkStateAlert`, `ExecutionPlan` with fallback,
  `ExecutionReceipt`, failures back to ATLAS. Ledger = recorded factory state,
  locals shelves, planets, freezes, version-hashed; stale version aborts back
  to Planner. `transaction_id` idempotent: replay returns the original receipt.
- **Native triads**: 17 planets x 3 = 51 seat IDs (`native_triads.json`;
  locals are unnamed in recorded state, no invented lore). Same-planet only;
  cross-planet/blocked/>50/UNKNOWN escalates JSON up. Dropworld sealed.
- **Dual + fast learning**: brain 1 deterministic, always on, authoritative;
  brain 2 small LLM through the dock for classify/sort/anomaly/allowed options,
  advisory and capped. Every checked cycle writes a lesson to that planet's
  own memory (`triad_memory.json`), retrieved first next cycle; lessons never
  override gates or mix planets. **Memory/lesson learning, not weight training.**
- **Capability Registry** (`capabilities.py` -> `capabilities.json`): actual
  repo discovery (59 programs, 14 ledgers/data, 17 planets, 11 registered
  tools), allowlist binding by role, scoped file gateway (traversal refused,
  delete = owner gate, archive/quarantine), REST/webhook/WebSocket/gRPC/broker/
  IPC as **disabled seams**, recorded public data real, OpenAPI = propose an
  allowlist for owner approval, self-healing = registered sibling then escalate.

## Rehearsal proof (`llm_rehearsal.json`, one finite cycle)

Real model run: **Qwen2.5-1.5B-Instruct q4_k_m** (1,117,320,736 bytes, already
cached, llama.cpp, one model at a time), 4 calls, ~7-10 s each. Honest
outputs: ATLAS wrongly called a 7-topic shelf "depleted"; Tova proposed a
handoff with fallback; ROUTE-1 noted execution; the social small brain
wrongly said "Blocked." That is exactly why gates decide, not the model.

Deterministic cycle on real recorded state (run 12, 36 capped drafts):
alert -> plan -> receipt OK. Ugly cases all correct: duplicate transaction
replayed not double-counted, 501 units pending, critical SLA pending, stale
ledger aborted, improvisation refused, planner-executing and monitor-modifying
refused, real money pending, injection refused, blocked market gate pending,
overlap refused+queued, native cross-planet escalated. Natives: 16 planet
packet cycles done from actual shelves, Dropworld sealed, 0 empty faked.
Learning: cycle 1 cross-planet mistake refused and recorded, cycle 2 retrieved
the lesson and escalated with no dispatch attempted.

Tests: brain-dock 40/40, capabilities 20/20; regression practice 13/13,
steps10 25/25, location 16/16, audit/freeze 13/13, planets 16/16, conductor
16/16, shell-presence 37/37.

## Honest limits / next gate

Local only, not pushed, phone not tested, no shared live room. 1.5B language
is weak; natives' LLM brain is called, not always-on. Network adapters are
seams with no capability claimed. 0 buyer-ready, 0 sales.

**Exact one step to a truly large model:** approve an OC server route (our
server holds the API key, spend gate first) and point `ServerRoute` at it —
same seats, leases, schemas and gates, no redesign. Alternative: approve
downloading a bigger open model; this machine has ~8 GB RAM, so quality and
speed stay limited.
