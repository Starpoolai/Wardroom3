#!/usr/bin/env python3
"""OC immune access gate. Dec 16, 2026 8:43 AM PST.

Owner direction, paraphrased in code so no credential is ever recorded:
the immune system permits Ace and a guest AI only the owner can invite;
100 unique 20-digit one-time invite codes the owner can pass out, an
owner return path as Supreme Grand Master Architect, buried deep in code.

Security truth: "buried deep" is salted hashes in this gate, never plain
codes. Plain codes live only in one private file outside the repo
(chmod 600), never in the repo, chat, handoff, or logs. This module never
prints a code. One use, expiry, revoke, failed-attempt rate limit.
Local programs only: Ace's local seat is a bounded process identity, not
a cryptographic network login; no server exists yet.
"""
import hashlib,hmac,json,os,secrets,sqlite3,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B
FAC=B.FAC
HASHES=FAC/"immune_access_hashes.json"
PRIVATE=Path.home()/"workspace/private/oc-immune-codes-2026-12-16.txt"
NOW=1797439380.0  # 2026-12-16 08:43 PST
SETTINGS={"guestInviteCodes":100,"ownerReturnCodes":10,"digits":20,"oneUse":True,
 "guestExpiryDays":180,"ownerExpiryDays":365,"guestSessionMinutes":60,
 "ownerSessionHours":12,"failedAttemptsCap":5,"rateWindowSeconds":900,
 "hash":"SHA-256, unique random salt per code; constant-time compare",
 "plainCodes":"one private file outside repo, chmod 600; never repo/chat/logs",
 "outsideAccess":"Ace local seat, owner return code, or owner-invited guest AI code only",
 "inside":"named OC agents keep bounded immune roles; no outside identity inherits them",
 "guestGets":"read recorded shared OC + propose; no spend/publish/send/sale/rights/sealed/private heads",
 "ownerGets":"Supreme Grand Master Architect seat; external actions still his explicit tap",
 "revoke":"owner or Ace revokes any unused code by id; used stays used",
 "honest":"local gate and hashes; no server/network login claimed"}
def _hash(salt,code): return hashlib.sha256(bytes.fromhex(salt)+b":"+code.encode()).hexdigest()
def _new_code(seen):
 while True:
  c=str(secrets.randbelow(9*10**19)+10**19)  # exactly 20 digits
  if c not in seen: seen.add(c); return c
def ensure_codes():
 """Generate once. Returns counts only; never a code value."""
 if HASHES.exists():
  d=json.loads(HASHES.read_text())
  return {"generated":False,"codes":len(d["codes"]),"privateFileExists":PRIVATE.exists()}
 seen=set(); rows=[]; lines=[
  "OC immune codes - PRIVATE. Never commit, paste in chat, or share this file.",
  "Give one guest code to one invited AI only. Every code works once.",
  "Guest codes expire 180 days from 2026-12-16. Owner return codes 365 days.","",
  "GUEST AI INVITE CODES (100)"]
 for kind,n,days,prefix in (("guest",100,180,"G"),("owner",10,365,"O")):
  if kind=="owner": lines += ["","OWNER RETURN CODES - Supreme Grand Master Architect (10)"]
  for i in range(1,n+1):
   code=_new_code(seen); salt=secrets.token_hex(16); cid=f"{prefix}-{i:03d}"
   rows.append({"id":cid,"kind":kind,"salt":salt,"hash":_hash(salt,code),
                "expires":NOW+days*86400})
   lines.append(f"{cid}  {code}")
 PRIVATE.parent.mkdir(parents=True,exist_ok=True)
 os.chmod(PRIVATE.parent,0o700)
 fd=os.open(PRIVATE,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 with os.fdopen(fd,"w") as f: f.write("\n".join(lines)+"\n")
 HASHES.write_text(json.dumps({"schema":"oc-immune-access-hashes-v1",
  "at":"2026-12-16 08:43 PST","settings":SETTINGS,"codes":rows,
  "plainCodesInRepo":0},indent=1,sort_keys=True)+"\n")
 return {"generated":True,"codes":len(rows),"privateFileExists":True}

class Gate:
 def __init__(self,hashes=None,db=None):
  self.rows=(hashes or json.loads(HASHES.read_text()))["codes"]
  self.db=sqlite3.connect(db or FAC/"swarm_memory.db"); self.db.row_factory=sqlite3.Row
  self.db.executescript("""
  CREATE TABLE IF NOT EXISTS immune_access(id TEXT PRIMARY KEY,status TEXT,
   used_by TEXT,used_at REAL,note TEXT);
  CREATE TABLE IF NOT EXISTS immune_access_attempts(who TEXT,at REAL,ok INT);""")
  self.db.commit()
 def close(self): self.db.close()
 def _status(self,cid):
  r=self.db.execute("SELECT * FROM immune_access WHERE id=?",(cid,)).fetchone()
  return dict(r) if r else {"id":cid,"status":"unused"}
 def _attempt(self,who,now,ok):
  self.db.execute("INSERT INTO immune_access_attempts VALUES(?,?,?)",(who,now,int(ok)))
  self.db.commit()
 def redeem(self,code,who,kind="guest",now=NOW):
  code=str(code).strip().replace(" ","").replace("-","")
  fails=self.db.execute("SELECT COUNT(*) FROM immune_access_attempts WHERE who=? "
   "AND ok=0 AND at>?",(who,now-SETTINGS["rateWindowSeconds"])).fetchone()[0]
  if fails>=SETTINGS["failedAttemptsCap"]:
   return {"ok":False,"refused":"rate limited: 5 failed attempts, wait 15 minutes"}
  if not (code.isdigit() and len(code)==20):
   self._attempt(who,now,False); return {"ok":False,"refused":"code must be 20 digits"}
  hit=None
  for r in self.rows:  # check every hash, constant-time compare
   if hmac.compare_digest(_hash(r["salt"],code),r["hash"]): hit=r
  if not hit or hit["kind"]!=kind:
   self._attempt(who,now,False); return {"ok":False,"refused":"code not recognized for this door"}
  st=self._status(hit["id"])
  if st["status"]!="unused":
   self._attempt(who,now,False); return {"ok":False,"refused":f"code {hit['id']} is {st['status']}; one use only"}
  if now>hit["expires"]:
   self._attempt(who,now,False); return {"ok":False,"refused":f"code {hit['id']} expired"}
  self.db.execute("INSERT INTO immune_access VALUES(?,?,?,?,?)",
   (hit["id"],"used",who,now,kind)); self.db.commit(); self._attempt(who,now,True)
  mins=SETTINGS["guestSessionMinutes"] if kind=="guest" else SETTINGS["ownerSessionHours"]*60
  return {"ok":True,"id":hit["id"],"kind":kind,"who":who,"sessionMinutes":mins,
   "expiresAt":now+mins*60,"gets":SETTINGS["guestGets"] if kind=="guest" else SETTINGS["ownerGets"],
   "speak":("Welcome, invited guest AI. One hour, recorded shared OC, propose only."
            if kind=="guest" else "Welcome back, Supreme Grand Master Architect.")}
 def revoke(self,cid,by="Ace"):
  if by not in ("Ace","Supreme Grand Master Architect","owner"):
   return {"ok":False,"refused":"owner or Ace only"}
  if cid not in {r["id"] for r in self.rows}: return {"ok":False,"refused":"unknown code id"}
  if self._status(cid)["status"]!="unused":
   return {"ok":False,"refused":"only an unused code can be revoked"}
  self.db.execute("INSERT INTO immune_access VALUES(?,?,?,?,?)",
   (cid,"revoked",by,NOW,"owner/Ace revoke")); self.db.commit()
  return {"ok":True,"id":cid,"status":"revoked"}
 def ace(self):
  return {"ok":True,"who":"Ace","door":"local Ace seat, no code in repo",
   "honest":"bounded local process identity, not a network login"}
 def summary(self):
  used={r["id"]:r["status"] for r in self.db.execute("SELECT * FROM immune_access")}
  return {"settings":SETTINGS,
   "counts":{"guest":sum(r["kind"]=="guest" for r in self.rows),
    "ownerReturn":sum(r["kind"]=="owner" for r in self.rows),
    "used":sum(v=="used" for v in used.values()),
    "revoked":sum(v=="revoked" for v in used.values()),"plainCodesInRepo":0},
   "ace":self.ace(),
   "privateFile":"outside repo, chmod 600 (path held by Ace, values never reported)",
   "speak":"Immune gate: Ace, the Supreme Grand Master Architect by owner return code, or one invited guest AI per one-time code. One hundred guest codes, ten owner return codes, twenty digits each. Only salted hashes live in OC."}
def build():
 ensure_codes(); g=Gate(); s=g.summary(); g.close(); return s
if __name__=="__main__":
 print(build()["counts"])  # counts only, never codes
