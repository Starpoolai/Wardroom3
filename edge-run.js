/* OC EDGE RUN + SCENARIOS + FIVE SMOOTHER UPGRADES (Dec 15, 2026)
   Honest system able to run, reusing what exists: the PWA/service worker,
   OC7.edge tiny distilled trees, planet skill chips/adapters, offline RAG,
   the in-page peer mesh, and the Bridgekeeper little AI in index.html.
   Added here: a scenario switch, browser-brain opt-in seam (NO heavy model
   bundled or downloaded), catch-up on open, sneakernet export/import with
   hashes, one-truth sync stamps (conflict honest, no silent overwrite),
   Ace's data feeder queue, speed/battery governor, human rehearsal lane
   (never a fake rehearsal), snapshots/undo, and the recorded lore ledger
   tying every new system to its Dec 15, 2026 origin. Nothing removed.
   Limits plain: a service worker needs HTTPS or localhost; file:// runs
   the page without it. The mesh is in-page, not multi-device Wi-Fi. The
   edge box is a runnable local package, no hardware bought or claimed.
   No client private data in OC, no secrets in snapshots or bundles,
   Orbitals never dollars, 0 sales. */
(function(root){
'use strict';
var LORE=[
 ['filters','Filter map','Dec 15, 2026 the FILTER button was born: tap a category, only that layer shows over the base planets.'],
 ['tracking','Live tracking','Dec 15, 2026 everything designed got a current spot — page-open movement, live planet, assignment or home seat, said plainly, never GPS.'],
 ['mini-planets','Fractal mini planets','Dec 15, 2026 every planet became a native-controlled mini of the whole, under its existing ruler and government; agents ask and make treaties, never command natives.'],
 ['specialties','Specialties','Dec 15, 2026 each planet named its domain specialty agent seats and native specialty groups; open seats stayed open plainly.'],
 ['tiny-brains','Tiny Brains','Dec 15, 2026 the TB button began posting one tiny deterministic helper at a time to the neediest uncovered planet, no overlap unless forcibly moved.'],
 ['edge','Edge run','Dec 15, 2026 the offline edge was wired to run: PWA cache, distilled trees, skill chips, offline RAG, in-page mesh, opt-in brain seam with no model bundled, edge-box package, sneakernet hashes, bounded catch-up.'],
 ['scenarios','Scenario switch','Dec 15, 2026 OC learned its situations: no internet, phone only, shop or client, conference, low battery, server down, travel.'],
 ['sync','One-truth sync','Dec 15, 2026 phone, GitHub and local got hash and version stamps; a conflict is shown, never silently overwritten.'],
 ['data-feeder','Ace data feeder','Dec 15, 2026 Ace took charge of real data and fed recorded public titles and URLs to the empty planets; Dropworld stayed sealed.'],
 ['governor','Speed and battery governor','Dec 15, 2026 the map learned to slow its frame and chatter caps when the battery or the room asked.'],
 ['rehearsal','Rehearsal lane','Dec 15, 2026 drafts got a human test queue with instructions; only a named human can record a result, a rehearsal is never faked.'],
 ['snapshots','Snapshots and undo','Dec 15, 2026 safe local state got hash-bound snapshots and an undo, secrets never included.']
].map(function(x){return {id:x[0],system:x[1],at:'2026-12-15',origin:'recorded Dec 15, 2026; no earlier past invented',line:x[2]}});
var SCENARIOS={
 normal:{label:'Normal',icon:'🌐',network:'on',pwaCache:'refresh when online',distilled:1,rag:1,mesh:1,brainSeam:'opt-in only',catchupMax:12,chatterCap:40,frameMs:0,scrapers:'recorded rules',note:'Everything recorded runs; gates stand.'},
 'no-internet':{label:'No internet',icon:'📴',network:'off',pwaCache:'serve cached page and state',distilled:1,rag:1,mesh:1,brainSeam:'fallback trees',catchupMax:12,chatterCap:25,frameMs:80,scrapers:'paused',note:'Cached PWA, tiny trees, offline RAG and in-page mesh keep working. No fetch is needed for them.'},
 'phone-only':{label:'Phone only',icon:'📱',network:'optional',pwaCache:'phone cache first',distilled:1,rag:1,mesh:1,brainSeam:'opt-in only, no heavy model',catchupMax:8,chatterCap:20,frameMs:100,scrapers:'paused on phone',note:'The phone is the edge device. Phone-safe caps, no model download.'},
 'shop-client':{label:'Shop / client',icon:'🏪',network:'optional',pwaCache:'cached demo',distilled:1,rag:1,mesh:0,brainSeam:'off',catchupMax:4,chatterCap:10,frameMs:100,scrapers:'paused',note:'Demo from recorded OC only. NO client private data in OC, nothing sent, owner stays in charge.'},
 conference:{label:'Conference',icon:'🎪',network:'untrusted, treat as off',pwaCache:'cached page',distilled:1,rag:1,mesh:0,brainSeam:'off',catchupMax:4,chatterCap:10,frameMs:120,scrapers:'paused',note:'Booth-safe: cached, quiet, no private data, no sign-ins on conference Wi-Fi.'},
 'low-battery':{label:'Low battery',icon:'🪫',network:'off',pwaCache:'cached page',distilled:1,rag:1,mesh:0,brainSeam:'off',catchupMax:2,chatterCap:5,frameMs:500,scrapers:'paused',note:'Map frames slow to twice a second, mesh and chatter rest, trees and RAG still answer.'},
 'server-down':{label:'Server down',icon:'🛠',network:'server unreachable',pwaCache:'last cached page and factory state',distilled:1,rag:1,mesh:1,brainSeam:'fallback trees',catchupMax:12,chatterCap:25,frameMs:80,scrapers:'paused',note:'Last recorded truth runs locally; sync stamps show the gap, nothing is silently overwritten when the server returns.'},
 travel:{label:'Travel',icon:'✈',network:'intermittent',pwaCache:'cache first, refresh on trusted network',distilled:1,rag:1,mesh:1,brainSeam:'opt-in only',catchupMax:8,chatterCap:15,frameMs:150,scrapers:'paused',note:'Sneakernet bundle travels with you; catch-up is bounded when you open it.'}};
function applyScenario(id){
 var s=SCENARIOS[id];
 if(!s)return {ok:false,id:'normal',config:SCENARIOS.normal,
  speech:'Unknown scenario "'+id+'", staying Normal. Nothing invented.'};
 return {ok:true,id:id,config:s,speech:s.icon+' '+s.label+'. Network '+s.network+'. PWA: '+s.pwaCache+
  '. Distilled trees '+(s.distilled?'on':'paused')+', offline RAG '+(s.rag?'on':'paused')+
  ', peer mesh '+(s.mesh?'on in-page':'paused')+', browser brain '+s.brainSeam+
  '. Catch-up at most '+s.catchupMax+' steps, chatter cap '+s.chatterCap+
  ', map frame '+(s.frameMs?('every '+s.frameMs+' milliseconds'):'full speed')+', scrapers '+s.scrapers+'. '+s.note}}
function governor(id){var s=(SCENARIOS[id]||SCENARIOS.normal);
 return {scenario:SCENARIOS[id]?id:'normal',frameMs:s.frameMs,chatterCap:s.chatterCap,
  catchupMax:s.catchupMax,mesh:!!s.mesh,note:'Frame and chatter caps only; recorded truth and gates never slow down or skip.'}}
function stable(x){if(x===null||typeof x!=='object')return JSON.stringify(x);
 if(Array.isArray(x))return '['+x.map(stable).join(',')+']';
 return '{'+Object.keys(x).sort().map(function(k){return JSON.stringify(k)+':'+stable(x[k])}).join(',')+'}'}
function hash(x){var s=typeof x==='string'?x:stable(x),h=2166136261;
 for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)>>>0}
 return 'fnv1a-'+('0000000'+h.toString(16)).slice(-8)+'-'+s.length}
/* Browser brain: seam only. No model bundled, nothing downloaded here. */
function brainSeam(opts){opts=opts||{};
 if(opts.optIn!==true)return {ok:false,state:'opt_in_required',model:null,downloaded:false,
  fallback:'tiny distilled trees + offline RAG',
  speech:'Browser brain is opt-in only and no heavy model is bundled. Tiny trees and offline RAG answer.'};
 if(typeof opts.provider!=='function')return {ok:false,state:'no_provider_registered',model:null,
  downloaded:false,fallback:'tiny distilled trees + offline RAG',
  speech:'Opted in, but no brain provider is registered on this device. Nothing downloaded; fallback answers.'};
 var out;try{out=opts.provider(String(opts.prompt||'').slice(0,2000))}catch(e){
  return {ok:false,state:'provider_error',fallback:'tiny distilled trees + offline RAG',why:String(e&&e.message||e)}}
 return {ok:true,state:'advisory_only',advisory:String(out).slice(0,4000),downloaded:false,
  gates:'Advisory text only; deterministic checker, SEAL-1 and owner gates decide. Never spend, publish, price, rights, rehearsal or sale.'}}
function catchUp(lastOpen,now,scenario){
 var s=SCENARIOS[scenario]||SCENARIOS.normal;
 if(lastOpen==null)return {firstOpen:true,gapMs:0,steps:0,sales:0,
  speech:'First recorded open on this device. No past invented, no catch-up claimed.'};
 var gap=Math.max(0,(now||Date.now())-lastOpen),hours=gap/3600000,
  steps=Math.min(s.catchupMax,Math.floor(hours));
 return {firstOpen:false,gapMs:gap,gapHours:Math.round(hours*10)/10,steps:steps,
  cap:s.catchupMax,scenario:scenario||'normal',sales:0,buyerReady:0,
  work:'bounded checks only: sync stamps, feeder queue, rehearsal queue, treasury runway. Page-open transport moves ships; no work, rehearsal or sale is invented for the gap.',
  speech:'Welcome back. Recorded gap '+Math.round(hours*10)/10+' hours. Catch-up bounded to '+steps+
   ' of at most '+s.catchupMax+' check steps. No fake work or sales for time away.'}}
/* 1 one-truth sync */
function syncStamp(place,data,version,now){return {place:place,version:version||0,hash:hash(data),
 at:now||null,note:'hash and version of recorded state; the stamp moves no data'}}
function syncCompare(local,remote,base){
 if(!local||!remote)return {state:'missing',action:'show what is missing; overwrite nothing'};
 if(local.hash===remote.hash)return {state:'in_sync',action:'nothing to move',hash:local.hash};
 if(base&&local.hash===base.hash)return {state:'remote_newer',action:'owner may pull remote; not applied silently',
  local:local,remote:remote};
 if(base&&remote.hash===base.hash)return {state:'local_newer',action:'owner may push local; not applied silently',
  local:local,remote:remote};
 return {state:'conflict',action:'STOP: phone, GitHub and local disagree. Show both hashes and versions; a human picks. No silent overwrite, ever.',
  local:local,remote:remote,base:base||null}}
/* 2 data feeder */
function dataFeeder(planets,factory){
 factory=factory||{};var queue=[],filled=[];
 planets.forEach(function(p){var loc=(factory.locals||{})[p.id]||{filed:0,topics:[]},
   w=(factory.planetWork||{})[p.id]||{};
  if(loc.filed)filled.push({planet:p.id,name:p.name,filed:loc.filed,topics:loc.topics});
  else queue.push({planet:p.id,name:p.name,sealed:p.id==='dropworld',
   aceBrings:p.id==='dropworld'?'nothing from outside: sealed custody, internal records only':
    'recorded public sources for "'+(w.namedJob||p.name)+'": official or primary titles and URLs, checked date and time, no copied summaries, no invented numbers',
   status:p.id==='dropworld'?'sealed, correctly empty of external data':'waiting on Ace'})});
 return {filled:filled,queue:queue,record:factory.dataFeeder||null,
  speech:'Data feeder: '+filled.length+' planets have recorded topics, '+queue.length+' in the queue'+
   (queue.length?' ('+queue.map(function(x){return x.name+(x.sealed?' sealed':'')}).join(', ')+')':'')+
   '. Ace brings recorded sources only.'}}
/* 4 rehearsal lane */
function rehearsalQueue(factory,results){
 results=results||{};
 return ((factory||{}).warehouse||[]).filter(function(w){return w.humanRehearsal==='not_done'})
  .map(function(w,i){return {place:i+1,sku:w.sku,title:w.title,planet:w.planet,maker:w.maker,
   checker:w.checker,scoreCapped:w.score_capped,result:results[w.sku]||null,
   instructions:'A human opens '+w.sku+', follows only what the draft says, on a real phone or paper. '+
    'Write what worked, what confused, and what broke, in your own words. No AI may do this test or record it for you.',
   gates:'Result is evidence for the owner; rights and owner approval still stand. 0 sales until then.'}})}
function recordRehearsal(state,sku,o){
 o=o||{};state=state||{results:{},history:[]};state.results=state.results||{};state.history=state.history||[];
 if(o.humanConfirmed!==true||!o.humanName)
  return {ok:false,refused:true,why:'Only a named human who really did the test can record a rehearsal. Never faked, never by an AI.'};
 if(['worked','confusing','broke'].indexOf(o.outcome)<0)
  return {ok:false,refused:true,why:'Outcome must be worked, confusing, or broke, in the human\'s own words in the notes.'};
 if(!String(o.notes||'').trim())return {ok:false,refused:true,why:'The human\'s own notes are the evidence; blank records nothing.'};
 var r={sku:sku,human:o.humanName,outcome:o.outcome,notes:String(o.notes).slice(0,1000),at:o.at||null,
  buyerReady:false,sales:0,note:'Human rehearsal evidence only; rights and owner approval still owed.'};
 state.results[sku]=r;state.history.push(r);return {ok:true,result:r}}
/* 5 snapshots / undo, secrets never included */
function safeState(obj){var out={};
 Object.keys(obj||{}).forEach(function(k){
  if(!/vault|cred|secret|token|password|api.?key|private/i.test(k))out[k]=obj[k]});
 return out}
function takeSnapshot(store,label,data,now){
 store=store||{snapshots:[]};store.snapshots=store.snapshots||[];
 var safe=safeState(data),s={id:'SNAP-'+(store.snapshots.length+1),label:label||'snapshot',
  at:now||null,hash:hash(safe),data:JSON.parse(JSON.stringify(safe))};
 store.snapshots.push(s);store.snapshots=store.snapshots.slice(-12);return s}
function undoSnapshot(store,current){
 var s=((store||{}).snapshots||[]).pop();
 if(!s)return {ok:false,refused:true,why:'No snapshot to undo to. Nothing changed.'};
 if(hash(s.data)!==s.hash)return {ok:false,refused:true,why:'Snapshot hash does not match; refusing a corrupted restore.'};
 return {ok:true,restored:s,data:JSON.parse(JSON.stringify(s.data)),
  speech:'Undone to '+s.id+' ('+s.label+'), hash verified. Secrets were never in the snapshot.'}}
/* sneakernet */
function sneakernetExport(files,meta){
 var list=Object.keys(files||{}).sort().filter(function(k){
   return !/vault|cred|secret|token|password|\.env|private/i.test(k)})
  .map(function(k){return {path:k,bytes:String(files[k]).length,hash:hash(String(files[k])),content:String(files[k])}});
 var b={schema:'oc-sneakernet-run/1',meta:meta||{},files:list,
  note:'Titles, code and recorded state only; no secrets or client private data. SHA256SUMS are made by the edge-box package script.'};
 b.bundleHash=hash(list.map(function(x){return x.path+x.hash}).join('|'));return b}
function sneakernetImport(b){
 if(!b||b.schema!=='oc-sneakernet-run/1')return {ok:false,refused:true,why:'Not an OC sneakernet bundle.'};
 var bad=(b.files||[]).filter(function(x){return hash(String(x.content))!==x.hash});
 if(bad.length)return {ok:false,refused:true,why:'Hash mismatch on '+bad.map(function(x){return x.path}).join(', ')+'. Nothing imported.'};
 if(hash(b.files.map(function(x){return x.path+x.hash}).join('|'))!==b.bundleHash)
  return {ok:false,refused:true,why:'Bundle hash mismatch. Nothing imported.'};
 return {ok:true,files:b.files.map(function(x){return x.path}),
  speech:'Sneakernet bundle verified: '+b.files.length+' files, every hash matches. Applying it is still the owner\'s call.'}}
/* run the real existing edge pieces under a scenario */
function runEdgeCycle(env,scenario,query){
 env=env||{};var a=applyScenario(scenario||'normal'),s=a.config,out={scenario:a.id,ran:[],paused:[],fetch:0};
 if(s.distilled&&env.edge){out.distilled=env.edge.predict('routing',query||'experiment log hypothesis research');
  out.compact={bytes:env.edge.status().compact.compactBytes,hash:env.edge.status().compact.hash};out.ran.push('distilled trees')}
 else out.paused.push('distilled trees');
 if(s.rag&&env.edge){var r=env.edge.search(query||'experiment hypothesis checks');
  out.rag={docs:r.docs,terms:r.terms,hits:r.hits.map(function(h){return h.id}),fetch:r.fetch};out.ran.push('offline RAG')}
 else out.paused.push('offline RAG');
 if(env.edge){out.skillChips=env.edge.adapters().map(function(x){return {planet:x.planet,hash:x.hash,bytes:x.bytes}});
  out.ran.push('planet skill chips')}
 if(s.mesh&&env.floor){var m=env.floor.mesh();out.mesh={messages:(m.messages||[]).length,
  tasks:(m.tasks||[]).length,kind:'in-page peer mesh, no multi-device Wi-Fi claimed'};out.ran.push('peer mesh')}
 else out.paused.push('peer mesh');
 out.brain=brainSeam({optIn:!!env.brainOptIn,provider:env.brainProvider,prompt:query});
 out.pwa={manifest:'manifest.webmanifest',serviceWorker:'sw.js',cache:'oc-edge-v2',
  limit:'Service worker needs HTTPS or localhost; file:// runs the page without it.'};
 out.speech=a.speech+' Ran: '+out.ran.join(', ')+(out.paused.length?'. Paused: '+out.paused.join(', '):'')+'. Fetch 0.';
 return out}
function loreLedger(extra){return {entries:LORE.concat(extra||[]),
 speech:LORE.length+' recorded origins, all Dec 15, 2026. '+LORE.map(function(x){return x.system}).join(', ')+
  '. Feed and ledger entries grow only from recorded events; no invented past.'}}
var api={LORE:LORE,SCENARIOS:SCENARIOS,applyScenario:applyScenario,governor:governor,hash:hash,stable:stable,
 brainSeam:brainSeam,catchUp:catchUp,syncStamp:syncStamp,syncCompare:syncCompare,dataFeeder:dataFeeder,
 rehearsalQueue:rehearsalQueue,recordRehearsal:recordRehearsal,safeState:safeState,takeSnapshot:takeSnapshot,
 undoSnapshot:undoSnapshot,sneakernetExport:sneakernetExport,sneakernetImport:sneakernetImport,
 runEdgeCycle:runEdgeCycle,loreLedger:loreLedger};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}

/* ── browser: EDGE button, scenario switch, catch-up, lore feed ── */
function boot(){
 if(!root.OC7||!root.OC7.web||!document.getElementById('mapWrap'))return setTimeout(boot,300);
 var wrap=document.getElementById('mapWrap');
 var btn=document.createElement('button');btn.id='edgeRunBtn';
 btn.style.cssText='position:absolute;left:8px;top:46px;z-index:9;background:rgba(20,14,4,.95);color:#ffe9a8;border:2px solid #a8862a;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 wrap.appendChild(btn);
 var panel=document.createElement('div');panel.id='edgePanel';
 panel.style.cssText='display:none;position:absolute;left:8px;right:8px;top:82px;z-index:11;max-height:66%;overflow:auto;background:rgba(10,8,3,.97);color:#fff2d8;border:1px solid #a8862a;border-radius:12px;padding:10px;font:12px monospace';
 wrap.appendChild(panel);
 function load(k,d){try{var r=localStorage.getItem(k);return r?JSON.parse(r):d}catch(e){return d}}
 function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
 var scenario=load('OC7_SCENARIO','normal');if(!SCENARIOS[scenario])scenario='normal';
 var snaps=load('OC7_SNAPSHOTS',{snapshots:[]}),reh=load('OC7_REHEARSAL',{results:{},history:[]});
 var lore=load('OC7_SYSTEM_LORE',null);
 if(!lore){lore={seeded:'2026-12-15',entries:LORE};save('OC7_SYSTEM_LORE',lore);
  LORE.forEach(function(x){try{root.OC.feed('sys','📜 '+x.line)}catch(e){}})}
 var last=load('OC7_LAST_OPEN',null),cu=catchUp(last,Date.now(),scenario);
 save('OC7_LAST_OPEN',Date.now());
 if(cu.gapMs>3600000)try{root.OC.feed('sys','⏰ '+cu.speech)}catch(e){}
 function speak(t){if(root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(t)}
 function setScenario(id){var a=applyScenario(id);scenario=a.id;save('OC7_SCENARIO',scenario);
  root.__OC_EDGE_CAPS=governor(scenario);
  btn.textContent='📴 EDGE · '+SCENARIOS[scenario].label;return a}
 function line(text,speech){var b=document.createElement('button');b.textContent=text;
  b.style.cssText='display:block;width:100%;text-align:left;margin:3px 0;padding:9px;border-radius:8px;background:#1a1408;color:#fff2d8;border:1px solid #a8862a;font:12px monospace';
  b.onclick=function(){speak(speech||text)};panel.appendChild(b);return b}
 function render(){
  panel.innerHTML='';
  var h=document.createElement('div');
  h.textContent='📴 EDGE RUN · SCENARIOS · FIVE UPGRADES — tap anything to hear it';
  h.style.cssText='font-weight:bold;color:#ffe9a8;margin-bottom:6px';panel.appendChild(h);
  Object.keys(SCENARIOS).forEach(function(id){var s=SCENARIOS[id],b=document.createElement('button');
   b.textContent=s.icon+' '+s.label;
   b.style.cssText='margin:3px;padding:9px 10px;border-radius:999px;font:bold 12px monospace;'+
    (scenario===id?'background:#ffd700;color:#081226':'background:#1a1408;color:#fff2d8;border:1px solid #a8862a');
   b.onclick=function(){speak(setScenario(id).speech);render()};panel.appendChild(b)});
  var cyc;try{cyc=runEdgeCycle({edge:root.OC7.edge,floor:root.OC7.floor},scenario)}catch(e){cyc={speech:'Edge pieces loading: '+e.message}}
  line('▶ Run edge now: '+(cyc.ran||[]).join(', '),cyc.speech);
  line('⏰ Catch-up: '+cu.speech,cu.speech);
  var f=root.OC7.web.factory(),planets=root.OC7.web.planets();
  var feed=dataFeeder(planets,f);
  line('🌱 Data feeder: '+feed.filled.length+' filled, '+feed.queue.length+' queued',
   feed.speech+' '+feed.queue.map(function(x){return x.name+': Ace brings '+x.aceBrings}).join('. '));
  var q=rehearsalQueue(f,reh.results);
  line('🎭 Rehearsal lane: '+q.length+' drafts wait on a human',
   q.length?q.length+' drafts in the human rehearsal lane. First: '+q[0].title+'. '+q[0].instructions+' '+q[0].gates:
   'No drafts waiting in recorded state.');
  var local=syncStamp('phone',f,f.runs||0,Date.now()),base=load('OC7_SYNC_BASE',null);
  line('🔗 One-truth sync: factory run '+(f.runs||0)+' · '+local.hash,
   'Phone stamp run '+(f.runs||0)+', hash '+local.hash+'. '+(base?syncCompare(local,base,base).action:
   'No base stamp yet; the first stamp is recorded, nothing overwritten.'));
  if(!base)save('OC7_SYNC_BASE',local);
  var snap=line('📸 Snapshot safe local state ('+snaps.snapshots.length+' kept)');
  snap.onclick=function(){var data={};
   for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);
    if(/^OC7_/.test(k))data[k]=localStorage.getItem(k)}
   var s=takeSnapshot(snaps,'owner snapshot',data,Date.now());save('OC7_SNAPSHOTS',snaps);
   speak('Snapshot '+s.id+' kept, hash '+s.hash+'. Secrets never included.');render()};
  var undo=line('↩ Undo to last snapshot');
  undo.onclick=function(){var r=undoSnapshot(snaps);save('OC7_SNAPSHOTS',snaps);
   if(r.ok)Object.keys(r.data).forEach(function(k){try{localStorage.setItem(k,r.data[k])}catch(e){}});
   speak(r.ok?r.speech+' Reload to see it everywhere.':r.why);render()};
  line('🧠 Browser brain: opt-in seam, no model bundled',brainSeam({}).speech);
  line('📦 Edge box + sneakernet: runnable local package, hashes, no hardware claimed',
   'The edge box is a local package you can run on any computer with Node: it serves OC on localhost and verifies SHA256 hashes. No hardware was bought or claimed. Sneakernet bundles carry no secrets or client private data.');
  line('📜 History and lore: '+LORE.length+' recorded origins, Dec 15 2026',
   loreLedger().speech+' '+LORE.map(function(x){return x.line}).join(' '));
  var close=document.createElement('button');close.textContent='🗺 SEE MAP ✕';
  close.style.cssText='margin:8px 0;padding:9px 12px;border-radius:8px;background:#ffd700;color:#081226;font:bold 12px monospace';
  close.onclick=function(){panel.style.display='none'};panel.appendChild(close)}
 btn.onclick=function(){if(panel.style.display!=='none'){panel.style.display='none';return}
  render();panel.style.display='block';speak(applyScenario(scenario).speech)};
 setScenario(scenario);
 root.OC7.edgeRun={api:api,scenario:function(){return scenario},
  setScenario:function(id){var a=setScenario(id);return a},catchUp:function(){return cu},
  cycle:function(q){return runEdgeCycle({edge:root.OC7.edge,floor:root.OC7.floor},scenario,q)},
  feeder:function(){return dataFeeder(root.OC7.web.planets(),root.OC7.web.factory())},
  rehearsal:function(){return rehearsalQueue(root.OC7.web.factory(),reh.results)},
  recordRehearsal:function(sku,o){var r=recordRehearsal(reh,sku,o);save('OC7_REHEARSAL',reh);return r},
  lore:function(){return loreLedger()}};}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})(typeof window!=='undefined'?window:globalThis);
