#!/usr/bin/env python3
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import brain_dock as B, color_index as C
n=0
def c(name, ok):
    global n; n+=1; print(("PASS " if ok else "FAIL ")+name); assert ok, name
idx=C.build_index(); led=B.ledger(); r=C.teach_and_practice(idx, led)
c("picture png+svg", C.PNG.exists() and C.SVG.exists() and C.PNG.read_bytes()[:8]==b"\x89PNG\r\n\x1a\n")
c("17 unique planet colors from pixels", len({v['hex'] for v in idx['planets'].values()})==17)
c("colors match index.html", all(idx['planets'][k]['hex']==v for k,v in C.planet_colors().items()))
c("sectors gates roles states", len(idx['sectors'])==5 and len(idx['gates'])==5 and len(idx['roles'])==3 and len(idx['routeStates'])==5)
c("codes unique", len(idx['codes'])==len(set(idx['codes']))==70)
cmd=idx['planets']['command']
c("same cyan O1 O2 O3 O4", [cmd['codes'][k][-2:] for k in ('planet','shelf','triad','headquarters')]==['O1','O2','O3','O4'])
let=C.Lettering(); rows=[let.register('#00e5ff',d,'x') for d in 'PSTHGR']
c("lettering keeps counting", [x['occurrence'] for x in rows]==['O1','O2','O3','O4','O5','O6'])
c("resolve both ways", C.resolve_code(cmd['codes']['shelf'],idx)['hex']==cmd['hex'] and cmd['codes']['shelf'] in C.identify_color(cmd['hex'],idx)['codes'])
c("unknown color no guess", C.identify_color('#010203',idx)['codes']==[])
c("blind 17/17", r['blind']['right']==17)
c("practice improves", r['practice']['round1ColorOnly'].startswith('18/') and r['practice']['round2TaughtLedgerGates'].startswith('21/21'))
c("16 real packets filed", sum(x['action']=='FILED' for x in r['practice']['results'][:16])==16)
c("mistake memory fixed", r['mistakeThenMemory']['cycle2']['ok'])
c("body model move receipt", r['bodyModelMove']['receipt']['ok'] and r['bodyModelMove']['selfDataUsed']['recordedRouteExists'])
c("speakable not color alone", all(v['speak'] and v['colorName'] in v['speak'] for v in idx['planets'].values()))
c("dock prompt has color body", 'COLOR LOGISTICS' in B.color_context() and cmd['codes']['planet'] in B.color_context())
c("native prompt own color", idx['planets']['social']['codes']['planet'] in B.color_context('social'))
d=r['dynamicTracking']
c("redirect round1 many hops", d['round1']['hopCount']>d['round2']['hopCount'])
c("learned 3 hops 100%", d['round2']['hopCount']==3 and d['round2']['successRate']==1.0)
c("color changed on proof", d['round2']['colorChangedOnProof'] and d['round2']['color']=='#06d6a0')
c("human gates stop", 'rights UNKNOWN' in d['round2']['humanGatesStop'])
c("tracking file routes scored", C.TRACKING.exists() and C.load_tracking()['routes'])
c("finite hops", C.redirect_packet({'id':'x','planet':'command'},[{'need':'n','topic':'not recorded'}],idx,led,{'hops':[],'routes':{}},'naive',max_hops=3)['hopCount']<=3)
ex=B.Executor(); lease=ex.leases.claim('other',['native_execute'],'native_execute','t','social:shelf:social')
c("anti-overlap lease still", not C.route_packet(dict(C.packet_for('social',idx,led),transaction_id='overlap-color'),idx,led,ex)['ok'])
import swarm_capability as S
s=S.Swarm(); c("registry color tools", all(k in s.tools for k in ('color.index','color.identify','color.route','color.tracking')))
print(f"color-index {n}/{n}")
