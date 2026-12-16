import sys,json,pathlib
sys.path.insert(0,__file__.rsplit('/',1)[0])
import swarm_24_more as S
d=S.load_24();n=0
def ck(c,m):
 global n;n+=1;assert c,m
ck([r['n'] for r in d['rows']]==list(range(101,125)),'24')
ck(d['counts']=={'GOT':18,'PARTIAL':6,'BLOCKED':0} and d['partial']==[102,116,121,122,123,124],'counts')
ck(all(r['evidence'] and r['owner'] and r['limits'] and len(r['countermeasures'])==8 for r in d['rows']),'evidence countermeasures')
ck(len(d['proof']['cards'])==56 and all(c['planet']!='dropworld' for c in d['proof']['cards']),'cards sealed omitted')
ck(all(x['envelope']['externalCalls']==0 for x in d['proof']['seams']),'local seams')
ck(d['proof']['identity']['revokedDrill']['identity']['status']=='revoked' and d['proof']['identity']['reissued']['ok'],'identity')
ck(d['proof']['idempotency']['second']['replay'] and d['proof']['saga']['truthDeleted']==0,'idempotent saga')
ck(d['proof']['shadowCanary']['canary']['badCandidate']['action']=='auto rollback','canary')
ck(d['proof']['drift']['currentDrift']==[] and d['proof']['drift']['labelledInjectedDrift'],'drift')
ck(d['proof']['evals']['judge']['correct']==d['proof']['evals']['judge']['of'],'judge')
ck(d['proof']['sbom']['count']>50 and d['proof']['sbom']['secrets']==0,'sbom')
ck(d['proof']['rehearsal']['allHashesExact'] and not d['proof']['rehearsal']['buyerReady'],'rehearsal gate')
ck(d['proof']['compute']['energy']=='UNKNOWN','energy honest')
ck(d['proof']['strengthening']['blindVerification']['authorTraceWithheld'],'blind')
ck(d['proof']['temperature']['range']==[30,99] and 'never melt' in d['proof']['temperature']['rule'],'temperature')
ck(not d['proof']['iceman']['badUnfreeze']['ok'] and d['proof']['iceman']['thaw']['ok'],'iceman canon')
ck(d['proof']['iceman']['freeze']['drones']['brain'] is False,'drones no brain')
ck(d['filter']['examples'][-1]['count']==0 and all(r['planet']!='dropworld' for r in d['filter']['publicIndex']),'filter sealed')
ck(S.parse_filter('system=cargo planet=assay')['ok'] and not S.parse_filter('__import__=x')['ok'],'safe parser')
ck(len(d['history']['entries'])>=13 and len({x['id'] for x in d['history']['entries']})==len(d['history']['entries']),'history idempotent ids')
ck('Johntrail' not in json.dumps(d['history']) and 'Supreme Grand Architect' in json.dumps(d['history']),'secret inside')
ck(d['endToEnd']['result'].startswith('held_human_gate'),'e2e')
print(f"swarm-24-more {n}/{n}")
