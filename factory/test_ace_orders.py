import json,pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from ace_orders import *
r=pathlib.Path(__file__).parents[1];s=json.load(open(r/'factory/state.json'))
ds=[d for d in json.load(open(r/'factory/designs.json'))['designs'] if not d.get('goodsDisabled')]
by={f"{d['designId']}|{a}":(d,a) for d in ds for a in AUDIENCES}
done={x['combo'] for x in s['warehouse']};q=ordered_combos(by,done);c=conductor(s,[{"planet":"m2m","sku":"X"}])
checks=[len(PLANETS)==17,len(TEAMS)==6,set().union(*[set(t['planets']) for t in TEAMS])==set(PLANETS),
 q[:3]==['handoff_cards|a busy dispatcher','aeo_skeleton|a busy dispatcher','listing_readiness|a busy dispatcher'],
 not any(x.split('|')[0] in HOLD for x in q),len(SOURCES)==4,all(x['url'].startswith('https://') for x in SOURCES),
 c['crossPlanetTeams'][0]['status']=='active',c['crossPlanetTeams'][1]['status']=='standby',
 'Supreme Grand Architect' in c['score'],'79 capped' in ' '.join(QUALITY),len(PRIORITY)==12,c['cycle']['finite'],c['cycle']['steps'][-1]=='stop',c['cycle']['trades'][0]['to']=='proving','280' in c['cycle']['productMath']['meaningfulEnabled']]
print(f"ace conductor {sum(checks)}/{len(checks)} next={q[:3]}")
assert all(checks)
