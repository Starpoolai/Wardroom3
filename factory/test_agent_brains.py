import json,pathlib,sys
FAC=pathlib.Path(__file__).parent; d=json.load(open(FAC/"agent_brains.json")); n=0
def t(name,ok):
 global n; n+=1; assert ok,name
t("97",d["counts"]["agents"]==97 and d["counts"]["distinctAgentHashes"]==97)
t("params",9000000<d["counts"]["agentParametersEach"]<10500000)
t("natives",d["counts"]["natives"]==48)
t("identity",d["identityHashesUnchanged"])
t("desk",d["desk"]["ordinary"]["ctx"]==16384 and d["desk"]["hq"]["ctx"]==24576)
t("factory",d["factory"]=={"run":16,"drafts":68,"scoreCapped":79,"rights":"UNKNOWN","buyerReady":0,"sales":0,"dollars":0})
t("dynamic",d["dynamicOrbital"]["orbital"]["pollReduction"]>0)
t("language",len(d["languageProof"])==5)
print(f"agent brains {n}/{n}")
