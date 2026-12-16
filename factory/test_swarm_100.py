import sys
sys.path.insert(0,__file__.rsplit('/',1)[0])
import swarm_100 as S
d=S.load_100(); n=0
def ck(c,m):
 global n;n+=1;assert c,m
ck(len(d['rows'])==100 and [r['n'] for r in d['rows']]==list(range(1,101)),'all 100')
ck(all(r['evidence'] and r['owner'] and r['limits'] for r in d['rows']),'evidence')
ck(d['counts']=={'before':{'GOT':58,'PARTIAL':32,'DONT_GOT':10},'after':{'GOT':88,'PARTIAL':11,'DONT_GOT':1}},'counts')
ck(len(d['builtNow'])==30,'built now')
ck(d['after']['DONT_GOT']==[68],'credential vault blocked')
ck(d['proof']['deadlock']['deadlock'] and d['proof']['compression']['roundTrip'],'deadlock compression')
ck(d['proof']['graph']['edges']>1000 and d['proof']['gc']['truthDeleted']==0,'graph gc')
ck(d['proof']['convert']['pdfHeader'].startswith('%PDF'),'converters')
ck('[REDACTED]' in d['proof']['sanitized'],'pii')
ck(d['proof']['dashboard']['scorecards']['sales']==0,'honest')
print(f"swarm-100 {n}/{n}")
