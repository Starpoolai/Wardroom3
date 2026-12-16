import json,re,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
import universe_bible_book as B
d=B.build(); x=d["text"]; s=B.j("state.json"); c=[]
def t(n,v): c.append((n,bool(v)))
t("14 chapters",d["chapters"]==14 and d["lines"]>500 and d["words"]>5000)
t("state counts",f"factory run {s['runs']}" in x and f"{len(s['warehouse'])} drafts capped 79" in x)
t("all planets",all(f"`planet:{p}`" in x for p in s["planetWork"]) and d["planets"]==17)
t("all drafts",all(f"`draft:{w['sku']}`" in x and w["title"] in x for w in s["warehouse"]))
t("all agents",all(f"`agent:{a}`" in x for a in B.j("drone_ability.json")["agents"]))
t("organizers",d["organizers"]==32 and all(p["name"] in x for p in B.j("information_organizers.json")["species"]["people"]))
t("locals",f"{sum(v['filed'] for v in s['locals'].values())} topics filed" in x)
t("registry audit",str(B.j("capability_registry.json")["counts"]["entries"]) in x
  and all(e["audit_id"] in x for e in B.j("master_audit.json")["trail"]))
t("gates honest","0 buyer-ready" in x and "rights UNKNOWN" in x and "not a video game" in x)
t("open slot hooks","[OPEN_SLOT]" in x and "exactly three Canon Hooks" in x and "quarantine" in x)
t("sources each chapter",x.count("> Sources:")>=14)
t("index",d["canonIds"]>200 and "canon IDs indexed" in x)
t("private screen",not B.PRIVATE.search(x) and "Supreme Grand Architect sent Ace" in x)
t("no sale claim","not a SKU for sale" in x and "no shared live brain" in x)
t("generated sync",B.build(write=False)["text"]==x)
for n,ok in c: print(("PASS " if ok else "FAIL ")+n)
print(f"{sum(v for _,v in c)}/{len(c)}"); sys.exit(0 if all(v for _,v in c) else 1)
