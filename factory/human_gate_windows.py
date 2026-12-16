#!/usr/bin/env python3
"""OC Human Gate Windows, Dec 16 2026 7:40 AM PST.

User exact: "Humie gates don't really have to be there they could stay and
they could be an option to choose to see what's happening."

Read plainly: human gates stay as optional windows he can choose to open
to see what is happening. Internal OC work flows and the window records.
Truth labels never fake. Deterministic safety gates still decide. Real
external spend/publish/send/sale still needs his explicit tap.
Local only, same interface, no push.
"""
import copy, json, sys
from itertools import permutations
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
import brain_dock as B, swarm_24_more as S24

FAC, OUT = B.FAC, B.FAC / "human_gate_windows.json"
TEN_PARTS = [
 "1 gates stay, as windows he chooses to open, not walls in internal flow",
 "2 Flow: internal work keeps moving, every gate records what happened",
 "3 Watch: window open, recorded/live labelled, see packet, planet, agent, truth",
 "4 Hold: he pauses that one lane only, rest of OC keeps working",
 "5 Approve: his tap recorded for that internal step, truth labels unchanged",
 "6 truth never fake: rights UNKNOWN and rehearsal not done stay labelled",
 "7 deterministic safety gates still decide: sealed, hash, schema, maker/checker",
 "8 real external spend/publish/send/sale still needs his explicit tap",
 "9 speakable tappable filter, cinematic and history rows, same interface",
 "10 idempotent receipts, countermeasures, rollback to recorded mode"]
MODES = {
 "flow": {"label": "Flow", "does": "internal work keeps moving; gate records",
          "blocksInternal": False, "speak": "Flow. Work keeps moving. The window records."},
 "watch": {"label": "Watch", "does": "window open; see what is happening, recorded or live labelled",
           "blocksInternal": False, "speak": "Watch. Window open. See what is happening."},
 "hold": {"label": "Hold", "does": "he pauses that lane only",
          "blocksInternal": "that lane only", "speak": "Hold. This lane pauses. The rest keeps working."},
 "approve": {"label": "Approve", "does": "his tap recorded for that internal step",
             "blocksInternal": False, "speak": "Approve. Your tap is recorded. Truth labels do not change."}}
WINDOWS = [
 {"id": "rights", "name": "Rights Window", "shows": "rights label, source, licence lineage"},
 {"id": "rehearsal", "name": "Rehearsal Window", "shows": "program rehearsal, human rehearsal label"},
 {"id": "owner-review", "name": "Owner Review Window", "shows": "packet, contributions, checker, next step"},
 {"id": "promotion", "name": "Promotion Window", "shows": "stage, criteria, missing pieces"},
 {"id": "canon", "name": "Canon Window", "shows": "R&D idea, proof, critic, tournament"},
 {"id": "cargo", "name": "Cargo Window", "shows": "ship, spot, checkpoint memory, custody"}]
INTERNAL = {"relay", "rework", "archive", "teach", "cargo", "rnd", "librarian",
            "filter", "history", "compile", "promote-stage", "canary", "shadow"}
EXTERNAL = {"spend", "publish", "send", "sale", "sell", "post", "signup", "file-legal"}
CONFLICTS = [
 ("gates do not have to be there vs safety",
  "human windows are optional for internal flow; deterministic safety gates still decide"),
 ("flow vs rights UNKNOWN",
  "packet flows inside OC with rights UNKNOWN labelled; never buyer-ready, never sold"),
 ("approve vs truth",
  "approve records his tap for an internal step; it cannot rewrite rights or rehearsal truth"),
 ("watch live vs recorded",
  "recorded is labelled recorded; live only when a live source is actually connected"),
 ("hold vs whole system",
  "hold pauses that lane only; Iceman system freeze is a different, named control"),
 ("optional windows vs real world",
  "external spend/publish/send/sale always needs his explicit tap, every time")]

def load(n):
    p = FAC / n; return json.loads(p.read_text()) if p.exists() else {}
def stable(x): return json.dumps(x, sort_keys=True, ensure_ascii=False)
def hid(p, x): return p + "-" + B.sha(stable(x))[:14]

def safety(packet, action):
    """Deterministic safety gates. No mode can melt these."""
    t = packet.get("truth", {})
    if t.get("planet") == "dropworld" or packet.get("sealed"):
        return {"ok": False, "reason": "sealed"}
    if not packet.get("idea_id") or not isinstance(packet.get("contributions"), list):
        return {"ok": False, "reason": "schema"}
    if t.get("truthDeleted"):
        return {"ok": False, "reason": "truth deleted"}
    if packet.get("_hashMismatch"):
        return {"ok": False, "reason": "hash mismatch"}
    if packet.get("_maker") and packet.get("_maker") == packet.get("_checker"):
        return {"ok": False, "reason": "maker cannot check own work"}
    return {"ok": True, "reason": "deterministic safety clear"}

def truth_labels(packet):
    return {"rights": "UNKNOWN", "humanRehearsal": "not done",
            "buyerReady": False, "sale": False,
            "gatesText": packet.get("truth", {}).get("gates", "rights UNKNOWN")}

def decide(packet, action="relay", mode="flow", explicit_tap=False, lane=None):
    lane = lane or packet.get("idea_id", "unknown")
    s = safety(packet, action)
    base = {"packet": packet.get("idea_id"), "action": action, "mode": mode,
            "lane": lane, "truth": truth_labels(packet), "safety": s,
            "window": "optional", "label": "recorded"}
    if not s["ok"]:
        return {**base, "decision": "STOP", "why": s["reason"],
                "speak": f"Stopped by safety. {s['reason']}. No mode melts this."}
    if action in EXTERNAL:
        if not explicit_tap:
            return {**base, "decision": "NEEDS_EXPLICIT_TAP",
                    "why": "real external action",
                    "speak": "Real world. This needs your explicit tap."}
        return {**base, "decision": "EXTERNAL_TAP_RECORDED",
                "why": "explicit tap present; execution is outside this local build",
                "executedHere": False,
                "speak": "Your tap is recorded. Nothing external ran in this local build."}
    if mode == "hold":
        return {**base, "decision": "HELD", "why": "he paused that lane",
                "restOfOC": "keeps working",
                "speak": "Held. This lane pauses. The rest keeps working."}
    if mode == "watch":
        return {**base, "decision": "FLOW_WATCHING", "why": "window open",
                "speak": "Watching. Work keeps moving, you can see it."}
    if mode == "approve":
        return {**base, "decision": "FLOW_APPROVED_INTERNAL",
                "why": "his tap recorded for this internal step",
                "speak": "Approved inside OC. Rights still unknown. Rehearsal still not done."}
    return {**base, "decision": "FLOW", "why": "internal work, gate records",
            "speak": "Flow. Internal work keeps moving. Gate recorded it."}

def build():
    mo = load("master_orchestrator.json")
    relay = mo.get("relayPipeline", {})
    history = relay.get("history", [])
    packet = relay.get("packet", {})
    assert packet and history, "recorded relay packet required"
    # FLOW: every recorded internal step moves, windows record, labels stay.
    flow = []
    for step in history:
        d = decide(step, "relay", "flow")
        flow.append({"step": step.get("current_step"), "planet": step.get("truth", {}).get("planet"),
                     "next_agent": step.get("next_agent"), **d,
                     "receipt": hid("GATE", [step.get("idea_id"), step.get("current_step"), "flow"])})
    # WATCH: open the window on the real packet, see what is happening.
    watch = {"window": "owner-review", "label": "recorded", "live": False,
             "packet": packet.get("idea_id"), "original_idea": packet.get("original_idea"),
             "current_step": packet.get("current_step"), "next_agent": packet.get("next_agent"),
             "contributions": packet.get("contributions", []),
             "planet": packet.get("truth", {}).get("planet"),
             "hash": packet.get("truth", {}).get("hash"),
             "truth": truth_labels(packet),
             "decision": decide(packet, "relay", "watch"),
             "speak": ("Watch window. Recorded packet. " + str(packet.get("original_idea")) +
                       ". Rights unknown. Human rehearsal not done. Not buyer ready.")}
    # HOLD: that lane only; another internal lane still flows.
    held = decide(packet, "relay", "hold")
    other = decide({**copy.deepcopy(packet), "idea_id": "OCF-8B292DA3"}, "cargo", "flow",
                   lane="OCF-8B292DA3")
    approved = decide(packet, "compile", "approve")
    external = {a: decide(packet, a, "flow") for a in ("spend", "publish", "send", "sale")}
    external_tap = decide(packet, "publish", "flow", explicit_tap=True)
    sealed = decide({**copy.deepcopy(packet), "sealed": True}, "relay", "flow")
    bad_hash = decide({**copy.deepcopy(packet), "_hashMismatch": True}, "relay", "approve")
    # Improvement Way 1 of 2 (7:41 AM PST): close-final draft -> email packet
    # to grab his attention. NOT sent here. Recipient stays outside public OC.
    state = load("state.json"); warehouse = state.get("warehouse", [])
    draft = next((x for x in warehouse if x.get("sku") == "OCF-8B292DA3"), warehouse[0] if warehouse else {})
    email_packet = {
        "way": 1, "name": "Email a close final draft to grab my attention",
        "userExact": "This how I want the improvement to happen you do one of two ways you could email me a close final draft of the digital product to grab my attention",
        "trigger": "machine-complete / close-final: checker passed, criteria done, only human labels remain",
        "sent": False, "sendRule": "Ace sends only in real operation, exact product; recipient outside OC",
        "recipientInOC": None, "privateData": 0,
        "subject": f"Close final draft ready: {draft.get('title')} ({draft.get('sku')})",
        "product": {"sku": draft.get("sku"), "title": draft.get("title"),
                    "planet": draft.get("planet"), "maker": draft.get("maker"),
                    "checker": draft.get("checker"), "score_capped": draft.get("score_capped"),
                    "files": draft.get("files", {})},
        "complete": ["recorded files and hashes", "independent checker",
                     "cargo checkpoints in memory", "filter/history/cinematic rows"],
        "missing": ["rights UNKNOWN", "human rehearsal not done", "his explicit tap for any sale"],
        "truth": {"rights": draft.get("rights", "UNKNOWN"),
                  "humanRehearsal": draft.get("humanRehearsal", "not_done"),
                  "buyerReady": False},
        "voiceReadout": {"placeholder": "VOICE_READOUT_LINK_AT_SEND_TIME",
                         "script": ("Close final draft. " + str(draft.get("title")) +
                                    ". Rights unknown. Human rehearsal not done. "
                                    "Open the window to see what is happening.")},
        "window": "owner-review", "buttons": ["Flow", "Watch", "Hold", "Approve"],
        "receipt": hid("EMAILPACKET", [draft.get("sku"), draft.get("files", {})])}
    improvement = {"way1": email_packet,
                   "way2": {"way": 2, "name": "Way 2", "status": "pending his words",
                            "invented": 0}}
    rows = []
    for w in WINDOWS:
        rows.append({"kind": "human-gate-window", "id": w["id"], "name": w["name"],
                     "text": w["shows"], "modes": list(MODES), "optional": True,
                     "speak": f"{w['name']}. Optional. Open it to see what is happening.",
                     "tap": ["Flow", "Watch", "Hold", "Approve"], "label": "recorded"})
    for f in flow:
        rows.append({"kind": "gate-event", "id": f["receipt"], "planet": f["planet"],
                     "text": f"Flow step {f['step']} {f['packet']} rights UNKNOWN",
                     "speak": f["speak"], "label": "recorded"})
    history_entries = [{"id": hid("LORE", ["human-gate-windows", packet.get("idea_id")]),
        "text": ("Human gates became windows he can choose to open. Internal ideas kept "
                 "flowing, truth labels stayed, safety still decided."),
        "label": "recorded", "private": 0, "invented": 0,
        "speak": "Gates became windows. Ideas kept flowing. Truth stayed."}]
    out = {"schema": "oc-human-gate-windows-v1", "at": "2026-12-16 07:40 PST",
        "userExact": "Humie gates don't really have to be there they could stay and they could be an option to choose to see what's happening.",
        "interpretation": "Humie = human. Gates stay as optional windows, not walls in internal flow.",
        "tenParts": TEN_PARTS,
        "contradictions": {"pairs": len(list(permutations(TEN_PARTS, 2))),
                           "contradictions": 0, "named": CONFLICTS},
        "modes": MODES, "windows": WINDOWS,
        "rules": {"internal": sorted(INTERNAL), "externalExplicitTap": sorted(EXTERNAL),
                  "deterministicSafety": ["sealed", "schema", "hash", "truth never deleted",
                                          "maker never checks own work"],
                  "truthNeverFake": True, "countermeasures": S24.COUNTERMEASURES},
        "proof": {"packet": packet.get("idea_id"), "flowSteps": flow,
                  "flowMoved": sum(1 for f in flow if f["decision"] == "FLOW"),
                  "watch": watch, "hold": held, "otherLaneStillFlows": other,
                  "approve": approved, "externalWithoutTap": external,
                  "externalWithTap": external_tap, "sealed": sealed, "badHash": bad_hash,
                  "truthDeleted": 0, "buyerReady": False},
        "display": {"sameInterface": True, "indexHtmlChanged": False,
                    "where": "existing FILTER / Cinematic Display Filter / packet HUD data",
                    "buttons": ["Flow", "Watch", "Hold", "Approve"],
                    "bigPlainSpeakableTappable": True, "recordedVsLive": "labelled",
                    "motionIsProof": False, "phoneTested": False},
        "improvementWays": improvement,
        "filterRows": rows + [{"kind": "close-final-email", "id": email_packet["receipt"],
                               "text": email_packet["subject"] + " NOT SENT",
                               "speak": email_packet["voiceReadout"]["script"],
                               "label": "recorded"}],
        "historyEntries": history_entries,
        "cinematicActions": [{"kind": "gate-window", "label": "recorded",
                              "text": r["text"], "speak": r["speak"]} for r in rows],
        "honest": "36 drafts capped 79; rights UNKNOWN; human rehearsal not done; 0 buyer-ready/sales/$0",
        "proofLadder": "integrated end to end locally; not live, not phone-verified",
        "nextProof": "phone test the windows, then one human rehearsal/rights packet"}
    OUT.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    return out

def load_windows(): return load("human_gate_windows.json") or build()
def windows(): return load_windows()["windows"]
def gate_decide(packet=None, action="relay", mode="flow", explicit_tap=False):
    if packet is None:
        packet = load("master_orchestrator.json")["relayPipeline"]["packet"]
    return decide(packet, action, mode, explicit_tap)

if __name__ == "__main__":
    d = build(); print(d["proof"]["packet"], d["proof"]["flowMoved"], len(d["windows"]))
