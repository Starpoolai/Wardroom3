import json,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent)); import spatial_3d as S
d=json.load(open(S.FAC/"spatial_3d.json")); n=0
def t(x,ok):
 global n;n+=1;assert ok,x
t("hq",S.pos3("command",100)==(0,0,0))
t("height",any(abs(S.pos3(p,4605)[2])>10 for p in S.AB.PLANETS))
t("sealed",not d["sealedRefused"]["ok"])
t("crisis",d["testStrike"]["currentCrisis"])
t("treasury",d["extras"]["treasury"]["minting"]==0)
t("factory",d["factory"]["sales"]==0)
t("hq not meteor planet",not S.meteor_strike("command")["ok"])
t("picked shower stays picked",S.meteor_strike("market",shower=True)["targets"]==["market"])
t("random pool no hq sealed",all("command" not in S.meteor_strike(seed=x,shower=True)["targets"] and "dropworld" not in S.meteor_strike(seed=x,shower=True)["targets"] for x in range(20)))
print(f"spatial 3d {n}/{n}")
