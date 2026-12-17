import sys, tempfile
from pathlib import Path
sys.path.insert(0, __file__.rsplit('/',1)[0])
import rd_swarm as R, swarm_memory as M
tmp=Path(tempfile.mkdtemp())/"brain.db"; d=R.build(tmp,write=False); n=0
def ck(c,msg):
 global n; n+=1; assert c,msg
ck(len(d["tenParts"])==10 and len(d["bigRD"]["strictGates"])==11,"10 parts gates")
ck(d["counts"]=={"planetSystems":17,"activeReports":16,"sealed":1,"tracks":48,"ideas":11,"negativeTracks":0},"counts")
ck(d["planetSystems"]["dropworld"]["sealed"],"sealed")
ck(all(r["receipt"]["via"]=="Cargo/Librarian" for p,r in d["planetSystems"].items() if p!="dropworld"),"receipts")
ck(all(r["critique"]["verdict"]=="verified" for p,r in d["planetSystems"].items() if p!="dropworld"),"critics")
ck(all(set(r["scouts"])=={"records","sources","repo","datasets"} for p,r in d["planetSystems"].items() if p!="dropworld"),"scouts")
ck(d["planetSystems"]["patternry"]["negativeResults"],"negative")
ck(all(x["proofState"]=="partial" and x["missingProof"] and x["gapExperiments"] for x in d["ideasTournament"]),"partial proof gaps")
ck(all(not x["canon"] and not x["sold"] and x["rights"]=="UNKNOWN" for x in d["ideasTournament"]),"partial never canon sold")
ck(all(x["criteria458"]["total"]==458 and x["debate"]["evidenceHash"] for x in d["ideasTournament"]),"criteria debate")
ck("pasted citations not used" in d["honest"],"citations")
m=M.SwarmMemory(tmp)
ck(not m.baby_librarian_view("Klik","rnd")["ok"] and m.baby_librarian_view("rnd-monitor","rnd")["ok"],"baby access")
ck(m.db.execute("SELECT COUNT(*) FROM rd_reports").fetchone()[0]==16,"reports db")
m.close()
print(f"rd-swarm {n}/{n}")
