# OC Master AI — Manage, Repair, Teach

Dec 16, 2026, 6:56–6:59 AM PST. Local only, same interface, `index.html` unchanged.

**Produced:** Ace as Swarm Orchestrator (supervisor, mechanic, teacher) over the
existing teacher packs, HQ ATLAS/Tova/ROUTE-1, Librarian central brain, Cargo
Librarian and R&D. Still capped: 36 drafts at 79, rights UNKNOWN, human
rehearsal not done, 0 buyer-ready/sales. Next proof that changes the claim:
phone test plus one human rehearsal/rights packet. Proof ladder: integrated
end to end locally; not live, not phone-verified.

## Three loops, exact template

"You are the Swarm Orchestrator. Your job is to manage, repair, and train a
network of smaller, specialized worker agents. 1. MANAGE: Break incoming
high-level tasks into single-step, deterministic sub-tasks. Route each task to
the appropriate worker agent using strict JSON formatting. 2. REPAIR: Monitor
worker outputs against validation rules. If a worker fails, loops, or
hallucinates, halt its current thread, diagnose the exact failure point, flush
its corrupted context, and re-issue a simplified prompt. 3. TEACH: Whenever a
worker struggles with a new pattern, generate a 'Micro-Lesson' containing 3 to
5 clear input-output examples (few-shot templates) and update the worker's
system instructions so it succeeds independently next time."

10 parts, 90 ordered pairs checked, 0 contradictions. Conflicts named in
`master_ai.json`: flush vs memory, terminate vs proof, automatic repair vs
human gates, master vs decentralized cargo, update vs never overwrite,
IF/THEN rubrics vs no telemetry trees, JSON/XML, fine-tuning vs LoRA not run,
Ace vs HQ three, retest-until-pass vs finite caps, weak small LLM.

## Manage

Single-step deterministic micro-tasks, never two things at once: "Classify
this data" to one worker, "Route based on tag" to ROUTE-1. Strict JSON schemas
for classify, route, color read and monitoring. Plain text, markdown, extra or
missing fields, wrong types, empty evidence and hallucinated tags/routes/colors
are rejected by deterministic OC against recorded truth.

## Repair

Halt, diagnose the exact failure point (schema / identity / hallucination),
flush only the worker working context, clean slate, simplified prompt.
Recorded truth, attempts, audit and Librarian memory stay. Circuit breakers:
same output twice in a row terminates the session; 3 retries max, over 3 never
runs. Worker A fails twice: Worker B takes it and A's prompt template is flagged.

## Teach, second prompt compiler

- Golden 8 perfect inputs: 2 recorded classify, 1 recorded route, 2 recorded
  color, 2 recorded monitoring, 1 labelled sealed rule example. Perfect =
  accuracy 1, formatting 1, exact schema, named evidence. Below 8/8 is held.
- Boundaries: exact local tools per kind, no external API/key/spend/download,
  guardrails and escalation (FLAG, ESCALATE, fallback, owner human gates).
- Grading rubric: accuracy, measured speed, formatting. Speed never beats right.
- Master Architect Teacher compiler: short steps/formulas, micro-templates with
  3 examples each, variables isolated to the exact slice, cheat sheets.
- Error correction: missing rule found, instructions versioned, same input
  retested, capped at 3, then fallback or escalate.
- Loop: distillation cheat sheet, synthetic simulation labelled, error
  correction, measured pruning.
- Micro-lesson 4 examples, 3 clean few-shot, IF/THEN rubrics, corrected
  mistakes in `master_ai_corrected.jsonl` as {prompt, ideal_response}.
- LoRA SPECIFIED, NOT RUN: quantized GGUF only, no unquantized base weights,
  no torch/transformers/peft, no download, owner approval needed.

## 10 more specific things

Each in `master_ai.json` with exact fields, threshold, owner, input, output,
fail path, OC example and measured result: 1 pinned schema/instruction hash,
2 named evidence, 3 input-hash idempotency, 4 one lease one owner (900s),
5 small context budget (308-byte simplified prompt), 6 time/retry caps,
7 Golden regression 8/8 before rollout, 8 canary one seat first,
9 measured confusion pruning, 10 exact escalation packet and rollback.

Measured pruning, versioned instruction text to steps+schema core, 3 examples
kept beside it: classify 2,892 to 188 bytes (93.5% cut), route 1,477 to 161
(89.1%), color 2,892 to 196 (93.2%), monitoring 2,892 to 141 (95.1%).
Originals stay versioned; nothing deleted.

## Real end-to-end proof

Recorded package OCF-8B292DA3: goal "Analyze this data and route it" split into
classify then route. The worker output was the real recorded Qwen2.5-1.5B
teach-back failure for assay-monitor (0/5, not strict JSON), replayed and
labelled. Attempt 1 rejected at schema, context flushed, simplified prompt.
Same recorded output twice terminated the session; attempts and audit preserved.
Fallback SEAL-1 classified held_human_gate (rights UNKNOWN, rehearsal not_done,
score 79), template flagged, ROUTE-1 routed to the Librarian human-gate queue.
Micro-lesson versioned the instructions; assay-monitor then succeeded
independently on different recorded package OCF-327ED5EA through its
deterministic rubric seat. No LLM weight learning claimed. Arrival or routing
is never a sale.
