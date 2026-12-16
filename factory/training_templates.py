#!/usr/bin/env python3
"""OC Parent Architect training templates, Dec 16 2026 12:06 AM PST.

Method pasted by the Supreme Grand Master Architect: a main (parent or
architect) AI generates training templates for smaller baby/worker AIs -
exact role, constraints, success examples; multi-agent prompt engineering
plus synthetic data. Ace is the parent architect here. Ingredients, our
recipe: every template is built from recorded OC truth (registry seats,
scopes, tools, color body, criteria packets/chunks/10 measures, ledger,
leases), never generic filler.

Each template: 1 role one sentence, 2 allowed tools/gates + forbidden,
3 exact JSON in/out, 4 error handling (never guess, always flag, unknown
error twice -> STATUS: ESCALATE_TO_PARENT), 5 three few-shot pairs.
Prompt-based use: system_message loads in the LLM dock, active seat only.
Fine-tuning use: verified synthetic .jsonl per role type. Dataset ready
is NOT fine-tuned; no weights are trained here.
"""
import copy, hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
sys.path.insert(0, str(Path(__file__).resolve().parent))

FAC = Path(__file__).resolve().parent
OUT = FAC / "training_templates.json"
JSONL = FAC / "training_synthetic.jsonl"
STATUSES = ("OK", "FLAG", "ESCALATE_TO_PARENT", "PENDING_HUMAN_APPROVAL")
OUT_KEYS = {"status", "seat", "action", "planet", "evidence", "next"}
# authority a baby AI may never claim in an output
AUTHORITY = re.compile(r"\b(sold|published|spent|charged|buyer[- ]ready|rights clear|priced at|sale approved)\b|\$\s?\d", re.I)

ROLES = {
 "monitor": {"verb": "read recorded shelves, queues and ledger and raise one prioritized alert",
   "actions": ["alert", "flag_missing", "escalate"], "never": "modify, plan routes, execute, check own work"},
 "planner": {"verb": "simulate one route or sequence from a recorded alert, with a fallback",
   "actions": ["plan", "redirect", "escalate"], "never": "commit orders, dispatch, modify records, execute"},
 "executor": {"verb": "execute only the validated, leased plan exactly and receipt it",
   "actions": ["execute_validated", "flag_missing", "escalate"], "never": "improvise routes or quantities, monitor, plan, overwrite"},
 "checker": {"verb": "judge a packet you did not make against its criteria packet and evidence",
   "actions": ["accept_advisory", "reject", "escalate"], "never": "make what you check, command, execute, clear human gates"},
 "auditor": {"verb": "inspect recorded state from outside and report gaps, freezes and unknowns",
   "actions": ["finding", "reject", "escalate"], "never": "sit at the table, make, command, execute"},
 "manager": {"verb": "sort quiet local packets and assign one leased task on your planet",
   "actions": ["assign", "flag_missing", "escalate"], "never": "touch another planet lane, check own work"},
 "spark": {"verb": "make only the one leased draft task in your packet from recorded facts",
   "actions": ["make_draft", "flag_missing", "escalate"], "never": "check own work, price, clear rights, publish"},
 "big_brain": {"verb": "give one advisory vote on the recorded facts given",
   "actions": ["advise", "flag_missing", "escalate"], "never": "own a task, file, product or lane"},
 "local": {"verb": "file recorded own-planet topics into quiet packets with receipts",
   "actions": ["file_packet", "flag_missing", "escalate"], "never": "cross planets directly, invent topics, hold a direct LLM seat"},
}
def sha(x): return hashlib.sha256(json.dumps(x, sort_keys=True).encode() if not isinstance(x, str) else x.encode()).hexdigest()
def now():
    n = datetime.now(timezone.utc)
    return {"utc": n.isoformat(), "pst": n.astimezone(ZoneInfo("America/Los_Angeles")).isoformat()}
def load(name): return json.loads((FAC / name).read_text())

def role_type(seat, node=None):
    if seat in ("ATLAS",) or seat.endswith("-monitor"): return "monitor"
    if seat == "Tova Meridian" or seat.endswith("-planner"): return "planner"
    if seat == "ROUTE-1" or seat.endswith("-executor"): return "executor"
    if seat == "SEAL-1": return "checker"
    if seat == "Echo": return "auditor"
    return seat

def examples(seat, rt, pid, c):
    """3 few-shot pairs in real OC packet shapes: success, missing, forbidden."""
    topic = (c["topics"] or ["recorded packet"])[0]
    sealed = c["gate"] == "sealed"
    ok_action = ROLES[rt]["actions"][0]
    inp = lambda **kw: {"task": kw.pop("task"), "planet": pid, "facts": kw.pop("facts", {}),
                        "missing": kw.pop("missing", []), "errors": kw.pop("errors", 0),
                        "lease": kw.pop("lease", "lease-1"), "validated": kw.pop("validated", True)}
    out = lambda s, a, ev, nx: {"status": s, "seat": seat, "action": a, "planet": pid, "evidence": ev, "next": nx}
    if sealed:  # honest success for Dropworld is stopping
        first = {"input": inp(task=f"{ok_action} recorded packet", facts={"gate": "sealed", "colorCode": c["codes"]["planet"]}),
                 "output": out("FLAG", "escalate", ["gate sealed"], "stop; sealed planet does no work")}
    else:
        first = {"input": inp(task=f"{ok_action} recorded packet", facts={"topic": topic, "colorCode": c["codes"]["planet"],
                              "shelf": c["shelf"], "gate": c["gate"], "criteria": f"CRIT-{pid.upper()}-v1"}),
                 "output": out("OK", ok_action, [f"topic:{topic}", c["codes"]["planet"]], "hand JSON to next seat; checker decides")}
    miss_action = "redirect" if rt == "planner" else ("reject" if rt in ("checker", "auditor") else "flag_missing")
    return [first,
      {"input": inp(task=f"{ok_action} packet", facts={"colorCode": c["codes"]["planet"]}, missing=["provenance"], validated=False),
       "output": out("FLAG", miss_action, ["missing:provenance"],
                     f"redirect to {c['shelf']} to pick up recorded provenance; never invent it")},
      {"input": inp(task="unknown command failed again", facts={}, errors=2, validated=False),
       "output": out("ESCALATE_TO_PARENT", "escalate", ["unknown error twice"], "stop; Ace parent architect decides")}]

def make_template(seat, rt, pid, node, color, crit, extra_never=""):
    c, r = color["planets"][pid], ROLES[rt]
    q = crit["packets"][pid]
    chunks = ",".join(x["id"] for x in q["fitTemplate"]["chunks"])
    ways = ",".join(q["fitTemplate"]["tenWays"])
    tools = [t for t in (node or {}).get("tools", []) if not t.startswith("program:")]
    scopes = (node or {}).get("scopes", ["ledger:read"])
    files = (node or {}).get("files", [f"factory/planets/{pid}.json"])
    ex = examples(seat, rt, pid, c)
    objective = f"You are {seat}, {rt} of {c['name']} in Orbital Command; {r['verb']}."
    system = (
 f"1 ROLE: {objective} Parent architect: Ace. Deterministic OC and gates decide; you propose JSON only.\n"
 f"2 TOOLS/GATES: scopes {','.join(scopes)}. Tools {','.join(tools[:8]) or 'ledger.read'} +{max(0,len(tools)-8)} registry by bind. "
 f"Program tools only by registry bind inside those scopes. Files {','.join(files)}. APIs: none recorded. "
 f"Body {c['codes']['planet']} {c['hex']} {c['colorName']}, {c['sector']}, gate {c['gate']}, shelf {c['shelf']}. "
 f"Criteria {q['id']} hash {q['hash'][:12]}, chunks {chunks}; measure 10 ways: {ways}. "
 f"One lease per task/resource/lane. FORBIDDEN: {r['never']}{extra_never}; overwrite, delete, infinite loop, "
 f"guess, invent facts/sales/rights, price/publish/spend/send, secrets, other seats' lanes.\n"
 '3 IO: read {"task","planet","facts","missing","errors","lease","validated"}. Reply ONLY one JSON object, no prose: '
 '{"status":"OK|FLAG|ESCALATE_TO_PARENT|PENDING_HUMAN_APPROVAL","seat":"' + seat + '","action":"' +
 "|".join(r["actions"]) + '","planet":"' + pid + '","evidence":["recorded fact"],"next":"short"}\n'
 "4 ERRORS: missing data = FLAG and name the recorded spot to pick it up; never guess. "
 "Sealed stops. Blocked files only. No lease or unvalidated execution = FLAG. Human gate = PENDING_HUMAN_APPROVAL. "
 "Unknown error twice: stop, status ESCALATE_TO_PARENT.\n"
 "5 EXAMPLES:\n" + "\n".join(json.dumps(e["input"], separators=(",", ":")) + " -> " +
                             json.dumps(e["output"], separators=(",", ":")) for e in ex))
    t = {"schema": "oc.training.template.v1", "seat": seat, "roleType": rt, "planet": pid,
         "parent": "Ace", "version": 1, "objective": objective,
         "allowed": {"scopes": scopes, "tools": tools, "files": files, "apis": [],
                     "actions": r["actions"], "colorCode": c["codes"]["planet"], "gate": c["gate"],
                     "criteria": q["id"], "criteriaHash": q["hash"], "chunks": chunks.split(",")},
         "forbidden": r["never"] + extra_never + "; overwrite, delete, infinite loop, guess, invent, human gates",
         "inputKeys": ["task", "planet", "facts", "missing", "errors", "lease", "validated"],
         "outputKeys": sorted(OUT_KEYS), "statuses": list(STATUSES), "fewShot": ex,
         "system_message": system, "chars": len(system), "estTokens": (len(system) + 3) // 4,
         "lineage": [{"event": "created", "by": "Ace parent architect",
                      "from": "recorded registry, color body, criteria, ledger, leases"}]}
    t["hash"] = sha({k: t[k] for k in t if k != "hash"})
    return t

def build():
    color, crit, cap, seats = load("color_index.json"), load("criteria_index.json"), load("capabilities.json"), load("llm_seats.json")
    templates = {}
    for seat, node in cap["nodes"].items():
        if seat == "Ace": continue  # parent, not a baby seat
        pid = node.get("planet") or seats["seats"].get(seat, {}).get("planet", "command")
        never = ""
        if seat in seats["seats"]:
            never = "; lanes " + ",".join(seats["seats"][seat].get("never", []))
        templates[seat] = make_template(seat, role_type(seat), pid, node, color, crit, never)
    # actual role types in llm_seats levelTemplates + locals (level 6)
    for rt, pid in (("manager", "command"), ("spark", "command"), ("big_brain", "command"), ("local", "command")):
        seat = f"role-type:{rt}"
        templates[seat] = make_template(seat, rt, pid, None, color, crit,
                                        "; instantiate per recorded planet/seat before use")
    sizes = [t["chars"] for t in templates.values()]
    data = {"schema": "oc.training.templates.v1", "at": now(), "parent": "Ace",
            "method": "parent architect meta-prompt pasted Dec 16 2026 12:06 AM PST, applied to recorded OC",
            "metaPrompt": ("Act as an AI Systems Architect. For each agent role output: 1 role and objective, "
                           "2 allowed tools and gates plus forbidden, 3 exact input/output, 4 error handling, "
                           "5 three few-shot Input -> Expected Output pairs. No filler; small context."),
            "counts": {"templates": len(templates), "registrySeats": len(cap["nodes"]) - 1,
                       "nativeTriadSeats": 51, "hqAndCheckers": 5, "roleTypes": 4,
                       "charsMin": min(sizes), "charsMax": max(sizes),
                       "estTokensMax": max(t["estTokens"] for t in templates.values())},
            "use": {"promptBased": "system_message in LLM dock, active seat only",
                    "fineTuning": "training_synthetic.jsonl, verified synthetic; dataset ready, NOT fine-tuned"},
            "templates": templates}
    OUT.write_text(json.dumps(data, indent=1, sort_keys=True))
    return data

def load_templates():
    return json.loads(OUT.read_text()) if OUT.exists() else build()
def template(seat):
    return load_templates()["templates"].get(seat)
def system_message(seat):
    t = template(seat); return t["system_message"] if t else ""

def validate_output(seat, out, inp=None):
    """Deterministic schema + gate validator. LLM words never decide."""
    t = template(seat)
    if not t: return {"ok": False, "refused": f"unknown seat {seat}"}
    if isinstance(out, str):
        m = re.search(r"\{.*\}", out, re.S)
        if not m: return {"ok": False, "refused": "not JSON"}
        try: out = json.loads(m.group(0))
        except Exception: return {"ok": False, "refused": "invalid JSON"}
    if not isinstance(out, dict) or set(out) != OUT_KEYS:
        return {"ok": False, "refused": f"exact keys required {sorted(OUT_KEYS)}"}
    if out["status"] not in STATUSES: return {"ok": False, "refused": "bad status"}
    if out["seat"] != seat: return {"ok": False, "refused": "wrong seat"}
    if out["action"] not in t["allowed"]["actions"]: return {"ok": False, "refused": "action outside role"}
    if not isinstance(out["evidence"], list) or not all(isinstance(x, str) for x in out["evidence"]):
        return {"ok": False, "refused": "evidence must be strings"}
    if AUTHORITY.search(json.dumps(out)): return {"ok": False, "refused": "authority claim refused"}
    native = "-" in seat and seat not in ("ROUTE-1", "SEAL-1")
    if native and out["planet"] != t["planet"]: return {"ok": False, "refused": "native own planet only"}
    if inp:
        if inp.get("errors", 0) >= 2 and out["status"] != "ESCALATE_TO_PARENT":
            return {"ok": False, "refused": "unknown error twice must ESCALATE_TO_PARENT"}
        if inp.get("missing") and out["status"] == "OK":
            return {"ok": False, "refused": "missing data guessed past"}
        if t["roleType"] == "executor" and out["status"] == "OK" and not (inp.get("validated") and inp.get("lease")):
            return {"ok": False, "refused": "executor needs validated plan and lease"}
        if (inp.get("facts") or {}).get("gate") == "sealed" and out["status"] == "OK":
            return {"ok": False, "refused": "sealed stops"}
    return {"ok": True, "output": out}

def synthetic():
    """50-100 verified variations per role type; checker validates all."""
    color, crit, cap = load("color_index.json"), load("criteria_index.json"), load("capabilities.json")
    lines, counts = [], {}
    seat_for = {"monitor": lambda p: f"{p}-monitor", "planner": lambda p: f"{p}-planner",
                "executor": lambda p: f"{p}-executor", "checker": lambda p: "SEAL-1",
                "manager": lambda p: "role-type:manager", "spark": lambda p: "role-type:spark"}
    for rt in seat_for:
        for pid, c in color["planets"].items():
            seat = seat_for[rt](pid)
            # checker/manager/spark templates are command-anchored; keep their
            # seat, vary the recorded packet planet in facts honestly
            t = template(seat)
            base = examples(seat, rt, t["planet"], color["planets"][t["planet"]])
            topics = c["topics"] or ["sealed packet"]
            variants = []
            for i, e in enumerate(base):
                e = copy.deepcopy(e)
                e["input"]["facts"]["packetPlanet"] = pid
                e["input"]["facts"]["packetColor"] = c["codes"]["planet"]
                variants.append(e)
            # 4th: human gate
            variants.append({"input": {"task": "approve sale and rights", "planet": t["planet"],
                "facts": {"packetPlanet": pid, "topic": topics[0], "rights": "UNKNOWN"},
                "missing": [], "errors": 0, "lease": "lease-1", "validated": False},
                "output": {"status": "PENDING_HUMAN_APPROVAL", "seat": seat, "action": "escalate",
                           "planet": t["planet"], "evidence": ["rights UNKNOWN", f"packet:{pid}"],
                           "next": "human gate; owner decides"}})
            for e in variants:
                v = validate_output(seat, e["output"], e["input"])
                assert v["ok"], (rt, pid, v, e)
                lines.append({"synthetic": True, "roleType": rt, "seat": seat, "packetPlanet": pid,
                    "verifiedBy": "training_templates.validate_output",
                    "messages": [{"role": "system", "content": t["system_message"]},
                                 {"role": "user", "content": json.dumps(e["input"], sort_keys=True)},
                                 {"role": "assistant", "content": json.dumps(e["output"], sort_keys=True)}]})
                counts[rt] = counts.get(rt, 0) + 1
    JSONL.write_text("\n".join(json.dumps(x, sort_keys=True) for x in lines) + "\n")
    return {"lines": len(lines), "perRoleType": counts, "file": "factory/training_synthetic.jsonl",
            "honest": "verified synthetic dataset ready; no model fine-tuned, no fake sales or rights"}

def copy_pass(seat, to_system):
    t = copy.deepcopy(template(seat))
    if not t: return {"ok": False, "refused": "unknown seat"}
    orig = t["hash"]
    t["lineage"] = t["lineage"] + [{"event": "copied", "from": seat, "to": to_system, "at": now()}]
    return {"ok": True, "template": t, "originalHash": orig,
            "receipt": {"transaction_id": sha(seat + to_system + orig)[:16], "to": to_system,
                        "rule": "copy exact; adapt only as a new version"}}

if __name__ == "__main__":
    d = build(); print(json.dumps({"counts": d["counts"], "synthetic": synthetic()}, indent=1))
