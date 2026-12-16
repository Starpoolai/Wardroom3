import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import system_integration as S
d=S.build(write=False);c=[]
def t(n,x):c.append((n,bool(x)))
t("acks",len(d["broadcast"]["acks"])==161)
t("chat labelled",all(x["source"] for x in d["chat"]) and d["feed"])
t("worries",len(d["worries"])==16)
t("puzzle",d["puzzle"]["loadSpread"] and d["puzzle"]["duplicated"]==0 and "Tess Curvature" in str(d["puzzle"]))
t("friendship",[h["meter"] for h in d["friendshipFiles"]["NOVA-7|QUILL"]["history"]]==[35,20,40])
t("judge",d["disputes"][0]["judge"]["who"] not in d["disputes"][0]["parties"] and d["disputes"][0]["pairDisqualified"])
t("doom slow","Iceman" in d["disputes"][0]["doom"] and "physically slower" in d["disputes"][0]["badBehavior"])
t("bible","not finished yet" in d["bibleChapter"]["notFinished"] and len(d["bibleChapter"]["characters"])==99)
t("ui","ocIntegrationHTML" in (S.FAC.parent/"index.html").read_text())
t("honest",d["factory"]["sales"]==0 and "not live" in d["honest"])
for n,o in c:print(("PASS " if o else "FAIL ")+n)
print(f"{sum(o for _,o in c)}/{len(c)}");sys.exit(0 if all(o for _,o in c) else 1)
