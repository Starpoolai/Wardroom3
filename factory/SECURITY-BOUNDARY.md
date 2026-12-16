# OC External Security Boundary

Dec 16, 2026, 9:00 AM PST. Local only. Same interface.

Research first, checked Dec 16, 2026 09:00 PST (America/Los_Angeles):
Teleport swarm security lessons (Oct 19, 2026), American Banker rogue
AI agent swarms (Sep 22, 2026), KnowBe4 lethal trifecta (updated
Dec 4, 2026), OWASP Cornucopia agentic AI (checked Dec 16, 2026),
Kiteworks 2026 guide (updated Dec 23, 2025 — older supplied source,
labelled; newer sources decide). Ingredients, OC recipe. Supplied
videos are not proof.

Protection lives **outside agents and prompts**, in deterministic code:

1. Disposable task sandbox leases: CPU, memory, file, network and timer
   caps. Network none. A lease policy, **not a container or microVM**.
2. Identity outside the agent: HQ, Echo, GUARD-1 or ROUTE-1 issues.
   An agent never authenticates itself. No secrets or tokens held.
3. Least privilege by task, planet, tool allowlist, file/library slice,
   timer. Sealed planet refused.
4. Lethal trifecta cut: private data + untrusted input + egress in one
   lease is refused and split reader / checker / owner tap.
5. Inputs inspected before execution; data is never instructions.
6. Inter-agent and pub-sub traffic untrusted: exact schema, provenance
   hash, payload filter, hop limit, DLQ to Echo with why. Poisoned
   payloads are not stored.
7. High-stakes handoffs hash-bound with 2-of-3 deterministic quorum;
   maker never checks own work. Hash-bound is not signing: no keys or
   certificates. External spend/publish/send/sale/rights: owner tap.
8. Recorded trace summaries, tool calls and blocked attempts. No
   invented private chain-of-thought.
9. Granular kill switches pause/freeze the smallest scope first through
   circuit breakers and Iceman. Swarm halt only on a recorded critical
   rule. Destruction 0, processes killed 0.
10. Eight local adversarial drills, CI-ready command: multi-turn
    injection, poisoned packet, trifecta, egress, self-authentication,
    loop/drift/rate limit, impossible edge, clean work still flows.

Controls: **10 GOT_LOCAL, 4 PARTIAL, 4 BLOCKED.** Partial: real
containers/microVMs, signing keys/certificates, network
microsegmentation/firewall, production CI/CD. Blocked: cloud security
products, process killing, secrets inside OC, unrestricted egress.

Honest: 36 drafts capped 79; rights UNKNOWN; human rehearsal not done;
0 buyer-ready/sales/$0. Not live, not phone-verified.
