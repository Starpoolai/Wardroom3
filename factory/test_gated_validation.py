import gated_validation as G
o=G.build(write=False); n=0
def t(c):
 global n; n+=1; assert c,n
t(set(o["planets"])=={"market","rnd","m2m","proving","assay"})
t(len(o["reroutingRoom"])==11 and "dropworld" not in o["reroutingRoom"])
t(o["proof"]["counts"]["seedPass"]==5)
t(o["proof"]["counts"]["failCaught"]==9)
t(all(v["seedVerdict"]["gates"]=={k:"PASS" for k in v["gates"]} for v in o["planets"].values()))
t(all(v["seedPayload"]["maker"]!=v["seedPayload"]["checker"] for v in o["planets"].values()))
t(all(v["seedPayload"]["realityManifest"]["pricingTier"]=="UNKNOWN" for v in o["planets"].values()))
t(all("[OPEN_SLOT]" in v["seedPayload"]["Verification_Source"]["humanComplaint"] for v in o["planets"].values()))
t(all(v["reroute"] for v in o["planets"].values()))
t(all("cap 79" in v["universalGates"] for v in o["reroutingRoom"].values()))
t(G.safe_formula("(2+3)*4")==20)
try:
 G.safe_formula("__import__('os')"); t(False)
except Exception: t(True)
t(o["requiredFields"]==G.REQUIRED and len(o["research"])==4)
t(G.build(write=False)==o)
print(f"gated-validation {n}/{n}")
