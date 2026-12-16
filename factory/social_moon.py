"""Social Media Moon (owner, Dec 15 2026).

A moon of the Social Media Hub for @lasvegas.ai.trustdesk. Public OC is
not the inbox: Ace's private bridge alone may touch Instagram. This
factory seam reads only an allowlisted safe snapshot and drops everything
else by construction. No DM text, other people, thread IDs, tokens,
cookies or draft text. Profile connected to Ace; messages are separate
and currently false. No frequent polling, bulk export, send or post.
"""
import json, re
from datetime import datetime

PROFILE = "@lasvegas.ai.trustdesk"
COUNTS = ("notificationsUnread","messagesUnread","messageRequests","commentsNew",
 "likesNew","followersNew","inboxThreads","leads","drafts","awaitingApproval","profilePosts")
POLICY = {
 "bridge":"Ace private bridge only; public GitHub OC has no Instagram credentials",
 "check":"on an Ace visit or owner request, at most once an hour; no frequent polling",
 "scope":"small recent check only, no bulk export or full-history scrape",
 "public":"safe status, counts and generic tasks only",
 "private":"message text, people, threads, drafts and tokens stay with Ace",
 "send":"Ace connector only, exact owner-approved text and confirmed recipient; OC never sends",
 "post":"no post, bio, like, follow or comment without verified confirmation and owner tap",
 "replies":"ONLY replies, never message anyone first; five topics, five approved patterns each, one per reply, no repeat to the same person; off topic gets no reply; no purchase, price, identity or internal information"}
# Reply gate summary mirrored from social-reply-gates.js. Drafting itself
# runs only in Ace's private bridge; the factory never sees a message.
REPLY_GATES={"inboundOnly":True,"neverMessageFirst":True,
 "intents":[{"id":i,"patterns":5} for i in ("helper","missed","start","timing","fit")],
 "patternsPerIntent":5,"onePatternPerReply":True,"noRepeatToSamePerson":True,
 "unrelated":"no reply, private task only","cooldownHours":24,"maxChars":380,
 "linkAllowlist":"the Get Started intake only","checker":"SEAL-1 independent",
 "comments":{"patterns":5,"relevanceThreshold":0.70,"withinDays":7,"oneReply":True},
 "likes":{"patterns":5,"queueIntakeLinkAutomatically":True,"dailyCap":10,"perPersonDays":30,
  "noBots":True,"sendStillNeedsOwnerExactApproval":True,"noSilentMassDM":True},
 "viewers":"none","ownerExactApprovalRequired":True,"ocCanSend":False}
AGENTS = [
 {"name":"AEO-1","seat":"search and organize","job":"asks the private bridge for small recent searches; organizes counts, leads and task lanes"},
 {"name":"VANTA","seat":"reply and content drafts","job":"drafts replies and social content privately with Ace; OC sees draft counts only"},
 {"name":"MUSE-9","seat":"comments, likes and persona","job":"sorts comment and like counts and drafts persona-safe responses"},
 {"name":"SEAL-1","seat":"independent checker","job":"checks claims, privacy and the exact-approval gate; never drafts and approves the same item"}]

def _count(x):
    return x if isinstance(x,int) and not isinstance(x,bool) and 0 <= x <= 1000000 else None

def _iso(x):
    if not isinstance(x,str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:?\d{2})",x):
        return None
    try:
        datetime.fromisoformat(x.replace("Z","+00:00")); return x
    except ValueError:
        return None

def sanitize(data):
    data = data if isinstance(data,dict) else {}
    c = data.get("connections") if isinstance(data.get("connections"),dict) else {}
    raw = data.get("counts") if isinstance(data.get("counts"),dict) else {}
    return {"schema":"oc-social-moon-safe/1","profile":PROFILE,"planet":"social",
     "connections":{"profile":c["profile"] if isinstance(c.get("profile"),bool) else True,
                    "messages":c.get("messages") is True},
     "checkedAt":_iso(data.get("checkedAt")),
     "counts":{k:_count(raw.get(k)) for k in COUNTS}}

def _shown(x): return "unknown" if x is None else x

def tasks(s):
    c=s["counts"]; out=[]
    def add(i,agent,kind,status,why):
        out.append({"id":"social:"+i,"agent":agent,"kind":kind,"status":status,
                    "why":why,"privateContentInOC":False})
    if not s["connections"]["messages"]:
        add("messages-connection","Ace","connect Instagram messages separately","blocked",
            "profile connection does not include messages; no DM access is claimed")
    if (c["notificationsUnread"] or 0)>0:
        add("notifications","AEO-1","organize notifications","ready private bridge",
            f"{c['notificationsUnread']} unread by count only")
    if s["connections"]["messages"] and ((c["messagesUnread"] or 0)>0 or (c["messageRequests"] or 0)>0):
        add("messages","VANTA","search recent messages and draft replies","ready private bridge",
            f"{_shown(c['messagesUnread'])} unread and {_shown(c['messageRequests'])} requests by count only")
    if (c["commentsNew"] or 0)>0 or (c["likesNew"] or 0)>0:
        add("comments-likes","MUSE-9","organize comments and likes","ready private bridge",
            f"{_shown(c['commentsNew'])} comments and {_shown(c['likesNew'])} likes by count only")
    if (c["leads"] or 0)>0:
        add("leads","AEO-1","organize leads","ready private bridge",f"{c['leads']} leads by count only")
    if (c["drafts"] or 0)>0 or (c["awaitingApproval"] or 0)>0:
        add("approval","SEAL-1","check drafts for owner approval","waiting owner",
            f"{_shown(c['drafts'])} drafts, {_shown(c['awaitingApproval'])} awaiting exact approval")
    if not out:
        add("quiet","AEO-1","quiet watch","standby","no safe count says work is waiting; nothing invented")
    return out

def send_gate(snapshot, approval=None):
    s=sanitize(snapshot); a=approval or {}; reasons=[]
    if not s["connections"]["messages"]: reasons.append("Instagram messages are not connected")
    if a.get("exactTextApprovedByOwner") is not True: reasons.append("exact text not owner-approved")
    if a.get("recipientConfirmedByAce") is not True: reasons.append("recipient not confirmed in the private bridge")
    if a.get("checkerPassed") is not True: reasons.append("independent checker has not passed it")
    return {"allowedForAceConnector":not reasons,"ocCanSend":False,"reasons":reasons,
            "note":"Booleans only here. Exact text and recipient never enter public OC."}

def moon(state, root):
    data={}
    p=root/"data"/"social-moon-status.json"
    if p.exists():
        try: data=json.loads(p.read_text())
        except Exception: data={}
    s=sanitize(data); t=tasks(s); c=s["counts"]
    speech=(f"Social Media Moon, {PROFILE}. Profile "
      f"{'connected to Ace' if s['connections']['profile'] else 'not connected'}; messages "
      f"{'connected' if s['connections']['messages'] else 'not connected'}. "
      f"Last private check {s['checkedAt'] or 'unknown'}. Notifications {_shown(c['notificationsUnread'])}, "
      f"messages {_shown(c['messagesUnread'])}, comments {_shown(c['commentsNew'])}, "
      f"likes {_shown(c['likesNew'])}, leads {_shown(c['leads'])}, drafts {_shown(c['drafts'])}. "
      "Counts and generic tasks only. OC never sends.")
    rec={"run":state.get("runs",0),"origin":"Dec 15, 2026, Supreme Grand Architect; no earlier past invented",
     "name":"Social Media Moon","planet":"social","profile":PROFILE,
     "connections":s["connections"],"checkedAt":s["checkedAt"],"counts":c,"tasks":t,"replyGates":REPLY_GATES,
     "agents":AGENTS,"policy":POLICY,"sendGate":send_gate(s),
     "purpose":"let the civilization see and organize social work without exposing the inbox",
     "history":"Raised Dec 15, 2026 as a moon of the Social Media Hub: Ace private bridge, safe counts in OC, owner exact approval before any message.",
     "limit":"Safe counts only; reply drafting runs in Ace private bridge and every send needs owner exact approval. No notification, DM, like or lead is invented.",
     "speech":speech}
    receipts=[
     {"name":"Social Media Moon","station":"Social Media Hub moon",
      "action":"safe status, counts and generic tasks","input":"Ace private-bridge allowlisted snapshot",
      "output":speech,"status":"active" if s["checkedAt"] else "standby",
      "reason":"" if s["checkedAt"] else "no safe checked snapshot yet; nothing invented"},
     {"name":"Ace Private Social Bridge","station":"outside public OC",
      "action":"small recent Instagram check on Ace visit or owner request",
      "input":"Ace connector only","output":"allowlisted counts only",
      "status":"active" if s["checkedAt"] else "standby",
      "reason":"" if s["checkedAt"] else "not checked in this record; no frequent polling"}]
    for a in AGENTS:
        mine=[x for x in t if x["agent"]==a["name"]]
        receipts.append({"name":a["name"]+" Social Moon","station":"Social Media Moon "+a["seat"],
         "action":a["job"],"input":"safe counts and private-bridge task lane",
         "output":"; ".join(x["kind"] for x in mine) or None,
         "status":"active" if any(x["status"]!="standby" for x in mine) else "standby",
         "reason":"" if mine else "no recorded social task this run"})
    rec["receipts"]=receipts
    hist=state.setdefault("socialMoonHistory",[])
    hist.append({k:rec[k] for k in ("run","checkedAt","connections","counts","tasks")})
    state["socialMoonHistory"]=hist[-30:]
    return rec
