const fs=require('fs'),E=require('./edge-run.js'),{execFileSync,spawn}=require('child_process');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const html=fs.readFileSync('index.html','utf8');
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
// real existing edge pieces, loaded the same way harness-edge.js loads them
const boot=fs.readFileSync('harness-edge.js','utf8').split('let pass=0')[0];
const {OC7,fetchCalls}=eval(boot+';({OC7,fetchCalls:()=>fetchCalls})');
(async()=>{
// PWA
const sw=fs.readFileSync('sw.js','utf8'),man=JSON.parse(fs.readFileSync('manifest.webmanifest','utf8'));
t(man.display==='standalone'&&/oc-edge-v2/.test(sw),'PWA manifest + v2 cache');
t(['pipelines.js','edge-run.js','conversation.js','factory/state.json'].every(x=>sw.includes(x)),'offline cache carries code + recorded state');
t(/HTTPS or localhost/.test(sw),'PWA limit plain');
// scenarios: each sets runs/pauses
for(const id of ['no-internet','phone-only','shop-client','conference','low-battery','server-down','travel','normal']){
 const a=E.applyScenario(id),s=a.config;
 t(a.ok&&s.pwaCache&&s.brainSeam&&s.catchupMax>0&&s.chatterCap>0&&'frameMs' in s,id+' complete config');
 t(/Distilled trees/.test(a.speech)&&/offline RAG/.test(a.speech)&&/peer mesh/.test(a.speech),id+' speakable runs/pauses');
 const cyc=E.runEdgeCycle({edge:OC7.edge,floor:OC7.floor},id);
 t(cyc.fetch===0&&cyc.ran.includes('distilled trees')&&cyc.ran.includes('offline RAG'),id+' trees+RAG really run, fetch 0');
 t(s.mesh?cyc.ran.includes('peer mesh'):cyc.paused.includes('peer mesh'),id+' mesh '+(s.mesh?'on':'paused'));
}
t(/NO client private data/.test(E.SCENARIOS['shop-client'].note),'shop: no client private data');
t(E.governor('low-battery').frameMs===500&&E.governor('low-battery').chatterCap===5,'battery governor caps');
t(fs.readFileSync('pipelines.js','utf8').includes('__OC_EDGE_CAPS'),'governor wired into map draw');
t(E.applyScenario('nope').ok===false,'unknown scenario honest');
// distilled, chips, RAG, mesh real
const cyc=E.runEdgeCycle({edge:OC7.edge,floor:OC7.floor},'no-internet');
console.log('EDGE',JSON.stringify({distilled:cyc.distilled,compact:cyc.compact,rag:cyc.rag,chips:cyc.skillChips.length,mesh:cyc.mesh}));
t(cyc.distilled&&cyc.compact.bytes>0&&cyc.rag.hits.length>0&&cyc.rag.fetch===0,'distilled + cited offline RAG');
t(cyc.skillChips.length===17&&cyc.skillChips.every(x=>x.hash&&x.bytes>0),'17 skill chips/adapters');
t(/in-page/.test(cyc.mesh.kind),'mesh honest in-page');
const meshRun=OC7.floor.run('experiment log hypothesis research test');
console.log('MESH RUN',meshRun.ok,OC7.floor.mesh().messages.length,'messages',OC7.floor.mesh().tasks.length,'tasks');
t(OC7.floor.mesh().messages.length>0,'peer mesh really bids/claims/hands off in-page');
t(OC7.edge.search('zzzzqqqq').hits.length===0,'RAG invents nothing');
// browser brain seam
t(E.brainSeam({}).state==='opt_in_required'&&E.brainSeam({}).downloaded===false,'brain opt-in, no model bundled');
t(E.brainSeam({optIn:true}).state==='no_provider_registered','no provider = fallback, no download');
t(E.brainSeam({optIn:true,provider:()=>'advisory text'}).state==='advisory_only','registered provider advisory only');
t(OC7.edge.webgpu({downloadModel:true}).state==='download_refused','existing WebGPU download refusal kept');
// catch-up
t(E.catchUp(null,1000).firstOpen,'first open invents no past');
const cu=E.catchUp(0,100*3600000,'low-battery');
t(cu.gapHours===100&&cu.steps===2&&cu.sales===0&&/No fake/.test(cu.speech),'bounded catch-up, no fake sales');
// 1 sync
const base=E.syncStamp('local',{a:1},7,1),same=E.syncStamp('phone',{a:1},7,2),
 newer=E.syncStamp('github',{a:2},8,3),mine=E.syncStamp('phone',{a:3},8,4);
t(E.syncCompare(same,base,base).state==='in_sync','sync in sync by hash');
t(E.syncCompare(base,newer,base).state==='remote_newer','remote newer shown');
t(E.syncCompare(mine,newer,base).state==='conflict'&&/No silent overwrite/.test(E.syncCompare(mine,newer,base).action),'conflict honest, no silent overwrite');
// 2 data feeder + real data
const feed=E.dataFeeder(planets,factory),rec=JSON.parse(fs.readFileSync('data/ace-feeder-2026-12-15.json','utf8'));
console.log('FEEDER filled',feed.filled.map(x=>x.planet+' '+x.filed).join(', '),'| queue',feed.queue.map(x=>x.planet).join(','));
t(feed.filled.length===16&&feed.queue.length===1&&feed.queue[0].planet==='dropworld'&&feed.queue[0].sealed,'16 filled, Dropworld sealed empty');
t(Object.keys(rec.topics).length===11&&Object.values(rec.topics).flat().every(x=>x.title&&/^https?:\/\//.test(x.url)&&x.source),'11 planets fed real titles/URLs/sources');
t(/America\/Los_Angeles/.test(JSON.stringify(rec))&&/2026-12-15 18:25:48 PST/.test(rec.checkedAt),'checked date/time Pacific');
t(!JSON.stringify(rec.topics).includes('summary'),'titles/URLs only, no copied summaries');
t(factory.dataFeeder&&factory.locals.ebook.filed===2&&!factory.locals.dropworld,'fed into locals recorded state');
// 4 rehearsal lane
const q=E.rehearsalQueue(factory,{});
t(q.length===factory.warehouse.filter(w=>w.humanRehearsal==='not_done').length&&q.every(x=>x.instructions&&x.gates),'rehearsal queue + instructions: '+q.length);
let rs={results:{},history:[]};
t(E.recordRehearsal(rs,q[0].sku,{outcome:'worked',notes:'ai did it'}).refused,'AI/unnamed rehearsal refused');
t(E.recordRehearsal(rs,q[0].sku,{humanConfirmed:true,humanName:'Test Human',outcome:'confusing',notes:'step 2 confused me'}).ok,'named human result recorded');
t(rs.results[q[0].sku].buyerReady===false,'rehearsal alone never buyer-ready');
// 5 snapshots/undo
let store={snapshots:[]};const s=E.takeSnapshot(store,'before',{OC7_FILTER:'all',OC7_VAULT:'SECRET',api_key:'x'},1);
t(!JSON.stringify(s).includes('SECRET')&&s.hash,'snapshot hash-bound, secrets excluded');
t(E.undoSnapshot(store).data.OC7_FILTER==='all','undo restores');
t(E.undoSnapshot(store).refused,'empty undo changes nothing');
let bad={snapshots:[{id:'SNAP-1',label:'x',hash:'fnv1a-deadbeef-1',data:{a:1}}]};
t(E.undoSnapshot(bad).refused,'corrupted snapshot refused');
// sneakernet hashes
const b=E.sneakernetExport({'index.html':'<html>oc</html>','vault.json':'SECRET','factory/state.json':'{}'},{at:'2026-12-15'});
t(b.files.length===2&&E.sneakernetImport(b).ok,'sneakernet export/import, secrets out');
b.files[0].content='tampered';t(E.sneakernetImport(b).refused,'tampered bundle refused');
// edge box package + server, really run
execFileSync('rm',['-rf','/tmp/oc-edge-test']);
console.log(execFileSync('node',['edge-box/build-package.mjs','/tmp/oc-edge-test'],{encoding:'utf8'}).trim());
console.log(execFileSync('node',['edge-box/verify.mjs','/tmp/oc-edge-test'],{encoding:'utf8'}).trim());
t(fs.existsSync('/tmp/oc-edge-test/SHA256SUMS')&&fs.existsSync('/tmp/oc-edge-test/edge-run.js'),'edge-box package runnable');
const srv=spawn('node',['edge-box/serve.mjs','18765'],{stdio:'pipe'});
await new Promise(r=>setTimeout(r,600));
try{const r=await fetch('http://localhost:18765/factory/state.json');
 t(r.ok&&(await r.json()).runs===factory.runs,'edge box serves recorded state on localhost');
 const x=await fetch('http://localhost:18765/../secret');t([403,404].includes(x.status),'edge box refuses escape/secrets');
}catch(e){t(false,'edge box server: '+e.message)}
srv.kill();
// lore ties everything
const lore=E.loreLedger();
t(lore.entries.length===12&&lore.entries.every(x=>x.at==='2026-12-15'&&/no earlier past/.test(x.origin)),'12 recorded Dec 15 origins');
t(['filters','tracking','mini-planets','tiny-brains','edge','scenarios','sync','data-feeder','governor','rehearsal','snapshots']
 .every(id=>lore.entries.some(x=>x.id===id)),'lore ties all new systems');
const src=fs.readFileSync('edge-run.js','utf8');
t(src.includes("btn.id='edgeRunBtn'")&&src.includes('OC7_SYSTEM_LORE')&&src.includes('root.OC.feed'),'EDGE UI + feed/ledger');
t(html.includes('edge-run.js')&&html.includes('pipelines.js')&&html.includes('conversation.js'),'nothing removed, all scripts kept');
t(fetchCalls()===0,'index edge fetch 0 in proof');
console.log(`edge-run ${n-f}/${n}`);process.exit(f?1:0);
})();
