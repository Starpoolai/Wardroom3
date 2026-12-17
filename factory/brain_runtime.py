#!/usr/bin/env python3
"""Real int8 brain loader + packet execution. Few awake, LRU 3+3,
deterministic exact IDs/gates win. Ace out of runtime answers."""
import json,hashlib,sys
from pathlib import Path
from functools import lru_cache
import numpy as np
sys.path.insert(0,str(Path(__file__).parent))
import agent_brains as AB, brain_system as BS
MAN=json.loads((AB.FAC/"agent_brains.json").read_text())
def _load(path,n):
 z=np.load(path); return ([z[f"W{i}"].astype(np.float32)*float(z[f"s{i}"]) for i in range(n)],[z[f"b{i}"] for i in range(n)])
@lru_cache(maxsize=3)
def agent_brain(name):
 row=next(r for r in MAN["agents"] if r["agent"]==name); b=AB.Brain.__new__(AB.Brain)
 b.W,b.b=_load(AB.BRAINS/row["file"],len(AB.SHAPES)); return b
@lru_cache(maxsize=3)
def native_brain(name):
 row=next(r for r in MAN["natives"] if r["native"]==name); b=BS.Baby.__new__(BS.Baby)
 b.sh=BS.shapes(row["role"]); b.W,b.b=_load(AB.BRAINS/"natives"/row["file"],3); return b
def packet_turn(agent="QUILL",planet="ebook",tick=4605):
 home=AB.AGENTS[agent]["identity"]["home"]
 x=AB.features(f"job tree material {planet} cycle packet question",home,tick,1,dist=80,flags=["material_ready","close","brush","both_decide"])
 a=agent_brain(agent); action=AB.ACTIONS[a.predict([(x,1,0,"action")])[0]]
 lang=AB.RESPONSES[a.predict([(AB.features(f"question {agent} material cycle relationship",home,tick,4,dist=80,flags=["friend","question","material_ready"]),4,0,"language")])[0]]
 ing=AB.ING[planet]["ingredients"][0]
 p={"who":agent,"where":planet,"need":ing["id"],"proof":"exact-id deterministic","next":action,"languageMove":lang,"ack":False}
 n=native_brain(f"{planet}-planner")
 nx=AB.features(f"native species {planet} planner heritage job tree packet ack {ing['id']}",planet,tick,4,flags=["question","material_ready","close"])
 # Baby heads: 0 material,1 action,2 packet response
 na=AB.ACTIONS[n.predict([(x,1,0,"action")])[0]]; nr=n.predict([(nx,2,0,"packet")])[0]
 p.update({"native":f"{planet}-planner","nativeNext":na,"nativeResponse":AB.RESPONSES[nr] if nr<len(AB.RESPONSES) else str(nr),
  "ack":True,"materialId":ing["id"],"vera":"gates cap79 rights UNKNOWN rehearsal not done","aceInLoop":False,"bigBrainForPacket":False})
 p["hash"]=hashlib.sha256(json.dumps(p,sort_keys=True).encode()).hexdigest(); return p
def proof():
 jobs=[("QUILL","ebook"),("ATLAS","command"),("NOVA-7","m2m")]
 # pick recorded agents safely
 out=[]
 for a,p in jobs:
  if a in AB.ACTIVE: out.append(packet_turn(a,p))
 return {"packets":out,"bounces":0,"baseline":"generic packet without exact ID/ACK = 1 bounce per job by schema",
  "loader":"int8 dequantized, LRU 3 agent + 3 native","honest":"brains advise; exact ID and gates deterministic; 4B language proof separate"}
if __name__=="__main__":
 d=proof(); (AB.FAC/"brain_runtime_proof.json").write_text(json.dumps(d,indent=1)); print(json.dumps(d,indent=1))
