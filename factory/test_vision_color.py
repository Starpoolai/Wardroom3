import sys, json
sys.path.insert(0, __file__.rsplit('/',1)[0])
import vision_color as V
d=V.load_vision(); n=0
def ck(c,msg):
 global n; n+=1; assert c,msg
ck(len(V.TEN_PARTS)==10,"10 parts")
ck(d["contradictionCheck"]["pairsChecked"]==90 and d["contradictionCheck"]["contradictions"]==0,"matrix")
ck(len(d["skillPacks"])==60,"60 packs")
ck(all(p["teacherVersion"]=="ace-vision/1" for p in d["skillPacks"].values()),"versioned")
t=d["lightingTests"]
ck(t["recorded"]["after"]["all"]==17,"recorded")
for c in ("warm_indoor","cool_shadow","glare"):
 ck(t[c]["before"]["all"]<17 and t[c]["after"]["all"]==17,c+" normalized")
ck(t["washed_out"]["after"]["process"]==0,"washed honest saturation")
for c in ("extreme_glare","night"):
 ck(t[c]["calibration"]["over40"],"over40 "+c)
 ck(t[c]["fallback"]["planetsNamedByShapePosition"]==17,"fallback "+c)
ck("FIRST" in V.DIRECTIVE and "40%" in V.DIRECTIVE,"directive")
ck(len(V.gold_set())==6 and len(V.IF_THEN)==10,"gold/ifthen")
l=V.levels()
ck(l["hq"]["bytes"]>l["nativeTriadOwnPlanet"]["bytes"]>l["local"]["bytes"],"sizes shrink")
ck(l["drone"]["llm"] is False and l["drone"]["memoryLearning"] is False,"drone no brain")
ck(l["drone"]["proof"]["warm_indoor"]["bandCorrect"]==17,"drone warm")
ck(l["drone"]["proof"]["night"]["unknownOver40"]==17,"drone night unknown")
ck(l["drone"]["refusedOtherOrder"]["status"]=="REFUSED","drone obey only")
ck(all(l["nativeTriadOwnPlanet"]["proofWarmOwnPlanet"].values()),"natives")
print(f"vision-color {n}/{n}")
