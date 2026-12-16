import json,sys,tempfile
from pathlib import Path
sys.path.insert(0,__file__.rsplit('/',1)[0])
import pruning_librarian as PL, bid_consequences as BC, mini_librarians as ML
n=0
def ck(c,m):
 global n;n+=1;assert c,m
p=PL.load_pruning(); b=BC.load_bids(); m=ML.load_mini()
ck(len(p['tenParts'])==10 and 'PRUNING' in p['center'],'pruning center')
ck(p['counts']['pruning_original']==4 and p['counts']['pruned_cheat_sheet']==6 and p['counts']['cut_ledger']==6,'originals cheats cuts')
ck(p['counts']['golden_path']==24 and p['counts']['edge_failure']==18 and p['counts']['boundary_pair']==7,'golden')
ck(p['counts']['dataset_row']==1575 and p['counts']['skill_pack']==120,'datasets packs')
ck(p['records']>1900 and p['receipts']>=p['filings'] and p['links']>1500,'index receipts links')
ck(p['proof']['validator']['ok'] and p['proof']['hashVerified'] and p['proof']['rollbackOk'],'retrieve use rollback')
ck(not p['proof']['outsiderRefused']['ok'],'baby privacy')
lib=PL.PruningLibrarian()
ck(lib.search('color productivity', 'assay-monitor', color='#f3dd62')['hits'],'color search')
ck(lib.search('rights human gate', 'assay-monitor', task='data_sorting')['hits'],'meaning task')
cut=lib.retrieve(p['bundles']['data_sorting']['cutLedger'],'assay-monitor')
ck(cut['content']['segments'] and all(x['why'] for x in cut['content']['segments']),'what cut why')
lib.close()
ck('no agent Orbital balances' in b['bond'] and 'never dollars' in b['honest'],'bid with what honest')
ck(set(b['matrix'])>={'no_output','partial','late','false_claim','repeat','external_blocker'},'matrix')
ck(b['realSuccess']['ok'] and b['appealProof']['ok'],'success appeal')
ck(all(v['destruction']=='none' and v['teacherLesson'] for v in b['simulatedFailures'].values()),'consequences no destruction')
ck(len(b['countermeasures'])>=8,'bid countermeasures')
ck(m['count']==58 and 'QUILL' in m['agents'] and 'Iceman' in m['agents'],'58 main named')
ck(not any(a in m['agents'] for a in ('assay-monitor','Porter','Klik','Tailor')),'natives species excluded')
caps=[m['caps'][k]['records'] for k in ('mini_in_head','baby_planet','species_cargo_pruning','main_central_hq')]
ck(caps==sorted(caps) and caps[0]==128,'smaller caps')
ck(m['proof']['validator']['ok'] and m['proof']['ownRecall'],'own recall proof')
ck(not m['proof']['otherAgentRefused']['ok'] and not m['proof']['nativeRefused']['ok'] and not m['proof']['droneRefused']['ok'],'access refusals')
ck(set(m['sealed'])=={'Gaia Knot','SIFT'},'sealed')
# Overflow in isolated DB: cap holds, link/hash stub remains.
tmp=Path(tempfile.mkdtemp())/'brain.db'; x=ML.MiniLibrarians(tmp); x.setup()
for i in range(140): x.file('QUILL','own_action',f'simulated own action {i}',{'i':i},now=1000+i)
ck(x.usage('QUILL')['records']<=128,'overflow cap')
ck(any(r['kind']=='overflow_link' for r in x.search('QUILL','simulated own action',now=2000)['hits']) or
   x.db.execute("SELECT COUNT(*) FROM mini_records WHERE kind='overflow_link'").fetchone()[0]>0,'overflow link')
x.close()
print(f'pruning-bids-mini {n}/{n}')
