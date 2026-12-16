import sys, json
sys.path.insert(0, __file__.rsplit('/',1)[0])
import color_math_teacher as M
d=M.build(); n=0
def ck(c,msg):
 global n; n+=1; assert c,msg
ck(len(M.TEN_PARTS)==10,"10 parts")
ck(d["contradictionCheck"]["pairsChecked"]==90 and d["contradictionCheck"]["contradictions"]==0,"matrix")
ms=d["loop"]["modules"]
ck(len(ms)==10 and len({m["conceptName"] for m in ms})==10,"10 cycles no repeats")
ck(all(len(m["practiceProblems"])==5 for m in ms),"5 each")
ck(all(m["verification"]["exact"]==5 for m in ms),"code verified exact")
ck(all(m["mathematicalFormula"] and m["pythonVerificationFunction"] and m["nextTopicSeed"] for m in ms),"JSON fields")
ck("Color(t) = A + t(B - A)" in ms[5]["mathematicalFormula"],"lerp exact")
ck(any("Delta-E" in m["conceptName"] for m in ms) and any("3x3" in m["conceptName"] for m in ms),"math")
ck(d["loop"]["cap"]==12 and d["killSwitchProof"]["modules"]==[],"finite kill")
ck("CIEDE2000" in d["loop"]["resumableSeed"],"seed")
ck(d["jsonl"]["lines"]==50,"jsonl")
ck(d["ragProof"] and "Delta-E" in d["ragProof"][0]["concept"],"rag")
ck(d["student"]["heldOut"]==170 and d["student"]["heldOutAccuracy"]>d["student"]["baselineHeldOut"],"student")
ck("not CNN" in d["student"]["honest"],"no fake neural")
ck(len(d["partials"])==4,"partials")
t=d["temporal"]
ck(t["tracked"]==t["of"]==3400,"tracking")
ck(t["smoothGradientMathTest"]["frames"]==21,"gradient")
ck(d["promptEditProof"]["status"]=="OK","prompt edit")
ck(M.prompt_edit("make it magical",[1,2,3])["status"]=="FLAG","unknown edit")
ck(d["semantic"]["taughtText"]["red"].startswith("stop"),"semantic")
ck(d["sizes"]["droneTableBytes"]<d["sizes"]["nativeOwnPlanetBytes"],"sizes")
ck(M._run_code(M.C["lerp"],{"a":[0,0,0],"b":[255,0,0],"t":.5})["rgb"]==[128,0,0],"lerp math")
ck(M._run_code(M.C["delta_e"],{"a":[255,0,0],"b":[255,0,0]})["deltaE"]==0,"deltaE zero")
print(f"color-math-teacher {n}/{n}")
