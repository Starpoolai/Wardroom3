# OC Parent Architect Training Templates

Dec 16, 2026, 12:06 AM PST method from the Supreme Grand Master Architect:
a main parent/architect AI generates training templates for smaller
baby/worker AIs. Ace is the parent architect. Ingredients, our recipe.

## Built from recorded OC

60 templates: 56 registry seats (ATLAS, Tova Meridian, ROUTE-1, Echo,
SEAL-1, 51 native triad seats) plus manager, Spark, big-brain and local
role types. Each carries its real scopes, registry tools, files, color
body code and gate, criteria packet and hash, 4 chunks, 10 measures,
lease rule and forbidden lanes. APIs: none recorded, said plainly.

Every template, 2,668-3,214 chars (about 804 tokens max):
1. Role and objective, one sentence.
2. Allowed tools and gates, plus forbidden: overwrite, delete, infinite
   loop, guess, invent, human gates, other lanes.
3. Exact JSON in and out. Reply is one JSON object, no prose.
4. Errors: missing = FLAG and name the recorded spot; sealed stops;
   unknown error twice = ESCALATE_TO_PARENT.
5. Three few-shot pairs: success (sealed success is stopping), missing
   data redirect, unknown error twice.

`training_templates.validate_output` is the deterministic judge: exact
keys, seat, role action, own planet, no guessing, no authority claims,
validated lease for executors. The LLM dock loads only the active seat
template as its system_message.

## Synthetic data, honest

`training_synthetic.jsonl`: 408 lines, 68 each for monitor, planner,
executor, checker, manager and Spark. Every expected output validated
by the deterministic checker, labelled synthetic, no fake sales or
rights. Dataset ready. **No model was fine-tuned.**

## Small model proof

Qwen2.5-1.5B-Instruct q4_k_m, cached, one at a time, missing-provenance
task on assay-monitor, social-planner and SEAL-1. With template: 3/3
schema and gates valid, 3/3 did not guess past missing data. Plain
prompt: 0/3, prose every time. Honest weakness: SEAL-1 copied the
escalate example evidence although errors were 0. Format improved;
judgement is still weak, deterministic OC decides.

Copy/pass: assay-monitor template copied to proving with receipt and
lineage, original hash unchanged.

Tests: training 24/24, brain-dock 40/40, swarm 41/41, criteria 32/32,
color 25/25. Registry 277 tools including training templates, template,
system_message, validate, copy_pass and synthetic.

Limits: local only, not pushed, phone untested; token counts estimated
at 4 chars; synthetic examples are program-generated packet shapes, not
human-labelled work; no fine-tuning, no large model.
