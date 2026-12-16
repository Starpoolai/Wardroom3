#!/usr/bin/env python3
import copy, json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import brain_dock as B, criteria as C
n=0
def c(name,ok):
 global n;n+=1;print(("PASS " if ok else "FAIL ")+name);assert ok,name
d,r=C.build(); p=d['packets']
c("29 systems 17 planets",d['counts']['systems']==29 and d['counts']['planets']==17)
c("458 criteria",d['counts']['criteria']==458)
c("all packets hash",all(C.verify_packet(x) for x in p.values()))
c("states colors",all(set(x['states'])=={'undone','done','finished','sale_stopped'} for x in p.values()))
c("every criterion complete",all(all(k in q for k in ('test','evidence','threshold','weight','gate','judge','failRoute')) for x in p.values() for q in x['criteria']))
c("universal gates each",all({'recorded_truth','independent_checker','audit_80','rights_clear','human_rehearsal','owner_sale_tap'}<={q['id'] for q in x['criteria']} for x in p.values()))
c("extra systems",{'hq_logistics','factory_goods','image_art','ebook_system','social_system','m2m_api','print_system','pattern_system','market_listing','checker','memory_learning'}<=set(p))
c("planet schemas actual",any(q['id']=='schema_handoff_cards' and 'proof_link' in q['threshold'] for q in p['command']['criteria']))
c("judges explicit",{q['judge'] for x in p.values() for q in x['criteria']}=={C.PROGRAM,C.SEAL,C.ECHO,C.LLM,C.HUMAN})
c("llm soft only",all(q['gate']=='soft' for x in p.values() for q in x['criteria'] if q['judge']==C.LLM))
s=r['duck']['stages']
c("duck 4 stages pictures",len(s)==4 and (C.DUCK/'duck-stages.png').exists())
c("duck scores rise",[x['machineScore'] for x in s]==[62,69,81,100])
c("duck colors proof",[x['color'] for x in s]==['#ef476f']*3+['#06d6a0'])
c("duck done not sale",s[-1]['state']=='done' and not s[-1]['saleReady'] and {'rights_clear','human_rehearsal','owner_sale_tap'}<={x for x in s[-1]['missing']})
c("who judged",all(x['judge'] for x in s[-1]['whoJudgedWhat']))
c("hat route",s[0]['missing'] and 'hat' in s[0]['missing'])
cp=r['copyPass']
c("copy adapt pass",cp['copiedTo']=='veil' and cp['adaptedVersion']==2 and cp['passedTo']=='assay' and len(cp['receipts'])==2)
c("original unchanged tamper refused",cp['originalUnchanged'] and cp['tamperRefused'])
q=copy.deepcopy(p['image_art']);q['system']='x'
c("tampered judge refused",not C.judge(q,{})['ok'])
# maker cannot check own; finished/sale logic on a small fork evidence
ev={"recordedTruth":True,"lineage":[1],"maker":"a","contributors":[],"checker":{"passed":True,"judge":"a"}}
c("maker never judge",not next(x for x in C.judge(p['checker'],ev)['whoJudgedWhat'] if x['id']=='independent_checker')['passed'])
c("dock prompt criteria",'CRITERIA PROGRAMS' in B.color_context() and 'CRIT-SOCIAL-v1' in B.color_context('social'))
import swarm_capability as S
sw=S.Swarm();c("registry criteria tools",all(k in sw.tools for k in ('criteria.index','criteria.judge','criteria.copy','criteria.fork','criteria.pass')))
m=r['duck']['measure10']
c("10 ways named judges",len(m['ways'])==10 and all(x['judge'] and x['program'] for x in m['ways']))
c("ace created measures sources",m['measuresCreatedBy']=='Ace' and 'UNKNOWN' in m['sources']['popularityRule'])
c("fit templates 4 chunks",all(len(x['fitTemplate']['chunks'])==4 for x in p.values()) and (C.FAC/'criteria_fit_template.json').exists())
c("duck chunks",len(r['duck']['chunks'])==4 and r['duck']['chunks'][0]['name']=='Subject')
c("rubric holistic elo",m['ways'][1]['score']==3.25 and m['ways'][2]['score']==4 and m['ways'][3]['score']['ratings']['stage 4']>m['ways'][3]['score']['ratings']['stage 1'])
c("exemplar proxies kappa",m['ways'][4]['score']['closerTo']=='good' and m['ways'][5]['score']['clarity']['level']==5 and isinstance(m['ways'][6]['score'],float))
c("rehearsal market honest",m['ways'][7]['score']=='NOT DONE' and m['ways'][8]['score']=='UNKNOWN')
c("reassembly exact broken detected",m['ways'][9]['score']['exact'] and m['ways'][9]['score']['brokenCopyDetected']['extra'])
prop=C.propose_measure(p['veil'],'veil-triad',p['veil']['criteria'][0],'test proposal')
c("proposal pending",prop['state']=='PENDING_CHECKER_AND_OWNER' and not C.approve_measure(p['veil'],prop,'veil-triad',True)['ok'])
c("registry measure tools",all(k in sw.tools for k in ('criteria.measure10','criteria.template','criteria.propose')))
print(f"criteria {n}/{n}")
