import ingredient_specs as I
o=I.build(write=False); p=o["planets"]; n=0
def t(c):
 global n; n+=1; assert c,n
t(len(p)==16 and "dropworld" not in p)
t(all(v["count"]>=10 for v in p.values()))
t(all(len({s["id"] for s in v["ingredients"]})==v["count"] for v in p.values()))
t(all(len(v["kinds"])>=7 for v in p.values()))
t(all(v["web"]>=5 for v in p.values()))
req=["what","source","date","taint","rights","use","inputs","outputs","checker","limits","construct","assembly","fileAndIndex","package","handoff","hash"]
t(all(all(s.get(k) for k in req) for v in p.values() for s in v["ingredients"]))
t(all(len(s["construct"])>=2 and len(s["assembly"])>=6 for v in p.values() for s in v["ingredients"]))
t(all(s["handoff"]["receiver"] and s["handoff"]["envelope"]["idempotency"] and s["handoff"]["qa"] and s["handoff"]["receipt"] for v in p.values() for s in v["ingredients"]))
t(all("untrusted" in s["taint"] for v in p.values() for s in v["ingredients"] if s["kind"]=="web-reference"))
t(p["market"]["blocked"] and p["patternry"]["blocked"] and p["printforge"]["blocked"])
t(o["counts"]["freshWeb"]==39)
t(I.build(write=False)==o)
print(f"ingredient-specs {n}/{n}")
