# OC Rerouting + Immune Gate — Dec 16, 2026 8:42–8:43 AM PST

Local only. Same interface. Decentralized event-driven routing: agents
bypass failed, overloaded or compromised nodes without waiting for a
central controller. Local tables choose the next hop; Cargo Librarian
records truth; ROUTE-1 validates cargo custody only.

## Rerouting
- Envelope: task_id, payload, specialized skill, hop_count,
  visited_nodes, priority, TTL, max hops 6, idempotency key, origin,
  label. Hash, checker and gates travel with the packet.
- Heartbeat/load: two missed pulses DEGRADED, three DEAD, queue over
  85% DEGRADED, quarantined compromised nodes excluded.
- Local gossip routing tables: neighbors only, skills, status, and
  deterministic cost (latency + queue + error + backpressure -
  pheromone). No master map, no random jitter, baby contents none.
- Pre-flight picks the lowest-cost neighbor holding the specialized
  recorded skill. Circuit breaker: 3 consecutive failures, 30 seconds
  open, then half-open. In-flight NACK never drops data: visited is
  appended and the packet forwards.
- Dead-letter quarantine to medic Echo with why on TTL, max hops, or no
  healthy unvisited specialized neighbor. The supplied code's
  sleep-and-recurse infinite retry is fixed: iterative and bounded.
- Asyncio blueprint adapted to 56 specialized agents. Pheromone and
  backpressure trails; speculative hedging for critical tasks only,
  two paths, first idempotent commit wins, duplicate cancelled;
  zero-payload drone scout probes, fixed orders, report through agent.
- Existing cargo gossip, pheromones, Contract Net and Q-routing kept
  and upgraded. Backbone is custom Python asyncio + SQLite libraries;
  Redis/Kafka/NATS/ZeroMQ are partial seams, none claimed.

Proof, labelled drill on recorded cargo: SEAL-1 overloaded and Aya
Archive quarantined, so OCF-8B292DA3 hash check rerouted ROUTE-1 to
Mira Summit, 4/4 files exact, cap 79. Critical hedge committed once.

## Immune gate
Outside access only: Ace's local seat, the Supreme Grand Master
Architect by owner return code, or a guest AI he invites. Named OC
agents keep bounded immune roles inside.

100 guest invite codes + 10 owner return codes, 20 digits each, one
use, expiry (guest 180 days, owner 365), revoke by owner/Ace, five
failed attempts rate-limits for 15 minutes. Guest session one hour,
recorded shared OC and propose only; no spend, publish, send, sale,
rights, sealed or private heads.

Buried deep means salted hashes only in `immune_access_hashes.json`.
Plain codes live in one private file outside the repo, chmod 600,
never in the repo, chat, handoff, or logs. Tests use synthetic codes
and never read the real ones. Local gate only; no server login claimed.

Honest: 36 drafts capped 79, rights UNKNOWN, human rehearsal not done,
0 buyer-ready/sales/$0. Integrated locally, not live or phone-verified.
