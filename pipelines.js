/* OC Ultimate Pipelines — the web (Dec 15, 2026)
   Planets + station + dock + spaceport each, one warehouse hub, five lane
   kinds (data, jobs, cargo, teaching, audit). Ships exist ONLY for recorded
   factory drafts being transported to their next real gate, plus the core
   recorded flights the core already draws. Transport runs on page-open time,
   arrivals are recorded, and arrival never performs the human rehearsal,
   rights check, approval, or sale. No ambient/fake ships. */
(function(root){
'use strict';
var CORP=(typeof module!=='undefined'&&module.exports)?require('./corporate.js'):((root.OC7||{}).corporate);
var NATEXP=(typeof module!=='undefined'&&module.exports)?require('./natural-explorers.js'):((root.OC7||{}).naturalExplorers);
var CHIP=(typeof module!=='undefined'&&module.exports)?require('./climate-chip.js'):((root.OC7||{}).climateChip);
var SOCIAL=(typeof module!=='undefined'&&module.exports)?require('./social-moon.js'):((root.OC7||{}).socialMoon);
var CAP={activeShips:16,drawShips:24,legMsMin:45000,legMsMax:180000};
var LANE_COLORS={data:'rgba(80,200,255,.20)',jobs:'rgba(255,210,90,.18)',
 cargo:'rgba(60,255,170,.22)',teaching:'rgba(200,140,255,.16)',audit:'rgba(255,90,120,.16)',
 infra:'rgba(180,220,255,.30)'};
function nodes(planets){
 var out=[];
 planets.forEach(function(p,i){
  out.push({id:'planet:'+p.id,kind:'planet',planet:p.id,name:p.name,dx:0,dy:0});
  out.push({id:'station:'+p.id,kind:'station',planet:p.id,name:p.name+' Station',dx:26,dy:-20});
  out.push({id:'dock:'+p.id,kind:'dock',planet:p.id,name:p.name+' Dock',dx:44,dy:8});
  out.push({id:'port:'+p.id,kind:'port',planet:p.id,name:p.name+' Spaceport',dx:-34,dy:22});
 });
 out.push({id:'warehouse',kind:'warehouse',planet:'command',name:'Orbital Warehouse',dx:78,dy:52});
 return out}
function lanes(planets){
 var L=[],ids=planets.map(function(p){return p.id});
 function add(kind,a,b){if(a!==b)L.push({kind:kind,from:a,to:b})}
 ids.forEach(function(id){
  add('infra','planet:'+id,'station:'+id);add('infra','station:'+id,'dock:'+id);
  add('infra','planet:'+id,'port:'+id);
  add('cargo','port:'+id,'warehouse');
  add('jobs','port:command','port:'+id);
  add('audit','station:'+id,'station:assay');
  add('teaching','dock:'+id,'dock:rnd');
  add('data','station:'+id,'station:command');
 });
 for(var i=0;i<ids.length;i++)add('data','port:'+ids[i],'port:'+ids[(i+1)%ids.length]);
 return L}
/* Recorded work -> shipments. A draft in the warehouse whose rehearsal is
   not done has a real next gate: the Proving Ground dock, waiting on a
   human. Anything else recorded stays docked at the warehouse. */
function seal(x){var h=2166136261;String(x).split('').forEach(function(c){h^=c.charCodeAt(0);h=Math.imul(h,16777619)>>>0});return ('0000000'+h.toString(16)).slice(-8)}
/* 1 sealed manifest/custody, 2 convoy schedule + drone escorts by risk */
function enrich(j){
 j.risk=j.kind==='cargo'?'checked-draft':'information';
 j.droneEscorts=j.kind==='cargo'?2:1;
 j.schedule={convoy:j.convoy,window:'page-open, max '+CAP.activeShips+' flying',relay:'station:command'};
 j.manifest={sku:j.sku,title:j.title,from:j.from,to:j.to,maker:j.maker,checker:j.checker,
  payload:j.kind,seal:seal(j.sku+'|'+j.from+'|'+j.to+'|'+j.maker+'|'+j.checker),
  custody:[{at:j.from,by:j.maker,event:'sealed'},{at:j.from,by:j.agent||j.checker,event:'picked up'}]};
 j.tradeOrbitals=j.kind==='cargo'?12:5; /* simulation Orbitals, never dollars */
 return j}
function jobsFromFactory(f){
 f=f||{};var jobs=[];
 (f.warehouse||[]).forEach(function(w){
  if(!w||!w.sku)return;
  var needs=w.humanRehearsal==='not_done'||w.state==='draft_needs_review';
  jobs.push({id:'SHIP-'+w.sku,sku:w.sku,title:w.title||w.sku,planet:w.planet,
   maker:w.maker||'',checker:w.checker||'',run:w.run||0,kind:'cargo',
   convoy:'CONVOY-RUN-'+(w.run||0),
   from:'warehouse',to:needs?'dock:proving':'warehouse',
   purpose:needs?'carry checked draft to Proving Ground, waiting on human rehearsal'
                :'docked in warehouse, no next transport recorded',
   recorded:true,buyerReady:false})});
 /* Natives process and file; a named agent visibly picks the packet up. */
 Object.keys(f.locals||{}).forEach(function(pid){var l=f.locals[pid];
  if(!l||!l.filed)return;
  var w=((f.planetWork||{})[pid]||{}).workers||[];
  jobs.push({id:'PICKUP-'+pid+'-'+l.filed,sku:'DATA-'+pid.toUpperCase()+'-'+l.filed,
   title:l.filed+' native-filed topics: '+(l.topics||[]).slice(0,3).join(', '),
   planet:pid,maker:'locals:'+pid,checker:w[0]||'ATLAS',agent:w[0]||'ATLAS',run:f.runs||0,
   kind:'data',convoy:'NATIVE-PICKUPS',from:'station:'+pid,to:'station:command',
   purpose:(w[0]||'ATLAS')+' picks up native-processed information for shared awareness',
   recorded:true,buyerReady:false})});
 return jobs.map(enrich)}
/* Three named, meaningful pipelines per planet, planned into lore with a
   travel goal each. Status comes only from recorded factory state. */
function planetPipelines(planets,f){
 f=f||{};var out=[];
 planets.forEach(function(p){
  var work=(f.planetWork||{})[p.id]||{},loc=(f.locals||{})[p.id]||{filed:0,topics:[]},
   drafts=(f.warehouse||[]).filter(function(w){return w.planet===p.id}).length,
   lessons=(f.peerLessons||[]).filter(function(x){
    return (f.warehouse||[]).some(function(w){return w.sku===x.sku&&w.planet===p.id})}).length;
  var lore='Planned Dec 15, 2026 in the Pipeline Web, after the Floor Awakening; '+
   p.name+' named job: '+(work.namedJob||p.desc||'recorded planet work')+'.';
  out.push({id:p.id+'-data',planet:p.id,kind:'data',name:p.name+' Native Data Pipeline',
   route:['planet:'+p.id,'station:'+p.id,'station:command'],lore:lore,
   travelGoal:'natives process information, named agent picks it up, everybody shares the picture',
   status:loc.filed?'working':'blocked_no_recorded_data',recorded:loc.filed||0,
   workers:work.workers||[]});
  out.push({id:p.id+'-goods',planet:p.id,kind:'cargo',name:p.name+' Goods Pipeline',
   route:['port:'+p.id,'warehouse','dock:proving'],lore:lore,
   travelGoal:'checked draft to warehouse, then Proving Ground waiting on human rehearsal',
   status:/blocked/.test(work.status||'')?work.status:(drafts?'working':(work.status||'waiting')),recorded:drafts,workers:work.workers||[]});
  out.push({id:p.id+'-learning',planet:p.id,kind:'teaching',name:p.name+' Learning and Audit Pipeline',
   route:['dock:'+p.id,'dock:rnd','station:assay'],lore:lore,
   travelGoal:'debrief and peer teaching to R&D, independent audit at the Assay, lesson back home',
   status:lessons?'working':'ready_no_lesson_recorded_yet',recorded:lessons,workers:work.workers||[]});
 });
 return out}
/* Live feedback + shared awareness, from recorded state only. */
function feedback(planets,f,st,jobs,now){
 f=f||{};var s=status(planets,st,jobs,now),pl=planetPipelines(planets,f),
  d=(f.debriefs||[])[(f.debriefs||[]).length-1]||{};
 return {goal:'Everybody together: real checked digital products, proof over motion, 0 sales until rehearsal, rights and owner approval.',
  run:f.runs||0,warehouse:(f.warehouse||[]).length,
  pipelines:pl.length,working:pl.filter(function(x){return x.status==='working'}).length,
  blocked:pl.filter(function(x){return /blocked/.test(x.status)}).map(function(x){return x.id}),
  flying:s.flying,queued:s.queued,docked:s.docked,
  nativesFiled:Object.keys(f.locals||{}).reduce(function(a,k){return a+((f.locals[k]||{}).filed||0)},0),
  lastMade:(d.made||[]).map(function(m){return m.sku+' by '+m.maker+', checked '+m.checker}),
  awareness:Object.keys(f.planetWork||{}).map(function(k){var w=f.planetWork[k];
   return k+': '+w.status+', '+(w.workers||[]).join('+')})}}
function createState(){return {version:2,shipments:{},arrivals:[],ledger:[],receipts:[],heritage:[],frozen:{},relayCache:{}}}
/* Dispatch/advance on page-open time. Deterministic given now + state. */
function advance(st,jobs,now){
 st=st||createState();now=now||Date.now();
 st.ledger=st.ledger||[];st.receipts=st.receipts||[];st.heritage=st.heritage||[];
 st.frozen=st.frozen||{};st.relayCache=st.relayCache||{};
 var byJob={};jobs.forEach(function(j){byJob[j.id]=j});
 jobs.forEach(function(j){if(!st.shipments[j.id]&&j.from!==j.to)
  st.shipments[j.id]={id:j.id,sku:j.sku,state:'queued',queuedAt:now}});
 var active=Object.keys(st.shipments).map(function(k){return st.shipments[k]})
  .filter(function(s){return s.state==='flying'});
 active.forEach(function(s){
  if(now>=s.startedAt+s.durationMs){s.state='docked';s.arrivedAt=s.startedAt+s.durationMs;
   if(!st.arrivals.some(function(a){return a.id===s.id}))
    {var j=byJob[s.id]||{};
     st.arrivals.push({id:s.id,sku:s.sku,arrivedAt:s.arrivedAt,to:s.reroutedTo||j.to,
      note:j.kind==='cargo'?'arrived; human rehearsal NOT done':'information package delivered'});
     /* 3 trade ledger in Orbitals + receipts both ways */
     st.ledger.push({sku:s.sku,orbitals:j.tradeOrbitals||0,from:j.from,to:j.to,
      seal:(j.manifest||{}).seal,note:'simulation Orbitals, never dollars or a sale'});
     st.receipts.push({sku:s.sku,direction:'sender',by:j.maker},{sku:s.sku,direction:'receiver',by:j.checker});
     /* 5 heritage: natives teach visiting agent, lore only from this delivery */
     st.heritage.push({sku:s.sku,planet:j.planet,lesson:'locals:'+j.planet+' taught '+
      (j.agent||j.checker)+' the recorded route and gates for '+s.sku,
      lore:'Recorded delivery '+s.sku+', seal '+((j.manifest||{}).seal||'')+'.'})}}});
 var flying=Object.keys(st.shipments).map(function(k){return st.shipments[k]})
  .filter(function(s){return s.state==='flying'}).length;
 jobs.forEach(function(j){var s=st.shipments[j.id];
  if(s&&s.state==='queued'&&flying<CAP.activeShips){
   if(st.frozen[j.to]){/* 4 relay cache/repair/reroute */
     s.reroutedTo='station:command';st.relayCache[j.sku]={at:'station:command',
      reason:'destination frozen: '+j.to,repair:'cached sealed manifest, reroute when unfrozen'}}
   s.state='flying';s.startedAt=now;
   /* stagger by sku so convoys spread out instead of stacking */
   var h=0;for(var i=0;i<j.sku.length;i++)h=(h*31+j.sku.charCodeAt(i))>>>0;
   s.durationMs=CAP.legMsMin+(h%(CAP.legMsMax-CAP.legMsMin));flying++}});
 return st}
function ships(st,jobs,now){
 now=now||Date.now();
 return jobs.map(function(j){var s=(st.shipments||{})[j.id];
  var state=s?s.state:'docked',t=state==='docked'?(s?1:0):
   state==='queued'?0:Math.min(1,Math.max(0,(now-s.startedAt)/s.durationMs));
  return {job:j,state:state,progress:t,
   label:j.sku+' · '+j.title+' · '+state+' · '+j.purpose+
    '. Maker '+j.maker+', checker '+j.checker+'. Recorded draft, not buyer-ready.'}})}
function status(planets,st,jobs,now){
 var sh=ships(st,jobs,now),n=nodes(planets),L=lanes(planets);
 function c(a,f){return a.filter(f).length}
 return {planets:planets.length,stations:c(n,function(x){return x.kind==='station'}),
  docks:c(n,function(x){return x.kind==='dock'}),ports:c(n,function(x){return x.kind==='port'}),
  warehouse:1,nodes:n.length,lanes:L.length,
  laneKinds:{data:c(L,function(x){return x.kind==='data'}),jobs:c(L,function(x){return x.kind==='jobs'}),
   cargo:c(L,function(x){return x.kind==='cargo'}),teaching:c(L,function(x){return x.kind==='teaching'}),
   audit:c(L,function(x){return x.kind==='audit'}),infra:c(L,function(x){return x.kind==='infra'})},
  ships:sh.length,flying:c(sh,function(x){return x.state==='flying'}),
  queued:c(sh,function(x){return x.state==='queued'}),docked:c(sh,function(x){return x.state==='docked'}),
  convoys:Object.keys(sh.reduce(function(m,x){m[x.job.convoy]=1;return m},{})).length,
  limit:'Ships only for recorded drafts to next gate; page-open transport; arrival is not rehearsal, rights, approval, or a sale.'}}

/* Drone stations (Dec 15, 2026, owner order): 120 aggregate drones at a
   station near EVERY planet (at least 100), phone-safe cluster, not heavy
   objects. Agents may order almost anything useful -- NEVER destruction.
   Order and control: allowlist only, recorded task, capacity, return. */
var DRONE_CFG={perPlanet:120,drawDots:12,
 tasks:['carry','scan','repair','escort','relay','build_help','traffic','rescue','inspect','deliver','clean','map','light','guard_custody'],
 lore:'Founded Dec 15, 2026 in the Pipeline Web: every planet keeps a drone station nearby, hands for the natives and agents, mindless and bounded. They carry and mend; they never destroy.'};
function droneStations(planets){return planets.map(function(p){
 return {id:'drones:'+p.id,planet:p.id,name:p.name+' Drone Station',drones:DRONE_CFG.perPlanet,
  dx:-52,dy:-34,lore:DRONE_CFG.lore,allowed:DRONE_CFG.tasks.slice(),
  limit:'Aggregate mindless drones, no Sparks. Destruction, harm, seizure and combat refused always.'}})}
function createDroneState(){return {version:1,seq:0,tasks:[],refusals:[]}}
function dronesBusy(st,pid){return (st.tasks||[]).filter(function(t){return t.planet===pid&&t.state==='working'})
 .reduce(function(a,t){return a+t.count},0)}
function taskDrones(st,planets,o){
 st=st||createDroneState();o=o||{};
 var kind=String(o.task||'').toLowerCase().replace(/[ -]/g,'_'),
  text=(kind+' '+(o.purpose||'')).toLowerCase();
 function refuse(why){st.refusals.push({at:o.now||null,planet:o.planet,agent:o.agent,task:o.task,why:why});
  return {ok:false,refused:true,why:why}}
 if(/destroy|destruction|attack|weapon|bomb|kill|harm|seize|combat|war|demolish|sabotage/.test(text))
  return refuse('Drones never destroy. Carry, scan, repair, escort, relay, build help, traffic, rescue only.');
 if(DRONE_CFG.tasks.indexOf(kind)<0)return refuse('Task not on the drone allowlist: '+DRONE_CFG.tasks.join(', '));
 if(!planets.some(function(p){return p.id===o.planet}))return refuse('Unknown planet.');
 if(!o.agent)return refuse('A named agent must order and control the drones.');
 var count=Math.max(1,Math.min(DRONE_CFG.perPlanet,Math.floor(o.count)||1)),
  free=DRONE_CFG.perPlanet-dronesBusy(st,o.planet);
 if(count>free)return refuse('Only '+free+' drones free at '+o.planet+'; no drone invented.');
 var t={id:'DRONE-TASK-'+(++st.seq),planet:o.planet,station:'drones:'+o.planet,agent:o.agent,
  task:kind,count:count,purpose:String(o.purpose||kind).slice(0,160),state:'working',
  orderedAt:o.now||null,limit:'Mindless hands under '+o.agent+'; no Spark, no destruction, proof still owed by named checker.'};
 st.tasks.push(t);return {ok:true,task:t,free:free-count}}
function finishDroneTask(st,id,proof){var t=(st.tasks||[]).filter(function(x){return x.id===id})[0];
 if(!t)return {ok:false,why:'unknown task'};t.state='returned';t.proof=String(proof||'returned, proof owed').slice(0,160);
 return {ok:true,task:t}}


/* Three distinct hands, never blurred:
   - TASK DRONES 120/planet at the drone station, ordered by named agents
   - NATIVE DRONES 60/planet, the natives' OWN drones for harvest/file/local
     work; agents cannot command them, only ask through the Planet Heart
   - Workers/natives themselves: people with lives, never drones
   PLANET HEART: one small central intelligence representing each planet.
   Tiny deterministic tree + planet adapter, far smaller than Granite Seat
   350M, Tova 0.5B and the Meridian Table 1.54B. Coordinates natives,
   both drone pools and pipelines from recorded state; checker/gates rule. */
var NATIVE_DRONES=60;
var HEART={kind:'tiny deterministic tree + planet adapter, no LLM',
 hierarchy:'Planet Heart < Granite Seat 350M < Tova 0.5B < Meridian Table 1.54B',
 lore:'Woke Dec 15, 2026 in the Pipeline Web: a small heart for every planet, so natives, drones and pipelines share one picture. It coordinates; it never rules, sells, or destroys.'};
function planetHearts(planets,f){f=f||{};return planets.map(function(p){
 var w=(f.planetWork||{})[p.id]||{};
 return {id:'heart:'+p.id,planet:p.id,name:p.name+' Heart',brain:HEART.kind,hierarchy:HEART.hierarchy,
  namedJob:w.namedJob||p.desc||'recorded planet work',workers:w.workers||[],
  taskDrones:DRONE_CFG.perPlanet,nativeDrones:NATIVE_DRONES,lore:HEART.lore,
  limit:'Coordinates recorded work only. No Spark personhood claim, no destruction, no spend/publish/price/sale, SEAL-1 and owner gates above it.'}})}
/* Tiny tree: recorded facts in, one priority + safe coordination out. */
function heartPlan(planets,f,pid,dst){
 f=f||{};var h=planetHearts(planets,f).filter(function(x){return x.planet===pid})[0];
 if(!h)return {ok:false,why:'unknown planet'};
 var loc=(f.locals||{})[pid]||{filed:0,topics:[]},w=(f.planetWork||{})[pid]||{},
  drafts=(f.warehouse||[]).filter(function(x){return x.planet===pid}),
  pl=planetPipelines(planets,f).filter(function(x){return x.planet===pid}),
  busy=dst?dronesBusy(dst,pid):0;
 var priority,why;
 if(/blocked|physical/.test(w.status||'')){priority='hold_and_report';why='planet blocked plainly: '+w.status}
 else if(!loc.filed){priority='natives_need_data';why='no recorded data filed yet; Ace must bring real data, nothing invented'}
 else if(drafts.length){priority='move_checked_drafts';why=drafts.length+' checked drafts waiting on human rehearsal'}
 else {priority='process_and_pickup';why=loc.filed+' native-filed topics ready'}
 return {ok:true,heart:h.name,planet:pid,priority:priority,why:why,
  natives:{filed:loc.filed||0,topics:(loc.topics||[]).slice(0,5),ownDrones:NATIVE_DRONES,
   nativeDroneWork:loc.filed?'harvest, file and carry local packets':'idle, no recorded data to process'},
  taskDrones:{total:DRONE_CFG.perPlanet,busy:busy,free:DRONE_CFG.perPlanet-busy},
  pipelines:pl.map(function(x){return x.name+': '+x.status}),
  coordination:priority==='move_checked_drafts'?'task drones escort/carry, natives keep filing, Heart reports to Command':
   priority==='natives_need_data'?'native drones idle honestly, task drones scan/relay only, Heart asks Ace for data':
   priority==='hold_and_report'?'drones hold custody, Heart reports blocker, Iceman scope respected':
   'native drones process, named agent picks up, task drones relay',
  feed:h.name+': '+priority.replace(/_/g,' ')+' — '+why+'.',
  lore:HEART.lore}}
function askHeart(planets,f,pid,q,dst){
 var plan=heartPlan(planets,f,pid,dst);if(!plan.ok)return plan;
 var t=String(q||'').toLowerCase(),h=planetHearts(planets,f).filter(function(x){return x.planet===pid})[0];
 var a;
 if(/drone/.test(t))a=plan.taskDrones.total+' task drones at the station ('+plan.taskDrones.free+' free), plus '+NATIVE_DRONES+' native drones that belong to the natives. Workers and natives are people, never drones. Never destruction.';
 else if(/native|local|people/.test(t))a='Natives filed '+plan.natives.filed+' topics. Their own drones: '+plan.natives.nativeDroneWork+'.';
 else if(/pipeline|ship|cargo/.test(t))a=plan.pipelines.join('; ')+'.';
 else if(/block|stuck|need/.test(t))a=plan.why+'.';
 else if(/who|you|heart|brain|smart/.test(t))a='I am the '+h.name+', '+HEART.kind+'. '+HEART.hierarchy+'. '+h.limit;
 else if(/goal|why|together/.test(t))a='Everybody together: real checked products, proof over motion. My planet job: '+h.namedJob+'.';
 else a=plan.feed+' '+plan.coordination+'.';
 return {ok:true,heart:h.name,answer:a,plan:plan}}
function heartFeed(planets,f,dst){return planets.map(function(p){
 var x=heartPlan(planets,f,p.id,dst);return {planet:p.id,heart:x.heart,line:x.feed,priority:x.priority}})}

/* Drone census, no invention, no double count. Core values come from the
   live recorded state in the browser (creation counts + fleet layers +
   Shell bodies); defaults are the code's founding records: 6,000 mass
   Soldiers reserve, 4 pilot stations x 12 drone guards, 0 generated.
   Pipeline escorts are assigned per recorded job (cargo 2, data 1). */
function droneCensus(jobs,core,planets){
 core=core||{};
 var mass=core.massSoldiers!=null?core.massSoldiers:6000,
  guards=core.stationGuards!=null?core.stationGuards:48,
  staff=(core.workerDrones||0)+(core.droneSoldiers||0),
  shell=core.shellEscorts||0,
  escorts=(jobs||[]).reduce(function(a,j){return a+(j.droneEscorts||0)},0),
  stationDrones=(planets?planets.length:17)*DRONE_CFG.perPlanet,nativeDrones=(planets?planets.length:17)*NATIVE_DRONES,
  cargo=(jobs||[]).filter(function(j){return j.kind==='cargo'}).length,
  data=(jobs||[]).filter(function(j){return j.kind==='data'}).length;
 return {total:mass+guards+staff+shell+escorts+stationDrones+nativeDrones,droneStations:stationDrones,nativeDrones:nativeDrones,nativePerPlanet:NATIVE_DRONES,perPlanet:DRONE_CFG.perPlanet,massSoldiers:mass,stationGuards:guards,
  generatedStaffDrones:staff,workerDrones:core.workerDrones||0,droneSoldiers:core.droneSoldiers||0,
  shellEscorts:shell,pipelineEscorts:escorts,cargoShips:cargo,dataShips:data,
  planetDrones:stationDrones,note:'120 drones at a station near every planet; pilot guards separate at 4 pilot stations. Mass Soldiers are mindless aggregates, no Sparks. Pipeline escorts are assigned per recorded job.',
  speech:(mass+guards+staff+shell+escorts+stationDrones+nativeDrones)+' drones and mindless units. '+mass+' mass Soldiers in the Headquarters reserve, '+
   guards+' pilot station drone guards, '+stationDrones+' at drone stations, 120 task drones near every planet, '+nativeDrones+' native drones, 60 owned by each planet natives, '+escorts+' pipeline escort drones on recorded ships, '+
   staff+' generated staff drones, '+shell+' Shell escorts. Drones carry and mend, never destroy.'}}

/* BIG-BRAIN FLEETS (Dec 15, 2026, owner order, corrected same night):
   Big brains move, but NEVER together. Each brain travels in its OWN
   separate fleet: flagship, whole escort, drone guards, named transport
   coordinators, organizing chatter, history/lore recorded. Cinematic on
   the map, phone-safe drawing caps. Every movement has a recorded job
   from factory state; no recorded state = no fleet invented. Arrival is
   a visit, never rehearsal, rights, approval, proof of sale, or a sale.
   Drone guards guard custody only; destruction refused always.
   TOUR: Tova and Granite Seat tour EVERY planet, separate fleets, separate
   orders, staggered so they are not together. At each stop: recommendation
   + upgrade + pipeline shift, all from recorded state, SEAL-1 checker gate.
   Safe simulation shifts only (priority/drone allocation); physical work,
   spend, publish, price and sale stay held. */
var BRAINS=[
 {id:'meridian',name:'Meridian Table',size:'1.54B',home:'command',color:'#ffd700',
  people:'ATLAS command + ROUTE-1 logistics aboard; Tova plan seat by relay, her brain travels separately; SEAL-1 outside',
  escortShips:12,droneGuards:60,coordinators:{transport:'ROUTE-1',guards:'GUARD-1',manifest:'PACK-1',audit:'Ace Echo'}},
 {id:'tova',name:'Tova Meridian',size:'0.5B',home:'command',color:'#00e5ff',tour:true,angle:'planning and teaching',
  people:'Tova Meridian, Command HQ planner',escortShips:8,droneGuards:40,
  coordinators:{transport:'NOVA-7',guards:'GUARD-1',manifest:'PACK-1',audit:'Ace Echo'}},
 {id:'ember',name:'Ember Coda',size:'360M',home:'ebook',color:'#ff8a3c',
  people:'Ember Coda, E-Book Nexus drafter',escortShips:6,droneGuards:36,
  coordinators:{transport:'SCRIBE-1',guards:'QUILL',manifest:'PACK-1',audit:'Ace Echo'}},
 {id:'granite',name:'Granite Seat',size:'350M',home:'rnd',color:'#c88cff',tour:true,angle:'experiments and R&D',
  people:'ORACLE-X + Nia Compass in the Granite Seat',escortShips:7,droneGuards:36,
  coordinators:{transport:'Nia Compass',guards:'ORACLE-X',manifest:'PACK-1',audit:'Ace Echo'}}];
var BRAIN_CFG={organizeMs:20000,legMs:180000,visitMs:60000,drawEscorts:12,drawDroneDots:18,
 lore:'Founded Dec 15, 2026: the big brains began to move, each in its own fleet, never together, drone-guarded, so every planet could be visited, taught and audited. History grows only from recorded visits.'};
function brainById(id){return BRAINS.filter(function(b){return b.id===id})[0]}
/* Recommendation + upgrade + pipeline shift from recorded state only. */
function brainStop(planets,f,brain,pid){
 var plan=heartPlan(planets,f,pid),w=(f.planetWork||{})[pid]||{},
  pname=(planets.filter(function(p){return p.id===pid})[0]||{}).name||pid;
 var R={natives_need_data:{rec:'Ace brings real recorded data for '+pname+'; nothing invented while shelves are empty',
    upgrade:'native intake checklist and planet adapter ready for the first real packet',
    shift:{pipeline:pid+'-data',move:'Native Data Pipeline to priority 1, Goods held honestly',drones:'12 task drones scan/relay only'}},
  move_checked_drafts:{rec:'human rehearsal queue first; drafts stay 79 capped until a human tries them',
    upgrade:'sealed-manifest and custody check tightened before Proving Ground',
    shift:{pipeline:pid+'-goods',move:'Goods Pipeline to priority 1 toward Proving Ground',drones:'16 task drones escort/carry'}},
  hold_and_report:{rec:'hold physical work plainly: '+(w.blocked||w.status||'blocked'),
    upgrade:'readiness checklist only, no physical claim',
    shift:{pipeline:pid+'-learning',move:'Learning and Audit first, Goods held',drones:'8 task drones guard custody'}},
  process_and_pickup:{rec:'named agent pickup on schedule, natives keep filing',
    upgrade:'index and Quiet Bridge packet check',
    shift:{pipeline:pid+'-data',move:'Native Data Pipeline to priority 1',drones:'12 task drones relay'}}}[
  plan.priority]||{};
 var physical=plan.priority==='hold_and_report';
 return {planet:pid,planetName:pname,priority:plan.priority,evidence:plan.why,
  recommendation:(brain.angle?brain.name+' ('+brain.angle+'): ':'')+R.rec,upgrade:R.upgrade,
  pipelineShift:R.shift,workers:w.workers||[],
  checker:{by:'SEAL-1',verdict:physical?'HOLD physical work; advisory shift only':'ACCEPT advisory simulation shift',
   gates:'no spend, publish, price, rights, buyer-ready or sale; rehearsal and owner gates stand'}}}
/* Tour order: every planet. Tova by need, Granite rotated half the system
   away, so the two touring fleets are never together. */
function brainTour(planets,f,brainId){
 var b=brainById(brainId);if(!b||!b.tour||!f||!f.planetWork)return [];
 var order=planets.map(function(p){return p.id}).filter(function(id){return id!==b.home});
 var need=function(id){var x=heartPlan(planets,f,id).priority;
  return x==='hold_and_report'?0:x==='natives_need_data'?1:x==='move_checked_drafts'?2:3};
 order.sort(function(a,c){return need(a)-need(c)||a.localeCompare(c)});
 if(brainId==='granite')order=order.slice(8).concat(order.slice(0,8)).reverse();
 return [b.home].concat(order).map(function(pid,i){
  var s=brainStop(planets,f,b,pid);s.stop=i;s.brain=brainId;return s})}
/* Non-touring brains: one recorded job each, only if evidence exists. */
function brainJobs(planets,f){
 if(!f||!f.planetWork||!(f.warehouse||[]).length)return [];
 var drafts=f.warehouse.filter(function(w){return w.humanRehearsal==='not_done'}).length,
  hollow=((f.planetWork.hollow||{}).output||{}).shallowest||[],jobs=[];
 if(drafts)jobs.push({brain:'meridian',to:'proving',kind:'plan',
  reason:'plan the rehearsal queue: '+drafts+' checked drafts waiting on a human, 0 buyer-ready'});
 if(hollow.length)jobs.push({brain:'ember',to:'hollow',kind:'teach',
  reason:'teach drafting depth: shallowest recorded goods '+hollow[0].sku+' at '+hollow[0].chars+' chars'});
 return jobs}
function createBrainState(){return {version:1,run:null,startedAt:null,history:[],chatter:[],pipelineShifts:{},seen:{}}}
/* Current leg per brain. Separate fleet objects, one brain each, always. */
function brainFleets(planets,f,st,now){
 st=st||createBrainState();now=now||Date.now();
 if(!f||!f.planetWork||!(f.warehouse||[]).length)return [];
 if(st.run!==(f.runs||0)||!st.startedAt){st.run=f.runs||0;st.startedAt=now;
  st.history=st.history||[];st.chatter=st.chatter||[];st.pipelineShifts={};st.seen={}}
 var t=now-st.startedAt,jobs=brainJobs(planets,f),out=[];
 BRAINS.forEach(function(b,bi){
  var offset=bi*30000,lt=t-offset,from=b.home,to=b.home,phase,progress=0,stop=null,reason='',kind='visit',leg=0;
  if(lt<BRAIN_CFG.organizeMs){phase='organizing'}
  else if(b.tour){
   var tour=brainTour(planets,f,b.id),cycle=BRAIN_CFG.legMs+BRAIN_CFG.visitMs,
    k=Math.floor((lt-BRAIN_CFG.organizeMs)/cycle),within=(lt-BRAIN_CFG.organizeMs)%cycle;
   leg=Math.min(k,tour.length-2);
   if(k>=tour.length-1){phase='tour_complete_visiting';from=tour[tour.length-2].planet;
    to=tour[tour.length-1].planet;stop=tour[tour.length-1];progress=1;leg=tour.length-1}
   else{from=tour[leg].planet;to=tour[leg+1].planet;stop=tour[leg+1];
    if(within<BRAIN_CFG.legMs){phase='flying';progress=within/BRAIN_CFG.legMs}
    else{phase='visiting';progress=1}}
   kind='tour';reason=stop.recommendation;
  }else{
   var j=jobs.filter(function(x){return x.brain===b.id})[0];if(!j)return;
   to=j.to;kind=j.kind;reason=j.reason;stop=brainStop(planets,f,b,to);
   var ft=lt-BRAIN_CFG.organizeMs;
   if(ft<BRAIN_CFG.legMs+60000){phase='flying';progress=Math.max(0,ft/(BRAIN_CFG.legMs+60000))}
   else{phase='visiting';progress=1}
  }
  if(phase==='organizing'){var first=b.tour?brainTour(planets,f,b.id)[1]:
    brainStop(planets,f,b,(jobs.filter(function(x){return x.brain===b.id})[0]||{}).to||b.home);
   stop=first;to=first.planet;reason=first.recommendation||reason;kind=b.tour?'tour':kind}
  out.push({brain:b.id,brains:[b.id],name:b.name,size:b.size,color:b.color,home:b.home,
   people:b.people,from:from,to:to,phase:phase,progress:Math.min(1,Math.max(0,progress)),
   leg:leg,kind:kind,reason:reason,stop:stop,flagship:1,escortShips:b.escortShips,
   droneGuards:b.droneGuards,dronePool:'home drone station '+b.home+' ('+b.droneGuards+' of 120), custody guard only, never destruction',
   coordinators:b.coordinators,separateFleet:true,
   label:b.name+' '+b.size+', own separate fleet: flagship + '+b.escortShips+' escort ships + '+
    b.droneGuards+' drone guards. '+phase.replace(/_/g,' ')+' '+from+' to '+to+'. Job: '+reason+
    '. Transport '+b.coordinators.transport+', guards '+b.coordinators.guards+
    '. SEAL-1: '+((stop||{}).checker||{}).verdict+'. Visit is never rehearsal, rights, approval or a sale.'});
 });
 /* Record history/lore, organizing chatter and checker-gated shifts once. */
 out.forEach(function(x){
  var key=x.brain+'|'+x.leg+'|'+x.to+'|'+x.phase;
  if(st.seen[key])return;st.seen[key]=1;
  st.history.push({at:now,brain:x.name,phase:x.phase,from:x.from,to:x.to,leg:x.leg,
   job:x.reason,lore:BRAIN_CFG.lore,record:'recorded visit, run '+st.run+', separate fleet'});
  if(x.phase==='organizing'||x.phase==='flying'){
   var heart=(x.stop||{}).planetName||x.to;
   st.chatter.push(
    {who:x.coordinators.transport+' → '+x.name,line:'Route set '+x.from+' to '+x.to+', separate fleet, nobody else aboard.'},
    {who:x.coordinators.guards+' → drone guards',line:x.droneGuards+' drones guard custody. Carry and mend, never destroy.'},
    {who:x.coordinators.manifest+' → '+x.coordinators.transport,line:'Flagship + '+x.escortShips+' escorts manifested, sealed, proof owed.'},
    {who:heart+' Heart → '+x.name,line:'Natives and pipelines ready. Recorded evidence: '+((x.stop||{}).evidence||'')},
    {who:'SEAL-1 → '+x.name,line:((x.stop||{}).checker||{}).verdict+'. Gates stand.'});
  }
  if(/visiting/.test(x.phase)&&x.stop)
   st.pipelineShifts[x.to]={by:x.name,at:now,shift:x.stop.pipelineShift,
    recommendation:x.stop.recommendation,upgrade:x.stop.upgrade,checker:x.stop.checker};
 });
 st.history=st.history.slice(-160);st.chatter=st.chatter.slice(-120);
 return out}
function brainSpeech(fleets){return fleets.length?fleets.map(function(x){return x.label}).join(' '):
 'No recorded factory state, no big-brain fleet invented.'}


/* CIVILIZATION MAP + INDEX (Dec 15, 2026): real recorded counts for
   everything, drone locations spread out, traveling agents/workers
   including the new Group B workers, warehouse locations, layers/legend.
   Counts come from factory state + live core snapshot when in browser;
   brain drone guards are a SUBSET of home stations, never double counted. */
var CIV_LAYERS=['pipelines','ships','drones','brains','people','warehouses','hearts'];
function civilizationIndex(planets,f,st,jobs,bst,dst,core,now){
 f=f||{};core=core||{};now=now||Date.now();jobs=jobs||jobsFromFactory(f);
 var fleets=bst?brainFleets(planets,f,bst,now):[],census=droneCensus(jobs,core,planets),
  sh=st?ships(st,jobs,now):[],pl=planetPipelines(planets,f);
 var droneLocations=planets.map(function(p){
  var busy=dst?dronesBusy(dst,p.id):0,
   guards=fleets.filter(function(x){return x.home===p.id}).reduce(function(a,x){return a+x.droneGuards},0),
   escorts=jobs.filter(function(j){return j.planet===p.id}).reduce(function(a,j){return a+(j.droneEscorts||0)},0);
  return {planet:p.id,name:p.name,station:'drones:'+p.id,taskDrones:120,busy:busy,
   brainGuardsSubset:guards,free:120-busy-guards,nativeDrones:60,pipelineEscorts:escorts,
   spread:'station cluster NW, natives SW, escorts on ships, guards with brain fleets'}});
 droneLocations.push({planet:'command',name:'Headquarters reserve',massSoldiers:census.massSoldiers,
  stationGuards:census.stationGuards,note:'6,000 mass Soldiers + 48 pilot-station guards, mindless aggregates'});
 var factoryAgents={};
 Object.keys(f.planetWork||{}).forEach(function(p){((f.planetWork[p]||{}).workers||[])
  .forEach(function(w){factoryAgents[w]={name:w,planet:p,source:'factory planetWork'}})});
 (f.warehouse||[]).forEach(function(w){[w.maker,w.checker].forEach(function(a){
  if(a&&!factoryAgents[a])factoryAgents[a]={name:a,planet:w.planet,source:'warehouse record'}})});
 var newWorkers=(core.newWorkers||[]).map(function(w){return {name:w.name,planet:w.planet,
   seat:w.seat,mentor:w.mentor,group:'B_new',travel:'home seat; travels only on recorded plan/ticket'}});
 var coreAgents=(core.agents||[]).map(function(a){return {name:a.name,planet:a.planet,
   status:a.status,rank:a.rank||a.role}});
 var flights=(core.flights||[]).map(function(x){return {agent:(x.agent||{}).name||x.agent,
   from:x.from,to:x.to,progress:x.progress}});
 var travel=flights.concat(sh.filter(function(s){return s.state==='flying'}).map(function(s){
   return {agent:s.job.agent||s.job.maker,cargo:s.job.sku,from:s.job.from,to:s.job.to,
    progress:Math.round(s.progress*100)/100}}))
  .concat(fleets.map(function(x){return {agent:x.name,brain:true,from:x.from,to:x.to,
    phase:x.phase,progress:Math.round(x.progress*100)/100}}));
 var warehouses=[{id:'warehouse',name:'Orbital Warehouse',planet:'command',
    drafts:(f.warehouse||[]).length,buyerReady:0,sales:0},
   {id:'dock:proving',name:'Proving Ground Dock',planet:'proving',
    waiting:(f.warehouse||[]).filter(function(w){return w.humanRehearsal==='not_done'}).length,
    note:'checked drafts waiting on human rehearsal'}]
  .concat(planets.map(function(p){return {id:'shelf:'+p.id,name:p.name+' intake shelf',planet:p.id,
    nativeFiled:((f.locals||{})[p.id]||{}).filed||0,
    draftsFromPlanet:(f.warehouse||[]).filter(function(w){return w.planet===p.id}).length}}));
 return {run:f.runs||0,layers:CIV_LAYERS,
  legend:{planets:'colored world',station:'blue ring',dock:'green bar',port:'orange triangle',
   droneStation:'purple 🤖120 NW',nativeDrones:'green dots SW',heart:'♥ Planet Heart',
   ship:'cyan flying / green docked',brainFleet:'glowing flagship + V escorts + drone ring',
   people:'white/gold dots at planets',warehouse:'gold WAREHOUSE + shelves'},
  counts:{planets:planets.length,stations:17,docks:17,ports:17,droneStations:17,planetHearts:17,
   nodes:nodes(planets).length,lanes:lanes(planets).length,pipelines:pl.length,
   pipelinesWorking:pl.filter(function(x){return x.status==='working'}).length,
   pipelinesBlocked:pl.filter(function(x){return /blocked/.test(x.status)}).length,
   ships:sh.length,shipsFlying:sh.filter(function(s){return s.state==='flying'}).length,
   shipsDocked:sh.filter(function(s){return s.state==='docked'}).length,
   drones:census.total,taskDrones:census.droneStations,nativeDrones:census.nativeDrones,
   massSoldiers:census.massSoldiers,brainFleets:fleets.length,
   brainEscortShips:fleets.reduce(function(a,x){return a+x.escortShips},0),
   brainDroneGuards:fleets.reduce(function(a,x){return a+x.droneGuards},0),
   factoryAgents:Object.keys(factoryAgents).length,coreAgents:coreAgents.length,
   newWorkers:newWorkers.length,nativesFiledTopics:Object.keys(f.locals||{})
     .reduce(function(a,k){return a+((f.locals[k]||{}).filed||0)},0),
   warehouseDrafts:(f.warehouse||[]).length,warehouses:warehouses.length,
   chatter:((bst||{}).chatter||[]).length,history:((bst||{}).history||[]).length,
   droneTasks:((dst||{}).tasks||[]).length,traveling:travel.length,buyerReady:0,sales:0},
  droneLocations:droneLocations,warehouses:warehouses,
  people:{factory:Object.keys(factoryAgents).map(function(k){return factoryAgents[k]}),
   core:coreAgents,newWorkers:newWorkers},travel:travel,fleets:fleets,
  hearts:heartFeed(planets,f,dst),trailWeather:(function(){var w=trailWeather(planets,f,{core:core});return {counts:w.counts,speech:w.speech,announcement:w.announcement.line,math:w.math.speech}})(),
  limit:'Recorded counts only; core/new-worker counts live in browser, factory counts from state.json. No fake proof, 0 sales.'}}

/* BRAIN COUNCIL, ARCHITECT SHELL, ORBITAL TREASURY (Dec 15, 2026)
   - The civilization index is a shared recorded packet: every big brain
     carries the same hash-bound index digest and uses it for tours,
     pipeline shifts and council topics. No index, no invented picture.
   - PRIVATE BRAIN CHANNEL: big brains only, closed to ordinary agents,
     FULLY VISIBLE TO THE OWNER. Deterministic council packets from
     recorded state (not claimed LLM conversation; runtime LLM seats stay
     advisory). When two brains deadlock or loop, a THIRD uninvolved brain
     breaks it with a recorded formula, SEAL-1 gates the result.
   - ATLAS can command big brains SOMETIMES: bounded allowlist, cooldown,
     never spend/publish/price/sell/destroy, never the Architect Shell.
   - SUPREME GRAND ARCHITECT SHELL (the existing one Super Seed Shell,
     SEEDKEEPER host): unaffected by freeze, deadlock, loops, economy or
     brain orders inside the simulation; unlimited repeatable simulation
     Orbitals through the core audited issuance (finite recorded number
     each time). Simulation command only: it never fakes rehearsal,
     rights, tests, sales, real money or external action.
   - FAT ORBITAL TREASURY: one big simulation account keeps the economy
     going (planet budgets, fleets, drones, pipelines), floor top-up by
     labeled Architect simulation issuance. Orbitals are NEVER dollars,
     issuance is never revenue, and there are no fake sales: sales 0. */
var COUNCIL={channel:'Private Brain Channel — big brains only, owner sees everything',
 lore:'Founded Dec 15, 2026: the big brains were given the civilization index and a private channel, with a third brain to break any deadlock, ATLAS allowed bounded orders, a fat Orbital treasury under the economy, and the Supreme Grand Architect Shell above every freeze, loop and ledger.',
 deadlockFormula:'deadlock if rounds>=3 AND evidenceDelta=0 AND positions incompatible; third brain scores each option evidence*3 + gates*4 + reversibility*2 - orbitalCost/1000; highest safe score wins, tie goes to the more reversible option; SEAL-1 must accept; loop closed + 60m cooldown on that issue',
 atlasOrders:['report','prioritize_planet','tour_pause','tour_resume','audit_visit','reroute_advisory'],
 atlasCooldownMs:3600000};
var TREASURY={runwayTargetDays:15,runwayBand:[10,20],lowDays:3,runsPerDay:24,
 planetBudget:10000,fleetBudget:25000,currency:'simulation Orbitals ◉, never dollars',
 note:'Sized from recorded daily burn, not a magic number: allocations + 15 days of operations. No silent auto-minting; owner or Ace injects, recorded.'};
function opsPerRun(planets,f){var jobs=jobsFromFactory(f||{});
 return jobs.reduce(function(a,j){return a+(j.tradeOrbitals||0)},0)+planets.length*120+BRAINS.length*500}
function treasuryView(t){if(!t)return null;
 var days=t.dailyBurn?Math.round(t.balance/t.dailyBurn*10)/10:null;
 return {balance:t.balance,dailyBurn:t.dailyBurn,opsPerRun:t.opsPerRun,runsPerDay:TREASURY.runsPerDay,
  runwayDays:days,band:TREASURY.runwayBand,low:days!=null&&days<TREASURY.lowDays,
  currency:t.currency,sales:0,
  speech:'Orbital Treasury '+t.balance.toLocaleString()+' simulation Orbitals. Daily burn '+
   t.dailyBurn.toLocaleString()+' a day ('+t.opsPerRun.toLocaleString()+' per hourly run: pipelines, drone upkeep, brain fleets). '+
   'Runway about '+days+' days, ten to twenty day band.'+(days<TREASURY.lowDays?' LOW: owner or Ace should inject more resources.':'')+
   ' Orbitals never dollars, zero sales.'}}
function injectResources(st,o,now){
 o=o||{};now=now||Date.now();
 if(!st.treasury)return {ok:false,refused:true,why:'Treasury not opened yet.'};
 var by=String(o.by||'');
 if(!/^(owner|ace)$/i.test(by))
  return {ok:false,refused:true,why:'Only the owner or Ace can inject resources. Brains, ATLAS and agents may request, never mint.'};
 var amt=Math.max(0,Math.round(o.orbitals||0)),kind=o.kind||(amt?'orbitals':'resources');
 if(!amt&&!o.what)return {ok:false,refused:true,why:'Injection needs Orbitals or a named resource (data, files, process).'};
 st.treasury.balance+=amt;st.treasury.issuance+=amt;
 var rec={at:now,kind:'injection_'+kind,by:/ace/i.test(by)?'Ace':'owner',orbitals:amt,
  what:String(o.what||'simulation Orbitals').slice(0,160),
  why:String(o.why||'keep the economy going').slice(0,160)+
   ' — recorded injection, simulation Orbitals only, not dollars, revenue or a sale',
  balanceAfter:st.treasury.balance,runwayDays:treasuryView(st.treasury).runwayDays};
 st.treasury.transactions.push(rec);
 st.feed.push('◉ '+rec.by+' injected '+(amt?amt.toLocaleString()+' Orbitals':'resources')+
  ' ('+rec.what+'). Runway about '+rec.runwayDays+' days. Recorded.');
 return {ok:true,injection:rec,view:treasuryView(st.treasury)}}
function brainKnowledge(planets,f,civ){
 f=f||{};var pl=planetPipelines(planets,f),
  counts=(civ||{}).counts||{planets:planets.length,pipelines:pl.length,
   warehouseDrafts:(f.warehouse||[]).length,sales:0,buyerReady:0},
  blocked=pl.filter(function(x){return /blocked/.test(x.status)}).map(function(x){return x.id}),
  digest=seal(JSON.stringify([f.runs||0,counts,blocked,
   (f.warehouse||[]).map(function(w){return w.sku})]));
 return BRAINS.map(function(b){return {brain:b.id,name:b.name,indexRun:f.runs||0,
  indexDigest:digest,knows:{counts:counts,blockedPipelines:blocked,
   warehouseDrafts:(f.warehouse||[]).length,buyerReady:0,sales:0,
   planets:planets.map(function(p){return p.id}),
   hearts:planets.length,droneStations:planets.length},
  uses:b.tour?'tour order by recorded need, stop recommendation, upgrade and pipeline shift from this index':
   b.id==='meridian'?'rehearsal queue and council topics from this index':
   'teaching target (shallowest recorded goods) from this index',
  limit:'Same recorded index for all four brains; a brain may not invent counts the index does not carry.'}})}
function createCouncilState(){return {version:1,seq:0,run:null,messages:[],deadlocks:[],
 atlasOrders:[],feed:[],lore:[],treasury:null,seen:{}}}
function ensureTreasury(st,planets,f,now){
 f=f||{};var ops=opsPerRun(planets,f),daily=ops*TREASURY.runsPerDay;
 if(!st.treasury){var alloc=planets.length*TREASURY.planetBudget+BRAINS.length*TREASURY.fleetBudget,
   opening=alloc+daily*TREASURY.runwayTargetDays;
  st.treasury={account:'Orbital Treasury (fat account)',balance:opening,opening:opening,
   currency:TREASURY.currency,opsPerRun:ops,dailyBurn:daily,planetBudgets:{},fleetBudgets:{},
   transactions:[{at:now||null,kind:'opening',orbitals:opening,by:'owner',
    why:'Architect simulation endowment Dec 15, 2026, sized allocations + 15 days at recorded daily burn '+daily.toLocaleString()+' — simulation Orbitals only, not dollars, revenue or a sale'}],
   issuance:opening,sales:0,buyerReady:0,runsCharged:{}};
  planets.forEach(function(p){st.treasury.planetBudgets[p.id]=TREASURY.planetBudget;
   st.treasury.balance-=TREASURY.planetBudget});
  BRAINS.forEach(function(b){st.treasury.fleetBudgets[b.id]=TREASURY.fleetBudget;
   st.treasury.balance-=TREASURY.fleetBudget});
  st.treasury.transactions.push({at:now||null,kind:'allocation',orbitals:-alloc,
   why:planets.length+' planet budgets + 4 brain-fleet budgets, economy kept going'});
  st.feed.push(treasuryView(st.treasury).speech);st.lore.push(COUNCIL.lore)}
 var t=st.treasury;t.opsPerRun=ops;t.dailyBurn=daily;var run=f.runs||0;
 if(run&&!t.runsCharged[run]){t.runsCharged[run]=1;t.balance-=ops;
  t.transactions.push({at:now||null,kind:'operations_run_'+run,orbitals:-ops,
   why:jobsFromFactory(f).length+' recorded pipeline jobs + drone upkeep + 4 brain fleets; daily burn '+
    daily.toLocaleString()+', no sale income claimed, sales 0'});
  if(treasuryView(t).low)st.feed.push('◉ LOW TREASURY: about '+treasuryView(t).runwayDays+
   ' days left at '+daily.toLocaleString()+' a day. Owner or Ace can inject more resources, recorded. No silent minting.')}
 t.transactions=t.transactions.slice(-120);t.view=treasuryView(t);return t}
function architectShell(core){
 core=core||{};
 return {id:'super-seed',name:'Supreme Grand Architect Shell',host:'SEEDKEEPER',
  planet:core.planet||'command',station:core.station||'Super Seed Dock, Command HQ',
  occupant:core.occupant||null,orbitals:'unlimited repeatable simulation Orbitals (finite audited issuance each use, core Super Seed panel)',
  unaffectedBy:['Iceman freeze','brain deadlock','loops','economy and treasury balance','ATLAS orders','brain council','pipeline shifts'],
  powers:'start anywhere, fast transit, one-touch upgrades, half the recorded fleet, create fleets (existing core, audited, Seed-and-Delta)',
  limit:'Simulation command only. Unaffected inside OC never fakes human rehearsal, rights, tests, buyer-ready, sales, real money or external action.'}}
function shellEffect(effect){return {shell:'Supreme Grand Architect Shell',effect:effect,
 applied:false,unaffected:true,why:'The Architect Shell stands above freeze, deadlock, loops and the economy inside the simulation.'}}
/* Third-brain deadlock breaker, recorded formula (COUNCIL.deadlockFormula). */
function resolveDeadlock(st,issue,now){
 issue=issue||{};var sides=issue.brains||[];
 if(sides.length!==2)return {ok:false,why:'deadlock needs exactly two brains'};
 if(!((issue.rounds||0)>=3&&(issue.evidenceDelta||0)===0&&issue.incompatible))
  return {ok:false,deadlock:false,why:'not a deadlock yet: '+COUNCIL.deadlockFormula};
 var third=BRAINS.filter(function(b){return sides.indexOf(b.id)<0})[0];
 var scored=(issue.options||[]).map(function(o){return {option:o,
   score:(o.evidence||0)*3+(o.gates||0)*4+(o.reversibility||0)*2-(o.orbitalCost||0)/1000}})
  .sort(function(a,b){return b.score-a.score||(b.option.reversibility||0)-(a.option.reversibility||0)});
 var win=scored[0];if(!win)return {ok:false,why:'no options recorded'};
 var unsafe=/sell|publish|spend real|destroy|price|buyer-ready/i.test(win.option.move||'');
 var rec={id:'DEADLOCK-'+(++st.seq),at:now||null,issue:issue.issue,brains:sides,
  rounds:issue.rounds,evidenceDelta:0,formula:COUNCIL.deadlockFormula,
  thirdBrain:third.name,scores:scored.map(function(s){return {move:s.option.move,score:Math.round(s.score*100)/100}}),
  decision:unsafe?'HOLD: winning move unsafe, nothing moves':win.option.move,
  loop:'closed, 60m cooldown on this issue',checker:{by:'SEAL-1',
   verdict:unsafe?'REJECT unsafe':'ACCEPT advisory simulation move',
   gates:'no spend, publish, price, rights, buyer-ready or sale'},
  shell:shellEffect('deadlock')};
 st.deadlocks.push(rec);
 st.messages.push({at:now||null,who:third.name+' → private channel',private:true,ownerVisible:true,
  line:'Deadlock broken on "'+issue.issue+'" by formula. '+rec.decision+'. SEAL-1: '+rec.checker.verdict+'.'});
 st.feed.push('🧠 '+third.name+' broke a brain deadlock: '+issue.issue+'. Loop closed.');
 return {ok:true,deadlock:true,record:rec}}
function atlasOrder(st,o,now){
 o=o||{};now=now||Date.now();
 function no(why){return {ok:false,refused:true,why:why}}
 if(o.brain==='super-seed'||/architect shell/i.test(o.brain||''))
  return no('ATLAS never commands the Supreme Grand Architect Shell.');
 var b=brainById(o.brain);if(!b)return no('Unknown big brain.');
 if(COUNCIL.atlasOrders.indexOf(o.order)<0)
  return no('ATLAS bounded allowlist only: '+COUNCIL.atlasOrders.join(', ')+'. Never spend, publish, price, sell or destroy.');
 var last=(st.atlasOrders||[]).filter(function(x){return x.brain===o.brain}).pop();
 if(last&&now-last.at<COUNCIL.atlasCooldownMs)
  return no('ATLAS commands big brains sometimes, not constantly: cooldown for '+b.name+'.');
 var rec={id:'ATLAS-ORDER-'+(++st.seq),at:now,from:'ATLAS, Commander',brain:o.brain,
  name:b.name,order:o.order,planet:o.planet||null,why:String(o.why||'recorded command').slice(0,160),
  ack:b.name+' acknowledges; advisory simulation order, SEAL-1 gates stand',
  limit:'Bounded command only; no spend, publish, price, rights, buyer-ready, sale or destruction.'};
 st.atlasOrders.push(rec);
 st.messages.push({at:now,who:'ATLAS → '+b.name,private:true,ownerVisible:true,
  line:'Order: '+o.order.replace(/_/g,' ')+(o.planet?' at '+o.planet:'')+'. '+rec.why});
 st.feed.push('⭐ ATLAS ordered '+b.name+': '+o.order.replace(/_/g,' ')+'.');
 return {ok:true,order:rec}}
/* Council session from recorded state, once per factory run. */
function brainCouncil(planets,f,st,civ,now,core){
 st=st||createCouncilState();now=now||Date.now();f=f||{};
 var treasury=ensureTreasury(st,planets,f,now);
 if(!f.planetWork||!(f.warehouse||[]).length)
  return {st:st,messages:[],treasury:treasury,note:'No recorded factory state; no brain talk invented.'};
 if(st.run===(f.runs||0))return {st:st,messages:st.messages,treasury:treasury,
  knowledge:brainKnowledge(planets,f,civ),shell:architectShell()};
 st.run=f.runs||0;
 var know=brainKnowledge(planets,f,civ),k=know[0],
  drafts=f.warehouse.filter(function(w){return w.humanRehearsal==='not_done'}).length,
  empty=planets.filter(function(p){return !((f.locals||{})[p.id]||{}).filed}),
  hollow=((f.planetWork.hollow||{}).output||{}).shallowest||[];
 function say(who,line){st.messages.push({at:now,who:who,private:true,ownerVisible:true,
  indexDigest:k.indexDigest,line:line})}
 say('Meridian Table → private channel','Index '+k.indexDigest+', run '+st.run+': '+
  f.warehouse.length+' warehouse drafts, '+drafts+' waiting on a human, 0 buyer-ready, 0 sales. Rehearsal queue is the bottleneck.');
 say('Tova Meridian → private channel',empty.length+' planets have no recorded data filed ('+
  empty.slice(0,5).map(function(p){return p.id}).join(', ')+'…). My tour puts Native Data first there; Ace must bring real data.');
 say('Granite Seat → private channel','R&D disagrees on order: experiments first, data will follow. '+
  ((f.rndExperiments||[]).length)+' recorded experiments in the index.');
 if(hollow.length)say('Ember Coda → private channel','Shallowest goods '+hollow[0].sku+' at '+
  hollow[0].chars+' chars. I teach depth before anybody calls a draft finished.');
 say('Meridian Table → private channel','Treasury ◉'+treasury.balance.toLocaleString()+
  ' simulation Orbitals, planet and fleet budgets funded. Orbitals never dollars.');
 /* The recorded Tova/Granite order disagreement, 3 rounds, no new evidence:
    a third brain breaks it by formula instead of looping. */
 resolveDeadlock(st,{brains:['tova','granite'],rounds:3,evidenceDelta:0,incompatible:true,
  issue:'empty-shelf planets: data first or experiments first',
  options:[
   {move:'Native Data Pipeline priority 1 on empty planets, experiments continue at R&D',
    evidence:5,gates:5,reversibility:5,orbitalCost:1200},
   {move:'experiments first everywhere, data later',evidence:2,gates:3,reversibility:3,orbitalCost:800}]},now);
 atlasOrder(st,{brain:'tova',order:'prioritize_planet',planet:(empty[0]||{}).id||'command',
  why:'index shows empty shelves; tour there first, bounded'},now);
 economyTrade(planets,f,st,core||{},now);
 st.feed.push('🔐 Private brain channel, run '+st.run+': index shared, deadlock broken, owner sees all.');
 st.messages=st.messages.slice(-160);st.feed=st.feed.slice(-80);
 return {st:st,messages:st.messages,knowledge:know,treasury:treasury,shell:architectShell(),
  channel:COUNCIL.channel,lore:COUNCIL.lore}}
function councilSpeech(r){var t=r.treasury||{};
 return 'Private brain channel, owner sees everything. '+(r.messages||[]).slice(-6)
  .map(function(m){return m.who+': '+m.line}).join(' ')+
  ' '+(t.view?t.view.speech:'')+' '+
  'Supreme Grand Architect Shell unaffected by freeze, deadlock and economy, unlimited simulation Orbitals.'}


/* TRADE + TREATIES, LEARNING TO STABILIZE (Dec 15, 2026)
   Big brains trade and make treaties with Planet Hearts (the natives'
   little brains), merchants/scavengers from the live core, and planet to
   planet. Every offer recorded: offer, accept or refuse with reason,
   Orbitals moved INSIDE existing budgets (no minting, no sale, Orbitals
   never dollars), SEAL-1 gates. Learning: trust per party moves only from
   recorded outcomes, refusals become lessons, next terms adjust. Trade
   cost is capped against daily burn so trade stabilizes, never drains.
   Physical planets refuse goods treaties; Dropworld stays sealed;
   uninspected scavenger finds and destruction refused always. */
var TRADE={capDailyBurnPct:5,lore:'Founded Dec 15, 2026: brains, Hearts, merchants, scavengers and planets began trading and making treaties to stabilize the economy, learning only from recorded accepts and refusals.'};
function economyTrade(planets,f,st,core,now){
 f=f||{};core=core||{};now=now||Date.now();
 st.trades=st.trades||[];st.treaties=st.treaties||[];st.economyLearning=st.economyLearning||{trust:{},lessons:[]};
 var treasury=ensureTreasury(st,planets,f,now);
 if(!f.planetWork||st.tradeRun===(f.runs||0))
  return {trades:st.trades,treaties:st.treaties,learning:st.economyLearning,view:treasuryView(treasury)};
 st.tradeRun=f.runs||0;
 var cap=Math.floor(treasury.dailyBurn*TRADE.capDailyBurnPct/100),spent=0,L=st.economyLearning;
 function trust(k,d){L.trust[k]=Math.max(0,Math.min(10,(L.trust[k]==null?5:L.trust[k])+d));return L.trust[k]}
 function offer(o){
  o.id='OFFER-'+(++st.seq);o.at=now;o.run=st.tradeRun;o.currency='simulation Orbitals, never dollars';
  if(o.accepted&&spent+(o.orbitals||0)>cap){o.accepted=false;o.reason='refused: trade cap '+TRADE.capDailyBurnPct+'% of daily burn, stabilize not drain'}
  if(o.accepted){spent+=o.orbitals||0;
   /* transfer inside budgets only, total conserved */
   if(o.fromBudget&&o.toBudget){
    var a=o.fromBudget.split(':'),b=o.toBudget.split(':'),
     A=a[0]==='planet'?treasury.planetBudgets:treasury.fleetBudgets,
     B=b[0]==='planet'?treasury.planetBudgets:treasury.fleetBudgets;
    if(A[a[1]]!=null&&B[b[1]]!=null&&A[a[1]]>=(o.orbitals||0)){A[a[1]]-=o.orbitals||0;B[b[1]]+=o.orbitals||0;o.moved=true}
    else{o.accepted=false;o.reason='refused: budget cannot cover it, no Orbitals invented'}}}
  o.checker={by:'SEAL-1',verdict:o.accepted?'ACCEPT simulation trade':'recorded refusal',
   gates:'no minting, sale, publish, price, rights or destruction'};
  o.trustAfter=trust(o.to,o.accepted?1:-0.5);
  if(!o.accepted)L.lessons.push({run:st.tradeRun,party:o.to,lesson:o.reason,
   nextTerms:'do not re-offer same terms; adjust from this recorded refusal'});
  (o.treaty?st.treaties:st.trades).push(o);
  st.messages.push({at:now,who:o.from+' → '+o.to,private:true,ownerVisible:true,
   line:(o.treaty?'Treaty':'Trade')+' offer: '+o.what+' for ◉'+(o.orbitals||0)+'. '+
    (o.accepted?'ACCEPTED':'REFUSED — '+o.reason)+'.'});
  return o}
 var empty=planets.filter(function(p){return !((f.locals||{})[p.id]||{}).filed&&p.id!=='dropworld'});
 var filed=Object.keys(f.locals||{});
 /* big brains <-> Planet Hearts */
 if(empty.length)offer({treaty:true,from:'Tova Meridian',to:empty[0].name+' Heart',planet:empty[0].id,
  what:'data-first treaty: natives ready intake, Ace brings real data, nothing invented',
  orbitals:500,fromBudget:'fleet:tova',toBudget:'planet:'+empty[0].id,accepted:true,reason:'Heart priority natives_need_data'});
 offer({treaty:true,from:'Granite Seat',to:'Assay Heart',planet:'assay',
  what:'provenance and experiment audit treaty, recorded hashes shared',orbitals:400,
  fromBudget:'fleet:granite',toBudget:'planet:assay',accepted:!!(f.locals||{}).assay,
  reason:(f.locals||{}).assay?'assay filed recorded topics':'no recorded assay data'});
 offer({treaty:true,from:'Ember Coda',to:'Hollow Heart',planet:'hollow',
  what:'teaching treaty: drafting depth for shallowest goods',orbitals:300,
  fromBudget:'fleet:ember',toBudget:'planet:hollow',accepted:true,reason:'recorded shallow goods need teaching'});
 offer({treaty:true,from:'Meridian Table',to:'Proving Ground Heart',planet:'proving',
  what:'rehearsal-queue treaty: custody and human gate, no fake rehearsal',orbitals:600,
  fromBudget:'fleet:meridian',toBudget:'planet:proving',accepted:true,reason:'21 drafts waiting on a human'});
 ['patternry','printforge'].forEach(function(pid){
  var w=(f.planetWork||{})[pid]||{};
  if(/blocked|physical/.test(w.status||''))
   offer({treaty:true,from:'Tova Meridian',to:pid+' Heart',planet:pid,
    what:'goods production treaty now',orbitals:500,accepted:false,
    reason:'physical planet blocked plainly: '+(w.blocked||w.status)+'; readiness only'})});
 offer({treaty:true,from:'Granite Seat',to:'Dropworld Heart',planet:'dropworld',
  what:'external data trade',orbitals:300,accepted:false,reason:'Dropworld sealed, no web scrapers, no external trade'});
 /* planet to planet, recorded topics only */
 [['command','rnd'],['assay','rnd'],['social','influencer'],['patternry','printforge']].forEach(function(pair){
  var a=(f.locals||{})[pair[0]];
  offer({from:pair[0]+' Heart',to:pair[1]+' Heart',planet:pair[1],
   what:a?('index pointers to '+a.filed+' native-filed topics ('+(a.topics||[]).slice(0,2).join(', ')+'), provenance kept'):'topics',
   orbitals:150,fromBudget:'planet:'+pair[1],toBudget:'planet:'+pair[0],
   accepted:!!a,reason:a?'recorded topics exist':'nothing filed to trade'})});
 /* merchants / scavengers from live core only */
 (core.scrapers||[]).slice(0,6).forEach(function(s){
  if(s.cls==='merchant')offer({from:'Meridian Table',to:s.name+' (merchant)',planet:s.planet,
   what:'carry sealed information packages between planets, manifested',orbitals:200,
   fromBudget:'fleet:meridian',toBudget:'planet:'+(s.planet||'command'),accepted:true,
   reason:'neutral merchant, sealed custody'});
  else offer({from:'Granite Seat',to:s.name+' (scavenger)',planet:s.planet,
   what:'uninspected finds for Orbitals',orbitals:200,accepted:false,
   reason:'analysis first: uninspected finds never bought, no instant Orbitals'})});
 if(!(core.scrapers||[]).length)L.lessons.push({run:st.tradeRun,party:'merchants/scavengers',
  lesson:'none in recorded factory state; live core scrapers trade in browser, none invented',
  nextTerms:'trade only with recorded core merchants/scavengers'});
 var acc=st.trades.concat(st.treaties).filter(function(x){return x.run===st.tradeRun&&x.accepted}).length,
  ref=st.trades.concat(st.treaties).filter(function(x){return x.run===st.tradeRun&&!x.accepted}).length;
 st.economy={run:st.tradeRun,accepted:acc,refused:ref,tradeOrbitals:spent,cap:cap,
  dailyBurn:treasury.dailyBurn,runwayDays:treasuryView(treasury).runwayDays,
  stabilization:'trade capped at '+TRADE.capDailyBurnPct+'% of daily burn, Orbitals moved inside budgets to recorded need, no minting, refusals taught next terms',
  sales:0,lore:TRADE.lore};
 st.feed.push('🤝 Trade/treaties run '+st.tradeRun+': '+acc+' accepted, '+ref+' refused with lessons, ◉'+spent+
  ' moved inside budgets (cap ◉'+cap+'). Runway '+st.economy.runwayDays+' days, 0 sales.');
 if(st.lore.indexOf(TRADE.lore)<0)st.lore.push(TRADE.lore);
 st.trades=st.trades.slice(-160);st.treaties=st.treaties.slice(-160);
 return {trades:st.trades,treaties:st.treaties,learning:L,economy:st.economy,view:treasuryView(treasury)}}


/* TRAIL WEATHER — experimental emergence (Dec 15, 2026, owner order)
   Our recipe from one outside ingredient: stigmergy, coordination through
   traces left in a shared environment (see TRAIL-WEATHER.md for the dated
   SwarmWorld 2026 citation; ingredients, never a copy). In OC the traces
   are RECORDED WORK ONLY: checked drafts, native-filed topics, peer
   teach-backs, R&D experiments, Echo audit findings, blockers and freezes
   leave sweet or bitter scent on the 51 pipelines. Scent decays every
   factory run, so old success fades unless real work renews it. Natives,
   named agents and deployed TBs can sense it; the advice is ADVISORY only.
   Gates, audit and Iceman freezes are supreme: a blocked or frozen route
   is never recommended however sweet its trail, scent never performs
   rehearsal, rights, approval, pricing or a sale, and no learning is
   claimed beyond the recorded events themselves. Storm drills are
   deterministic what-if tests on a copy, never events that happened.
   Artifact traits inherit or mutate ONLY from recorded checked drafts, as
   a gated R&D proposal. A new specialty behavior is named in lore ONLY
   when its evidence threshold is met; below it, it stays an unnamed
   seedling. Everything here is derived from recorded state, so the same
   records always give the same weather. */
var TRAIL={decayPerRun:.82,unknownAgeFactor:.5,
 weights:{checkedDraft:3,nativeFiledTopic:.5,teachBack:2,experimentHeld:2,
  experimentFailed:-2,auditWarning:-.5,auditCritical:-3,blocked:-2,freeze:-4,
  failure:-2,teachBackFailed:-2},
 threshold:{events:3,runs:2,kinds:2},
 lore:'Founded Dec 15, 2026: Trail Weather began reading the scent recorded work leaves on the pipelines — sweet where checked work passed, bitter where it blocked or failed, fading every run unless real work renewed it. The natives, agents and Tiny Brains may sense it; the gates still decide.',
 limit:'Experimental and advisory. Scent is derived from recorded events only, never ambient motion. Blocked or frozen routes are never recommended. Storm drills are what-if tests, trait crosses are gated proposals, and there are 0 sales.'};
function trailCheckedDraft(w){
 return !!(w&&w.sku&&w.planet&&w.maker&&w.checker&&w.maker!==w.checker&&
  w.files&&Object.keys(w.files).length&&typeof w.score_capped==='number')}
function trailFrozen(f,pl){
 return (f.freezes||[]).filter(function(x){
  return x.scope==='factory'||(x.scope==='planet'&&x.target===pl.planet)||
   (x.scope==='lane'&&(x.target===pl.id||x.target===pl.kind))})}
function trailDeposits(planets,f){
 f=f||{};var out=[],unplaced=[],bySku={},ids={};
 planets.forEach(function(p){ids[p.id]=1});
 (f.warehouse||[]).forEach(function(w){if(w&&w.sku)bySku[w.sku]=w});
 function add(pipeline,kind,amount,run,evidence,author){
  if(!pipeline||!ids[pipeline.split('-')[0]])return;
  out.push({pipeline:pipeline,kind:kind,amount:amount,
   run:typeof run==='number'?run:null,evidence:evidence,author:author||'system:gates'})}
 (f.warehouse||[]).forEach(function(w){
  if(trailCheckedDraft(w))add(w.planet+'-goods','checkedDraft',TRAIL.weights.checkedDraft,w.run,
   w.sku+' checked by '+w.checker+', '+w.score_capped+' capped, draft',w.maker);
  else if(w&&w.sku)unplaced.push(w.sku+': not a fully recorded checked draft, no scent')});
 Object.keys(f.locals||{}).forEach(function(pid){var l=f.locals[pid]||{};
  if(l.filed)add(pid+'-data','nativeFiled',TRAIL.weights.nativeFiledTopic*l.filed,f.runs,
   l.filed+' native-filed topics recorded now: '+(l.topics||[]).slice(0,3).join(', '),'natives:'+pid)});
 (f.peerLessons||[]).forEach(function(x){var w=bySku[x.sku];
  if(!w){unplaced.push('peer lesson for unknown '+(x.sku||'sku')+', no scent placed');return}
  add(w.planet+'-learning',x.teachBackPassed?'teachBack':'teachBackFailed',
   x.teachBackPassed?TRAIL.weights.teachBack:TRAIL.weights.teachBackFailed,x.run,
   x.teacher+' taught '+x.student+' on '+x.sku+', teach-back '+(x.teachBackPassed?'passed':'failed'),x.teacher)});
 (f.rndExperiments||[]).forEach(function(x){
  var failed=/^failed/.test(x.result||'');
  add('rnd-learning',failed?'experimentFailed':'experimentHeld',
   failed?TRAIL.weights.experimentFailed:TRAIL.weights.experimentHeld,
   typeof x.run==='number'?x.run:null,x.id+' '+x.result+': '+x.hypothesis,'planet:rnd')});
 var audits=f.audits||[],last=audits[audits.length-1];
 if(last)(last.findings||[]).forEach(function(x){
  if(x.scope==='planet'&&ids[x.target])
   add(x.target+'-data',x.severity==='critical'?'auditCritical':'auditWarning',
    x.severity==='critical'?TRAIL.weights.auditCritical:TRAIL.weights.auditWarning,
    typeof last.runs==='number'?last.runs:f.runs,
    'Echo '+last.when+' audit '+x.severity+' '+x.code+': '+x.detail,'Ace Echo');
  else unplaced.push('Echo finding '+x.code+' on '+x.scope+' '+x.target+', no pipeline scent')});
 planetPipelines(planets,f).forEach(function(pl){
  if(/blocked/.test(pl.status))add(pl.id,'blocked',TRAIL.weights.blocked,f.runs,
   pl.name+' status '+pl.status.replace(/_/g,' '));
  trailFrozen(f,pl).forEach(function(x){add(pl.id,'freeze',TRAIL.weights.freeze,f.runs,
   'Iceman freeze '+x.scope+' '+x.target+': '+(x.reason||x.code||'recorded freeze'),'Iceman')})});
 (f.debriefs||[]).forEach(function(d){(d.failures||[]).forEach(function(x){
  var sku=typeof x==='string'?(x.match(/OCF-[A-Z0-9]+/)||[])[0]:x.sku,w=bySku[sku],
   pid=w?w.planet:(typeof x==='object'?x.planet:null);
  if(pid&&ids[pid])add(pid+'-goods','failure',TRAIL.weights.failure,d.run,
   'recorded failure run '+d.run+': '+(typeof x==='string'?x:(x.detail||x.code||sku)));
  else unplaced.push('recorded failure run '+d.run+' names no known planet, no scent placed')})});
 return {deposits:out,unplaced:unplaced}}
function trailStrength(deposit,currentRun){
 if(typeof deposit.run!=='number')return deposit.amount*TRAIL.unknownAgeFactor;
 var age=Math.max(0,(currentRun||0)-deposit.run);
 return deposit.amount*Math.pow(TRAIL.decayPerRun,age)}
function trailWeather(planets,f,ctx){
 f=f||{};ctx=ctx||{};var run=f.runs||0,src=trailDeposits(planets,f),
  pls=planetPipelines(planets,f),tbs=((ctx.tinyBrains||{}).brains)||[];
 function pname(pid){return (planets.filter(function(p){return p.id===pid})[0]||{}).name||pid}
 var trails=pls.map(function(pl){
  var ds=src.deposits.filter(function(d){return d.pipeline===pl.id}).map(function(d){
    return Object.assign({},d,{strength:Math.round(trailStrength(d,run)*1000)/1000})}),
   sweet=ds.filter(function(d){return d.strength>0}).reduce(function(a,d){return a+d.strength},0),
   bitter=ds.filter(function(d){return d.strength<0}).reduce(function(a,d){return a-d.strength},0),
   freezes=trailFrozen(f,pl),blocked=/blocked/.test(pl.status),net=sweet-bitter;
  sweet=Math.round(sweet*100)/100;bitter=Math.round(bitter*100)/100;net=Math.round(net*100)/100;
  var weather=freezes.length?'frozen':blocked?'storm shadow':
   !ds.length?'no trail':net>=3?'bright trail':net>0?'faint sweet':
   net<=-2?'bitter weather':bitter>sweet?'crosswind':'still air',
   sensors=[pname(pl.planet)+' natives'].concat(pl.workers||[])
    .concat(tbs.filter(function(b){return b.planet===pl.planet}).map(function(b){return b.id}));
  return {id:'trail:'+pl.id,pipeline:pl.id,planet:pl.planet,kind:pl.kind,
   name:pl.name+' trail',route:pl.route,status:pl.status,blocked:blocked,
   frozen:freezes.length>0,freezes:freezes,deposits:ds,sweet:sweet,bitter:bitter,
   net:net,weather:weather,sensors:sensors,eligible:!blocked&&!freezes.length,
   speech:pl.name+' trail: '+weather+', sweet '+sweet+', bitter '+bitter+', net '+net+
    ' after decay of '+TRAIL.decayPerRun+' per factory run. '+
    (ds.length?'Recorded scent: '+ds.slice(0,4).map(function(d){
      return d.evidence+' ('+(d.strength>0?'+':'')+d.strength+')'}).join('; ')+'.':
     'No recorded work has left scent here yet; none invented.')+
    ' Sensed by '+sensors.join(', ')+'. '+
    (freezes.length?'FROZEN by Iceman — scent cannot open it.':
     blocked?'BLOCKED — scent cannot recommend it past the blocker.':
     'Advisory only; checker, rehearsal, rights and owner gates still decide.')}});
 var eligible=trails.filter(function(t){return t.eligible})
   .sort(function(a,b){return b.net-a.net||a.pipeline.localeCompare(b.pipeline)}),
  behaviors=trailBehaviors(planets,f,trails),
  cross=trailTraitCross(planets,f,trails),
  drills=trailStormDrills(planets,f,trails),
  signatures=trailSignatures(planets,f,ctx),translators=trailTranslators(planets,f),
  stone=stoneTrails(planets,f,trails),explorers=trailExplorers(planets,f,signatures,trails),
  wom=wordOfMouth(planets,f,trails),math=trailMath(planets,f,trails,signatures,stone),
  announcement=trailAnnouncement(planets,f,signatures,ctx),
  energy=orbitalEnergy(planets,f,signatures,ctx.energyState),
  competition=healthyCompetition(planets,f,signatures),
  economy=economyKeepers(planets,f,ctx,{trails:trails,energy:energy,competition:competition});
 trails.forEach(function(x){var e=energy.byPlanet[x.planet]||{average:70,speed:.77};
  x.energy=e;x.speech+=' Planet energy average ◉'+e.average+', speed '+Math.round(e.speed*100)+' percent.'});
 return {run:run,trails:trails,deposits:src.deposits,unplaced:src.unplaced,
  strongest:eligible[0]||null,routeAdvice:eligible.slice(0,8),
  behaviors:behaviors,traitCross:cross,stormDrills:drills,signatures:signatures,
  translators:translators,stone:stone,explorers:explorers,wordOfMouth:wom,math:math,
  announcement:announcement,energy:energy,competition:competition,economy:economy,feed:announcement.feed,radio:announcement.radio,ledger:announcement.ledger,
  history:announcement.history.concat(src.deposits.map(function(d){return {run:d.run,pipeline:d.pipeline,
   kind:d.kind,amount:d.amount,evidence:d.evidence}})),
  lore:[TRAIL.lore].concat(behaviors.filter(function(b){return b.named})
   .map(function(b){return b.lore})),
  counts:{trails:trails.length,withScent:trails.filter(function(t){return t.deposits.length}).length,
   bright:trails.filter(function(t){return t.weather==='bright trail'}).length,
   storm:trails.filter(function(t){return t.weather==='storm shadow'||t.weather==='frozen'}).length,
   noTrail:trails.filter(function(t){return t.weather==='no trail'}).length,
   deposits:src.deposits.length,namedBehaviors:behaviors.filter(function(b){return b.named}).length,
   seedlings:behaviors.filter(function(b){return !b.named}).length,
   stoneBuilt:stone.filter(function(s){return s.built}).length,signatures:signatures.length,
   translators:translators.filter(function(x){return x.named}).length,
   explorers:explorers.explorers.length,wordOfMouth:wom.length,sales:0},
  limit:TRAIL.limit,
  speech:'Trail Weather, run '+run+': '+trails.filter(function(t){return t.deposits.length}).length+
   ' of '+trails.length+' pipelines carry recorded scent, '+
   trails.filter(function(t){return t.weather==='bright trail'}).length+' bright, '+
   trails.filter(function(t){return t.weather==='storm shadow'||t.weather==='frozen'}).length+
   ' under storm or freeze. '+(eligible[0]?'Strongest eligible route: '+eligible[0].name+
   ', net '+eligible[0].net+'. ':'No eligible route. ')+TRAIL.limit}}
/* Who can smell what: natives of the planet, its recorded named agents,
   and a TB only when one is really deployed there. Advisory answer. */
function senseTrail(planets,f,ctx,who,pid){
 var w=trailWeather(planets,f,ctx),here=w.trails.filter(function(t){return t.planet===pid});
 if(!here.length)return {ok:false,why:'unknown planet; no trail invented'};
 var sensors=here[0].sensors;
 if(sensors.indexOf(who)<0&&!/natives$/.test(who||''))
  return {ok:false,why:who+' is not a recorded sensor on '+pid+
   ' (natives, its named agents, or a deployed TB only). No sensing invented.',sensors:sensors};
 var open=here.filter(function(t){return t.eligible})
  .sort(function(a,b){return b.net-a.net||a.pipeline.localeCompare(b.pipeline)});
 return {ok:true,who:who,planet:pid,trails:here,advice:open[0]||null,
  speech:who+' senses '+here.map(function(t){return t.kind+' '+t.weather+' net '+t.net}).join(', ')+
   '. '+(open[0]?'Advisory: '+open[0].pipeline+' carries the strongest eligible scent.':
    'No eligible route here; blockers and freezes stand.')+' Gates decide.'}}
/* Emergent specialty behaviors: named in lore ONLY at threshold —
   at least 3 recorded events, across 2 runs, of 2 evidence kinds. */
function trailBehaviors(planets,f,trails){
 f=f||{};var out=[],bySku={};
 (f.warehouse||[]).forEach(function(w){bySku[w.sku]=w});
 function judge(b){
  var runs={},kinds={};
  b.events.forEach(function(e){if(typeof e.run==='number')runs[e.run]=1;kinds[e.kind]=1});
  b.runs=Object.keys(runs).length;b.kinds=Object.keys(kinds).length;
  b.named=b.events.length>=TRAIL.threshold.events&&b.runs>=TRAIL.threshold.runs&&
   b.kinds>=TRAIL.threshold.kinds&&!b.frozen;
  if(!b.named)b.name=null;
  b.speech=(b.named?'Named behavior: '+b.name+'. ':'Unnamed seedling ('+b.pattern+'), below threshold. ')+
   b.events.length+' recorded events, '+b.runs+' runs, '+b.kinds+' evidence kinds; threshold is '+
   TRAIL.threshold.events+' events, '+TRAIL.threshold.runs+' runs, '+TRAIL.threshold.kinds+
   ' kinds. Evidence: '+b.events.slice(0,4).map(function(e){return e.evidence}).join('; ')+
   '. A pattern in records, not a claim of a new mind or a sale.';
  if(b.named)b.lore='Trail Weather named "'+b.name+'" Dec 15, 2026, only after '+b.events.length+
   ' recorded events across '+b.runs+' runs met the threshold. No earlier past is claimed.';
  out.push(b)}
 planets.forEach(function(p){
  var drafts=(f.warehouse||[]).filter(function(w){return w.planet===p.id&&trailCheckedDraft(w)}),
   lessons=(f.peerLessons||[]).filter(function(x){return (bySku[x.sku]||{}).planet===p.id&&x.teachBackPassed}),
   frozen=(trails||[]).some(function(t){return t.planet===p.id&&t.frozen});
  if(drafts.length||lessons.length)judge({pattern:'teach-back loop',planet:p.id,frozen:frozen,
   name:p.name+' Teach-Back Loop',
   events:drafts.map(function(w){return {kind:'checkedDraft',run:w.run,evidence:w.sku+' checked draft run '+w.run}})
    .concat(lessons.map(function(x){return {kind:'teachBack',run:x.run,
     evidence:x.teacher+' to '+x.student+' teach-back passed run '+x.run}}))});
  var loc=(f.locals||{})[p.id]||{};
  if(loc.filed&&drafts.length)judge({pattern:'native intake current',planet:p.id,frozen:frozen,
   name:p.name+' Native Intake Current',
   events:[{kind:'nativeFiled',run:f.runs,evidence:loc.filed+' native-filed topics'}]
    .concat(drafts.map(function(w){return {kind:'checkedDraft',run:w.run,
     evidence:w.sku+' checked draft run '+w.run}}))})});
 var checkers={};
 (f.warehouse||[]).filter(trailCheckedDraft).forEach(function(w){
  (checkers[w.checker]=checkers[w.checker]||[]).push(w)});
 Object.keys(checkers).sort().forEach(function(name){var ws=checkers[name],
   planetsSeen={};ws.forEach(function(w){planetsSeen[w.planet]=1});
  if(ws.length>=3&&Object.keys(planetsSeen).length>=3)
   judge({pattern:'checker crossroads',planet:null,who:name,frozen:false,
    name:name+' Checker Crossroads',
    events:ws.map(function(w){return {kind:'checked:'+w.planet,run:w.run,
     evidence:'checked '+w.sku+' from '+w.planet+' run '+w.run}})})});
 return out}
/* Trait inheritance/mutation: ONE gated proposal crossed from the two
   recorded checked drafts on the strongest eligible goods trails. */
function trailTraitCross(planets,f,trails){
 f=f||{};var net={};
 (trails||[]).forEach(function(t){net[t.pipeline]=t.eligible?t.net:-999});
 var drafts=(f.warehouse||[]).filter(trailCheckedDraft)
  .filter(function(w){return net[w.planet+'-goods']>-999})
  .sort(function(a,b){return net[b.planet+'-goods']-net[a.planet+'-goods']||
   (b.run||0)-(a.run||0)||a.sku.localeCompare(b.sku)});
 var a=drafts[0],b=drafts.filter(function(w){return a&&w.planet!==a.planet})[0];
 if(!a||!b)return {ok:false,why:'Fewer than two recorded checked drafts on eligible trails; no trait cross invented.'};
 function traits(w){return {sku:w.sku,design:w.design,planet:w.planet,maker:w.maker,
  checker:w.checker,scoreCapped:w.score_capped,formats:Object.keys(w.files).sort(),
  audience:String(w.combo||'').split('|')[1]||'recorded audience only',run:w.run}}
 var A=traits(a),B=traits(b),
  mutation='one bounded mutation: carry '+A.design+' structure into '+B.planet+
   ' domain words, keep every gate, change nothing else';
 return {ok:true,id:'TRAIL-X-'+seal(A.sku+'|'+B.sku),parents:[A,B],
  inherited:{structure:A.design+' from '+A.sku,domain:B.design+' / '+B.planet+' from '+B.sku,
   formats:A.formats.filter(function(x){return B.formats.indexOf(x)>=0}),
   gates:['maker != checker','hashes match','79 capped until human rehearsal',
    'rights UNKNOWN until checked','owner approval before price or sale']},
  mutation:mutation,state:'proposal_only',buyerReady:false,sales:0,
  speech:'Trait cross proposal from recorded checked drafts '+A.sku+' and '+B.sku+
   ': inherit '+A.design+' structure and '+B.planet+' domain, '+mutation+
   '. Proposal only for R&D spec and independent checker; nothing built, priced or sold.'}}
/* Storm drills: deterministic what-ifs on a copy of the weather. They test
   whether eligible routes remain; they never change recorded state. */
function trailStormDrills(planets,f,trails){
 trails=trails||[];
 function drill(id,name,cut,why){
  var before=trails.filter(function(t){return t.eligible}),
   after=before.filter(function(t){return !cut(t)}),
   planetsLeft={};after.forEach(function(t){planetsLeft[t.planet]=1});
  return {id:id,name:name,whatIf:why,eligibleBefore:before.length,
   eligibleAfter:after.length,planetsWithRoute:Object.keys(planetsLeft).length,
   resilience:before.length?Math.round(after.length/before.length*100):0,
   changedRecordedState:false,
   speech:name+' drill: '+why+' Eligible routes '+before.length+' to '+after.length+
    ', '+Object.keys(planetsLeft).length+' planets keep a route, resilience '+
    (before.length?Math.round(after.length/before.length*100):0)+
    ' percent. A what-if test only; no storm happened and no record changed.'}}
 var strongest=trails.filter(function(t){return t.eligible})
   .sort(function(a,b){return b.net-a.net||a.pipeline.localeCompare(b.pipeline)})[0];
 return [drill('data-drought','Data Drought',function(t){return t.kind==='data'},
   'every native data pipeline stops for one run.'),
  drill('brightest-lost','Brightest Trail Lost',
   function(t){return strongest&&t.pipeline===strongest.pipeline},
   'the strongest eligible trail ('+(strongest?strongest.pipeline:'none')+') is cut.'),
  drill('learning-silence','Learning Silence',function(t){return t.kind==='teaching'},
   'every learning and audit pipeline goes quiet.'),
  drill('goods-freeze','Goods Freeze',function(t){return t.kind==='cargo'},
   'Iceman freezes every goods lane; data and learning must carry the civilization.')]}


/* TWO TRAILS, SIGNATURES, WORD OF MOUTH, PURPOSE, TRAIL MATH
   (Dec 15, 2026, owner refinements; formulas and dated ingredients in
   TRAIL-WEATHER.md). 1 SCENT Trails: fast-fading work signals above.
   2 STONE Trails: slow niche construction — repeated recorded success
   across runs lays a permanent shortcut, station or tool later workers
   inherit; storms test scent, stone survives unless a critical audit or
   Iceman freeze closes it. Every species, worker, agent, native group,
   Planet Heart, TB and drone pool carries a unique trail signature.
   Reading: IDENTITY gets the full meaning, same SPECIES gets more detail,
   an OUTSIDER still notices the trail is there — basic direction,
   strength and age, not the full meaning. Safety scent (blocker, freeze,
   critical audit) is readable by everybody. Translators emerge only from
   recorded cross-planet checking/teaching. A minority of explorers ignore
   trails so the civilization cannot lock in. Word of mouth rolls related
   information planet to planet with trust decay and distortion risk;
   rumors never become facts. All math is deterministic, bounded and
   advisory under the gates. */
var TRAIL_PATTERNS=['dots','waves','chevrons','rings','dashes','spirals','triangles','crosshatch'];
var TRAIL_SENSES={
 'natives':{senses:'home soil, filed topics, bitter weather',strengths:'knows its own planet first',blind:'far planets arrive as word of mouth'},
 'planet-heart':{senses:'all three home pipelines at once',strengths:'one shared picture for natives and drones',blind:'cannot rule, sell or leave its planet'},
 'tiny-brain':{senses:'need, blockers, queues',strengths:'tidy deterministic tree plus skill adapter',blind:'not an LLM, no Spark, no invention'},
 'drone-pool':{senses:'orders, custody seals, frozen lanes',strengths:'hands that carry, scan and mend',blind:'mindless; meaning is not theirs'},
 'core-agent':{senses:'jobs, gates, old routes',strengths:'named life and recorded experience',blind:'outsider scent is basic only'},
 'new-worker':{senses:'lessons, mentors, fresh trails',strengths:'teach-back and new eyes',blind:'thin history until records grow'},
 'named-agent':{senses:'recorded work and home pipelines',strengths:'maker or checker evidence',blind:'outsider scent is basic only'},
 'system':{senses:'gates, audits, freezes',strengths:'safety truth for everybody',blind:'no taste, no invention, no sale'}};
function trailSignature(id,species,planet){
 var h=parseInt(seal(id+'|'+species),16),s=TRAIL_SENSES[species]||TRAIL_SENSES['named-agent'];
 return {id:id,species:species,planet:planet||null,
  color:'hsl('+(h%360)+' 85% 65%)',pattern:TRAIL_PATTERNS[h%TRAIL_PATTERNS.length],
  scentCode:'TW-'+seal(id+'|'+species).toUpperCase(),
  decayPerRun:Math.round((.76+(h%13)/100)*100)/100,
  senses:s.senses,strengths:s.strengths,blindSpots:s.blind,
  speech:id+' trail signature: '+species+', color hsl '+(h%360)+', '+
   TRAIL_PATTERNS[h%TRAIL_PATTERNS.length]+' pattern, scent code TW-'+
   seal(id+'|'+species).toUpperCase()+', own scent fades at '+
   Math.round((.76+(h%13)/100)*100)/100+' per run. Senses '+s.senses+
   '. Strength: '+s.strengths+'. Blind spot: '+s.blind+
   '. Assigned Dec 15, 2026; no earlier past claimed.'}}
function trailSignatures(planets,f,ctx){
 f=f||{};ctx=ctx||{};var core=ctx.core||{},out=[],seen={};
 function add(id,species,planet){if(!id||seen[id])return;seen[id]=1;
  out.push(trailSignature(id,species,planet))}
 planets.forEach(function(p){
  add('natives:'+p.id,'natives',p.id);add('heart:'+p.id,'planet-heart',p.id);
  add('drones:'+p.id,'drone-pool',p.id);add('native-drones:'+p.id,'drone-pool',p.id);
  add('planet:'+p.id,'system',p.id)});
 (core.agents||[]).forEach(function(a){add(a.name,'core-agent',a.planet)});
 (core.newWorkers||[]).forEach(function(a){add(a.name,'new-worker',a.seat||a.planet)});
 Object.keys(f.planetWork||{}).forEach(function(pid){
  ((f.planetWork[pid]||{}).workers||[]).forEach(function(n){add(n,'named-agent',pid)})});
 (f.warehouse||[]).forEach(function(w){add(w.maker,'named-agent',w.planet);
  add(w.checker,'named-agent',null)});
 (f.peerLessons||[]).forEach(function(x){add(x.teacher,'named-agent',null);
  add(x.student,'named-agent',null)});
 (((ctx.tinyBrains||{}).brains)||[]).forEach(function(b){add(b.id,'tiny-brain',b.planet)});
 add('Ace Echo','system','command');add('Iceman','system','command');
 add('system:gates','system','command');add('SEAL-1','named-agent','assay');
 return out}
function trailTranslators(planets,f){
 f=f||{};var bySku={},hits={};
 (f.warehouse||[]).forEach(function(w){bySku[w.sku]=w;
  if(trailCheckedDraft(w))(hits[w.checker]=hits[w.checker]||[]).push(
   {planet:w.planet,run:w.run,evidence:'checked '+w.sku+' from '+w.planet})});
 (f.peerLessons||[]).forEach(function(x){var w=bySku[x.sku];if(!w)return;
  (hits[x.teacher]=hits[x.teacher]||[]).push({planet:w.planet,run:x.run,
   evidence:'taught '+x.student+' on '+w.planet+' work'})});
 return Object.keys(hits).sort().map(function(name){var ev=hits[name],ps={};
   ev.forEach(function(e){ps[e.planet]=1});
   return {name:name,events:ev,planets:Object.keys(ps),
    named:ev.length>=3&&Object.keys(ps).length>=3,
    speech:name+(ev.length>=3&&Object.keys(ps).length>=3?
     ' is a Trail Translator':' is a translator seedling, below threshold')+
     ': '+ev.length+' recorded cross-planet checks or lessons across '+
     Object.keys(ps).length+' planets. A translator reads outsider scent at species detail, never private identity meaning, and gates still decide.'}})
  .filter(function(x){return x.events.length>=2})}
/* IDENTITY full > SPECIES detailed > OUTSIDER basic. Safety full for all. */
function readTrail(planets,f,ctx,readerId,pipelineId){
 var w=trailWeather(planets,f,ctx),t=w.trails.filter(function(x){return x.pipeline===pipelineId})[0];
 if(!t)return {ok:false,why:'unknown pipeline; no trail invented'};
 var sigs={};w.signatures.forEach(function(s){sigs[s.id]=s});
 var reader=sigs[readerId];
 if(!reader)return {ok:false,why:readerId+' has no recorded trail signature; no reading invented'};
 var translator=w.translators.some(function(x){return x.named&&x.name===readerId});
 var readings=t.deposits.map(function(d){
  var author=sigs[d.author]||trailSignature(d.author||'system:gates','system',t.planet),
   safety=['blocked','freeze','auditCritical'].indexOf(d.kind)>=0,
   level=safety?'safety-full':d.author===readerId?'identity-full':
    author.species===reader.species?'species-detailed':
    translator?'translator-detailed':'outsider-basic',
   age=typeof d.run==='number'?Math.max(0,(f.runs||0)-d.run)+' runs old':'age not recorded',
   basic={present:true,direction:t.route.join(' to '),strength:d.strength,age:age,
    signature:author.scentCode,color:author.color,pattern:author.pattern};
  if(level==='outsider-basic')return {level:level,basic:basic,
   speech:'A trail is there: '+author.pattern+' '+author.scentCode+', strength '+d.strength+
    ', '+age+', direction '+basic.direction+'. Outsider reading; full meaning is not yours.'};
  if(/detailed/.test(level))return {level:level,basic:basic,kind:d.kind,authorSpecies:author.species,
   speech:(level==='translator-detailed'?'Translator reading: ':'Same-species reading: ')+
    d.kind+' scent by '+author.species+', strength '+d.strength+', '+age+
    ', on '+t.pipeline+'. More than an outsider gets; exact identity evidence stays with its maker.'};
  return {level:level,basic:basic,kind:d.kind,author:d.author,evidence:d.evidence,
   speech:(safety?'Safety scent, readable by everybody: ':'Your own trail, full meaning: ')+d.evidence+
    ' ('+d.strength+', '+age+').'}});
 return {ok:true,reader:reader,translator:translator,trail:t,readings:readings,
  speech:readerId+' reads '+t.name+': '+(readings.length?readings.map(function(r){return r.speech}).join(' '):
   'no recorded scent here yet.')+' Identity full, species detailed, outsider basic. Gates decide.'}}
/* STONE Trails: stone integral of repeated recorded success. */
function stoneTrails(planets,f,trails){
 f=f||{};var bySku={};(f.warehouse||[]).forEach(function(w){bySku[w.sku]=w});
 return (trails||[]).map(function(t){
  var ev=[];
  if(t.kind==='cargo'){
   (f.warehouse||[]).filter(function(w){return w.planet===t.planet&&trailCheckedDraft(w)})
    .forEach(function(w){ev.push({kind:'checkedDraft',run:w.run,weight:3,evidence:w.sku+' checked draft'});
     (f.peerLessons||[]).filter(function(x){return x.sku===w.sku&&x.teachBackPassed})
      .forEach(function(x){ev.push({kind:'teachBack',run:x.run,weight:2,evidence:'teach-back passed on '+w.sku})})})}
  else if(t.kind==='teaching'){
   (f.peerLessons||[]).filter(function(x){return (bySku[x.sku]||{}).planet===t.planet&&x.teachBackPassed})
    .forEach(function(x){ev.push({kind:'teachBack',run:x.run,weight:2,evidence:x.teacher+' to '+x.student})});
   if(t.planet==='rnd')(f.rndExperiments||[]).filter(function(x){return !/^failed/.test(x.result||'')})
    .forEach(function(x){ev.push({kind:'experimentHeld',run:typeof x.run==='number'?x.run:null,weight:2,evidence:x.id+' held'})})}
  else{var loc=(f.locals||{})[t.planet]||{};
   if(loc.filed)ev.push({kind:'nativeFiled',run:f.runs,weight:loc.filed*.5,
    evidence:loc.filed+' native-filed topics, one recorded snapshot'});
   (f.planetHistory||[]).filter(function(h){return (h.working||[]).indexOf(t.planet)>=0})
    .forEach(function(h){ev.push({kind:'planetWorking',run:h.run,weight:1,
     evidence:'planet working recorded run '+h.run})})}
  var runs={},kinds={};
  ev.forEach(function(e){if(typeof e.run==='number')runs[e.run]=1;kinds[e.kind]=1});
  /* stone integral: success kept almost whole, decay 0.995 per run */
  var integral=Math.round(ev.reduce(function(a,e){
    return a+e.weight*(typeof e.run==='number'?Math.pow(.995,Math.max(0,(f.runs||0)-e.run)):.5)},0)*100)/100,
   critical=t.deposits.some(function(d){return d.kind==='auditCritical'}),
   built=ev.length>=4&&Object.keys(runs).length>=2&&Object.keys(kinds).length>=2&&integral>=6,
   closed=t.frozen||critical,
   structure=t.kind==='cargo'?'permanent shortcut':t.kind==='data'?'stone station':'inherited tool';
  return {id:'stone:'+t.pipeline,pipeline:t.pipeline,planet:t.planet,kind:t.kind,
   structure:structure,built:built,closed:closed,events:ev,runs:Object.keys(runs).length,
   kinds:Object.keys(kinds).length,integral:integral,threshold:{events:4,runs:2,kinds:2,integral:6},
   decayPerRun:.995,stormSurvives:built&&!closed,
   speech:t.name+' Stone Trail: '+(built?'a '+structure+' is laid in stone':'not stone yet')+
    ' — '+ev.length+' recorded successes, '+Object.keys(runs).length+' runs, '+
    Object.keys(kinds).length+' kinds, stone integral '+integral+' of 6. '+
    (built?'Later workers inherit it; storms test scent, stone survives unless a critical audit or Iceman freeze closes it.':
     'Repeated success across runs must lay it; nothing permanent is claimed early.')+
    (closed?' CLOSED now by freeze or critical audit; gates supreme.':'')+
    ' Evidence: '+(ev.slice(0,4).map(function(e){return e.evidence}).join('; ')||'none yet')+'.'}})}
/* Minority explorers: epsilon 0.15, rotating by run, ignore scent. */
function trailExplorers(planets,f,signatures,trails){
 var people=(signatures||[]).filter(function(s){return /agent|worker/.test(s.species)}),
  n=Math.max(1,Math.round(people.length*.15)),
  picked=people.slice().sort(function(a,b){
   return seal((f.runs||0)+'|'+a.id).localeCompare(seal((f.runs||0)+'|'+b.id))}).slice(0,n),
  targets=(trails||[]).filter(function(t){return t.eligible})
   .sort(function(a,b){return a.deposits.length-b.deposits.length||a.net-b.net||a.pipeline.localeCompare(b.pipeline)});
 return {epsilon:.15,of:people.length,explorers:picked.map(function(s,i){
   var t=targets[i%Math.max(1,targets.length)];
   return {name:s.id,signature:s.scentCode,ignoresTrails:true,
    explores:t?t.pipeline:null,
    speech:s.id+' is a minority explorer this run: ignores scent on purpose and checks '+
     (t?t.pipeline:'no eligible route')+' so strong trails cannot lock the civilization in. Blocked and frozen routes stay closed even to explorers.'}}),
  speech:picked.length+' of '+people.length+' named people explore without trails this run, epsilon 0.15.'}}
/* WORD OF MOUTH: related information rolls slowly, planet to planet. */
function wordOfMouth(planets,f,trails){
 f=f||{};var order=planets.map(function(p){return p.id}),sources=[];
 (f.warehouse||[]).filter(trailCheckedDraft).slice().sort(function(a,b){return ((f.peerLessons||[]).some(function(x){return x.sku===b.sku})?1:0)-((f.peerLessons||[]).some(function(x){return x.sku===a.sku})?1:0)||(b.run||0)-(a.run||0)}).slice(0,3).forEach(function(w){
  sources.push({origin:w.planet,run:w.run,text:w.sku+' '+w.title+' checked draft, 79 capped, not buyer-ready',
   related:(f.peerLessons||[]).filter(function(x){return x.sku===w.sku})
    .map(function(x){return x.teacher+' taught '+x.student+' on it'})})});
 (f.rndExperiments||[]).slice(-1).forEach(function(x){
  sources.push({origin:'rnd',run:f.runs,text:x.id+' '+x.result+': '+x.hypothesis,related:[]})});
 planetPipelines(planets,f).filter(function(p){return /blocked/.test(p.status)}).forEach(function(p){
  sources.push({origin:p.planet,run:f.runs,text:p.name+' blocked: '+p.status.replace(/_/g,' '),related:[]})});
 return sources.map(function(s,si){
  var hash=seal(s.origin+'|'+s.run+'|'+s.text),start=order.indexOf(s.origin),
   hops=planets.map(function(p,i){
    var d=Math.min((i-start+order.length)%order.length,(start-i+order.length)%order.length),
     /* Bayesian trust: recorded source prior .9, each mouth .92 reliable */
     like=Math.pow(.92,d),trust=d===0?1:Math.round((.9*like)/(.9*like+.1*(1-like+.01))*1000)/1000;
    return {planet:p.id,hops:d,arrivesRun:(s.run||0)+d,trust:trust,
     distortionRisk:Math.round((1-Math.pow(.92,d))*100)/100,
     status:d===0?'recorded source':'word-of-mouth copy, unverified until Echo or SEAL-1 checks the source hash',
     carrier:d===0?'record':'travelers, natives and agents on the data trails'}});
  return {id:'WOM-'+hash.toUpperCase(),sourceHash:hash,origin:s.origin,run:s.run,
   text:s.text,related:s.related,hops:hops,pipeline:s.origin+'-data',
   speech:'Word of mouth from '+s.origin+': '+s.text+
    (s.related.length?' Related: '+s.related.join('; ')+'.':'')+
    ' Source hash '+hash+'. It rolls one planet per run through travelers, natives and agents; trust decays, distortion risk rises, and Echo or SEAL-1 must check the hash before anybody acts. A rumor never becomes a fact or a sale.'}})}
/* OC TRAIL MATH — deterministic, bounded, advisory. Plain words included. */
function trailMath(planets,f,trails,signatures,stone){
 f=f||{};trails=trails||[];var byId={};trails.forEach(function(t){byId[t.pipeline]=t});
 var order=planets.map(function(p){return p.id});
 function neighbors(t){
  var i=order.indexOf(t.planet),out=trails.filter(function(x){return x.planet===t.planet&&x.pipeline!==t.pipeline});
  [order[(i+1)%order.length],order[(i-1+order.length)%order.length]].forEach(function(pid){
   var x=byId[pid+'-'+t.pipeline.split('-')[1]];if(x)out.push(x)});
  return out}
 var diffusion=trails.map(function(t){
   var ns=neighbors(t),avg=ns.length?ns.reduce(function(a,x){return a+x.net},0)/ns.length:t.net,
    /* reaction-diffusion: keep 84%, diffuse 16% toward neighbors, clamp */
    next=Math.max(-10,Math.min(10,t.net*.84+avg*.16));
   return {pipeline:t.pipeline,net:t.net,neighborAverage:Math.round(avg*100)/100,
    nextRun:Math.round(next*100)/100,neighbors:ns.map(function(x){return x.pipeline})}}),
  flux=trails.map(function(t){
   var ns=neighbors(t),avg=ns.length?ns.reduce(function(a,x){return a+x.net},0)/ns.length:0,
    resistance=t.eligible?Math.round((1+t.bitter)*100)/100:null;
   return {pipeline:t.pipeline,resistance:resistance,
    flux:t.eligible?Math.round((t.net-avg)/resistance*1000)/1000:0,
    note:t.eligible?'flux = scent gradient / resistance, Ohm-like':'blocked or frozen: infinite resistance, zero flux'}}),
  kinds={};
 trails.forEach(function(t){t.deposits.forEach(function(d){kinds[d.kind]=(kinds[d.kind]||0)+1})});
 var total=Object.keys(kinds).reduce(function(a,k){return a+kinds[k]},0),
  entropy=total?-Object.keys(kinds).reduce(function(a,k){var p=kinds[k]/total;
   return a+p*Math.log2(p)},0):0,
  prev=trails.map(function(t){return t.deposits.reduce(function(a,d){
    return a+(typeof d.run==='number'&&d.run<=(f.runs||0)-1?trailStrength(d,(f.runs||0)-1):0)},0)}),
  calculus=trails.map(function(t,i){return {pipeline:t.pipeline,
   ratePerRun:Math.round((t.net-prev[i])*100)/100,
   totalIntegral:Math.round(t.deposits.reduce(function(a,d){return a+Math.abs(d.amount)},0)*100)/100,
   limit:'scent tends to 0 as runs pass without new recorded work'}}),
  gradient=trails.filter(function(t){return t.eligible})
   .sort(function(a,b){return b.net-a.net||a.pipeline.localeCompare(b.pipeline)})[0]||null,
  refraction=trails.map(function(t){
   var speedHere=1+Math.max(0,t.net)/10,
    angle=Math.round(Math.asin(Math.min(1,Math.sin(Math.PI/6)/speedHere))*180/Math.PI*10)/10;
   return {pipeline:t.pipeline,scentSpeed:Math.round(speedHere*100)/100,refractionAngle:angle,
    straightness:t.eligible?Math.round(Math.min(1,.55+Math.max(0,t.net)/20)*100)/100:0}});
 return {decay:'scent(run) = deposit x speciesDecay^(age in runs); base '+TRAIL.decayPerRun+
   ', signatures '+(signatures||[]).slice(0,3).map(function(s){return s.id+' '+s.decayPerRun}).join(', '),
  diffusion:diffusion,flux:flux,gradient:gradient?gradient.pipeline:null,
  calculus:calculus,entropy:Math.round(entropy*1000)/1000,depositKinds:kinds,
  refraction:refraction,epsilon:.15,
  stoneIntegral:(stone||[]).filter(function(s){return s.built}).map(function(s){
   return {pipeline:s.pipeline,integral:s.integral}}),
  speech:'OC Trail Math in plain words: scent fades by multiplication every run, spreads a little to neighbor pipelines, flows down the scent gradient against resistance, and blocked routes have zero flow. Calculus rate shows what changed this run, the integral totals recorded work, and the limit is zero without new work. Diversity entropy '+
   Math.round(entropy*1000)/1000+' bits. Explorers are epsilon 0.15. Stone needs an integral of 6. Math advises; gates decide.'}}
/* Announcement: everybody is told, origin Dec 15, 2026. */
function trailAnnouncement(planets,f,signatures,ctx){
 var line='Trail Weather, founded Dec 15, 2026 by the Supreme Grand Architect: recorded work leaves fast Scent Trails and, when success repeats across runs, slow Stone Trails. Your own trail reads full, your species reads more, outsiders notice direction, strength and age. Word of mouth rolls slowly and must be hash-checked. Gates, audit and freezes are supreme; 0 sales.',
  packets=[];
 (signatures||[]).forEach(function(s){packets.push({to:s.id,species:s.species,
   kind:/natives/.test(s.species)?'native teaching packet':
    s.species==='planet-heart'?'Heart packet':s.species==='tiny-brain'?'TB packet':'agent teaching packet',
   text:line+' Your signature: '+s.speech})});
 planets.forEach(function(p){packets.push({to:p.id+' mini council',species:'council',
   kind:'council packet',text:line})});
 packets.push({to:'Private Brain Channel',species:'council',kind:'council packet',text:line});
 return {origin:'Dec 15, 2026, Supreme Grand Architect',line:line,packets:packets,
  feed:['🌦 '+line],radio:[{id:'TRAIL-WEATHER',text:line}],
  ledger:[{id:'TRAIL-WEATHER',at:'2026-12-15',origin:'Supreme Grand Architect',text:line}],
  history:[{id:'TRAIL-WEATHER',at:'2026-12-15',text:line+' No invented past.'}],
  lore:[TRAIL.lore],
  answer:function(who){return who+': '+line}}}
/* PURPOSE LEDGER — no decoration without a job. */
function purposeLedger(planets,f,ctx,tw){
 f=f||{};ctx=ctx||{};tw=tw||trailWeather(planets,f,ctx);var out=[];
 function add(cat,id,name,drive,purpose,serves,success,failure,gates,planet){
  out.push({category:cat,id:'purpose:'+id,name:name,planet:planet||null,drive:drive,
   purpose:purpose,serves:serves,successEvidence:success,failureSignal:failure,gates:gates,
   speech:name+'. Drive: '+drive+'. Purpose: '+purpose+'. Serves '+serves+
    '. Success evidence: '+success+'. Failure signal: '+failure+'. Gates: '+gates+
    '. No decoration without a job.'})}
 var G='recorded truth, independent checker, audit and freeze, human rehearsal, rights and owner approval before any sale';
 planets.forEach(function(p){var w=(f.planetWork||{})[p.id]||{};
  add('planets','planet:'+p.id,p.name,'do its named job',w.namedJob||p.desc||'recorded planet work',
   'its natives and the whole civilization','recorded topics, checked drafts, lessons',
   'blocked pipeline or empty shelves',G,p.id);
  [['government','natives decide','native control and representation'],
   ['mini HQ and Heart','one shared picture','coordinate natives, drones and pipelines'],
   ['mini council','consent before treaties','natives decide offers'],
   ['mini factory','make checked goods','domain production'],
   ['specialties','deep skill','domain agents and native specialty groups'],
   ['mini warehouse','custody','intake shelf and draft queue'],
   ['mini treasury','stable economy','planet budget in Orbitals'],
   ['pipelines','movement with reason','data, goods, learning routes'],
   ['drones','hands','carry, scan, mend, escort, never destroy'],
   ['training','grow people','peer lessons and teach-back'],
   ['trade','stabilize','treaties and recorded offers'],
   ['audit and freeze','stop damage small','Echo findings, Iceman scope'],
   ['feed and lore','memory','recorded history only'],
   ['Trail Weather','sense recorded work','scent, stone and word of mouth'],
   ['tracking','see everything','current spot and basis']]
  .forEach(function(x){add('mini-systems','mini:'+p.id+':'+x[0].replace(/ /g,'-'),
    p.name+' '+x[0],x[1],x[2],'the natives of '+p.name,'recorded state changes',
    'empty, blocked or frozen records',G,p.id)});
  add('natives','natives:'+p.id,p.name+' natives','home and craft',
   'file real data, control the mini planet, teach visitors','their planet',
   'filed topics and heritage lessons','empty shelves',G,p.id);
  add('hearts','heart:'+p.id,p.name+' Heart','coordination','small central intelligence, never ruler',
   'natives and agents','heart plan and priorities','blocked or frozen pipelines',G,p.id);
  add('drone-pools','drones:'+p.id,p.name+' task drones','orders','120 mindless hands',
   'agents and natives','finished recorded tasks','frozen lane','never destruction; '+G,p.id);
  add('drone-pools','native-drones:'+p.id,p.name+' native drones','native orders',
   '60 native-owned hands','the natives','native work records','agents commanding instead of asking',G,p.id);
  add('warehouses','shelf:'+p.id,p.name+' intake shelf','custody','native topics and draft intake',
   'natives and factory','filed counts','empty shelf',G,p.id)});
 tw.signatures.filter(function(s){return /agent|worker/.test(s.species)}).forEach(function(s){
  add('agents-workers','agent:'+s.id,s.id,'named life and craft',
   'make, check, teach or explore from recorded work','their planet and civilization',
   'checked drafts, lessons, audits','no recorded work or failed teach-back',G,s.planet)});
 (((ctx.tinyBrains||{}).brains)||[]).forEach(function(b){
  add('tiny-brains',b.id,b.id+' Tiny Brain','need',b.job,'the natives and Heart',
   'tidy queues and honest blockers','overlap or invention',G,b.planet)});
 add('tiny-brains','tb-button','TB button','coverage','one tap, neediest uncovered planet, no overlap',
  'uncovered planets','recorded deployments','overlap without force',G,'command');
 jobsFromFactory(f).forEach(function(j){
  add('ships',j.id,j.sku+' ship','custody',j.purpose,'maker, checker and natives',
   'sealed manifest and arrival record','frozen destination','arrival is never rehearsal or sale; '+G,j.planet)});
 planetPipelines(planets,f).forEach(function(p){
  add('pipelines',p.id,p.name,'travel goal',p.travelGoal,'its planet and Command',
   p.recorded+' recorded','blocked status',G,p.planet)});
 add('warehouses','warehouse','Orbital Warehouse','custody','checked drafts under cap','everybody',
  (f.warehouse||[]).length+' drafts','placeholder or duplicate',G,'command');
 add('warehouses','proving','Proving Ground dock','proof','human rehearsal queue','owner and buyers later',
  'rehearsal records','drafts waiting',G,'proving');
 [['treasury','Orbital Treasury','stable economy','10 to 20 days of Orbitals, never dollars'],
  ['audit','Ace Echo audit','truth','find damage before it breaks'],
  ['audit','Iceman freeze','safety','freeze only the scope at fault'],
  ['trails','Scent Trails','fast signal','fading scent from recorded work'],
  ['trails','Stone Trails','slow niche construction','inherited shortcuts, stations and tools'],
  ['trails','Word of Mouth','related news','slow hash-checked information'],
  ['trails','Minority Explorers','anti lock-in','ignore trails, epsilon 0.15'],
  ['explorers','Natural Explorers','curiosity','1% of each species sometimes explores if idle; fractions carry, approved data, hashes, energy, never steal active jobs'],
  ['trails','Trail Translators','understanding','cross-planet detail at threshold'],
  ['edge','Edge and offline','keep running','PWA, RAG, skill chips, scenarios'],
  ['factory','Scheduled factory','real products','checked drafts, debrief, peer teaching'],
  ['factory','Ace follow-up','real data','Ace brings data, teaches and fixes after GitHub'],
  ['council','Brain Council','logistics','private channel, deadlock breaker'],
  ['council','Meridian Table','command','three-seat advisory brain'],
  ['shell','Supreme Grand Architect Shell','sovereignty','unaffected simulation command'],
  ['filter','Filter and tracking','sight','every thing, current spot, tap to hear'],
  ['conversation','Conversation','understanding','recorded answers only'],
  ['content','Content engine','reach','drafts only until owner tap'],
  ['economy','Trade and treaties','stability','Orbitals inside budgets'],
  ['learning','Teaching curriculum','growth','lessons, exams, teach-back'],
  ['data','Real-data feeder','truth','public sources, titles and URLs'],
  ['energy','Orbital Energy','fuel and battery','low slows, same species may give or loan'],
  ['energy','Healthy Competition','quality speed helping','no destruction or sabotage'],
  ['economy','Economy Keepers','keep it alive','paid jobs, tolls, rescue, rest, no silent minting'],
  ['sync','One-truth sync','one universe','conflicts stop, snapshots and undo'],
  ['climate','OC Climate Chip','climate without picking','every tap and run a fresh seeded shrunk UTCC combination that produces a factory lane; Right Hand retrieves, Left Hand indexes and cues; gates never melt']]
 .forEach(function(x){add(x[0],x[1].toLowerCase().replace(/[^a-z0-9]+/g,'-'),x[1],x[2],x[3],
   'the whole civilization','recorded proof','missing or invented records',G,'command')});
 add('social-moon','social-media-moon','Social Media Moon','reach without exposing the inbox',
  'safe Instagram status, counts and generic tasks for @lasvegas.ai.trustdesk','Social Media Hub and owner',
  'dated allowlisted counts and task receipts','unknown counts or messages not connected',
  'Ace private bridge only; no DMs, people, tokens or draft text in public OC; exact owner approval before any send; '+G,'social');
 add('social-moon','ace-private-social-bridge','Ace Private Social Bridge','privacy',
  'small recent Instagram check on Ace visit or owner request, at most hourly','the owner',
  'allowlisted snapshot','not checked or messages separate connection false',
  'no frequent polling, bulk export, post or send from OC; '+G,'social');
 BRAINS.forEach(function(b){add('big-brains','brain:'+b.id,b.name,'tour and teach',
  'separate fleet, recommendations and audit','every planet','recorded visits',
  'deadlock or loop',G,b.home)});
 return {entries:out,categories:out.reduce(function(a,e){a[e.category]=(a[e.category]||0)+1;return a},{}),
  speech:'Purpose Ledger: '+out.length+' systems and things, every one with a drive, purpose, who it serves, success evidence, failure signal and gates. No decoration without a job.'}}


/* HEALTHY COMPETITION + ORBITAL ENERGY (Dec 15, 2026, owner order)
   Orbitals are fuel, energy, battery inside the simulation — never
   dollars. Less energy means run slow, never killed or deleted, unless
   somebody gives some. Same species may gift or loan with receipts and
   trust; other species move energy only by trade or treaty. Competition
   is quality, speed and helping — no destruction, no sabotage, nobody
   loses their life or records. Treasury limits cap every transfer, the
   Supreme Grand Architect Shell is unaffected, and gates stay supreme. */
var ENERGY={base:70,floor:10,full:120,transferCap:40,
 lore:'Founded Dec 15, 2026: Orbitals became fuel and battery as well as currency. Low energy slows a worker, never kills or deletes them; the same species may give or loan energy with receipts, other species trade by treaty, and competition stayed healthy — quality, speed and helping, no destruction.'};
function orbitalEnergy(planets,f,signatures,state){
 f=f||{};var work={};
 function bump(id,n,why){if(!id)return;work[id]=work[id]||{points:0,why:[]};
  work[id].points+=n;work[id].why.push(why)}
 (f.warehouse||[]).filter(trailCheckedDraft).forEach(function(w){
  bump(w.maker,12,w.sku+' checked draft');bump(w.checker,8,'checked '+w.sku);
  bump('natives:'+w.planet,4,'home draft '+w.sku)});
 (f.peerLessons||[]).forEach(function(x){if(x.teachBackPassed){
  bump(x.teacher,7,'taught '+x.student);bump(x.student,5,'teach-back passed')}});
 Object.keys(f.locals||{}).forEach(function(pid){
  bump('natives:'+pid,(f.locals[pid].filed||0)*2,'filed real topics');
  bump('heart:'+pid,(f.locals[pid].filed||0),'coordinated intake')});
 var balances={};
 (signatures||[]).forEach(function(s){
  var earned=(work[s.id]||{}).points||0,
   balance=Math.max(ENERGY.floor,ENERGY.base+earned+(((state||{}).adjust||{})[s.id]||0));
  balances[s.id]={id:s.id,species:s.species,planet:s.planet,balance:balance,earned:earned,
   speed:Math.round((.45+.55*Math.min(1,balance/ENERGY.full))*100)/100,
   low:balance<85,why:((work[s.id]||{}).why||[]).slice(0,4),
   speech:s.id+' energy ◉'+balance+' simulation Orbitals, speed '+
    Math.round((.45+.55*Math.min(1,balance/ENERGY.full))*100)+
    ' percent. '+(balance<85?'Low battery: runs slow until somebody gives some. Never killed, never deleted.':
    'Charged from recorded work.')+' Orbitals never dollars.'}});
 function pool(key){var out={};
  Object.keys(balances).forEach(function(id){var b=balances[id],k=b[key]||'command';
   out[k]=out[k]||{id:k,balance:0,members:0};out[k].balance+=b.balance;out[k].members++});
  Object.keys(out).forEach(function(k){out[k].average=Math.round(out[k].balance/out[k].members);
   out[k].speed=Math.round((.45+.55*Math.min(1,out[k].average/ENERGY.full))*100)/100});
  return out}
 return {balances:balances,bySpecies:pool('species'),byPlanet:pool('planet'),
  receipts:(state||{}).receipts||[],lore:ENERGY.lore,sales:0,
  shell:{unaffected:true,speech:'Supreme Grand Architect Shell: unaffected by energy, competition, freeze and economy. Unlimited simulation Orbitals, never real money.'},
  speech:'Orbital energy: '+Object.keys(balances).length+' batteries, '+
   Object.keys(balances).filter(function(k){return balances[k].low}).length+
   ' low and running slow, nobody killed or deleted. Same species may gift or loan; other species trade or treaty. Orbitals never dollars, 0 sales.'}}
function transferEnergy(planets,f,signatures,state,o){
 state=state||{adjust:{},receipts:[]};state.adjust=state.adjust||{};state.receipts=state.receipts||[];
 o=o||{};var e=orbitalEnergy(planets,f,signatures,state),a=e.balances[o.from],b=e.balances[o.to];
 if(/shell|super-seed|SEEDKEEPER/i.test(o.from||'')||/shell|super-seed|SEEDKEEPER/i.test(o.to||''))
  return {ok:false,refused:true,why:'The Architect Shell is unaffected; energy never debits or limits it.'};
 if(!a||!b)return {ok:false,refused:true,why:'Unknown battery; no transfer invented.'};
 if(!(o.amount>0)||o.amount>ENERGY.transferCap)
  return {ok:false,refused:true,why:'Treasury limit: one transfer is 1 to '+ENERGY.transferCap+' Orbitals.'};
 var same=a.species===b.species,kind=o.kind||(same?'gift':'trade');
 if(!same&&['trade','treaty'].indexOf(kind)<0)
  return {ok:false,refused:true,why:'Other species move energy only by trade or treaty, with SEAL-1 gating.'};
 if(a.balance-o.amount<ENERGY.floor)
  return {ok:false,refused:true,why:'Floor stands: nobody is drained below ◉'+ENERGY.floor+'. Low slows, never kills.'};
 state.adjust[o.from]=(state.adjust[o.from]||0)-o.amount;
 state.adjust[o.to]=(state.adjust[o.to]||0)+o.amount;
 var r={id:'NRG-'+seal(o.from+'|'+o.to+'|'+o.amount+'|'+state.receipts.length).toUpperCase(),
  from:o.from,to:o.to,amount:o.amount,kind:kind,sameSpecies:same,
  trust:same?.95:.85,checker:same?'receipt both ways':'SEAL-1 trade/treaty gate',
  repay:kind==='loan'?'recorded loan, repay from future recorded work, no interest in dollars':null,
  speech:o.from+' gave ◉'+o.amount+' energy to '+o.to+' by '+kind+
   '. Receipt recorded, trust '+(same?.95:.85)+'. Orbitals never dollars.'};
 state.receipts.push(r);return {ok:true,receipt:r,state:state,
  energy:orbitalEnergy(planets,f,signatures,state),speech:r.speech}}
function healthyCompetition(planets,f,signatures){
 f=f||{};var s={};
 function row(id){return s[id]=s[id]||{name:id,quality:0,speed:0,helping:0,evidence:[]}}
 (f.warehouse||[]).filter(trailCheckedDraft).forEach(function(w){
  row(w.maker).quality+=3;row(w.maker).speed+=Math.max(0,3-((f.runs||0)-w.run));
  row(w.maker).evidence.push(w.sku+' checked draft');
  row(w.checker).quality+=2;row(w.checker).helping+=1});
 (f.peerLessons||[]).forEach(function(x){if(x.teachBackPassed){
  row(x.teacher).helping+=3;row(x.student).helping+=1;
  row(x.teacher).evidence.push('taught '+x.student)}});
 var board=Object.keys(s).map(function(k){var r=s[k];
   r.total=r.quality+r.speed+r.helping;
   r.speech=r.name+': quality '+r.quality+', speed '+r.speed+', helping '+r.helping+
    ', total '+r.total+'. Healthy competition only: no destruction, no sabotage, nobody deleted, gates decide.';
   return r}).sort(function(a,b){return b.total-a.total||a.name.localeCompare(b.name)});
 return {board:board,rules:'quality + recent speed + helping; helping counts, harm is refused and scores nothing',
  speech:'Healthy competition: '+(board[0]?board[0].speech:'no recorded work yet.')+
   ' Everybody keeps their life, records and floor energy.'}}


/* ECONOMY KEEPERS (Dec 15, 2026, owner order)
   What keeps the Orbital economy alive without silent minting: paid useful
   jobs, trade and treaties, same-species energy sharing, a treasury floor,
   recycling failed drafts and data, maintenance and repair work, teaching
   bounties, tiny trail tolls, warehouse demand signals, competition
   prizes, an insurance and rescue fund, rest and recharge, real-data
   injections by Ace or the owner, anti-hoarding decay above the cap, and
   individual savings, budgets and reputation. Every Orbital here is
   allocated from the recorded Orbital Treasury or moved between recorded
   batteries; if no treasury is loaded the ledger is queued and unpaid.
   Orbitals are never dollars, internal demand is never market demand,
   and there are 0 sales. */
var ECONOMY={cap:140,floor:10,toll:1,allocationCap:3000,
 lore:'Founded Dec 15, 2026: the Economy Keepers began paying for useful recorded work from the Treasury allocation — jobs, teaching, repair, recycling, tiny trail tolls, prizes, rescue and rest — with no silent minting and Orbitals never dollars.'};
function economyKeepers(planets,f,ctx,parts){
 f=f||{};ctx=ctx||{};parts=parts||{};
 var trails=parts.trails||[],energy=parts.energy||{balances:{},receipts:[]},
  competition=parts.competition||{board:[]},cst=ctx.council||{},treasury=cst.treasury||null,
  allocation=treasury?Math.min(ECONOMY.allocationCap,Math.floor(treasury.balance*.005)):0,
  entries=[];
 function add(kind,to,amount,why,source){
  entries.push({kind:kind,to:to,amount:amount,why:why,
   source:source||'Orbital Treasury allocation',run:f.runs||0,
   id:'ECO-'+seal(kind+'|'+to+'|'+why+'|'+(f.runs||0)).toUpperCase()})}
 /* paid useful jobs: recorded checked work and native filing only */
 (f.warehouse||[]).filter(trailCheckedDraft).forEach(function(w){
  add('paid-useful-job',w.maker,20,w.sku+' checked draft, 79 capped');
  add('paid-useful-job',w.checker,10,'independent check of '+w.sku)});
 Object.keys(f.locals||{}).forEach(function(pid){var l=f.locals[pid]||{};
  if(l.filed)add('paid-useful-job','natives:'+pid,l.filed*2,l.filed+' real topics filed')});
 /* teaching bounties */
 (f.peerLessons||[]).filter(function(x){return x.teachBackPassed}).forEach(function(x){
  add('teaching-bounty',x.teacher,12,'taught '+x.student+', teach-back passed on '+x.sku)});
 /* recycling: recorded failures become lessons and material, never goods */
 (f.rndExperiments||[]).filter(function(x){return /^failed/.test(x.result||'')}).forEach(function(x){
  add('recycling','planet:rnd',15,x.id+' failed experiment recycled into a recorded lesson: '+x.verdict)});
 (f.debriefs||[]).forEach(function(d){(d.failures||[]).forEach(function(x,i){
  add('recycling','command',10,'recorded failure run '+d.run+' #'+i+' recycled into repair data')})});
 /* maintenance and repair */
 trails.filter(function(t){return t.blocked||t.frozen}).forEach(function(t){
  add('maintenance-repair','drones:'+t.planet,30,'watch and repair plan for '+t.pipeline+
   ' ('+t.weather+'); blocker itself stays honest')});
 /* tiny trail tolls on recorded ship jobs, to the home natives */
 jobsFromFactory(f).forEach(function(j){
  add('trail-toll','natives:'+j.planet,ECONOMY.toll,
   'tiny toll for recorded '+j.kind+' job '+j.sku+'; safety and explorers exempt',
   'recorded job budget')});
 /* competition prizes, helping counts */
 competition.board.slice(0,3).forEach(function(r,i){
  add('competition-prize',r.name,[50,30,20][i],
   'healthy competition #'+(i+1)+': quality '+r.quality+', speed '+r.speed+', helping '+r.helping)});
 /* insurance / rescue + rest / recharge */
 add('insurance-rescue','rescue-fund',200,'freeze, storm and low-battery rescue pool');
 var low=Object.keys(energy.balances).map(function(k){return energy.balances[k]})
   .filter(function(b){return b.low});
 low.forEach(function(b){add('rest-recharge',b.id,2,
  'rest and recharge at '+Math.round(b.speed*100)+' percent speed; slow, never deleted')});
 /* anti-hoarding: decay above cap flows to rescue, nobody drained */
 var hoarding=Object.keys(energy.balances).map(function(k){return energy.balances[k]})
  .filter(function(b){return b.balance>ECONOMY.cap}).map(function(b){
   var decay=Math.ceil((b.balance-ECONOMY.cap)*.10);
   return {id:b.id,balance:b.balance,cap:ECONOMY.cap,decay:decay,to:'rescue-fund',
    speech:b.id+' holds ◉'+b.balance+' above the ◉'+ECONOMY.cap+' cap; ◉'+decay+
     ' decays to the rescue fund this run. Savings under the cap are safe.'}});
 hoarding.forEach(function(h){add('anti-hoarding','rescue-fund',h.decay,
  h.id+' excess above cap','recorded battery excess')});
 var total=entries.reduce(function(a,e){return a+e.amount},0),
  funded=!!treasury&&total<=allocation+entries.filter(function(e){
    return e.source!=='Orbital Treasury allocation'}).reduce(function(a,e){return a+e.amount},0),
  treasuryDue=entries.filter(function(e){return e.source==='Orbital Treasury allocation'})
   .reduce(function(a,e){return a+e.amount},0);
 /* Debit the recorded Treasury once per run, idempotent. No minting. */
 var charged=false;
 var treasuryPaid=treasury?Math.min(treasuryDue,allocation):0;
 if(treasury&&treasuryPaid>0){
  treasury.economyKeepersCharged=treasury.economyKeepersCharged||{};
  if(!treasury.economyKeepersCharged[f.runs||0]){
   treasury.economyKeepersCharged[f.runs||0]=treasuryPaid;
   treasury.balance-=treasuryPaid;charged=true;
   treasury.transactions=treasury.transactions||[];
   treasury.transactions.push({at:null,kind:'economy_keepers_run_'+(f.runs||0),
    orbitals:-treasuryPaid,why:'paid useful jobs, teaching, repair, recycling, prizes, rescue and rest; allocation only, no silent minting, sales 0'})}}
 var demand=planets.map(function(p){
   var drafts=(f.warehouse||[]).filter(function(w){return w.planet===p.id}),
    loc=(f.locals||{})[p.id]||{filed:0};
   return {planet:p.id,drafts:drafts.length,filed:loc.filed||0,
    signal:!loc.filed?'needs real data':drafts.length>=2?'rehearsal queue full, teach and repair':
     'room for one checked draft',
    speech:p.name+' warehouse demand signal: '+drafts.length+' drafts, '+(loc.filed||0)+
     ' filed topics — '+(!loc.filed?'needs real data':drafts.length>=2?
     'rehearsal queue full, teach and repair':'room for one checked draft')+
     '. Internal signal only, never market demand or a sale.'}}),
  people=Object.keys(energy.balances).map(function(k){var b=energy.balances[k],
    c=competition.board.filter(function(r){return r.name===k})[0];
   return {id:k,species:b.species,balance:b.balance,
    savings:Math.max(0,b.balance-100),budget:120,floor:ECONOMY.floor,
    reputation:c?c.total:0,speed:b.speed,
    speech:k+': battery ◉'+b.balance+', savings ◉'+Math.max(0,b.balance-100)+
     ', budget ◉120, floor ◉10, reputation '+(c?c.total:0)+
     ' from recorded quality, speed and helping.'}}),
  feeder=f.dataFeeder||null;
 return {entries:entries,total:total,treasuryDue:treasuryDue,treasuryPaid:treasuryPaid,unpaidQueued:treasuryDue-treasuryPaid,allocation:allocation,
  funded:funded,charged:charged,queued:!treasury,
  tradeTreaties:(cst.trades||[]).concat(cst.treaties||[]),
  energySharing:energy.receipts||[],
  treasuryFloor:{individual:ECONOMY.floor,
   treasury:treasury?{balance:treasury.balance,runwayDays:(treasuryView(treasury)||{}).runwayDays}:null,
   speech:'Floor ◉10 per battery; Treasury low warning stands, owner or Ace injects recorded resources. No silent minting.'},
  demandSignals:demand,antiHoarding:hoarding,people:people,
  dataInjections:feeder?[{by:feeder.by,checkedAt:feeder.checkedAt,filled:feeder.filled,
    speech:'Real-data injection by '+feeder.by+', checked '+feeder.checkedAt+': '+
     (feeder.filled||[]).length+' planets filled with public titles and URLs. '+feeder.limit}]:[],
  categories:entries.reduce(function(a,e){a[e.kind]=(a[e.kind]||0)+1;return a},{}),
  lore:ECONOMY.lore,sales:0,
  speech:'Economy Keepers run '+(f.runs||0)+': '+entries.length+' recorded ledger entries, ◉'+total+
   ' total, ◉'+treasuryDue+' from a ◉'+allocation+' Treasury allocation'+
   (treasury?'':' (no Treasury loaded here, so queued and unpaid)')+
   '. Paid useful jobs, teaching bounties, repair, recycling, tiny trail tolls, prizes, rescue, rest and anti-hoarding. Trade and treaties '+
   ((cst.trades||[]).length+(cst.treaties||[]).length)+', same-species energy receipts '+
   (energy.receipts||[]).length+'. No silent minting, Orbitals never dollars, 0 sales.'}}


/* FILTER + LIVE TRACKING MAP (Dec 15, 2026, owner order)
   One clear FILTER screen over the civilization index: tap a preset and
   the overlay shows ONLY that layer (the core planets stay as the base
   map, so you never lose where you are). Live counts come from
   civilizationIndex and the recorded council state, never invented.
   EVERYTHING designed is a tracked thing with a current spot: planets,
   drone pools and ship escorts, ships, big-brain fleets, every named
   worker (old core agents, new Group B workers, factory agents merged
   by name, never double counted), native groups, pipelines, warehouses,
   blocked, trade/treaties, Hearts, stations/docks/spaceports, traveling,
   the Architect Shell and the Orbital Treasury.
   CURRENT SPOT honesty: page-open movement first (core flight, brain
   fleet leg, recorded ship), then a live core planet, then factory
   assignment, then home seat, then roster planet. If a record carries no
   place, the spot says unknown plainly; a work assignment is never sold
   as GPS, an aggregate is never sold as a person, Orbitals never dollars,
   and there are 0 sales. Search finds planet, agent, or any tracked
   thing by recorded name; no match says so and invents nothing. */
var FILTER_LAYERS=['planets','drones','ships','brains','people','natives','pipelines',
 'warehouses','blocked','trade','hearts','stations','traveling','specialties','tinybrains','trails','purpose','socialmoon','markers'];
var FILTER_PRESETS=[
 {id:'all',label:'All',icon:'🌐',layers:FILTER_LAYERS.slice()},
 {id:'planets',label:'Planets',icon:'🪐',layers:['planets']},
 {id:'drones',label:'Drones',icon:'🤖',layers:['drones']},
 {id:'ships',label:'Ships',icon:'🛰',layers:['ships']},
 {id:'brains',label:'Big Brains',icon:'🧠',layers:['brains']},
 {id:'workers',label:'Workers',icon:'🧑‍🚀',layers:['people']},
 {id:'natives',label:'Natives',icon:'🌱',layers:['natives']},
 {id:'pipelines',label:'Pipelines',icon:'🕸',layers:['pipelines']},
 {id:'warehouses',label:'Warehouses',icon:'🏬',layers:['warehouses']},
 {id:'blocked',label:'Blocked',icon:'⛔',layers:['blocked']},
 {id:'trade',label:'Trade',icon:'🤝',layers:['trade']},
 {id:'hearts',label:'Hearts',icon:'♥',layers:['hearts']},
 {id:'stations',label:'Stations & Ports',icon:'📡',layers:['stations']},
 {id:'traveling',label:'Traveling',icon:'✈',layers:['traveling']},
 {id:'specialties',label:'Specialties',icon:'⭐',layers:['specialties']},
 {id:'tinybrains',label:'Tiny Brains',icon:'🧩',layers:['tinybrains']},
 {id:'trails',label:'Trail Weather',icon:'🌦',layers:['trails']},
 {id:'purpose',label:'Purpose Ledger',icon:'🎯',layers:['purpose']},
 {id:'socialmoon',label:'Social Media Moon',icon:'🌙',layers:['socialmoon']},
 {id:'shell',label:'Shell & Treasury',icon:'👑',layers:['markers']}];
function applyFilter(id){
 var p=FILTER_PRESETS.filter(function(x){return x.id===id})[0],layers={};
 FILTER_LAYERS.forEach(function(k){layers[k]=0});
 if(!p){FILTER_LAYERS.forEach(function(k){layers[k]=1});
  return {id:'all',label:'All',unknown:id||null,layers:layers,only:FILTER_LAYERS.slice(),
   speech:'Unknown filter "'+id+'", showing All. Nothing invented.'}}
 p.layers.forEach(function(k){layers[k]=1});
 return {id:p.id,label:p.label,icon:p.icon,layers:layers,only:p.layers.slice(),
  speech:p.id==='all'?'All layers on the map.':'Only '+p.label+' on the map. Planets stay as the base map.'}}
/* Old core agents + new workers + factory agents, merged by name. */
function trackedPeople(civ){
 var by={},order=[];
 function add(a,source){if(!a||!a.name)return;
  if(!by[a.name]){by[a.name]={name:a.name,assignments:[],sources:[]};order.push(a.name)}
  var p=by[a.name];
  if(p.sources.indexOf(source)<0)p.sources.push(source);
  if(a.planet)p.assignments.push({source:source,planet:a.planet});
  if(source==='new worker'){p.group='B_new';p.seat=a.seat||a.planet;p.mentor=a.mentor}
  if(source==='core agent'){p.rank=a.rank;if(a.status)p.status=a.status;p.corePlanet=a.planet}
  if(source==='factory agent')p.factoryPlanet=a.planet}
 ((civ.people||{}).factory||[]).forEach(function(a){add(a,'factory agent')});
 ((civ.people||{}).core||[]).forEach(function(a){add(a,'core agent')});
 ((civ.people||{}).newWorkers||[]).forEach(function(a){add(a,'new worker')});
 return order.map(function(n){return by[n]})}
function filterIndex(planets,f,ctx){
 f=f||{};ctx=ctx||{};var now=ctx.now||Date.now(),core=ctx.core||{},
  jobs=ctx.jobs||jobsFromFactory(f),st=ctx.st||createState(),
  civ=ctx.civ||civilizationIndex(planets,f,ctx.st,jobs,ctx.bst,ctx.dst,core,now),
  cst=ctx.council||{},c=civ.counts,pl=planetPipelines(planets,f),
  sh=ships(st,jobs,now),fleets=civ.fleets||[],census=droneCensus(jobs,core,planets),
  flights=core.flights||[],items={};
 FILTER_PRESETS.forEach(function(p){if(p.id!=='all')items[p.id]=[]});
 function pname(pid){return (planets.filter(function(p){return p.id===pid})[0]||{}).name||pid||'unknown'}
 function nodePlanet(x){return !x?null:x==='warehouse'?'command':
  String(x).indexOf(':')>0?String(x).split(':')[1]:x}
 function place(x){if(!x)return 'unknown place';if(x==='warehouse')return 'Orbital Warehouse';
  var q=String(x).split(':');
  return q.length>1?pname(q[1])+' '+q[0].replace('port','spaceport'):pname(x)}
 function at(pid,basis,off){return {kind:pid?'planet':'unknown',planet:pid||null,
  offset:off||[0,0],basis:basis}}
 function route(from,to,progress,basis){return {kind:'route',from:from,to:to,
  planet:nodePlanet(to),progress:Math.max(0,Math.min(1,progress||0)),offset:[0,0],basis:basis}}
 function spotText(a){if(!a||a.kind==='unknown')return 'current spot unknown in the records';
  if(a.kind==='route')return Math.round(a.progress*100)+'% of the way from '+place(a.from)+' to '+place(a.to);
  return 'at '+pname(a.planet)}
 function push(cat,x){x.category=cat;x.spot=spotText(x.at);x.recorded=true;
  var loc=(f.locals||{})[x.planet]||{};
  x.climate=CHIP.generate({category:x.climateCategory||cat,planet:x.planet||'command',id:x.id,run:f.runs||0,
   blocked:cat==='blocked'||/blocked|frozen/i.test(x.speech||''),trailNet:x.net,
   recorded:(loc.topics||[]).concat([x.name+' '+(x.speech||'').slice(0,120)]),
   publicSources:((f.dataFeeder||{}).planets||{})[x.planet]||ctx.publicSources||[]},
   (f.runs||0)+':'+x.id+':0');
  x.speech=x.name+'. Current spot: '+x.spot+' ('+((x.at||{}).basis||'recorded')+'). '+x.speech+' '+x.climate.speech;
  items[cat].push(x);return x}
 function shipAt(s,basis){return s.state==='flying'?route(s.job.from,s.job.to,s.progress,basis):
  s.state==='queued'?at(nodePlanet(s.job.from),basis+'; queued at '+place(s.job.from)):
  at(nodePlanet(s.progress>=1?s.job.to:s.job.from),basis+'; docked at '+place(s.progress>=1?s.job.to:s.job.from))}
 /* planets */
 planets.forEach(function(p){var w=(f.planetWork||{})[p.id]||{},loc=(f.locals||{})[p.id]||{},
   drafts=(f.warehouse||[]).filter(function(x){return x.planet===p.id}).length,
   h=heartPlan(planets,f,p.id,ctx.dst);
  push('planets',{id:'planet:'+p.id,name:p.name,planet:p.id,at:at(p.id,'its own orbit on the base map'),
   speech:'Named job: '+(w.namedJob||p.desc||'recorded planet work')+'. Status '+(w.status||'not in factory state')+
    (w.blocked?'. Blocked: '+w.blocked:'')+'. Natives filed '+(loc.filed||0)+' topics, '+drafts+
    ' warehouse drafts from here, workers '+((w.workers||[]).join(', ')||'none in factory record')+
    '. Heart priority: '+(h.priority||'').replace(/_/g,' ')+' — '+(h.why||'')+'.'})});
 /* drones: task stations, native pools, ship escorts, reserves */
 civ.droneLocations.slice(0,planets.length).forEach(function(d){
  push('drones',{id:'drones:'+d.planet,name:d.name+' Drone Station',planet:d.planet,count:d.taskDrones,
   at:at(d.planet,'drone station northwest of the planet',[-52,-34]),
   speech:d.taskDrones+' task drones, '+d.busy+' working, '+d.free+' free, '+d.brainGuardsSubset+
    ' of them guarding a big-brain fleet (a subset, never double counted). Mindless hands, never destruction.'});
  push('drones',{id:'native-drones:'+d.planet,name:d.name+' native drones',planet:d.planet,count:d.nativeDrones,
   at:at(d.planet,'native drone cluster southwest of the planet',[-38,34]),
   speech:d.nativeDrones+' drones owned by the natives of '+d.name+'. Agents ask through the Planet Heart; they do not command them.'})});
 sh.forEach(function(s){if(!(s.job.droneEscorts||0))return;
  push('drones',{id:'escorts:'+s.job.id,name:s.job.droneEscorts+' escort drones with '+s.job.sku,
   planet:s.job.planet,count:s.job.droneEscorts,at:shipAt(s,'with their recorded ship'),
   speech:'Escorting the sealed manifest '+((s.job.manifest||{}).seal||'')+', '+s.state+'. Custody guard only.'})});
 push('drones',{id:'drones:hq-reserve',name:'Headquarters mass Soldier reserve',planet:'command',
  count:census.massSoldiers,at:at('command','Headquarters reserve in the census',[0,58]),
  speech:census.massSoldiers.toLocaleString()+' mindless mass Soldiers, an aggregate reserve. No Sparks, no personhood claim.'});
 push('drones',{id:'drones:pilot-guards',name:'Pilot station drone guards',planet:null,count:census.stationGuards,
  at:at(null,'four pilot stations; the factory index does not name which station each guard stands at'),
  speech:census.stationGuards+' pilot-station drone guards in the census. Exact station per guard is not in this record, so no spot is invented.'});
 if(census.generatedStaffDrones)push('drones',{id:'drones:generated-staff',name:'Generated staff drones',
  planet:null,count:census.generatedStaffDrones,at:at(null,'live core count, no per-drone place in this index'),
  speech:census.generatedStaffDrones+' generated staff drones from the live core count.'});
 if(census.shellEscorts)push('drones',{id:'drones:shell-escorts',name:'Shell escort drones',planet:'command',
  count:census.shellEscorts,at:at('command','with the Architect Shell',[64,-46]),
  speech:census.shellEscorts+' Shell escorts from the live core count.'});
 /* ships */
 sh.forEach(function(s){push('ships',{id:s.job.id,name:s.job.sku+' ship',planet:s.job.planet,
  at:shipAt(s,'page-open recorded transport'),
  speech:s.label+' '+(s.job.droneEscorts||0)+' drone escorts, sealed manifest '+
   ((s.job.manifest||{}).seal||'')+'. Arrival is never rehearsal, rights, approval or a sale.'})});
 /* big brains */
 fleets.forEach(function(fl){
  push('brains',{id:'brain:'+fl.brain,name:fl.name,planet:fl.to,
   at:fl.phase==='flying'?route('station:'+fl.from,'station:'+fl.to,fl.progress,'page-open fleet leg'):
    at(/visiting/.test(fl.phase)?fl.to:fl.from,'page-open fleet state, '+fl.phase.replace(/_/g,' ')),
   speech:fl.label})});
 /* workers: everybody named, merged, current spot by the honesty ladder */
 var people=trackedPeople(civ),slots={};
 people.forEach(function(p){
  var fl=flights.filter(function(x){return ((x.agent||{}).name||x.agent)===p.name||
    (x.passengers||[]).indexOf(p.name)>=0})[0],
   brain=fleets.filter(function(x){return x.name===p.name})[0],
   ship=sh.filter(function(s){return s.job.agent===p.name&&s.job.kind==='data'})[0],a;
  if(fl)a=route(fl.from,fl.to,fl.progress,'live core flight, page-open movement');
  else if(brain)a=brain.phase==='flying'?route('station:'+brain.from,'station:'+brain.to,brain.progress,'their own big-brain fleet leg'):
   at(/visiting/.test(brain.phase)?brain.to:brain.from,'their own big-brain fleet, '+brain.phase.replace(/_/g,' '));
  else if(ship&&ship.state==='flying')a=route(ship.job.from,ship.job.to,ship.progress,'recorded native-data pickup ship '+ship.job.sku);
  else if(p.status&&p.corePlanet)a=at(p.corePlanet,'live core planet, status '+p.status);
  else if(p.factoryPlanet)a=at(p.factoryPlanet,'factory work assignment, not live GPS');
  else if(p.seat)a=at(p.seat,'new-worker home seat; travels only on a recorded plan or ticket');
  else if(p.corePlanet)a=at(p.corePlanet,'core roster planet');
  else a=at(null,'no planet in any record that names them');
  if(a.kind==='planet'){var n=slots[a.planet]=(slots[a.planet]||0)+1,ang=(n-1)/8*6.283;
   a.offset=[Math.round(Math.cos(ang)*(20+Math.floor((n-1)/8)*9)),Math.round(Math.sin(ang)*(20+Math.floor((n-1)/8)*9))]}
  var seen={};p.assignments.forEach(function(x){seen[x.source+' at '+pname(x.planet)]=1});
  push('workers',{id:'agent:'+p.name,name:p.name,planet:a.planet,at:a,sources:p.sources,
   speech:(p.group?'New Group B worker. ':'')+'Records: '+Object.keys(seen).join('; ')+'.'+
    (p.mentor?' Mentor '+p.mentor+'.':'')+(p.rank?' Rank '+p.rank+'.':'')+
    (p.status?' Status '+p.status+'.':'')+' A named person with a life, never a drone.'})});
 /* natives */
 planets.forEach(function(p){var loc=(f.locals||{})[p.id]||{filed:0,topics:[]},
   h=heartPlan(planets,f,p.id,ctx.dst);
  push('natives',{id:'natives:'+p.id,name:p.name+' natives',planet:p.id,filed:loc.filed||0,
   at:at(p.id,'their home planet; natives are a people, counted as a group, not as invented individuals',[-38,34]),
   speech:'Filed '+(loc.filed||0)+' recorded topics'+((loc.topics||[]).length?': '+loc.topics.slice(0,4).join(', '):' — shelves empty, Ace must bring real data, nothing invented')+
    '. Their own '+NATIVE_DRONES+' drones: '+((h.natives||{}).nativeDroneWork||'')+'. Heart priority '+(h.priority||'').replace(/_/g,' ')+'.'})});
 /* specialty agents + specialty natives, every planet */
 planets.forEach(function(p){var sp=planetSpecialties(planets,f,civ,p.id),gv=planetGovernment(p.id,core);
  sp.agents.forEach(function(x,i){push('specialties',{id:x.id,
   name:(x.name||'Open seat')+' — '+x.role+' ('+p.name+')',planet:p.id,
   at:at(p.id,'specialty seat on their planet',[58,-20+i*16]),speech:x.speech})});
  sp.natives.forEach(function(x,i){push('specialties',{id:x.id,
   name:x.role+' ('+p.name+' natives)',planet:p.id,
   at:at(p.id,'native specialty group under their own '+gv.government,[-64,6+i*16]),speech:x.speech})})});
 /* pipelines + blocked (same recorded things, blocked is a view) */
 pl.forEach(function(x,i){var off=x.kind==='data'?[-16,-46]:x.kind==='cargo'?[16,-46]:[0,48];
  var it=push('pipelines',{id:x.id,name:x.name,planet:x.planet,
   at:at(x.planet,'its home planet; route '+x.route.map(place).join(' to '),off),
   speech:'Status '+x.status.replace(/_/g,' ')+', '+x.recorded+' recorded. Travel goal: '+x.travelGoal+
    '. Workers '+((x.workers||[]).join(', ')||'none recorded')+'. '+x.lore});
  if(/blocked/.test(x.status)){var b=Object.assign({},it);b.category='blocked';items.blocked.push(b)}});
 /* warehouses */
 civ.warehouses.forEach(function(w){
  push('warehouses',{id:w.id,name:w.name,planet:w.planet,
   at:at(w.planet,w.id==='warehouse'?'the warehouse hub':w.id==='dock:proving'?'Proving Ground dock':'planet intake shelf',
    w.id==='warehouse'?[78,52]:[46,30]),
   speech:w.id==='warehouse'?w.drafts+' checked drafts, 0 buyer-ready, 0 sales. Human rehearsal, rights and owner approval still stand.':
    w.id==='dock:proving'?w.waiting+' checked drafts waiting on a human rehearsal. Arrival here is never the rehearsal.':
    'Native filed '+w.nativeFiled+' topics, '+w.draftsFromPlanet+' drafts from this planet in the Orbital Warehouse.'})});
 /* products: every checked draft is its own tap */
 (f.warehouse||[]).forEach(function(w,i){
  push('warehouses',{id:'product:'+w.sku,name:w.title+' ('+w.sku+')',planet:w.planet,climateCategory:'products',
   at:at('command','Orbital Warehouse, made on '+w.planet+' run '+w.run,[78+(i%5)*7,66+Math.floor(i/5)%4*7]),
   speech:'Checked draft, '+w.score_capped+' capped, maker '+w.maker+', checker '+w.checker+
    '. Human rehearsal not done, rights UNKNOWN, not buyer-ready, 0 sales.'})});
 /* trade + treaties, council records only */
 var offers=(cst.treaties||[]).concat(cst.trades||[]),tslots={};
 offers.forEach(function(o){var n=tslots[o.planet]=(tslots[o.planet]||0)+1;
  push('trade',{id:o.id||('offer:'+o.from+'>'+o.to),name:(o.treaty?'Treaty: ':'Trade: ')+o.from+' → '+o.to,
   planet:o.planet||null,accepted:!!o.accepted,
   at:at(o.planet||null,o.planet?'the planet named in the recorded offer':'the offer record names no planet',
    [34+(n-1)*10,-58]),
   speech:o.what+' for ◉'+(o.orbitals||0)+' simulation Orbitals, never dollars. '+
    (o.accepted?'ACCEPTED':'REFUSED — '+(o.reason||'recorded refusal'))+
    '. SEAL-1: '+((o.checker||{}).verdict||'gated')+'. No minting, no sale.'})});
 /* hearts */
 planetHearts(planets,f).forEach(function(h){var plan=heartPlan(planets,f,h.planet,ctx.dst);
  push('hearts',{id:h.id,name:h.name,planet:h.planet,at:at(h.planet,'the small central intelligence of its planet',[18,-30]),
   speech:askHeart(planets,f,h.planet,'status',ctx.dst).answer+' Priority '+(plan.priority||'').replace(/_/g,' ')+'. '+h.limit})});
 /* stations, docks, spaceports */
 nodes(planets).filter(function(n){return ['station','dock','port'].indexOf(n.kind)>=0}).forEach(function(n){
  push('stations',{id:n.id,name:n.name,planet:n.planet,at:at(n.planet,'its fixed node in the pipeline web',[n.dx,n.dy]),
   speech:n.kind.replace('port','spaceport')+' node: data, jobs, cargo, teaching and audit lanes.'})});
 /* traveling: the civilization travel record, as a view */
 (civ.travel||[]).forEach(function(x,i){
  push('traveling',{id:'travel:'+i+':'+(x.cargo||x.agent),name:(x.agent||'recorded movement')+(x.cargo?' with '+x.cargo:''),
   planet:nodePlanet(x.to),at:route(x.from,x.to,x.progress,'civilization travel record'+(x.phase?', '+String(x.phase).replace(/_/g,' '):'')),
   speech:(x.brain?'Big-brain fleet movement, separate fleet. ':x.cargo?'Recorded ship carrying '+x.cargo+'. ':'Live core flight. ')+
    'Movement is page-open recorded transport, never proof of rehearsal, rights or a sale.'})});
 /* Tiny Brains, recorded deployments only */
 (((ctx.tinyBrains||{}).brains)||[]).forEach(function(b){
  push('tinybrains',{id:b.id,name:b.id+' Tiny Brain ('+b.planetName+')',planet:b.planet,
   at:at(b.planet,(b.forced?'forcibly moved next to another Tiny Brain, adjacent slot '+b.slot:
     'the one Tiny Brain covering this planet, no overlap'),[-58,-58+(b.slot||0)*18]),
   speech:b.kind+'. Job: '+b.job+'. Posted because: '+((b.need||{}).why||'recorded need')+
    '. Answers to '+b.answersTo+'. '+b.limit})});
 /* Trail Weather: scent on every pipeline, recorded events only */
 var tw=trailWeather(planets,f,ctx);
 tw.trails.forEach(function(x){var off=x.kind==='data'?[-16,-62]:x.kind==='cargo'?[16,-62]:[0,64];
  push('trails',{id:x.id,name:x.name,planet:x.planet,weather:x.weather,net:x.net,
   sweet:x.sweet,bitter:x.bitter,eligible:x.eligible,
   at:at(x.planet,'scent over its home pipeline; route '+x.route.map(place).join(' to '),off),
   speech:x.speech})});
 tw.behaviors.filter(function(b){return b.named&&b.planet}).forEach(function(b,i){
  push('trails',{id:'behavior:'+b.planet+':'+b.pattern.replace(/ /g,'-'),name:b.name,
   planet:b.planet,weather:'named behavior',net:0,eligible:true,
   at:at(b.planet,'named only where its recorded evidence met threshold',[72,58+i*14]),
   speech:b.speech+' '+b.lore})});
 tw.stone.filter(function(s){return s.built}).forEach(function(s){
  push('trails',{id:s.id,name:'Stone Trail: '+s.pipeline+' '+s.structure,planet:s.planet,
   weather:'stone',net:s.integral,eligible:!s.closed,
   at:at(s.planet,'stone laid where recorded success repeated',[84,-8]),speech:s.speech})});
 tw.wordOfMouth.forEach(function(s,i){
  push('trails',{id:s.id,name:'Word of mouth from '+s.origin,planet:s.origin,
   weather:'word of mouth',net:0,eligible:true,
   at:at(s.origin,'rolling one planet per run on the data trails',[-84,-8+i*10]),speech:s.speech})});
 push('trails',{id:'trail-math',name:'OC Trail Math',planet:'command',weather:'math',net:0,eligible:true,
  at:at('command','the math table at Command HQ',[84,72]),speech:tw.math.speech+' '+tw.math.decay+'.'});
 push('trails',{id:'trail-announcement',name:'Trail Weather announcement',planet:'command',
  weather:'announcement',net:0,eligible:true,at:at('command','feed, radio, ledger and teaching packets',[58,84]),
  speech:tw.announcement.line+' '+tw.announcement.packets.length+' packets to agents, natives, Hearts, TBs and councils.'});
 push('trails',{id:'trail-explorers',name:'Minority Explorers',planet:'command',weather:'explorers',
  net:0,eligible:true,at:at('command','rotating minority, epsilon 0.15',[-58,84]),
  speech:tw.explorers.speech+' '+tw.explorers.explorers.map(function(x){return x.speech}).join(' ')});
 var _pops={};tw.signatures.forEach(function(s){(_pops[s.species]=_pops[s.species]||[]).push({id:s.id,planet:s.planet,active:false})});
 var _src=[];Object.keys(f.locals||{}).forEach(function(pid){((f.locals[pid]||{}).topics||[]).forEach(function(t){_src.push({recorded:t,planet:pid})})});
 var _ne=NATEXP.explore(Object.keys(_pops).map(function(k){return {species:k,members:_pops[k]}}),_src,f.runs||0);
 push('trails',{id:'natural-explorers',name:'Natural Explorers 1%',planet:'command',weather:'explorers',net:0,eligible:true,
  at:at('command','rotating 1% of each species, idle only',[-28,96]),
  speech:_ne.speech+' '+_ne.species.map(function(x){return x.species+' '+x.picked+' of '+x.population}).join(', ')+'. '+_ne.lore});
 var _corp=CORP.corporate(planets,f,{signatures:tw.signatures});
 push('trails',{id:'corporate-model',name:'Corporate Model',planet:'command',weather:'corporate',net:0,eligible:true,
  at:at('command','17 planet companies, councils and departments',[0,-96]),
  speech:_corp.speech+' '+_corp.lore});
 _corp.companies.forEach(function(c){push('trails',{id:'company:'+c.planet,name:c.name,planet:c.planet,weather:'company',net:0,eligible:true,
  at:at(c.planet,'planet company HQ',[96,64]),
  speech:c.departments.length+' departments, budget ◉'+c.finance.budgetOrbitals+', net ◉'+c.finance.netOrbitals+' internal Orbitals, 0 sales. Quarterly: '+c.quarterly.plan+'.'})});
 push('trails',{id:'orbital-energy',name:'Orbital Energy and Healthy Competition',planet:'command',
  weather:'energy',net:0,eligible:true,at:at('command','batteries, receipts and leaderboard',[0,96]),
  speech:tw.energy.speech+' '+tw.competition.speech+' '+tw.energy.lore});
 push('trails',{id:'economy-keepers',name:'Economy Keepers',planet:'command',
  weather:'economy',net:0,eligible:true,at:at('command','Treasury allocation ledger',[28,96]),
  speech:tw.economy.speech+' '+tw.economy.lore});
 var pl2=purposeLedger(planets,f,ctx,tw);
 pl2.entries.forEach(function(e,i){
  push('purpose',{id:e.id,name:e.name,planet:e.planet||'command',category2:e.category,
   at:at(e.planet||'command','Purpose Ledger: '+e.category,[-90+(i%7)*8,90+Math.floor(i/7)%5*7]),
   speech:e.speech})});
 /* Social Media Moon: public safe status/counts/tasks only */
 var _social=SOCIAL.moon(f),_sc=_social.counts;
 function _shown(x){return x===null||x===undefined?'unknown':x}
 push('socialmoon',{id:'social-media-moon',name:'Social Media Moon',planet:'social',
  at:at('social','moon of the Social Media Hub',[82,-72]),speech:_social.speech+' '+_social.history+' '+_social.limit});
 push('socialmoon',{id:'ace-private-social-bridge',name:'Ace Private Social Bridge',planet:'social',
  at:at('social','outside public OC, represented at the Moon dock',[112,-48]),
  speech:_social.policy.bridge+'. '+_social.policy.check+'. '+_social.policy.scope+'. '+_social.policy.private+'.'});
 push('socialmoon',{id:'social-profile',name:'Instagram Profile '+_social.profile,planet:'social',
  at:at('social','profile desk on the Moon',[58,-96]),
  speech:'Profile '+(_social.connections.profile?'connected to Ace':'not connected')+'. Posts '+_shown(_sc.profilePosts)+', new followers '+_shown(_sc.followersNew)+'. Profile by itself; no post or bio change without owner tap.'});
 push('socialmoon',{id:'social-messages-gate',name:'Instagram Messages Gate',planet:'social',
  at:at('social','sealed message gate on the Moon',[104,-92]),
  speech:'Messages '+(_social.connections.messages?'connected':'not connected; separate connection, no DM access claimed')+'. Unread '+_shown(_sc.messagesUnread)+', requests '+_shown(_sc.messageRequests)+'. '+_social.policy.send+'.'});
 push('socialmoon',{id:'social-notifications',name:'Social Notifications',planet:'social',
  at:at('social','notification desk, counts only',[48,-58]),
  speech:_shown(_sc.notificationsUnread)+' unread notifications by safe count. AEO-1 organizes through Ace; no notification text in public OC.'});
 push('socialmoon',{id:'social-comments-likes',name:'Comments and Likes',planet:'social',
  at:at('social','MUSE-9 comments and likes desk',[122,-70]),
  speech:_shown(_sc.commentsNew)+' new comments, '+_shown(_sc.likesNew)+' new likes. Counts only; people and words stay private.'});
 push('socialmoon',{id:'social-leads-drafts',name:'Social Leads and Drafts',planet:'social',
  at:at('social','lead and approval desk',[72,-38]),
  speech:_shown(_sc.leads)+' leads, '+_shown(_sc.drafts)+' drafts, '+_shown(_sc.awaitingApproval)+' awaiting exact owner approval. Draft text never enters OC.'});
 _social.agents.forEach(function(a,i){var mine=_social.tasks.filter(function(x){return x.agent===a.name});
  push('socialmoon',{id:'social-agent:'+a.name,name:a.name+' — '+a.seat,planet:'social',
   at:at('social','named Social Moon seat',[42+i*24,-122]),
   speech:a.job+'. Tasks: '+(mine.map(function(x){return x.kind+' ('+x.status+')'}).join('; ')||'none recorded this run')+'.'})});
 /* Shell + Treasury */
 var shell=architectShell();
 push('shell',{id:'super-seed',name:shell.name,planet:shell.planet,
  at:at(shell.planet,shell.station,[64,-46]),
  speech:'SEEDKEEPER host. Unaffected by freeze, deadlock, loops and the economy. Unlimited repeatable simulation Orbitals. '+shell.limit});
 if(cst.treasury){var v=treasuryView(cst.treasury);
  push('shell',{id:'orbital-treasury',name:'Orbital Treasury',planet:'command',
   at:at('command','the treasury vault at Command HQ',[96,18]),
   speech:v.speech+' Owner or Ace can inject more resources, recorded.'})}
 var primary={};Object.keys(items).forEach(function(k){if(k!=='blocked'&&k!=='traveling'&&k!=='purpose')
  items[k].forEach(function(x){primary[x.id]=1})});
 var counts={all:{count:Object.keys(primary).length,unit:'tracked things (blocked, traveling and purpose are views, not double counted)'},
  planets:{count:c.planets,unit:'planets'},
  drones:{count:c.drones,unit:'drones and mindless units in '+items.drones.length+' tracked pools'},
  ships:{count:c.ships,unit:'recorded ships, '+c.shipsFlying+' flying, '+c.shipsDocked+' docked'},
  brains:{count:c.brainFleets,unit:'separate big-brain fleets, never together'},
  workers:{count:people.length,unit:'named people merged by name: '+c.coreAgents+' old core agents, '+c.newWorkers+' new workers, '+c.factoryAgents+' factory agents in the records'},
  natives:{count:items.natives.length,unit:'planet native groups, '+c.nativesFiledTopics+' recorded topics filed, '+c.nativeDrones+' native drones'},
  pipelines:{count:c.pipelines,unit:'pipelines, '+c.pipelinesWorking+' working'},
  warehouses:{count:c.warehouses,unit:'warehouse places, '+c.warehouseDrafts+' drafts, 0 buyer-ready, 0 sales'},
  blocked:{count:c.pipelinesBlocked,unit:'blocked pipelines; '+c.warehouseDrafts+' drafts also wait on a human, counted in warehouses, not here'},
  trade:{count:offers.length,unit:'recorded trades and treaties, '+offers.filter(function(o){return o.accepted}).length+' accepted, '+offers.filter(function(o){return !o.accepted}).length+' refused, simulation Orbitals only'},
  hearts:{count:c.planetHearts,unit:'Planet Hearts'},
  stations:{count:c.stations+c.docks+c.ports,unit:'nodes: '+c.stations+' stations, '+c.docks+' docks, '+c.ports+' spaceports'},
  traveling:{count:c.traveling,unit:'recorded movements right now'},
  specialties:{count:items.specialties.length,unit:'specialty seats and native groups: 3 domain agent seats and 3 native specialty groups on every planet, named only where records support'},
  tinybrains:{count:items.tinybrains.length,unit:'Tiny Brains deployed, one per covered planet, no overlap unless forcibly moved; tap TB + to deploy another where needed'},
  trails:{count:tw.counts.trails,unit:'pipeline trails, '+tw.counts.withScent+' with recorded scent, '+tw.counts.bright+' bright, '+tw.counts.storm+' storm or frozen, '+tw.counts.namedBehaviors+' named behaviors at threshold, experimental and advisory, gates supreme, 0 sales'},
  purpose:{count:pl2.entries.length,unit:'systems and things with drive, purpose, who it serves, success evidence, failure signal and gates; no decoration without a job'},
  socialmoon:{count:items.socialmoon.length,unit:'Social Media Moon places and named seats; profile '+(_social.connections.profile?'connected to Ace':'not connected')+', messages '+(_social.connections.messages?'connected':'not connected')+', safe counts and generic tasks only, OC never sends'},
  shell:{count:items.shell.length,unit:cst.treasury?'the Architect Shell and the Orbital Treasury':'the Architect Shell; treasury loads with recorded state'}};
 var presets=FILTER_PRESETS.map(function(p){return {id:p.id,label:p.label,icon:p.icon,layers:p.layers.slice(),
   count:counts[p.id].count,unit:counts[p.id].unit,
   speech:p.label+': '+counts[p.id].count.toLocaleString()+' '+counts[p.id].unit+'.'}});
 return {run:f.runs||0,at:now,civ:civ,trailWeather:tw,purposeLedger:pl2,corporate:_corp,socialMoon:_social,presets:presets,counts:counts,items:items,
  people:people,limit:'Recorded state only. Base planets always stay on the map; a filter isolates the overlay. '+
   'Current spot is page-open movement, a live core planet, an assignment, or a home seat — said plainly, never GPS. '+
   'Aggregates are pools, not people. Orbitals never dollars, 0 sales.'}}
function searchFilters(index,q){
 var t=String(q||'').trim().toLowerCase();
 if(!t)return {query:q||'',results:[],speech:'Type a planet, an agent, or any tracked thing.'};
 var pool=[],seen={};
 Object.keys((index||{}).items||{}).forEach(function(k){if(k==='traveling')return;
  index.items[k].forEach(function(x){if(!seen[x.id]){seen[x.id]=1;pool.push(x)}})});
 function score(x){var n=x.name.toLowerCase(),id=String(x.id).toLowerCase();
  if(n===t||id===t||id==='planet:'+t||id==='agent:'+t)return 0;
  if(n.indexOf(t)===0)return 1;
  if(n.indexOf(t)>=0)return 2;
  if(id.indexOf(t)>=0)return 3;
  if(x.planet===t)return 4;
  if(x.category.indexOf(t)>=0||((x.sources||[]).join(' ')).indexOf(t)>=0)return 5;
  return 99}
 var results=pool.map(function(x){return {x:x,s:score(x)}}).filter(function(r){return r.s<99})
  .sort(function(a,b){return a.s-b.s||a.x.name.localeCompare(b.x.name)})
  .slice(0,20).map(function(r){return r.x});
 return {query:q,results:results,
  speech:results.length?results.length+' recorded match'+(results.length===1?'':'es')+' for "'+q+'". Tap one to hear it and see its current spot.':
   'No recorded planet, agent, or tracked thing matches "'+q+'". Nothing invented — check the spelling, or clear the search.'}}

/* FRACTAL MINI PLANETS + SPECIALTIES (Dec 15, 2026, owner order)
   Every planet is a mini version of the larger scale, from recorded state
   only: native government and representatives, mini HQ/Heart, council,
   factory, specialty agents and specialty natives, warehouse, treasury,
   pipelines, drones, training, trade, audit/freeze, feed/lore, and a
   tracking filter for that one planet.
   THE NATIVES CONTROL THE MINI PLANET. Rulers and governments are the
   existing ones in index.html (ADMIN_PERSONAS + GOVERNMENTS, cross-checked
   in the harness; a live core government flip wins over the founding
   default). The Planet Heart represents the natives. Agents and big brains
   ASK, offer trade, or make treaties through the Heart and the government
   procedure — they never command natives or native drones. Specialty seats
   are domain roles: a named worker fills one only where factory or
   new-worker records put them on that planet, an unfilled seat stays open
   plainly, and a domain role is never sold as a recorded title. */
var PLANET_GOV={ /* existing index.html ADMIN_PERSONAS + GOVERNMENTS */
 command:['empire','Empire','Emperor Cassian the Steady','central permit office'],
 social:['democracy','Democracy','Speaker Marisol Bright','public posting and vote'],
 ebook:['tribal','Tribal Council','Chief Speaker Elder Thorn','council quorum'],
 rnd:['communism','Communism','First Secretary Ilya Kade','shared queue'],
 pleasure:['monarchy','Monarchy','King Dario and Queen Selene the Golden','ruler signature'],
 influencer:['democracy','Democracy','Speaker Lumen Vale','public posting and vote'],
 market:['hybrid','Hybrid','Guildmaster-Chair Bram Tally','guild and council signatures'],
 m2m:['communism','Communism','First Secretary Factor One','shared queue'],
 veil:['tribal','Tribal Council','Chief Speaker Mother Static','council quorum'],
 farreach:['monarchy','Monarchy','King Hale and Queen Wren the Far-Sighted','ruler signature'],
 hollow:['tribal','Tribal Council','Chief Speaker Chief Stone','council quorum'],
 assay:['democracy','Democracy','Speaker Verity the True','public posting and vote'],
 proving:['hybrid','Hybrid','Guildmaster-Chair Marlowe the Director','guild and council signatures'],
 almanac:['monarchy','Monarchy','King Orin the Far-Seeing and Queen Mira the True Count','ruler signature'],
 patternry:['hybrid','Hybrid','Guildmistress Maren the Measured','guild and council signatures'],
 printforge:['communism','Communism','First Printer Koss the Patient','shared queue'],
 dropworld:['tribal','Tribal Council','SIFT','council quorum']};
var GOV_PROCEDURE={monarchy:['Monarchy','ruler signature'],empire:['Empire','central permit office'],
 democracy:['Democracy','public posting and vote'],communism:['Communism','shared queue'],
 tribal:['Tribal Council','council quorum'],hybrid:['Hybrid','guild and council signatures']};
var PLANET_SPECIALTIES={ /* domain, agent seats, native specialty groups */
 command:['command and planning',['queue planner','blocker hunter','assignment dispatcher'],['incident filers','escalation keepers','decision-table natives']],
 social:['social evidence and structured data',['structured-data specialist','accessibility checker','draft-only content maker'],['schema harvesters','local-business filers','accessibility natives']],
 ebook:['books and guides',['outline architect','guide drafter','continuity checker'],['chapter filers','source keepers','proof natives']],
 rnd:['experiments and evidence',['experiment designer','evidence analyst','prototype checker'],['lab harvesters','measurement filers','failure-log natives']],
 pleasure:['recovery and rest',['worker-load auditor','rest scheduler','morale checker'],['rest keepers','load watchers','recovery natives']],
 influencer:['short-video drafts, never posting',['shot-list maker','hook specialist','no-post checker'],['scene filers','camera natives','caption keepers']],
 market:['evidence and listing readiness',['evidence auditor','listing packer','no-invented-numbers checker'],['sourced-evidence filers','readiness natives','custody keepers']],
 m2m:['machine schemas',['schema validator','AI-lane checker','packet router'],['schema filers','validation natives','interface keepers']],
 veil:['symbols and story',['symbol designer','story prompter','lore checker'],['symbol filers','story natives','mystery keepers']],
 farreach:['routes and relays',['route planner','convoy scheduler','relay checker'],['route filers','traffic natives','relay keepers']],
 hollow:['depth',['shallow-goods hunter','depth drafter','depth checker'],['depth filers','gap natives','evidence keepers']],
 assay:['provenance and audit',['provenance auditor','hash checker','rights gatekeeper'],['chain-of-custody filers','hash natives','license keepers']],
 proving:['scenario and failure tests',['scenario tester','failure tester','rehearsal custodian'],['test filers','failure natives','gate keepers']],
 almanac:['counts and sealed forecasts',['count keeper','sealed forecaster','later checker'],['count filers','seal natives','calendar keepers']],
 patternry:['patterns and measurement readiness',['pattern specialist','measurement checker','safety gatekeeper'],['pattern filers','material natives','safety keepers']],
 printforge:['print preflight readiness',['preflight specialist','material checker','safety gatekeeper'],['print filers','filament natives','spec keepers']],
 dropworld:['sealed custody',['custody indexer','seal checker','no-external-trade gatekeeper'],['sealed filers','custody natives','quiet keepers']]};
function planetGovernment(pid,core){
 var g=PLANET_GOV[pid];if(!g)return null;
 var live=(((core||{}).gov||{})[pid]||{}).type,type=live&&GOV_PROCEDURE[live]?live:g[0];
 return {planet:pid,type:type,government:GOV_PROCEDURE[type][0],ruler:g[2],
  procedure:GOV_PROCEDURE[type][1],founding:g[1],
  basis:live?'live core government state':'existing founding government in index.html',
  control:'The natives control this planet through their '+GOV_PROCEDURE[type][0]+
   ', represented by '+g[2]+' and the Planet Heart. Agents and big brains ask, offer trade, or make treaties by '+GOV_PROCEDURE[type][1]+' — they never command natives or native drones.'}}
function planetSpecialties(planets,f,civ,pid){
 f=f||{};var p=planets.filter(function(x){return x.id===pid})[0],s=PLANET_SPECIALTIES[pid];
 if(!p||!s)return null;
 var named=(((f.planetWork||{})[pid]||{}).workers||[]).slice();
 (((civ||{}).people||{}).newWorkers||[]).forEach(function(w){
  if((w.seat||w.planet)===pid&&named.indexOf(w.name)<0)named.push(w.name)});
 var loc=(f.locals||{})[pid]||{filed:0,topics:[]};
 return {planet:pid,domain:s[0],
  agents:s[1].map(function(role,i){return {id:'specialty:'+pid+':agent:'+i,role:role,
    name:named[i]||null,open:!named[i],
    speech:(named[i]?named[i]+' sits in the ':'Open seat: the ')+role+' specialty seat on '+p.name+
     ' ('+s[0]+'). '+(named[i]?'Named because the records put them on this planet; the seat is a domain role, not a recorded title.':
     'No record names a worker for it yet, so it stays open plainly.')+
     ' They ask the natives through the Heart; they do not command them.'}}),
  natives:s[2].map(function(role,i){return {id:'specialty:'+pid+':natives:'+i,role:role,
    speech:'The '+role+' of '+p.name+', specialty natives of '+s[0]+'. '+
     (loc.filed?'Their planet filed '+loc.filed+' recorded topics.':'Shelves empty: no recorded data to work yet, nothing invented.')+
     ' They answer to their own government and Heart, with their own '+NATIVE_DRONES+' native drones between them.'}}),
  extraNamed:named.slice(s[1].length)}}
function miniPlanet(planets,f,ctx,pid){
 f=f||{};ctx=ctx||{};
 var p=planets.filter(function(x){return x.id===pid})[0];
 if(!p)return {ok:false,why:'unknown planet; no mini planet invented'};
 var idx=ctx.index||filterIndex(planets,f,ctx),cst=ctx.council||{},core=ctx.core||{},
  w=(f.planetWork||{})[pid]||{},loc=(f.locals||{})[pid]||{filed:0,topics:[]},
  gov=planetGovernment(pid,core),spec=planetSpecialties(planets,f,idx.civ,pid),
  plan=heartPlan(planets,f,pid,ctx.dst),drafts=(f.warehouse||[]).filter(function(x){return x.planet===pid}),
  pl=idx.items.pipelines.filter(function(x){return x.planet===pid}),
  blocked=idx.items.blocked.filter(function(x){return x.planet===pid}),
  trade=idx.items.trade.filter(function(x){return x.planet===pid}),
  workers=idx.items.workers.filter(function(x){return x.planet===pid}),
  drones=idx.items.drones.filter(function(x){return x.planet===pid}),
  shipsHere=idx.items.ships.filter(function(x){return x.planet===pid}),
  brainsHere=idx.items.brains.filter(function(x){return x.planet===pid}),
  names=(w.workers||[]).concat(workers.map(function(x){return x.name})),
  lessons=(f.peerLessons||[]).filter(function(x){return names.indexOf(x.teacher)>=0||
    names.indexOf(x.student)>=0||drafts.some(function(d){return d.sku===x.sku})}),
  skills=Object.keys(f.workerSkills||{}).filter(function(k){return names.indexOf(k)>=0}),
  findings=(f.audits||[]).reduce(function(a,x){return a.concat((x.findings||[])
    .filter(function(y){return y.target===pid}))},[]),
  freezes=(f.freezes||[]).filter(function(x){return x.target===pid||x.planet===pid}),
  budget=cst.treasury?(cst.treasury.planetBudgets||{})[pid]:null,
  hist=(f.planetHistory||[]).slice(-1)[0]||{},
  here={};
 Object.keys(idx.items).forEach(function(k){here[k]=idx.items[k].filter(function(x){return x.planet===pid})});
 var S=[
  {id:'government',label:'🏛 Native government',count:1,
   speech:gov.control+' Government: '+gov.government+' ('+gov.basis+'). Representatives: '+gov.ruler+
    ', the '+p.name+' Heart, and the native specialty groups '+
    spec.natives.map(function(x){return x.role}).join(', ')+'.'},
  {id:'hq',label:'♥ Mini HQ / Heart',count:1,
   speech:askHeart(planets,f,pid,'status',ctx.dst).answer+' Named job: '+(w.namedJob||p.desc||'recorded planet work')+
    '. The Heart represents the natives; it coordinates, it never rules over them, sells, or destroys.'},
  {id:'council',label:'🔐 Mini council',count:1+spec.natives.length,
   speech:'The '+p.name+' council table: '+gov.ruler+', the Heart, and '+spec.natives.length+
    ' native specialty groups, by '+gov.procedure+'. Visiting agents '+
    (workers.map(function(x){return x.name}).join(', ')||'none recorded here')+
    (brainsHere.length?' and big brains '+brainsHere.map(function(x){return x.name}).join(', '):'')+
    ' may ask and offer treaties; the natives decide. Topic right now: '+plan.why+
    '. Deterministic recorded packets, no separate LLM council claimed.'},
  {id:'factory',label:'🏭 Mini factory',count:drafts.length,
   speech:'Status '+(w.status||'not in factory state')+(w.blocked?'. Blocked plainly: '+w.blocked:'')+
    '. Workers '+((w.workers||[]).join(', ')||'none in factory record')+', '+drafts.length+
    ' checked drafts from here, 79 capped, 0 buyer-ready. Recorded topics '+(loc.filed||0)+'.'},
  {id:'specialties',label:'⭐ Specialties',count:spec.agents.length+spec.natives.length,
   speech:'Domain: '+spec.domain+'. Specialty agents: '+spec.agents.map(function(x){
     return (x.name||'open seat')+' — '+x.role}).join('; ')+'. Specialty natives: '+
    spec.natives.map(function(x){return x.role}).join(', ')+'.'},
  {id:'warehouse',label:'🏬 Mini warehouse',count:drafts.length,
   speech:'Intake shelf: natives filed '+(loc.filed||0)+' topics'+((loc.topics||[]).length?': '+loc.topics.slice(0,4).join(', '):'')+
    '. '+drafts.length+' drafts from this planet sit in the Orbital Warehouse waiting on human rehearsal, rights and owner approval. 0 sales.'},
  {id:'treasury',label:'◉ Mini treasury',count:budget==null?0:1,
   speech:budget==null?'No treasury record loaded yet; no balance invented.':
    'Planet budget ◉'+budget.toLocaleString()+' simulation Orbitals, never dollars, inside the Orbital Treasury. '+
    trade.length+' recorded trades or treaties touch this planet. The natives spend by '+gov.procedure+
    '; brains may offer, never mint or take.'},
  {id:'pipelines',label:'🕸 Pipelines',count:pl.length,
   speech:pl.map(function(x){return x.name+' — '+x.spot}).join('; ')+'. '+blocked.length+' blocked.'},
  {id:'drones',label:'🤖 Drones',count:drones.reduce(function(a,x){return a+(x.count||0)},0),
   speech:'120 task drones at the station, '+NATIVE_DRONES+' native drones owned by the natives'+
    (shipsHere.length?', escorts with '+shipsHere.length+' recorded ships from here':'')+
    '. Agents order task drones; native drones they only ask for, through the Heart. Never destruction.'},
  {id:'training',label:'🎓 Training',count:lessons.length,
   speech:lessons.length?lessons.length+' recorded peer lessons touch this planet ('+
     lessons.slice(0,3).map(function(x){return x.teacher+' taught '+x.student}).join('; ')+
     '), skill records for '+skills.length+' of its people. Teach-back and checker gates stand.':
    'No recorded peer lesson touches this planet yet; none invented. Skill records for '+skills.length+' of its people.'},
  {id:'trade',label:'🤝 Trade & treaties',count:trade.length,
   speech:trade.length?trade.map(function(x){return x.name+(x.accepted?' accepted':' refused')}).join('; ')+
     '. Simulation Orbitals inside budgets, SEAL-1 gated, no sale.':
    'No recorded trade or treaty touches this planet yet; none invented.'},
  {id:'audit',label:'🧊 Audit & freeze',count:findings.length+freezes.length,
   speech:findings.length+' recorded Echo audit findings name this planet'+
    (findings.length?' ('+findings.slice(0,3).map(function(x){return x.code}).join(', ')+')':'')+
    ', '+freezes.length+' active freezes here. SEAL-1 gates; a freeze holds the scope at fault, never the natives\' whole lives.'},
  {id:'feed',label:'📰 Feed & lore',count:1,
   speech:plan.feed+' Last recorded planet history run '+(hist.run||f.runs||0)+': '+
    ((hist.blocked||{})[pid]?'blocked — '+hist.blocked[pid]:
     (hist.working||[]).indexOf(pid)>=0?'working':'not listed')+
    '. Lore: a native-controlled mini of the whole civilization, '+gov.government+' under '+gov.ruler+'.'},
  {id:'trails',label:'🌦 Trail Weather',count:(idx.trailWeather?idx.trailWeather.trails.filter(function(x){return x.planet===pid&&x.deposits.length}).length:0),
   speech:(idx.trailWeather?idx.trailWeather.trails.filter(function(x){return x.planet===pid}).map(function(x){return x.speech}).join(' '):'No trail record loaded.')+
    ' Experimental scent from recorded work only; natives, named agents and a deployed TB may sense it, gates and freezes still decide.'},
  {id:'tracking',label:'🔎 Tracking here',count:Object.keys(here).reduce(function(a,k){
     return a+(k==='blocked'||k==='traveling'?0:here[k].length)},0),
   speech:Object.keys(here).map(function(k){return k+' '+here[k].length}).join(', ')+
    '. Tap any tracked thing below to hear its current spot.'}];
 return {ok:true,planet:pid,name:p.name,government:gov,specialties:spec,sections:S,items:here,
  speech:p.name+', a native-controlled mini planet. '+gov.government+', represented by '+gov.ruler+
   ' and the Heart. '+plan.why+'. '+drafts.length+' drafts, '+blocked.length+' blocked pipelines, '+
   trade.length+' trades or treaties, 0 sales.',
  limit:'Recorded state only; domain seats are roles, aggregates are groups, Orbitals never dollars.'}}
function miniPlanets(planets,f,ctx){
 ctx=ctx||{};var idx=ctx.index||filterIndex(planets,f,ctx);
 return planets.map(function(p){return miniPlanet(planets,f,Object.assign({},ctx,{index:idx}),p.id)})}

/* TINY BRAINS — TBs (Dec 15, 2026, owner order)
   One tap deploys another TB where it is needed and uncovered. A TB is a
   tiny deterministic tree plus that planet's skill adapter, a helper to
   the Planet Heart — not an LLM, not a Spark person, and it answers to the
   natives' government. NO OVERLAP: one TB covers one planet and the button
   never puts a second TB on a covered planet. The only exception is a
   forcible move: the owner may force a TB next to another, recorded as
   forced, in the adjacent slot. Need is scored from recorded state only
   (blocked pipelines, empty shelves, open specialty seats, drafts,
   physical block); all covered means the button says so and invents no
   posting. History: founded Dec 15, 2026 with the filter map; no earlier
   TB past is claimed. */
var TB_LORE='Founded Dec 15, 2026: the Tiny Brain button began posting one tiny deterministic helper at a time to the neediest uncovered planet, never overlapping, under the natives and their Heart.';
function createTinyBrainState(){return {version:1,seq:0,brains:[],history:[],lore:[TB_LORE],feed:[]}}
function tinyBrainNeeds(planets,f,ctx){
 f=f||{};ctx=ctx||{};var pl=planetPipelines(planets,f);
 return planets.map(function(p,i){var w=(f.planetWork||{})[p.id]||{},loc=(f.locals||{})[p.id]||{filed:0},
   blocked=pl.filter(function(x){return x.planet===p.id&&/blocked/.test(x.status)}),
   drafts=(f.warehouse||[]).filter(function(x){return x.planet===p.id}).length,
   spec=planetSpecialties(planets,f,ctx.civ,p.id),
   open=spec?spec.agents.filter(function(x){return x.open}).length:0,
   why=[];
  if(blocked.length)why.push(blocked.length+' blocked pipeline'+(blocked.length>1?'s':''));
  if(!loc.filed)why.push('empty native shelves, data needed');
  if(open)why.push(open+' open specialty seat'+(open>1?'s':''));
  if(drafts)why.push(drafts+' drafts waiting on a human');
  if(/blocked|physical/.test(w.status||''))why.push('physical block: '+(w.blocked||w.status));
  return {planet:p.id,name:p.name,order:i,blocked:blocked.length,filed:loc.filed||0,openSeats:open,
   drafts:drafts,score:blocked.length*3+(!loc.filed?4:0)+open*2+drafts+(/blocked|physical/.test(w.status||'')?2:0),
   why:why.join(', ')||'steady; coverage only',
   job:!loc.filed?'ready the native intake and list exactly what recorded data Ace must bring':
    blocked.length?'watch the blocked pipeline and report the honest blocker':
    drafts?'keep the rehearsal queue and custody tidy':'index, check and report recorded work'}})
  .sort(function(a,b){return b.score-a.score||a.order-b.order})}
function tinyBrainCoverage(planets,st){
 st=st||createTinyBrainState();var covered={};
 (st.brains||[]).forEach(function(b){covered[b.planet]=(covered[b.planet]||0)+1});
 return {deployed:(st.brains||[]).length,covered:Object.keys(covered),
  uncovered:planets.map(function(p){return p.id}).filter(function(id){return !covered[id]}),
  overlaps:Object.keys(covered).filter(function(k){return covered[k]>1}),
  forced:(st.brains||[]).filter(function(b){return b.forced}).length}}
function deployTinyBrain(planets,f,st,ctx,now){
 st=st||createTinyBrainState();st.brains=st.brains||[];st.history=st.history||[];st.feed=st.feed||[];
 if(!f||!f.planetWork)return {ok:false,refused:true,why:'No recorded factory state; no Tiny Brain posting invented.'};
 var cov=tinyBrainCoverage(planets,st),
  need=tinyBrainNeeds(planets,f,ctx).filter(function(x){return cov.uncovered.indexOf(x.planet)>=0})[0];
 if(!need)return {ok:false,refused:true,covered:cov.covered.length,
  why:'Every planet already has a Tiny Brain. No overlap: the button posts nothing. Only a forcible move can put one next to another.'};
 var gov=planetGovernment(need.planet,(ctx||{}).core),
  b={id:'TB-'+('0'+(++st.seq)).slice(-2),planet:need.planet,planetName:need.name,slot:0,forced:false,
   kind:'tiny deterministic tree + planet skill adapter, not an LLM',need:need,at:now||null,
   answersTo:gov.ruler+' and the '+need.name+' Heart ('+gov.government+')',
   job:need.job,limit:'Helper to the natives; asks, never commands. No Spark, no destruction, no spend, publish, price, rehearsal or sale.',
   lore:TB_LORE};
 st.brains.push(b);
 var line='🧩 '+b.id+' deployed to '+need.name+' — neediest uncovered planet ('+need.why+'). Job: '+need.job+'. No overlap.';
 st.history.push({at:now||null,event:'deploy',id:b.id,planet:b.planet,why:need.why,line:line});
 st.feed.push(line);if(st.lore.indexOf(TB_LORE)<0)st.lore.push(TB_LORE);
 return {ok:true,brain:b,coverage:tinyBrainCoverage(planets,st),speech:line+' It answers to '+b.answersTo+'.'}}
function moveTinyBrain(planets,st,id,pid,opts,now){
 opts=opts||{};var b=(st.brains||[]).filter(function(x){return x.id===id})[0];
 if(!b)return {ok:false,refused:true,why:'Unknown Tiny Brain.'};
 if(!planets.some(function(p){return p.id===pid}))return {ok:false,refused:true,why:'Unknown planet.'};
 var others=st.brains.filter(function(x){return x.planet===pid&&x.id!==id});
 if(others.length&&opts.force!==true)
  return {ok:false,refused:true,why:pid+' already has '+others.map(function(x){return x.id}).join(', ')+'. No overlap unless forcibly moved next to one.'};
 var from=b.planet;b.planet=pid;
 b.planetName=(planets.filter(function(p){return p.id===pid})[0]||{}).name;
 b.slot=others.length?others.length:0;b.forced=!!others.length;
 var line='🧩 '+b.id+' '+(b.forced?'FORCIBLY moved next to '+others.map(function(x){return x.id}).join(', ')+' on ':'moved to ')+b.planetName+' (from '+from+'), recorded.';
 st.history.push({at:now||null,event:b.forced?'forced_move':'move',id:b.id,from:from,planet:pid,line:line});
 st.feed.push(line);
 return {ok:true,brain:b,coverage:tinyBrainCoverage(planets,st),speech:line}}

/* ── OVERLAP WINDOW, Dec 16 2026 12:25 AM PST ──
 One filter window for US too, inside the existing FILTER panel; same
 interface and layout. Type numbers into a formula, put overlapping
 things together, cross-reference who was doing what and what was doing
 what at that time. Safe parser only: known keys, numbers and names,
 never eval. Orbit math is the engine's own: angle += speed*60 per
 1-second tick, y squashed 0.55. Recorded files decide gates, packets
 and criteria; anything not recorded says UNKNOWN. */
function parseOverlapFormula(text){
 var f={tick:0,distance:200,angle:null,planets:null,layers:['gates','routes','criteria','packets','success','time'],shrinking:null};
 var toks=String(text||'').trim().split(/\s+/).filter(Boolean);
 for(var i=0;i<toks.length;i++){var m=toks[i].match(/^([a-z]+)(=|<|<=)([A-Za-z0-9,.\-]+)$/);
  if(!m)return {ok:false,why:'I do not understand "'+toks[i]+'". Example: tick=1000 distance<200 shrinking=true'};
  var k=m[1],v=m[3];
  if(k==='tick'||k==='time'||k==='seconds'){f.tick=+v;if(!isFinite(f.tick)||f.tick<-100000||f.tick>1000000)return {ok:false,why:'tick must be a number'}}
  else if(k==='distance'){f.distance=+v;if(!isFinite(f.distance)||f.distance<0||f.distance>3000)return {ok:false,why:'distance must be 0 to 3000'}}
  else if(k==='angle'){f.angle=+v;if(!isFinite(f.angle)||f.angle<0||f.angle>3.2)return {ok:false,why:'angle must be 0 to 3.2 radians'}}
  else if(k==='planets')f.planets=v.toLowerCase().split(',');
  else if(k==='layers')f.layers=v.toLowerCase().split(',');
  else if(k==='shrinking')f.shrinking=(v==='true'?true:v==='false'?false:null);
  else return {ok:false,why:'Unknown formula word "'+k+'". Use tick, distance, angle, planets, layers, shrinking.'}}
 return {ok:true,formula:f}}
function overlapWindow(planets,text,data){
 var p=parseOverlapFormula(text);if(!p.ok)return p;var f=p.formula;
 data=data||{};var lay=data.overlaysTick0||{},moments=((data.pictureIndex||{}).recordedMoments)||[];
 function ang(x,t){return x.angle+x.speed*60*t}
 function pos(x,t){if(!x.orbit)return {x:0,y:0};var a=ang(x,t);
  return {x:Math.cos(a)*x.orbit,y:Math.sin(a)*x.orbit*0.55}}
 function dist(a,b,t){var u=pos(a,t),v=pos(b,t);return Math.hypot(v.x-u.x,v.y-u.y)}
 var list=planets.filter(function(x){return !f.planets||f.planets.indexOf(x.id)>-1});
 if(f.planets&&list.length!==f.planets.length)return {ok:false,why:'Unknown planet in formula. Nothing invented.'};
 var rows=[];
 for(var i=0;i<list.length;i++)for(var j=i+1;j<list.length;j++){
  var a=list[i],b=list[j],d=dist(a,b,f.tick),rate=dist(a,b,f.tick+1)-d;
  var gap=Math.abs(((ang(a,f.tick)-ang(b,f.tick)+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI);
  if(d>f.distance||(f.angle!==null&&gap>f.angle)||(f.shrinking!==null&&(rate<0)!==f.shrinking))continue;
  function side(x){var o=lay[x.id]||{},out={planet:x.id,name:x.name,code:o.code||'UNKNOWN',
    angle:+(ang(x,f.tick)%(2*Math.PI)).toFixed(4),who:o.who||'UNKNOWN',
    colorShift:((data.colorShift||{}).planets||{})[x.id]?{shiftedHex:data.colorShift.planets[x.id].shiftedHex,band:data.colorShift.planets[x.id].productivityBand,processes:data.colorShift.planets[x.id].numbers.processes,words:data.colorShift.planets[x.id].words}:'UNKNOWN'};
   f.layers.forEach(function(k){out[k]=o[k]===undefined?'UNKNOWN':o[k]});return out}
  var seen=moments.filter(function(m){return m.route&&m.route.indexOf(a.id)>-1&&m.route.indexOf(b.id)>-1})
   .map(function(m){return {id:m.id,label:m.label,at:m.at||'UNKNOWN',route:m.route,packetColor:m.packetColor}});
  rows.push({pair:[a.id,b.id],names:[a.name,b.name],tick:f.tick,distance:+d.toFixed(2),
   ratePerTick:+rate.toFixed(5),shrinking:rate<0,angleGap:+gap.toFixed(4),
   transitTicks:Math.max(2,Math.round(d/16)),a:side(a),b:side(b),
   recordedMomentsTogether:seen,
   whoAtExactTick:'UNKNOWN unless a recorded moment names it; triads and packets above are the recorded file',
   speech:a.name+' and '+b.name+'. Distance '+Math.round(d)+' units at tick '+f.tick+', '+
    (rate<0?'shrinking':'growing')+'. Gates '+((lay[a.id]||{}).gates||'UNKNOWN')+' and '+
    ((lay[b.id]||{}).gates||'UNKNOWN')+'. '+seen.length+' recorded moments together.'})}
 rows.sort(function(x,y){return x.distance-y.distance});
 return {ok:true,formula:f,rows:rows,
  files:{pictures:((data.pictureIndex||{}).pictures)||[],colorFiles:data.colorFiles||[],
   moments:moments.length},
  speech:'Overlap window. Tick '+f.tick+', distance under '+f.distance+'. '+rows.length+
   ' overlapping pairs. Tap any pair to hear who, gates, packets and recorded moments. UNKNOWN stays UNKNOWN.'}}


/* ── CINEMATIC DISPLAY FILTER + universal filter, Dec 16 2026 7:24-7:25 AM PST ──
   Selectable inside the existing FILTER system. Off = normal display, same
   interface. On = recorded actions woven cinematic. Safe parser, never eval.
   Recorded vs live honest; motion is never production proof. */
var UNIVERSAL_KEYS=['system','status','who','planet','gate','n','score','uncertainty','distance','tick','when','kind','text','sku'];
function parseUniversalFilter(text){
 var terms=[],toks=String(text||'').trim().split(/\s+/).filter(Boolean);
 for(var i=0;i<toks.length;i++){var m=toks[i].match(/^([a-z]+)(<=|>=|!=|=|<|>|~)([A-Za-z0-9_.,:\-]+)$/);
  if(!m)return {ok:false,why:'I do not understand "'+toks[i]+'". Example: system=cargo planet=assay'};
  if(UNIVERSAL_KEYS.indexOf(m[1])<0)return {ok:false,why:'Unknown filter word '+m[1]+'. Use '+UNIVERSAL_KEYS.join(', ')+'.'};
  terms.push({key:m[1],op:m[2],value:m[3]})}
 return {ok:true,terms:terms,eval:false}}
function universalFilter(rows,text){
 var p=parseUniversalFilter(text);if(!p.ok)return p;
 function match(r){if(r.planet==='dropworld')return false;
  return p.terms.every(function(t){var raw=r[t.key]===undefined?'UNKNOWN':r[t.key];
   if(t.op==='~')return String(raw).toLowerCase().indexOf(t.value.toLowerCase())>=0||
     String(r.text||'').toLowerCase().indexOf(t.value.toLowerCase())>=0;
   var a=parseFloat(raw),b=parseFloat(t.value),num=isFinite(a)&&isFinite(b)&&String(raw).trim()!==''&&/^-?\d/.test(String(raw));
   if(!num){a=String(raw).toLowerCase();b=t.value.toLowerCase()}
   if(t.op==='=')return a===b;if(t.op==='!=')return a!==b;
   if(!num)return false;
   return t.op==='<'?a<b:t.op==='<='?a<=b:t.op==='>'?a>b:a>=b})}
 var out=(rows||[]).filter(match);
 return {ok:true,formula:text,count:out.length,rows:out.slice(0,50),eval:false,
  speech:'Filter '+text+'. '+out.length+' recorded results. UNKNOWN stays UNKNOWN. Sealed and private contents omitted.'}}
function cinematicActions(data,local){
 var a=((data&&data.actions)||[]).concat(local||[]);
 return a.filter(function(x){return x.planet!=='dropworld'}).map(function(x){
  return {id:x.id,kind:x.kind,planet:x.planet||'command',text:x.text,label:x.label||'recorded',
   icon:{iceman:'🧊',temperature:'🌡',cargo:'📦',bid:'🤝',librarian:'📚',rd:'🔬',teacher:'🎓',gate:'🚦',filter:'🎬',history:'📜'}[x.kind]||'✦',
   speech:(x.label||'recorded')+'. '+x.text+' Motion is display only, never production proof.'}})}

/* Sleek swarm dashboard, Dec 16 2026 7:29-7:33 AM PST. Inside Cinematic
   Display Filter ON only. Planet hue/lightness/gate ring never change;
   agent state is outer glow and label only. Recorded, motion is not proof. */
var AGENT_STATE_COLORS={idle:'#22d3ee',active:'#10b981',rerouting:'#f59e0b',error:'#e11d48'};
function dashboardGraph(data,filter){
 var d=(data&&data.dashboard)||{},f=filter||{};
 function on(n){return (!f.status||n.state===f.status)&&(!f.role||String(n.role).toLowerCase().indexOf(f.role.toLowerCase())>=0)&&
  (!f.task||String(n.task).toLowerCase().indexOf(String(f.task).toLowerCase())>=0)&&(!f.agent||n.id.toLowerCase()===String(f.agent).toLowerCase())}
 return {nodes:(d.nodes||[]).slice(0,24).map(function(n){return Object.assign({},n,
   {spotlight:on(n),opacity:on(n)?1:.15,stateColor:AGENT_STATE_COLORS[n.state]||'#22d3ee'})}),
  edges:(d.edges||[]).slice(0,40),ships:(d.ships||[]).filter(function(x){return !x.sealed}),
  checkpoints:d.checkpoints||[],crate:d.crate,caps:d.caps,
  speech:'Swarm dashboard. Central orchestrator, orbiting agents, recorded packets, cargo ships and Hearth Crate. Motion is never production proof.'}}
function commandPalette(text){
 var f={},bad=null;String(text||'').trim().split(/\s+/).filter(Boolean).forEach(function(t){
  var m=t.match(/^(status|agent|role|task|ship|crate):([A-Za-z0-9_\-:]+)$/);
  if(!m)bad=t;else f[m[1]]=m[2]});
 return bad?{ok:false,why:'Use status:active agent:QUILL ship:assay crate:hearth'}:{ok:true,filter:f,eval:false}}
function temperatureWord(v){return v==='auto'?'Auto':v<=48?'Cold and exact':v>=68?'Hot and creative':'Balanced'}


var api={dashboardGraph:dashboardGraph,commandPalette:commandPalette,AGENT_STATE_COLORS:AGENT_STATE_COLORS,parseUniversalFilter:parseUniversalFilter,universalFilter:universalFilter,cinematicActions:cinematicActions,temperatureWord:temperatureWord,parseOverlapFormula:parseOverlapFormula,overlapWindow:overlapWindow,socialMoon:SOCIAL,corporate:CORP,naturalExplorers:NATEXP,climateChip:CHIP,TRAIL:TRAIL,trailCheckedDraft:trailCheckedDraft,trailDeposits:trailDeposits,trailStrength:trailStrength,trailWeather:trailWeather,senseTrail:senseTrail,trailBehaviors:trailBehaviors,trailTraitCross:trailTraitCross,trailStormDrills:trailStormDrills,trailSignature:trailSignature,trailSignatures:trailSignatures,trailTranslators:trailTranslators,readTrail:readTrail,stoneTrails:stoneTrails,trailExplorers:trailExplorers,wordOfMouth:wordOfMouth,trailMath:trailMath,trailAnnouncement:trailAnnouncement,purposeLedger:purposeLedger,ENERGY:ENERGY,orbitalEnergy:orbitalEnergy,transferEnergy:transferEnergy,healthyCompetition:healthyCompetition,ECONOMY:ECONOMY,economyKeepers:economyKeepers,TB_LORE:TB_LORE,createTinyBrainState:createTinyBrainState,tinyBrainNeeds:tinyBrainNeeds,tinyBrainCoverage:tinyBrainCoverage,deployTinyBrain:deployTinyBrain,moveTinyBrain:moveTinyBrain,PLANET_GOV:PLANET_GOV,PLANET_SPECIALTIES:PLANET_SPECIALTIES,planetGovernment:planetGovernment,planetSpecialties:planetSpecialties,miniPlanet:miniPlanet,miniPlanets:miniPlanets,FILTER_LAYERS:FILTER_LAYERS,FILTER_PRESETS:FILTER_PRESETS,applyFilter:applyFilter,trackedPeople:trackedPeople,filterIndex:filterIndex,searchFilters:searchFilters,TRADE:TRADE,economyTrade:economyTrade,COUNCIL:COUNCIL,TREASURY:TREASURY,brainKnowledge:brainKnowledge,createCouncilState:createCouncilState,ensureTreasury:ensureTreasury,opsPerRun:opsPerRun,treasuryView:treasuryView,injectResources:injectResources,architectShell:architectShell,shellEffect:shellEffect,resolveDeadlock:resolveDeadlock,atlasOrder:atlasOrder,brainCouncil:brainCouncil,councilSpeech:councilSpeech,CIV_LAYERS:CIV_LAYERS,civilizationIndex:civilizationIndex,BRAINS:BRAINS,BRAIN_CFG:BRAIN_CFG,brainStop:brainStop,brainTour:brainTour,brainJobs:brainJobs,createBrainState:createBrainState,brainFleets:brainFleets,brainSpeech:brainSpeech,CAP:CAP,droneCensus:droneCensus,DRONE_CFG:DRONE_CFG,droneStations:droneStations,createDroneState:createDroneState,taskDrones:taskDrones,finishDroneTask:finishDroneTask,dronesBusy:dronesBusy,NATIVE_DRONES:NATIVE_DRONES,HEART:HEART,planetHearts:planetHearts,heartPlan:heartPlan,askHeart:askHeart,heartFeed:heartFeed,nodes:nodes,lanes:lanes,jobsFromFactory:jobsFromFactory,
 createState:createState,advance:advance,ships:ships,status:status,planetPipelines:planetPipelines,feedback:feedback};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}

/* ── browser overlay on the main map ── */
function boot(){
 if(!root.OC||!root.OC.planets||!root.OC.planetPos)return setTimeout(boot,300);
 var wrap=document.getElementById('mapWrap'),base=document.getElementById('starmap');
 if(!wrap||!base)return;
 var cv=document.createElement('canvas');cv.id='webPipelines';
 cv.style.cssText='position:absolute;inset:0;width:100%;height:100%;pointer-events:none';
 if(getComputedStyle(wrap).position==='static')wrap.style.position='relative';
 wrap.appendChild(cv);
 var legend=document.createElement('button');legend.id='webLegend';
 legend.style.cssText='position:absolute;left:8px;bottom:8px;z-index:5;background:rgba(5,12,28,.88);color:#cfe9ff;border:1px solid #24507a;border-radius:10px;padding:7px 10px;font:11px monospace;text-align:left';
 legend.textContent='🕸 PIPELINE WEB — loading recorded jobs…';wrap.appendChild(legend);
 var droneBtn=document.createElement('button');droneBtn.id='droneCount';
 droneBtn.style.cssText='position:absolute;right:8px;bottom:8px;z-index:5;background:rgba(20,8,36,.9);color:#e6ccff;border:1px solid #6b3fa0;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 droneBtn.textContent='🤖 DRONES …';wrap.appendChild(droneBtn);
 var brainBtn=document.createElement('button');brainBtn.id='brainFleets';
 brainBtn.style.cssText='position:absolute;right:8px;top:8px;z-index:5;background:rgba(28,20,4,.92);color:#ffe9a8;border:1px solid #a8862a;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 brainBtn.textContent='🧠 BIG-BRAIN FLEETS';wrap.appendChild(brainBtn);
 var civBtn=document.createElement('button');civBtn.id='civIndex';
 civBtn.style.cssText='position:absolute;left:8px;top:8px;z-index:6;background:rgba(4,20,16,.92);color:#a8ffe0;border:1px solid #2a7a5f;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 civBtn.textContent='🏙 CIVILIZATION INDEX';wrap.appendChild(civBtn);
 var civPanel=document.createElement('div');civPanel.id='civPanel';
 civPanel.style.cssText='display:none;position:absolute;left:8px;top:46px;z-index:7;max-width:88%;max-height:72%;overflow:auto;background:rgba(3,10,24,.96);color:#d8f2ff;border:1px solid #2a7a5f;border-radius:12px;padding:10px;font:12px monospace;white-space:pre-wrap';
 wrap.appendChild(civPanel);
 var councilBtn=document.createElement('button');councilBtn.id='brainCouncil';
 councilBtn.style.cssText='position:absolute;left:50%;transform:translateX(-50%);bottom:8px;z-index:6;background:rgba(24,10,36,.94);color:#f0d8ff;border:1px solid #a86bd8;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 councilBtn.textContent='🔐 BRAINS · ◉ TREASURY';wrap.appendChild(councilBtn);
 var councilPanel=document.createElement('div');councilPanel.id='councilPanel';
 councilPanel.style.cssText='display:none;position:absolute;left:8px;right:8px;bottom:46px;z-index:8;max-height:72%;overflow:auto;background:rgba(12,4,26,.97);color:#f2e4ff;border:1px solid #a86bd8;border-radius:12px;padding:10px;font:12px monospace;white-space:pre-wrap';
 wrap.appendChild(councilPanel);
 var filterBtn=document.createElement('button');filterBtn.id='filterMap';
 filterBtn.style.cssText='position:absolute;left:50%;transform:translateX(-50%);top:8px;z-index:9;background:rgba(6,18,36,.95);color:#ffe9a8;border:2px solid #ffd700;border-radius:10px;padding:7px 12px;font:bold 13px monospace';
 filterBtn.textContent='🔎 FILTER · All';wrap.appendChild(filterBtn);
 var filterPanel=document.createElement('div');filterPanel.id='filterPanel';
 filterPanel.style.cssText='display:none;position:absolute;left:8px;right:8px;top:46px;z-index:10;max-height:66%;overflow:auto;background:rgba(3,10,24,.97);color:#d8f2ff;border:1px solid #ffd700;border-radius:12px;padding:10px;font:12px monospace';
 wrap.appendChild(filterPanel);
 var tbBtn=document.createElement('button');tbBtn.id='tinyBrainBtn';
 tbBtn.style.cssText='position:absolute;right:8px;top:46px;z-index:9;background:rgba(8,26,20,.95);color:#a8ffe0;border:2px solid #3cffb0;border-radius:10px;padding:7px 10px;font:bold 12px monospace';
 tbBtn.textContent='🧩 TB +';wrap.appendChild(tbBtn);
 function liveCore(){var c={};try{var k=root.OC7.creation.counts();
   c.massSoldiers=k.massSoldiers;c.workerDrones=k.workerDrones;c.droneSoldiers=k.droneSoldiers}catch(e){}
  try{c.stationGuards=root.OC7.bank.fleet().guards.reduce(function(a,g){return a+g.count},0)}catch(e){}
  try{c.shellEscorts=root.OC7.driverBodies.bodies().reduce(function(a,b){return a+((b.escorts||[]).length)},0)}catch(e){}
  return c}
 var planets=root.OC.planets,N=nodes(planets),L=lanes(planets),byId={};
 N.forEach(function(n){byId[n.id]=n});
 var LAY=applyFilter('all').layers,FILTER=applyFilter('all'),HL=null,filterQuery='',filterCache=null,miniPid=null;
 var overlapOpen=false,overlapFormula='tick=0 distance<200',overlapData=null;
 var cinematicOn=false,diagOpen=false,diagData=null,moreData=null,orchData=null,dashFilter={},dashZoom=1,systemTemp='auto',icemanLocal=[];
 try{cinematicOn=localStorage.getItem('OC7_CINEMATIC_FILTER')==='on';
  systemTemp=JSON.parse(localStorage.getItem('OC7_SYSTEM_TEMPERATURE')||'"auto"');
  icemanLocal=JSON.parse(localStorage.getItem('OC7_ICEMAN_ACTIONS')||'[]')}catch(e){}
 function loadMore(done){if(moreData)return done(moreData);
  fetch('factory/swarm_24_more.json',{cache:'no-store'}).then(function(r){return r.json()})
   .then(function(d){moreData=d;done(d)}).catch(function(){done(null)})}
 function loadOrch(done){if(orchData)return done(orchData);
  fetch('factory/master_orchestrator.json',{cache:'no-store'}).then(function(r){return r.json()})
   .then(function(d){orchData=d;done(d)}).catch(function(){done(null)})}
 if(cinematicOn){loadMore(function(){});loadOrch(function(){})}
 var jobs=[],factory={},st=createState(),dst=createDroneState(),bst=createBrainState(),cst=createCouncilState(),tst=createTinyBrainState();
 try{var traw=localStorage.getItem('OC7_TINY_BRAINS');if(traw)tst=JSON.parse(traw)}catch(e){}
 function saveTB(){try{localStorage.setItem('OC7_TINY_BRAINS',JSON.stringify(tst))}catch(e){}}
 try{var craw=localStorage.getItem('OC7_BRAIN_COUNCIL');if(craw)cst=JSON.parse(craw)}catch(e){}
 function saveCouncil(){try{localStorage.setItem('OC7_BRAIN_COUNCIL',JSON.stringify(cst))}catch(e){}}
 try{var braw=localStorage.getItem('OC7_BRAIN_FLEETS');if(braw)bst=JSON.parse(braw)}catch(e){}
 function saveBrains(){try{localStorage.setItem('OC7_BRAIN_FLEETS',JSON.stringify(bst))}catch(e){}}
 try{var draw2=localStorage.getItem('OC7_DRONE_STATIONS');if(draw2)dst=JSON.parse(draw2)}catch(e){}
 function saveDrones(){try{localStorage.setItem('OC7_DRONE_STATIONS',JSON.stringify(dst))}catch(e){}}
 try{var raw=localStorage.getItem('OC7_WEB_PIPELINES');if(raw)st=JSON.parse(raw)}catch(e){}
 function save(){try{localStorage.setItem('OC7_WEB_PIPELINES',JSON.stringify(st))}catch(e){}}
 function speak(t){if(root.OC7&&root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(t);
  legend.textContent='🕸 '+t}
 fetch('factory/state.json',{cache:'no-store'}).then(function(r){return r.json()})
  .then(function(f){factory=f;jobs=jobsFromFactory(f);advance(st,jobs,Date.now());save();
   var before=(cst.feed||[]).length;brainCouncil(planets,factory,cst,null,Date.now(),{scrapers:((root.OC7&&root.OC7.X&&root.OC7.X.scrapers)||(root.OC7&&root.OC7.scrapers)||[])});saveCouncil();
   (cst.feed||[]).slice(before).forEach(function(l){try{root.OC.feed('sys',l)}catch(e){}});
   try{if(!localStorage.getItem('OC7_TRAIL_WEATHER_ANNOUNCED')){
    root.OC.feed('sys',trailWeather(planets,factory,{tinyBrains:tst}).announcement.line);
    localStorage.setItem('OC7_TRAIL_WEATHER_ANNOUNCED','2026-12-15')}}catch(e){}})
  .catch(function(){legend.textContent='🕸 PIPELINE WEB — no factory state reachable, no ships invented'});
 function pos(n,scale){var p=planets.filter(function(x){return x.id===n.planet})[0];
  var b=root.OC.planetPos(p);return {x:b.x+n.dx*scale,y:b.y+n.dy*scale}}
 var hits=[];
 function draw(){
  requestAnimationFrame(draw);
  var view=document.getElementById('v-map');
  if(view&&!view.classList.contains('on'))return;
  if(cv.width!==base.width||cv.height!==base.height){cv.width=base.width;cv.height=base.height}
  var g=cv.getContext('2d');g.clearRect(0,0,cv.width,cv.height);
  var now=Date.now(),caps=root.__OC_EDGE_CAPS||{};
  if(caps.frameMs&&draw._f&&now-draw._f<caps.frameMs)return;draw._f=now;
  var scale=Math.min(1.4,Math.max(.55,cv.width/1100));
  advance(st,jobs,now);
  if(LAY.pipelines)L.forEach(function(l){var a=pos(byId[l.from],scale),b=pos(byId[l.to],scale);
   g.strokeStyle=LANE_COLORS[l.kind];g.lineWidth=l.kind==='cargo'?1.2:.8;
   g.beginPath();g.moveTo(a.x,a.y);g.lineTo(b.x,b.y);g.stroke()});
  hits=[];
  N.forEach(function(n){if(n.kind==='planet')return;
   if(n.kind==='warehouse'?!LAY.warehouses:!LAY.stations)return;var p=pos(n,scale);
   g.fillStyle=n.kind==='warehouse'?'#ffd700':n.kind==='station'?'#7fd4ff':
    n.kind==='dock'?'#3cffb0':'#ffb020';
   var r=(n.kind==='warehouse'?7:4)*scale;
   if(n.kind==='station'){g.beginPath();g.arc(p.x,p.y,r,0,7);g.fill();
    g.strokeStyle='rgba(127,212,255,.8)';g.beginPath();g.arc(p.x,p.y,r+4*scale,0,7);g.stroke()}
   else if(n.kind==='dock')g.fillRect(p.x-r,p.y-r*.6,r*2,r*1.2);
   else if(n.kind==='port'){g.beginPath();g.moveTo(p.x,p.y-r-2);g.lineTo(p.x+r+2,p.y+r);g.lineTo(p.x-r-2,p.y+r);g.closePath();g.fill()}
   else{g.fillRect(p.x-r,p.y-r,r*2,r*2);g.fillStyle='#ffd700';g.font='bold '+(9*scale)+'px monospace';
    g.textAlign='center';g.fillText('WAREHOUSE',p.x,p.y-r-5)}
   hits.push({x:p.x,y:p.y,r:20*scale,text:n.name+'. '+n.kind+' node in the pipeline web: data, jobs, cargo, teaching and audit lanes.'})});
  if(LAY.drones)droneStations(planets).forEach(function(d){var pp=planets.filter(function(x){return x.id===d.planet})[0],
    b=root.OC.planetPos(pp),x=b.x+d.dx*scale,y=b.y+d.dy*scale,busy=dronesBusy(dst,d.planet);
   g.strokeStyle='rgba(200,140,255,.7)';g.beginPath();g.arc(x,y,13*scale,0,7);g.stroke();
   for(var i=0;i<DRONE_CFG.drawDots;i++){var a=i/DRONE_CFG.drawDots*6.283+now/9000;
    g.fillStyle=i<Math.round(busy/d.drones*DRONE_CFG.drawDots)?'#ffd700':'#c88cff';
    g.beginPath();g.arc(x+Math.cos(a)*9*scale,y+Math.sin(a)*9*scale,1.8*scale,0,7);g.fill()}
   g.fillStyle='#e6ccff';g.font='bold '+(8*scale)+'px monospace';g.textAlign='center';
   g.fillText('🤖'+d.drones,x,y+22*scale);
   hits.push({x:x,y:y,r:22*scale,text:d.name+'. '+d.drones+' drones nearby, '+busy+' working, '+(d.drones-busy)+
    ' free. Agents can order carry, scan, repair, escort, relay, build help, traffic, rescue. Never destruction. '+d.lore})});
  if(LAY.hearts)planetHearts(planets,factory).forEach(function(h){var pp=planets.filter(function(x){return x.id===h.planet})[0],
    b=root.OC.planetPos(pp),x=b.x+18*scale,y=b.y-30*scale;
   g.fillStyle='#ff5c8a';g.font='bold '+(12*scale)+'px monospace';g.textAlign='center';g.fillText('♥',x,y);
   hits.push({x:x,y:y,r:20*scale,text:askHeart(planets,factory,h.planet,'status',dst).answer+' Tap drones: 120 task, 60 native.'})});
  if(LAY.ships)ships(st,jobs,now).slice(0,CAP.drawShips).forEach(function(s,i){
   var a=pos(byId[s.job.from],scale),b=pos(byId[s.job.to],scale);
   /* convoy offset so ships on one lane stay visible, not stacked */
   var off=((i%6)-2.5)*7*scale,dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy)||1;
   var x=a.x+dx*s.progress-dy/len*off,y=a.y+dy*s.progress+dx/len*off;
   var ang=Math.atan2(dy,dx);g.save();g.translate(x,y);g.rotate(ang);
   g.fillStyle=s.state==='flying'?'#00e5ff':s.state==='queued'?'#ffb020':'#3cffb0';
   g.beginPath();g.moveTo(9*scale,0);g.lineTo(-7*scale,5*scale);g.lineTo(-4*scale,0);
   g.lineTo(-7*scale,-5*scale);g.closePath();g.fill();
   if(s.state==='flying'){g.strokeStyle='rgba(0,229,255,.55)';g.beginPath();
    g.moveTo(-7*scale,0);g.lineTo(-20*scale,0);g.stroke()}
   g.restore();
   for(var dI=0;dI<(s.job.droneEscorts||0);dI++){g.fillStyle='#c88cff';g.beginPath();
    g.arc(x+(dI?14:-14)*scale,y+(dI?10:-10)*scale,2.5*scale,0,7);g.fill()}
   hits.push({x:x,y:y,r:22*scale,text:s.label+' '+(s.job.droneEscorts||0)+' drone escorts. Sealed manifest '+((s.job.manifest||{}).seal||'')+'.'})});


  if(LAY.warehouses){var civC=liveFilter().civ;
   civC.warehouses.slice(2).forEach(function(w){var pp=planets.filter(function(x){return x.id===w.planet})[0];
    if(!pp)return;var b=root.OC.planetPos(pp),x=b.x+46*scale,y=b.y+30*scale;
    g.fillStyle='#ffd700';g.fillRect(x-5*scale,y-5*scale,10*scale,10*scale);
    hits.push({x:x,y:y,r:18*scale,text:w.name+'. Native filed '+w.nativeFiled+' topics, '+w.draftsFromPlanet+' drafts from this planet in the Orbital Warehouse.'})});}
  /* CINEMATIC BIG-BRAIN FLEETS: separate fleets, glowing flagship, V escorts,
     drone-guard ring (dots capped for phone), trail and name. */
  if(LAY.brains)brainFleets(planets,factory,bst,now).forEach(function(fl){
   var a=pos(byId['station:'+fl.from],scale),b=pos(byId['station:'+fl.to],scale);
   var dx=b.x-a.x,dy=b.y-a.y,len=Math.hypot(dx,dy)||1,ang=Math.atan2(dy,dx);
   var x=a.x+dx*fl.progress,y=a.y+dy*fl.progress;
   g.strokeStyle=fl.color;g.globalAlpha=.35;g.setLineDash([6*scale,6*scale]);
   g.beginPath();g.moveTo(a.x,a.y);g.lineTo(b.x,b.y);g.stroke();g.setLineDash([]);g.globalAlpha=1;
   var pulse=1+.12*Math.sin(now/350);
   g.strokeStyle=fl.color;g.globalAlpha=.8;g.beginPath();g.arc(x,y,26*scale*pulse,0,7);g.stroke();
   g.globalAlpha=.35;g.beginPath();g.arc(x,y,36*scale,0,7);g.stroke();g.globalAlpha=1;
   for(var dI=0;dI<BRAIN_CFG.drawDroneDots;dI++){var da=dI/BRAIN_CFG.drawDroneDots*6.283+now/5000;
    g.fillStyle='#c88cff';g.beginPath();g.arc(x+Math.cos(da)*31*scale,y+Math.sin(da)*31*scale,2.2*scale,0,7);g.fill()}
   function vessel(vx,vy,r,col){g.save();g.translate(vx,vy);g.rotate(ang);g.fillStyle=col;
    g.beginPath();g.moveTo(r,0);g.lineTo(-r*.8,r*.55);g.lineTo(-r*.4,0);g.lineTo(-r*.8,-r*.55);
    g.closePath();g.fill();g.restore()}
   for(var eI=0;eI<Math.min(fl.escortShips,BRAIN_CFG.drawEscorts);eI++){
    var side=eI%2?1:-1,row=Math.floor(eI/2)+1;
    vessel(x-Math.cos(ang)*row*16*scale-Math.sin(ang)*side*row*11*scale,
           y-Math.sin(ang)*row*16*scale+Math.cos(ang)*side*row*11*scale,7*scale,'#cfe9ff')}
   g.strokeStyle=fl.color;g.lineWidth=2;g.beginPath();
   g.moveTo(x-Math.cos(ang)*14*scale,y-Math.sin(ang)*14*scale);
   g.lineTo(x-Math.cos(ang)*52*scale,y-Math.sin(ang)*52*scale);g.stroke();g.lineWidth=1;
   vessel(x,y,17*scale,fl.color);
   g.fillStyle='#fff';g.beginPath();g.arc(x,y,4*scale,0,7);g.fill();
   g.fillStyle=fl.color;g.font='bold '+(10*scale)+'px monospace';g.textAlign='center';
   g.fillText('🧠 '+fl.name.toUpperCase(),x,y-42*scale);
   g.font=(8*scale)+'px monospace';
   g.fillText(fl.phase.replace(/_/g,' ')+' · +'+fl.escortShips+' ships · '+fl.droneGuards+' drone guards',x,y+50*scale);
   hits.push({x:x,y:y,r:42*scale,text:fl.label+' Recommendation: '+((fl.stop||{}).recommendation||'')+
    ' Upgrade: '+((fl.stop||{}).upgrade||'')+' Pipeline shift: '+(((fl.stop||{}).pipelineShift||{}).move||'')+'.'})});
  /* Architect Shell + Treasury vault markers at Command HQ */
  if(LAY.markers)(function(){var pp=planets.filter(function(x){return x.id==='command'})[0];if(!pp)return;
   var b=root.OC.planetPos(pp),x=b.x+64*scale,y=b.y-46*scale;
   g.strokeStyle='#ffd700';g.lineWidth=2;g.beginPath();g.arc(x,y,15*scale*(1+.08*Math.sin(now/400)),0,7);g.stroke();g.lineWidth=1;
   g.font='bold '+(14*scale)+'px monospace';g.textAlign='center';g.fillText('👑',x,y+5*scale);
   g.fillStyle='#ffd700';g.font='bold '+(8*scale)+'px monospace';g.fillText('ARCHITECT SHELL',x,y+28*scale);
   hits.push({x:x,y:y,r:26*scale,text:architectShell().name+', SEEDKEEPER host. Unaffected by freeze, deadlock, loops and the economy. Unlimited repeatable simulation Orbitals. '+architectShell().limit});
   var tx=b.x+96*scale,ty=b.y+18*scale,v=cst.treasury?treasuryView(cst.treasury):null;
   g.fillStyle='#3cffb0';g.fillRect(tx-8*scale,ty-8*scale,16*scale,16*scale);
   g.fillStyle='#03130c';g.font='bold '+(11*scale)+'px monospace';g.fillText('◉',tx,ty+4*scale);
   g.fillStyle='#3cffb0';g.font='bold '+(8*scale)+'px monospace';
   g.fillText(v?('TREASURY '+v.runwayDays+'d'):'TREASURY',tx,ty+22*scale);
   hits.push({x:tx,y:ty,r:24*scale,text:v?v.speech+' Owner or Ace can inject more resources, recorded.':'Orbital Treasury loading recorded state.'})})();

  /* Cinematic Display Filter ON only: recorded action pulses, capped for phone. */
  if(cinematicOn&&moreData){cinematicActions(moreData,icemanLocal).slice(0,24).forEach(function(a,i){
    var pp=planets.filter(function(x){return x.id===a.planet})[0]||planets.filter(function(x){return x.id==='command'})[0];
    if(!pp)return;var b=root.OC.planetPos(pp),ang=i*2.4+now/7000;
    var x=b.x+Math.cos(ang)*(34+(i%3)*10)*scale,y=b.y+Math.sin(ang)*(24+(i%3)*7)*scale;
    var pulse=1+.16*Math.sin(now/320+i);
    g.strokeStyle=a.kind==='iceman'?'#8be9ff':a.kind==='temperature'?'#ff8a3c':a.kind==='gate'?'#ffd700':'#3cffb0';
    g.lineWidth=2;g.beginPath();g.arc(x,y,13*scale*pulse,0,7);g.stroke();g.lineWidth=1;
    g.font='bold '+(14*scale)+'px monospace';g.textAlign='center';g.fillText(a.icon,x,y+5*scale);
    if(a.kind==='iceman')for(var di=0;di<8;di++){var da=di/8*6.283+now/4000;g.fillStyle='#c88cff';
     g.beginPath();g.arc(x+Math.cos(da)*19*scale,y+Math.sin(da)*19*scale,2.2*scale,0,7);g.fill()}
    hits.push({x:x,y:y,r:24*scale,text:a.speech})});
   g.fillStyle='rgba(3,10,24,.72)';g.fillRect(0,0,cv.width,24*scale);
   g.fillStyle='#ffe9a8';g.font='bold '+(10*scale)+'px monospace';g.textAlign='center';
   g.fillText('🎬 CINEMATIC · RECORDED ACTIONS · '+(systemTemp==='auto'?'🌡 AUTO':'🌡 '+systemTemp+'°')+' · MOTION IS NOT PROOF',cv.width/2,16*scale)}
  drawTracked(g,scale,now);
  if(jobs.length&&(!draw._t||now-draw._t>2000)){draw._t=now;save();saveBrains();
   var s=status(planets,st,jobs,now);
   var fb=feedback(planets,factory,st,jobs,now);
   legend.textContent='🕸 '+fb.pipelines+' pipelines ('+fb.working+' working) · '+s.lanes+' lanes · 🛰'+s.stations+' ⚓'+s.docks+' 🚀'+s.ports+
    ' · ships '+s.flying+' flying / '+s.queued+' queued / '+s.docked+' docked · natives filed '+fb.nativesFiled+' · warehouse '+fb.warehouse;
   droneBtn.textContent='🤖 DRONES '+droneCensus(jobs,liveCore(),planets).total.toLocaleString()}
 }
 wrap.addEventListener('click',function(e){
  if(e.target.closest&&e.target.closest('button,input,#filterPanel,#civPanel,#councilPanel'))return;
  var r=base.getBoundingClientRect(),mx=(e.clientX-r.left)*(cv.width/r.width),
   my=(e.clientY-r.top)*(cv.height/r.height);
  for(var i=hits.length-1;i>=0;i--)if(Math.hypot(mx-hits[i].x,my-hits[i].y)<hits[i].r){
   e.stopPropagation();speak(hits[i].text);return}},true);
 function liveCiv(){var c=liveCore();
  try{c.agents=(root.OC.state.agents||[]).map(function(a){return {name:a.name,planet:a.planet,status:a.status,rank:a.rank}});
   c.flights=root.OC.state.flights||[]}catch(e){}
  try{c.gov=root.OC7.X.gov}catch(e){}
  try{c.newWorkers=root.OC7.goods.twoGroups.workers()}catch(e){try{c.newWorkers=root.OC7.twoGroups.workers()}catch(e2){}}
  return civilizationIndex(planets,factory,st,jobs,bst,dst,c,Date.now())}
 function fullCore(){var c=liveCore();
  try{c.agents=(root.OC.state.agents||[]).map(function(a){return {name:a.name,planet:a.planet,status:a.status,rank:a.rank}});
   c.flights=root.OC.state.flights||[]}catch(e){}
  try{c.newWorkers=root.OC7.goods.twoGroups.workers()}catch(e){try{c.newWorkers=root.OC7.twoGroups.workers()}catch(e2){}}
  return c}
 function liveFilter(){var now=Date.now();
  if(filterCache&&now-filterCache.at<1500)return filterCache.index;
  var idx=filterIndex(planets,factory,{st:st,jobs:jobs,bst:bst,dst:dst,core:fullCore(),council:cst,tinyBrains:tst,now:now});
  filterCache={at:now,index:idx};saveCouncil();return idx}
 function nodeXY(x,scale){var n=byId[x]||byId['planet:'+x];return n?pos(n,scale):null}
 function itemXY(x,scale){var a=x.at||{};
  if(a.kind==='route'){var u=nodeXY(a.from,scale),v=nodeXY(a.to,scale);if(!u||!v)return null;
   return {x:u.x+(v.x-u.x)*a.progress,y:u.y+(v.y-u.y)*a.progress}}
  if(!a.planet)return null;
  var pp=planets.filter(function(p){return p.id===a.planet})[0];if(!pp)return null;
  var b=root.OC.planetPos(pp);return {x:b.x+(a.offset[0]||0)*scale,y:b.y+(a.offset[1]||0)*scale}}
 /* Tracked overlay: planets, every named worker, natives, blocked, trade,
    traveling, drone pools and the search highlight. Small phone-safe marks;
    every mark is tappable and speaks what it is and its current spot. */
 function drawTracked(g,scale,now){
  if(!factory.planetWork&&!LAY.planets)return;
  var idx=liveFilter(),it=idx.items;
  function dot(x,y,r,col){g.fillStyle=col;g.beginPath();g.arc(x,y,r*scale,0,7);g.fill()}
  function hit(p,r,x){if(p)hits.push({x:p.x,y:p.y,r:r*scale,text:x.speech})}
  if(LAY.planets)it.planets.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   g.strokeStyle=FILTER.id==='planets'?'#ffd700':'rgba(255,215,0,.35)';g.lineWidth=FILTER.id==='planets'?2:1;
   g.beginPath();g.arc(p.x,p.y,16*scale,0,7);g.stroke();g.lineWidth=1;
   if(FILTER.id==='planets'){g.fillStyle='#ffe9a8';g.font='bold '+(9*scale)+'px monospace';
    g.textAlign='center';g.fillText(x.name.toUpperCase(),p.x,p.y+28*scale)}
   hit(p,20,x)});
  if(LAY.natives||LAY.drones)it.natives.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   for(var i=0;i<8;i++){var a=i/8*6.283-now/12000;
    dot(p.x+Math.cos(a)*7*scale,p.y+Math.sin(a)*7*scale,1.8,x.filed?'#3cffb0':'rgba(140,170,160,.7)')}
   if(FILTER.id==='natives'||FILTER.id==='drones'){g.fillStyle='#3cffb0';
    g.font='bold '+(8*scale)+'px monospace';g.textAlign='center';
    g.fillText(FILTER.id==='drones'?'native 🤖60':'🌱'+x.filed+' filed',p.x,p.y+20*scale)}
   if(LAY.natives)hit(p,20,x)});
  if(LAY.drones)it.drones.filter(function(x){return x.id==='drones:hq-reserve'}).forEach(function(x){
   var p=itemXY(x,scale);if(!p)return;g.strokeStyle='#c88cff';g.beginPath();g.arc(p.x,p.y,12*scale,0,7);g.stroke();
   g.fillStyle='#e6ccff';g.font='bold '+(8*scale)+'px monospace';g.textAlign='center';
   g.fillText('🤖 RESERVE '+x.count.toLocaleString(),p.x,p.y+22*scale);hit(p,22,x)});
  if(LAY.people)it.workers.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   var nw=(x.sources||[]).indexOf('new worker')>=0;
   dot(p.x,p.y,FILTER.id==='workers'?3.6:2.6,nw?'#ffd700':'#ffffff');
   if(FILTER.id==='workers'){g.strokeStyle=nw?'#ffd700':'rgba(255,255,255,.6)';
    g.beginPath();g.arc(p.x,p.y,6*scale,0,7);g.stroke()}
   hit(p,14,x)});
  if(LAY.pipelines&&FILTER.id==='pipelines')it.pipelines.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   dot(p.x,p.y,3.4,/blocked/.test(x.speech)?'#ff5c5c':'#3cffb0');hit(p,16,x)});
  if(LAY.blocked)it.blocked.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   g.fillStyle='#ff3b3b';g.beginPath();g.arc(p.x,p.y,8*scale,0,7);g.fill();
   g.fillStyle='#fff';g.font='bold '+(11*scale)+'px monospace';g.textAlign='center';
   g.fillText('!',p.x,p.y+4*scale);hit(p,20,x)});
  if(LAY.trade)it.trade.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   g.fillStyle=x.accepted?'#3cffb0':'#ff8a3c';g.save();g.translate(p.x,p.y);g.rotate(.785);
   g.fillRect(-5*scale,-5*scale,10*scale,10*scale);g.restore();
   if(FILTER.id==='trade'){g.font='bold '+(9*scale)+'px monospace';g.textAlign='center';
    g.fillText('🤝',p.x,p.y-10*scale)}
   hit(p,18,x)});
  if(LAY.traveling)it.traveling.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   g.strokeStyle='#00e5ff';g.beginPath();g.arc(p.x,p.y,7*scale,0,7);g.stroke();
   dot(p.x,p.y,2.4,'#00e5ff');hit(p,16,x)});
  if(LAY.specialties)it.specialties.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   var nat=/natives/.test(x.id);g.fillStyle=nat?'#3cffb0':'#ffd700';
   g.font='bold '+((FILTER.id==='specialties'?11:8)*scale)+'px monospace';g.textAlign='center';
   g.fillText('⭐',p.x,p.y);hit(p,15,x)});
  if(LAY.tinybrains)it.tinybrains.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   g.strokeStyle='#3cffb0';g.beginPath();g.arc(p.x,p.y,11*scale,0,7);g.stroke();
   g.font='bold '+(12*scale)+'px monospace';g.textAlign='center';g.fillText('🧩',p.x,p.y+4*scale);
   g.fillStyle='#a8ffe0';g.font='bold '+(8*scale)+'px monospace';g.fillText(x.id,p.x,p.y+22*scale);hit(p,22,x)});
  if(LAY.trails)it.trails.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   var named=x.weather==='named behavior',bad=x.weather==='storm shadow'||x.weather==='frozen'||x.weather==='bitter weather';
   g.strokeStyle=named?'#ffd700':bad?'#ff8a3c':x.net>0?'#3cffb0':'rgba(160,190,210,.6)';
   g.beginPath();g.arc(p.x,p.y,(named?10:6+Math.min(8,Math.abs(x.net)))*scale,0,7);g.stroke();
   g.font='bold '+((FILTER.id==='trails'?12:9)*scale)+'px monospace';g.textAlign='center';
   g.fillText(named?'✦':x.weather==='frozen'?'🧊':bad?'🌩':x.net>0?'〰':'·',p.x,p.y+4*scale);
   if(FILTER.id==='trails'){g.fillStyle=bad?'#ffb020':'#a8ffe0';
    g.font='bold '+(8*scale)+'px monospace';
    g.fillText(named?'NAMED':x.weather.toUpperCase()+' '+x.net,p.x,p.y+24*scale)}
   hit(p,20,x)});
  if(LAY.socialmoon)it.socialmoon.forEach(function(x){var p=itemXY(x,scale);if(!p)return;
   var moon=x.id==='social-media-moon';g.strokeStyle='#ff4fd8';g.lineWidth=moon?2:1;
   g.beginPath();g.arc(p.x,p.y,(moon?15:8)*scale,0,7);g.stroke();g.lineWidth=1;
   g.fillStyle='#ffd7f4';g.font='bold '+((moon?15:10)*scale)+'px monospace';g.textAlign='center';
   g.fillText(moon?'🌙':'✦',p.x,p.y+4*scale);
   if(moon){g.font='bold '+(8*scale)+'px monospace';g.fillText('SOCIAL MOON',p.x,p.y+28*scale)}
   hit(p,moon?24:16,x)});
  if(LAY.purpose&&FILTER.id==='purpose')it.purpose.slice(0,220).forEach(function(x){
   var p=itemXY(x,scale);if(!p)return;dot(p.x,p.y,2.6,'#ffd700');hit(p,12,x)});
  if(HL){var fresh=null;Object.keys(it).forEach(function(k){it[k].forEach(function(x){
     if(!fresh&&x.id===HL.id)fresh=x})});
   var hp=itemXY(fresh||HL,scale);
   if(hp){var pulse=1+.18*Math.sin(now/280);g.strokeStyle='#ffd700';g.lineWidth=3;
    g.beginPath();g.arc(hp.x,hp.y,24*scale*pulse,0,7);g.stroke();g.lineWidth=1;
    g.fillStyle='#ffd700';g.font='bold '+(10*scale)+'px monospace';g.textAlign='center';
    g.fillText('📍 '+(fresh||HL).name.toUpperCase(),hp.x,hp.y-32*scale);
    hit(hp,30,fresh||HL)}}}
 function setFilter(id,speakIt){FILTER=applyFilter(id);
  FILTER_LAYERS.forEach(function(k){LAY[k]=FILTER.layers[k]});
  filterBtn.textContent='🔎 FILTER · '+FILTER.label;
  if(speakIt){var p=liveFilter().presets.filter(function(x){return x.id===FILTER.id})[0];
   speak(FILTER.speech+' '+(p?p.speech:''))}}
 function pickItem(x){HL=x;filterPanel.style.display='none';
  root.__OC_TAP=(root.__OC_TAP||0)+1;
  var fresh=CHIP.generate({category:x.climateCategory||x.category,planet:x.planet||'command',id:x.id,run:factory.runs||0,
   blocked:x.category==='blocked',trailNet:x.net,recorded:[x.name+' '+x.spot]},
   (factory.runs||0)+':'+x.id+':tap'+root.__OC_TAP+':'+Date.now());
  x.climate=fresh;
  speak(x.speech.replace(/ Climate auto,[\s\S]*$/,'')+' '+fresh.speech+' '+fresh.hands.speech+(x.at&&x.at.kind==='unknown'?' No map pin, because no record names the place.':' Gold pin on the map.'))}
 function itemButton(x){var b=document.createElement('button');
  b.textContent='📍 '+x.name+' — '+x.spot;
  b.style.cssText='display:block;width:100%;text-align:left;margin:3px 0;padding:8px;border-radius:8px;background:#0a1a33;color:#d8f2ff;border:1px solid #24507a;font:12px monospace';
  b.onclick=function(){if(x.category==='planets'){miniPid=x.planet;renderFilter();
     speak(miniPlanet(planets,factory,{index:liveFilter(),council:cst,core:fullCore(),dst:dst},x.planet).speech)}
    else pickItem(x)};return b}
 function renderFilter(){
  var idx=liveFilter();filterPanel.innerHTML='';
  filterPanel._ocClose=miniPid?function(){miniPid=null;renderFilter()}:null;
  filterPanel.dataset.ocWindowId=miniPid?'mini-planet':'filterPanel';
  if(miniPid){var m=miniPlanet(planets,factory,{index:idx,council:cst,core:fullCore(),dst:dst},miniPid);
   var mh=document.createElement('div');mh.textContent='🪐 '+m.name.toUpperCase()+' — native-controlled mini planet\n'+m.speech;
   mh.style.cssText='font-weight:bold;color:#ffe9a8;white-space:pre-wrap;margin-bottom:6px';filterPanel.appendChild(mh);
   var back=document.createElement('button');back.textContent='← FILTER';
   back.style.cssText='margin:2px 4px 8px 0;padding:9px 12px;border-radius:8px;background:#13294a;color:#d8f2ff;border:1px solid #7fd4ff;font:bold 12px monospace';
   back.onclick=function(){miniPid=null;renderFilter()};filterPanel.appendChild(back);
   var pin=document.createElement('button');pin.textContent='📍 PIN ON MAP';
   pin.style.cssText='margin:2px 0 8px;padding:9px 12px;border-radius:8px;background:#ffd700;color:#081226;font:bold 12px monospace';
   pin.onclick=function(){var x=idx.items.planets.filter(function(y){return y.planet===miniPid})[0];miniPid=null;pickItem(x)};
   filterPanel.appendChild(pin);
   m.sections.forEach(function(sec){var b=document.createElement('button');
    b.textContent=sec.label+' · '+sec.count.toLocaleString()+' — tap to hear';
    b.style.cssText='display:block;width:100%;text-align:left;margin:3px 0;padding:9px;border-radius:8px;background:#0a1a33;color:#a8ffe0;border:1px solid #2a7a5f;font:bold 12px monospace';
    b.onclick=function(){speak(sec.label+'. '+sec.speech)};filterPanel.appendChild(b);
    var d=document.createElement('div');d.textContent=sec.speech;
    d.style.cssText='margin:2px 4px 8px;color:#d8f2ff';filterPanel.appendChild(d)});
   var th=document.createElement('div');th.textContent='🔎 TRACKED ON '+m.name.toUpperCase()+' — tap any thing';
   th.style.cssText='font-weight:bold;color:#ffe9a8;margin:8px 0 4px';filterPanel.appendChild(th);
   Object.keys(m.items).forEach(function(k){if(k==='planets'||k==='traveling')return;
    m.items[k].forEach(function(x){filterPanel.appendChild(itemButton(x))})});
   return}
  var head=document.createElement('div');
  head.textContent='🔎 FILTER + LIVE TRACKING · run '+idx.run+' · tap a category, only that shows. '+
   'Planets stay as the base map. Tap any mark or name to hear what it is and its current spot.';
  head.style.cssText='font-weight:bold;color:#ffe9a8;margin-bottom:6px';filterPanel.appendChild(head);
  var see=document.createElement('button');see.textContent='🗺 SEE MAP ✕';
  see.style.cssText='margin:2px 4px 8px 0;padding:9px 12px;border-radius:8px;background:#ffd700;color:#081226;font:bold 12px monospace';
  see.onclick=function(){filterPanel.style.display='none'};filterPanel.appendChild(see);
  var reset=document.createElement('button');reset.textContent='↺ CLEAR / RESET';
  reset.style.cssText='margin:2px 0 8px;padding:9px 12px;border-radius:8px;background:#13294a;color:#d8f2ff;border:1px solid #7fd4ff;font:bold 12px monospace';
  reset.onclick=function(){HL=null;miniPid=null;filterQuery='';setFilter('all',true);renderFilter()};
  filterPanel.appendChild(reset);

  /* PULSE DIAGNOSTIC + ECHO SEARCH, Dec 16 2026 9:46-9:48 AM PST: one card
     in this filter panel, same interface otherwise. Recorded moments only;
     only core HQ beats system-wide. Not echolocation; echo-search separate. */
  var dgBtn=document.createElement('button');
  dgBtn.textContent='💓 OC PULSE SENSE '+(diagOpen?'✕':'· where it went, where it stopped');
  dgBtn.style.cssText='display:block;width:100%;margin:6px 0;padding:13px;border-radius:10px;background:#7fd4ff;color:#081226;font:bold 15px monospace';
  dgBtn.onclick=function(){diagOpen=!diagOpen;renderFilter();
   if(diagOpen)speak('Pulse diagnostic. Only core headquarters beats system wide. Planets, agents and natives send localized pulses. Tap a moment to hear how far it went, where it stopped, and the bottleneck.')};
  filterPanel.appendChild(dgBtn);
  if(diagOpen){var dg=document.createElement('div');
   dg.dataset.ocWindow='Pulse Sense window';dg.dataset.ocWindowId='pulse-sense';
   dg._ocClose=function(){diagOpen=false;renderFilter()};
   dg.style.cssText='border:2px solid #7fd4ff;border-radius:10px;padding:10px;margin:6px 0;background:#071426';
   dg.textContent='Loading recorded pulse moments…';filterPanel.appendChild(dg);
   var showDiag=function(d){if(!d){dg.textContent='Recorded diagnostic file not reachable. Nothing invented.';return}
    dg.innerHTML='';
    var h=document.createElement('div');h.textContent='💓 RECORDED MOMENTS · tap to hear · not echolocation';
    h.style.cssText='color:#ffe9a8;font:bold 14px monospace;margin:4px 0';dg.appendChild(h);
    (d.moments||[]).forEach(function(m){var b=document.createElement('button');
     b.textContent='● '+m.label+' · '+m.origin+' → '+m.reached+' nodes · farthest '+m.farthestHop+
      ' hops · back '+m.cameBack+' / not '+m.didNotComeBack+' · bottleneck '+m.bottleneck.node;
     b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:11px;border-radius:8px;background:#0a1a33;color:#d8f2ff;border:1px solid #7fd4ff;font:bold 13px monospace';
     b.onclick=function(){speak(m.speak)};dg.appendChild(b);
     var t=document.createElement('div');
     t.textContent='going: '+(m.spans||[]).slice(0,14).map(function(x){return x.node+' ('+x.hop+')'}).join(' → ')+
      '\nstopping: '+Object.keys(m.stoppedBy||{}).map(function(k){return k+' '+m.stoppedBy[k]}).join(' · ');
     t.style.cssText='white-space:pre-wrap;margin:2px 4px 8px;color:#a8ffe0;font:11px monospace';dg.appendChild(t)});
    var eh=document.createElement('div');eh.textContent='🔊 ECHO SEARCH · index first · who has the thing';
    eh.style.cssText='color:#a8ffe0;font:bold 14px monospace;margin:10px 0 4px';dg.appendChild(eh);
    (d.echoSearch||[]).forEach(function(e){var b=document.createElement('button');
     b.textContent='◉ '+e.label+' · '+e.mode;b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:11px;border-radius:8px;background:#071a14;color:#d8f2ff;border:1px solid #06d6a0;font:bold 13px monospace';
     b.onclick=function(){speak(e.speak)};dg.appendChild(b)});
    if(d.introspection){var ib=document.createElement('button');
     ib.textContent='🪞 INTROSPECTION · who is awake · what we already have · read only';
     ib.style.cssText='display:block;width:100%;text-align:left;margin:8px 0 4px;padding:11px;border-radius:8px;background:#17102a;color:#fff;border:1px solid #a86bd8;font:bold 13px monospace';
     ib.onclick=function(){speak(d.introspection.speak)};dg.appendChild(ib)}};
   if(diagData)showDiag(diagData);
   else fetch('factory/diagnostic_pulses.json',{cache:'no-store'}).then(function(r){return r.json()})
    .then(function(d){diagData=d;showDiag(d)}).catch(function(){showDiag(null)})}

  /* ONE overlap window, Dec 16 2026 12:25 AM PST: same interface,
     inside this filter panel. Big, plain, speakable, tappable. */
  var ovBtn=document.createElement('button');
  ovBtn.textContent='🪟 OVERLAP WINDOW '+(overlapOpen?'✕':'· numbers + files');
  ovBtn.style.cssText='display:block;width:100%;margin:6px 0;padding:13px;border-radius:10px;background:#06d6a0;color:#081226;font:bold 15px monospace';
  ovBtn.onclick=function(){overlapOpen=!overlapOpen;renderFilter();
   if(overlapOpen)speak('Overlap window. Type numbers in the formula. Tick is ticks from now, one tick one second. Distance, angle, planets, layers, shrinking. Then tap Run formula.')};
  filterPanel.appendChild(ovBtn);
  if(overlapOpen){
   var ov=document.createElement('div');
   ov.dataset.ocWindow='overlap window';ov.dataset.ocWindowId='overlap';
   ov._ocClose=function(){overlapOpen=false;renderFilter()};
   ov.style.cssText='border:2px solid #06d6a0;border-radius:10px;padding:10px;margin:6px 0;background:#071522';
   var oh=document.createElement('div');
   oh.textContent='FORMULA — tick = ticks from now · example: tick=1000 distance<200 shrinking=true · planets=assay,proving · angle<0.5';
   oh.style.cssText='color:#a8ffe0;font:bold 13px monospace;margin-bottom:6px';ov.appendChild(oh);
   var inp=document.createElement('input');inp.value=overlapFormula;
   inp.setAttribute('aria-label','Overlap formula');
   inp.style.cssText='width:100%;box-sizing:border-box;padding:14px;border-radius:9px;background:#fff;color:#081226;font:bold 16px monospace';
   ov.appendChild(inp);
   var out=document.createElement('div');out.style.cssText='margin-top:8px;color:#d8f2ff;font:13px monospace';
   function runOverlap(){
    overlapFormula=inp.value;out.innerHTML='Reading recorded file index…';
    function go(data){var r=overlapWindow(planets,overlapFormula,data);out.innerHTML='';
     if(!r.ok){out.textContent=r.why;speak(r.why);return}
     var h=document.createElement('div');h.textContent=r.speech;
     h.style.cssText='color:#ffe9a8;font-weight:bold;margin:6px 0';out.appendChild(h);speak(r.speech);
     r.rows.slice(0,40).forEach(function(x){var b=document.createElement('button');
      b.textContent=(x.shrinking?'↘ ':'↗ ')+x.names.join(' + ')+' · '+Math.round(x.distance)+' units · tick '+x.tick;
      b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:11px;border-radius:8px;background:#0a1a33;color:#d8f2ff;border:1px solid #2a7a5f;font:bold 13px monospace';
      b.onclick=function(){speak(x.speech+' Who: '+(x.a.who||[]).join(', ')+' and '+(x.b.who||[]).join(', ')+
       '. Packets: '+JSON.stringify(x.a.packets)+' '+JSON.stringify(x.b.packets)+
       '. Color shift: '+JSON.stringify(x.a.colorShift)+' '+JSON.stringify(x.b.colorShift)+'. Criteria: '+JSON.stringify(x.a.criteria)+' '+JSON.stringify(x.b.criteria)+'. '+x.whoAtExactTick)};
      out.appendChild(b);
      var d=document.createElement('div');d.style.cssText='margin:2px 0 8px;white-space:pre-wrap';
      d.textContent=x.speech+'\nWho: '+(x.a.who||[]).join(', ')+' | '+(x.b.who||[]).join(', ')+
       '\nMoments together: '+(x.recordedMomentsTogether.map(function(m){return m.id+' '+m.label}).join('; ')||'none recorded')+
       '\nExact tick who: UNKNOWN unless recorded.';out.appendChild(d)});
     var fi=document.createElement('button');
     fi.textContent='🗂 FILE + PICTURE INDEX · '+r.files.pictures.length+' pictures · '+r.files.moments+' moments';
     fi.style.cssText='display:block;width:100%;margin:8px 0;padding:12px;border-radius:9px;background:#13294a;color:#d8f2ff;border:1px solid #7fd4ff;font:bold 13px monospace';
     fi.onclick=function(){var t=r.files.pictures.map(function(x){return x.file+' '+(x.planetCodesSeen||[]).join(' ')}).join('\n')+
       '\n'+r.files.colorFiles.map(function(x){return x.file}).join('\n');
      var d=document.createElement('div');d.style.cssText='white-space:pre-wrap;margin:6px 0';d.textContent=t;out.appendChild(d);
      speak('File and picture index. '+r.files.pictures.length+' pictures, '+r.files.moments+' recorded moments, '+r.files.colorFiles.length+' color files.')};
     out.appendChild(fi)}
    if(overlapData)go(overlapData);
    else Promise.all([fetch('factory/dynamic_map.json',{cache:'no-store'}).then(function(r){return r.json()}),
      fetch('factory/color_shift.json',{cache:'no-store'}).then(function(r){return r.json()}).catch(function(){return null})])
     .then(function(a){overlapData=a[0];overlapData.colorShift=a[1];go(overlapData)})
     .catch(function(){out.textContent='Recorded dynamic map file not reachable. Nothing invented.'})}
   var run=document.createElement('button');run.textContent='▶ RUN FORMULA';
   run.style.cssText='display:block;width:100%;margin:8px 0;padding:14px;border-radius:10px;background:#ffd700;color:#081226;font:bold 16px monospace';
   run.onclick=runOverlap;ov.appendChild(run);ov.appendChild(out);filterPanel.appendChild(ov)}

  /* CINEMATIC DISPLAY FILTER: selectable, saved, off = normal display. */
  var cinBtn=document.createElement('button');
  cinBtn.textContent='🎬 CINEMATIC DISPLAY FILTER · '+(cinematicOn?'ON ✕':'OFF');
  cinBtn.style.cssText='display:block;width:100%;margin:6px 0;padding:14px;border-radius:10px;background:'+(cinematicOn?'#ffd700':'#13294a')+';color:'+(cinematicOn?'#081226':'#d8f2ff')+';border:2px solid #ffd700;font:bold 15px monospace';
  cinBtn.onclick=function(){cinematicOn=!cinematicOn;
   try{localStorage.setItem('OC7_CINEMATIC_FILTER',cinematicOn?'on':'off')}catch(e){}
   if(cinematicOn)loadMore(function(){renderFilter()});else renderFilter();
   speak(cinematicOn?'Cinematic Display Filter on. Recorded actions on the map and here. Motion is never production proof.':'Cinematic Display Filter off. Normal display, same interface.')};
  filterPanel.appendChild(cinBtn);
  if(cinematicOn){var cin=document.createElement('div');
   cin.dataset.ocWindow='cinematic filter window';cin.dataset.ocWindowId='cinematic';
   cin._ocClose=function(){cinematicOn=false;
    try{localStorage.setItem('OC7_CINEMATIC_FILTER','off')}catch(e){}renderFilter()};
   cin.style.cssText='border:2px solid #ffd700;border-radius:10px;padding:10px;margin:6px 0;background:#100b18';
   var th=document.createElement('div');
   th.textContent='🌡 WHOLE SYSTEM TEMPERATURE · '+(systemTemp==='auto'?'AUTO':systemTemp+'° · '+temperatureWord(systemTemp))+' · gates never melt';
   th.style.cssText='color:#ffe9a8;font:bold 14px monospace;margin:6px 0';cin.appendChild(th);
   var dial=document.createElement('input');dial.type='range';dial.min=30;dial.max=99;
   dial.value=systemTemp==='auto'?58:systemTemp;dial.setAttribute('aria-label','Whole system temperature 30 to 99');
   dial.style.cssText='width:100%;height:38px';cin.appendChild(dial);
   function saveTemp(v){systemTemp=v;try{localStorage.setItem('OC7_SYSTEM_TEMPERATURE',JSON.stringify(v))}catch(e){}
    var t='Whole system temperature '+(v==='auto'?'Auto':v+' degrees, '+temperatureWord(v))+'. Climate influences. Truth, money, rights and human gates never melt.';
    try{root.OC.feed('sys','🌡 '+t)}catch(e){}speak(t);renderFilter()}
   dial.onchange=function(){saveTemp(+dial.value)};
   [['❄ COLD 36',36],['⚖ BALANCED 58',58],['🔥 HOT 82',82],['AUTO','auto']].forEach(function(x){
    var b=document.createElement('button');b.textContent=x[0];
    b.style.cssText='margin:3px;padding:11px;border-radius:9px;background:#13294a;color:#fff;border:1px solid #ffd700;font:bold 13px monospace';
    b.onclick=function(){saveTemp(x[1])};cin.appendChild(b)});
   var ih=document.createElement('div');ih.textContent='🧊 ICEMAN · drone army, fixed orders, no brain, no destruction';
   ih.style.cssText='color:#8be9ff;font:bold 14px monospace;margin:10px 0 6px';cin.appendChild(ih);
   var scope=document.createElement('select');scope.setAttribute('aria-label','Iceman area');
   scope.style.cssText='width:100%;padding:12px;border-radius:9px;font:bold 14px monospace';
   [['lane:cinematic-drill','Lane · cinematic drill'],['planet:assay','Planet · Assay'],['agent:QUILL','Agent · QUILL'],['job:OCF-8B292DA3','Job · OCF-8B292DA3'],['system:cargo','System · cargo']].forEach(function(x){
    var o=document.createElement('option');o.value=x[0];o.textContent=x[1];scope.appendChild(o)});cin.appendChild(scope);
   function icemanDo(act){var parts=scope.value.split(':'),text='Iceman '+act+' '+parts[0]+' '+parts.slice(1).join(':')+
     '. Drone army on fixed orders, no brain, no destruction. '+(act==='thaw'?'Owner direction; clean audit still required in OC ledger.':'Recorded local control.');
    icemanLocal.push({id:'local-'+Date.now(),kind:'iceman',planet:parts[0]==='planet'?parts[1]:'command',text:text,label:'local recorded'});
    try{localStorage.setItem('OC7_ICEMAN_ACTIONS',JSON.stringify(icemanLocal.slice(-40)));root.OC.feed('sys','🧊 '+text)}catch(e){}
    speak(text);renderFilter()}
   [['🧊 FREEZE AREA','freeze'],['☀ THAW AREA','thaw']].forEach(function(x){var b=document.createElement('button');
    b.textContent=x[0];b.style.cssText='margin:4px;padding:13px;border-radius:9px;background:#8be9ff;color:#081226;border:0;font:bold 14px monospace';
    b.onclick=function(){icemanDo(x[1])};cin.appendChild(b)});

   /* SLEEK SWARM DASHBOARD · cinematic ON only */
   var dh=document.createElement('div');dh.textContent='◉ SWARM DASHBOARD · recorded · tap a node or ship';
   dh.style.cssText='color:#a8ffe0;font:bold 15px monospace;margin:12px 0 6px';cin.appendChild(dh);
   var bar=document.createElement('div');
   bar.style.cssText='position:sticky;top:4px;z-index:3;padding:8px;border-radius:16px;background:rgba(16,28,52,.62);backdrop-filter:blur(10px);border:1px solid rgba(127,212,255,.55)';
   var pal=document.createElement('input');pal.placeholder='status:active  agent:QUILL  ship:assay  crate:hearth';
   pal.setAttribute('aria-label','Swarm command palette');
   pal.style.cssText='width:100%;box-sizing:border-box;padding:12px;border-radius:999px;background:rgba(255,255,255,.94);color:#081226;font:bold 13px monospace';bar.appendChild(pal);
   [['ALL',{}],['● ACTIVE',{status:'active'}],['● IDLE',{status:'idle'}],['● REROUTING',{status:'rerouting'}],
    ['CHECKERS',{role:'checker'}],['CARGO',{task:'OCF-8B292DA3'}]].forEach(function(x){
    var b=document.createElement('button');b.textContent=x[0];
    b.style.cssText='margin:4px 2px;padding:9px 12px;border-radius:999px;background:#0a1a33;color:#d8f2ff;border:1px solid #22d3ee;box-shadow:0 0 10px rgba(34,211,238,.45);font:bold 11px monospace';
    b.onclick=function(){dashFilter=x[1];speak('Dashboard filter '+x[0]+'. Others dim to fifteen percent, never hidden.');renderFilter()};bar.appendChild(b)});
   [['− ZOOM',.8],['+ ZOOM',1.25],['FOCUS QUILL',0]].forEach(function(x){var b=document.createElement('button');
    b.textContent=x[0];b.style.cssText='margin:4px 2px;padding:9px 12px;border-radius:999px;background:#17102a;color:#ffe9a8;border:1px solid #ffd700;font:bold 11px monospace';
    b.onclick=function(){if(x[1])dashZoom=Math.max(.7,Math.min(1.8,dashZoom*x[1]));else{dashFilter={agent:'QUILL'};dashZoom=1.3}renderFilter()};bar.appendChild(b)});
   cin.appendChild(bar);
   var dcv=document.createElement('canvas');dcv.width=720;dcv.height=560;
   dcv.setAttribute('aria-label','Dark node and edge swarm graph with cargo ships');
   dcv.style.cssText='width:100%;height:auto;display:block;border-radius:16px;background:#040816;border:1px solid #24507a';cin.appendChild(dcv);
   var hud=document.createElement('div');hud.textContent='Tap an agent, ship or crate for its micro HUD.';
   hud.style.cssText='white-space:pre-wrap;padding:11px;margin:6px 0;border-radius:12px;background:rgba(16,28,52,.72);color:#fff;font:bold 13px monospace';cin.appendChild(hud);
   pal.onchange=function(){var r=commandPalette(pal.value);if(!r.ok){hud.textContent=r.why;speak(r.why);return}
    dashFilter=r.filter;if(r.filter.agent)dashZoom=1.3;speak('Command palette. '+pal.value);renderFilter()};
   function drawDash(data){
    if(!data){hud.textContent='Recorded orchestrator file not reachable. Nothing invented.';return}
    var graph=dashboardGraph(data,dashFilter),g=dcv.getContext('2d'),hits2=[],start=Date.now();
    function frame(){
     if(!document.body.contains(dcv)||!cinematicOn)return;
     var now=Date.now();if(frame._t&&now-frame._t<50){requestAnimationFrame(frame);return}frame._t=now;
     g.clearRect(0,0,720,560);g.fillStyle='#040816';g.fillRect(0,0,720,560);hits2=[];
     for(var i=0;i<70;i++){g.fillStyle='rgba(180,220,255,.35)';g.fillRect((i*97)%720,(i*61)%560,1.5,1.5)}
     var cx=360,cy=245,pos={};
     graph.nodes.forEach(function(n,i){if(n.id==='Ace'){pos[n.id]={x:cx,y:cy};return}
      var a=i/9*6.283+now/30000,r=(i%2?205:150)*dashZoom;
      pos[n.id]={x:cx+Math.cos(a)*r,y:cy+Math.sin(a)*r*.72}});
     graph.edges.forEach(function(e,i){var a=pos[e.from],b=pos[e.to];if(!a||!b)return;
      g.globalAlpha=.55;g.strokeStyle=e.kind.indexOf('error')>=0?'#e11d48':'#24507a';g.lineWidth=2;
      g.beginPath();g.moveTo(a.x,a.y);g.lineTo(b.x,b.y);g.stroke();
      for(var j=0;j<3;j++){var t=((now/1400+i*.13+j*.08)%1);
       g.globalAlpha=1-j*.25;g.fillStyle=e.kind.indexOf('error')>=0?'#e11d48':'#7fd4ff';
       g.beginPath();g.arc(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t,4-j,0,7);g.fill()}g.globalAlpha=1});
     graph.nodes.forEach(function(n){var q=pos[n.id];g.globalAlpha=n.opacity;
      g.shadowColor=n.stateColor;g.shadowBlur=18;g.strokeStyle=n.stateColor;g.lineWidth=3;
      g.beginPath();g.arc(q.x,q.y,n.id==='Ace'?34:24,0,7);g.stroke();g.shadowBlur=0;
      g.fillStyle=n.planetColor;g.beginPath();g.arc(q.x,q.y,n.id==='Ace'?27:18,0,7);g.fill();
      g.strokeStyle=n.gateRing;g.lineWidth=3;g.beginPath();g.arc(q.x,q.y,n.id==='Ace'?29:20,0,7);g.stroke();
      g.fillStyle='#fff';g.font='bold 10px monospace';g.textAlign='center';
      g.fillText(n.id,q.x,q.y+42);g.fillStyle=n.stateColor;g.fillText(n.state.toUpperCase(),q.x,q.y+54);
      hits2.push({x:q.x,y:q.y,r:34,text:n.speak+'\\nTask: '+n.task+'\\nMemory: '+n.memory+'\\nConfidence: '+n.confidence});
      g.globalAlpha=1});
     var ships=[];graph.ships.forEach(function(f){(f.ships||[]).slice(0,2).forEach(function(s){ships.push(s)})});
     ships.slice(0,32).forEach(function(s,i){var x=35+(i%8)*92,y=475+Math.floor(i/8)*22;
      g.fillStyle=s.planetColor;g.beginPath();g.moveTo(x+16,y);g.lineTo(x-12,y-7);g.lineTo(x-7,y);g.lineTo(x-12,y+7);g.closePath();g.fill();
      g.fillStyle='#7fd4ff';for(var j=1;j<4;j++){g.globalAlpha=1-j*.22;g.beginPath();g.arc(x-14-j*7,y,2,0,7);g.fill()}g.globalAlpha=1;
      hits2.push({x:x,y:y,r:20,text:s.id+'. '+s.type+' at '+s.planet+' spaceport.\\nCargo: '+s.cargo+
       '\\nCrew: '+s.crew+'\\nCharge: '+s.chargeCells+' cells. Capacity '+s.capacityPackets+
       ' packets. Destination: recorded plan only. Time: distance window.'})});
     g.fillStyle='#f59e0b';g.fillRect(650,28,42,34);g.strokeStyle='#ffe9a8';g.strokeRect(650,28,42,34);
     g.fillStyle='#081226';g.font='bold 18px monospace';g.fillText('▦',671,52);
     hits2.push({x:671,y:45,r:30,text:(graph.crate||{}).speak||'Hearth Crate'});
     for(var ci=0;ci<8;ci++){var qx=45+ci*92;g.strokeStyle='#f59e0b';g.lineWidth=3;
      g.beginPath();g.moveTo(qx,455);g.lineTo(qx,425);g.lineTo(qx+34,425);g.lineTo(qx+34,442);g.stroke();
      g.fillStyle='#a8ffe0';for(var ni=0;ni<3;ni++){g.beginPath();g.arc(qx+8+ni*10,458,3,0,7);g.fill()}}
     hits2.push({x:360,y:440,r:42,text:'Native loading crew. Lift frames, mag sleds, dock cranes, sealers and hash scanners. Some natives travel with the ship and return home. Only recorded things move.'});
     g.fillStyle='#ffe9a8';g.font='bold 11px monospace';g.textAlign='center';
     g.fillText('THIS IS HOW IDEAS FLOW AROUND · SHIPS + PACKETS · MOTION IS NOT PROOF',360,20);
     dcv._hits=hits2;requestAnimationFrame(frame)}
    frame()}
   dcv.onclick=function(e){var r=dcv.getBoundingClientRect(),x=(e.clientX-r.left)*(720/r.width),
     y=(e.clientY-r.top)*(560/r.height),hs=dcv._hits||[];
    for(var i=hs.length-1;i>=0;i--)if(Math.hypot(x-hs[i].x,y-hs[i].y)<hs[i].r){
     hud.textContent=hs[i].text;speak(hs[i].text);return}};
   loadOrch(drawDash);
   var fh=document.createElement('div');fh.textContent='🔎 EVERYTHING FILTER · example: system=cargo planet=assay';
   fh.style.cssText='color:#a8ffe0;font:bold 14px monospace;margin:10px 0 6px';cin.appendChild(fh);
   var fin=document.createElement('input');fin.value='system=action';fin.setAttribute('aria-label','Universal filter formula');
   fin.style.cssText='width:100%;box-sizing:border-box;padding:13px;border-radius:9px;background:#fff;color:#081226;font:bold 15px monospace';cin.appendChild(fin);
   var fout=document.createElement('div');fout.style.cssText='margin-top:8px';
   function showRows(rows){fout.innerHTML='';rows.slice(0,30).forEach(function(r){var b=document.createElement('button');
     b.textContent='✦ '+(r.system||r.kind)+' · '+r.text;
     b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:11px;border-radius:8px;background:#0a1a33;color:#d8f2ff;border:1px solid #2a7a5f;font:bold 13px monospace';
     b.onclick=function(){speak(r.speak||r.text)};fout.appendChild(b)})}
   var frun=document.createElement('button');frun.textContent='▶ RUN EVERYTHING FILTER';
   frun.style.cssText='display:block;width:100%;margin:8px 0;padding:14px;border-radius:10px;background:#06d6a0;color:#081226;font:bold 15px monospace';
   frun.onclick=function(){loadMore(function(d){if(!d){fout.textContent='Recorded filter file not reachable. Nothing invented.';return}
     var r=universalFilter(d.filter.publicIndex,fin.value);
     if(!r.ok){fout.textContent=r.why;speak(r.why);return}speak(r.speech);showRows(r.rows)})};
   cin.appendChild(frun);
   ['system=action','system=cargo planet=assay','system=rights gate=held_human_gate','system=history','system=capability status=PARTIAL'].forEach(function(q){
    var b=document.createElement('button');b.textContent=q;
    b.style.cssText='margin:3px;padding:9px;border-radius:999px;background:#13294a;color:#d8f2ff;border:1px solid #06d6a0;font:bold 11px monospace';
    b.onclick=function(){fin.value=q;frun.onclick()};cin.appendChild(b)});
   cin.appendChild(fout);
   if(moreData){var ah=document.createElement('div');ah.textContent='🎬 RECORDED ACTIONS · tap to hear';
    ah.style.cssText='color:#ffe9a8;font:bold 14px monospace;margin:10px 0 6px';cin.appendChild(ah);
    cinematicActions(moreData,icemanLocal).forEach(function(a){var b=document.createElement('button');
     b.textContent=a.icon+' '+a.label.toUpperCase()+' · '+a.text;
     b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:11px;border-radius:8px;background:#17102a;color:#fff;border:1px solid #a86bd8;font:bold 13px monospace';
     b.onclick=function(){speak(a.speech)};cin.appendChild(b)})}
   filterPanel.appendChild(cin)}
  idx.presets.forEach(function(p){var b=document.createElement('button');
   b.textContent=p.icon+' '+p.label+' · '+p.count.toLocaleString();
   b.style.cssText='margin:3px;padding:9px 10px;border-radius:999px;font:bold 12px monospace;'+
    (FILTER.id===p.id?'background:#ffd700;color:#081226;border:2px solid #fff':
     'background:#0a1a33;color:#d8f2ff;border:1px solid #24507a');
   b.onclick=function(){setFilter(p.id,true);renderFilter()};filterPanel.appendChild(b)});
  var sel=idx.presets.filter(function(x){return x.id===FILTER.id})[0];
  var line=document.createElement('div');line.style.cssText='margin:8px 0;color:#a8ffe0';
  line.textContent=(sel?sel.speech:'')+' '+idx.limit;filterPanel.appendChild(line);
  var box=document.createElement('input');box.type='search';box.value=filterQuery;
  box.placeholder='Search planet, agent, ship, brain…';
  box.setAttribute('aria-label','Search planet or agent');
  box.style.cssText='width:100%;box-sizing:border-box;padding:11px;border-radius:9px;background:#fff;color:#081226;font:14px monospace;margin:4px 0';
  filterPanel.appendChild(box);
  var results=document.createElement('div');filterPanel.appendChild(results);
  function showResults(){results.innerHTML='';if(!filterQuery.trim())return;
   var r=searchFilters(liveFilter(),filterQuery),h=document.createElement('div');
   h.textContent=r.speech;h.style.cssText='margin:6px 0;color:#ffe9a8';results.appendChild(h);
   r.results.forEach(function(x){results.appendChild(itemButton(x))})}
  box.oninput=function(){filterQuery=box.value;showResults()};showResults();
  if(FILTER.id!=='all'){(idx.items[FILTER.id]||[]).slice(0,90).forEach(function(x){
    filterPanel.appendChild(itemButton(x))});
   if(!(idx.items[FILTER.id]||[]).length){var e=document.createElement('div');
    e.textContent='Nothing recorded in this category yet. Nothing invented.';filterPanel.appendChild(e)}}}
 filterBtn.onclick=function(){
  if(filterPanel.style.display!=='none'){filterPanel.style.display='none';return}
  renderFilter();filterPanel.style.display='block';
  var idx=liveFilter();
  speak('Filter and live tracking. '+idx.counts.all.count+' tracked things. Tap drones, ships, big brains, workers, natives, pipelines, warehouses, blocked, trade, hearts, stations, traveling, or planets. Search any planet or agent.')};
 tbBtn.onclick=function(){var r=deployTinyBrain(planets,factory,tst,{core:fullCore(),civ:liveFilter().civ},Date.now());
  saveTB();filterCache=null;
  if(r.ok){HL=liveFilter().items.tinybrains.filter(function(x){return x.id===r.brain.id})[0];
   try{root.OC.feed('sys',r.speech)}catch(e){}speak(r.speech+' Gold pin on the map.')}
  else speak(r.why);
  tbBtn.textContent='🧩 TB + · '+tst.brains.length};
 tbBtn.textContent='🧩 TB + · '+tst.brains.length;
 civBtn.onclick=function(){var c=liveCiv();
  if(civPanel.style.display!=='none'){civPanel.style.display='none';return}
  civPanel.innerHTML='';
  var head=document.createElement('div');
  head.textContent='🏙 CIVILIZATION INDEX run '+c.run+'\n'+Object.keys(c.counts).map(function(k){return k+': '+c.counts[k]}).join(' · ')+
   '\n\nLEGEND: '+Object.keys(c.legend).map(function(k){return k+' = '+c.legend[k]}).join('; ')+
   '\n\nDRONES: '+c.droneLocations.slice(0,17).map(function(d){return d.name+' 120 task ('+d.free+' free) +60 native'}).join('; ')+
   '\n\nWAREHOUSES: '+c.warehouses.map(function(w){return w.name}).join('; ')+
   '\n\nNEW WORKERS: '+(c.people.newWorkers.map(function(w){return w.name+'@'+w.planet}).join(', ')||'open core to load')+
   '\n\nTRAVELING: '+c.travel.length+' recorded movements. '+c.limit;
  civPanel.appendChild(head);
  CIV_LAYERS.forEach(function(k){var btn=document.createElement('button');
   btn.textContent=(LAY[k]?'☑ ':'☐ ')+k;btn.style.cssText='margin:4px;padding:7px 9px;border-radius:8px';
   btn.onclick=function(){LAY[k]=LAY[k]?0:1;btn.textContent=(LAY[k]?'☑ ':'☐ ')+k;speak(k+' layer '+(LAY[k]?'on':'off'))};
   civPanel.appendChild(btn)});
  civPanel.style.display='block';
  speak('Civilization index. '+c.counts.drones+' drones, '+c.counts.ships+' ships, '+c.counts.brainFleets+' separate brain fleets, '+c.counts.newWorkers+' new workers, '+c.counts.warehouseDrafts+' warehouse drafts, zero sales.')};
 councilBtn.onclick=function(){var r=brainCouncil(planets,factory,cst,liveCiv(),Date.now(),{scrapers:((root.OC7&&root.OC7.X&&root.OC7.X.scrapers)||(root.OC7&&root.OC7.scrapers)||[])});saveCouncil();
  if(councilPanel.style.display!=='none'){councilPanel.style.display='none';return}
  var v=treasuryView(r.treasury);
  councilPanel.textContent='🔐 PRIVATE BRAIN CHANNEL — big brains only, YOU see everything\n'+
   (r.messages||[]).slice(-14).map(function(m){return m.who+': '+m.line}).join('\n')+
   '\n\nDEADLOCK FORMULA: '+COUNCIL.deadlockFormula+
   '\n\nATLAS ORDERS (sometimes, bounded): '+((cst.atlasOrders||[]).map(function(o){return o.name+' '+o.order}).join('; ')||'none')+
   '\n\n◉ '+(v?v.speech:'')+'\nOwner or Ace can inject more resources, every injection recorded. Brains may request, never mint.'+
   '\n\n👑 '+architectShell().name+': unaffected by freeze, deadlock, loops, economy. Unlimited simulation Orbitals. '+architectShell().limit+
   '\n\n🤝 TRADE/TREATIES: '+((cst.economy||{}).accepted||0)+' accepted, '+((cst.economy||{}).refused||0)+' refused. '+((cst.economy||{}).stabilization||'')+
   '\n'+((cst.treaties||[]).concat(cst.trades||[]).slice(-10).map(function(o){return o.from+' → '+o.to+': '+o.what+' ['+(o.accepted?'ACCEPTED':'REFUSED: '+o.reason)+']'}).join('\n'))+
   '\n\nLORE: '+COUNCIL.lore;
  councilPanel.style.display='block';speak(councilSpeech(r))};
 brainBtn.onclick=function(){speak(brainSpeech(brainFleets(planets,factory,bst,Date.now())))};
 droneBtn.onclick=function(){speak(droneCensus(jobs,liveCore(),planets).speech)};
 legend.onclick=function(){var s=status(planets,st,jobs,Date.now());
  speak('Ultimate pipeline web. '+s.lanes+' lanes, '+s.stations+' stations, '+s.docks+
   ' docks, '+s.ports+' spaceports, one warehouse. '+s.flying+' recorded ships flying, '+
   s.queued+' queued, '+s.docked+' docked. '+s.limit)};
 root.OC7=root.OC7||{};root.OC7.web={status:function(){return status(planets,st,jobs,Date.now())},
  nodes:function(){return N},lanes:function(){return L},jobs:function(){return jobs},
  state:function(){return st},pipelines:function(){return planetPipelines(planets,factory)},feedback:function(){return feedback(planets,factory,st,jobs,Date.now())},drones:function(){return droneCensus(jobs,liveCore(),planets)},
  droneStations:function(){return droneStations(planets)},
  taskDrones:function(o){var r=taskDrones(dst,planets,Object.assign({now:Date.now()},o||{}));saveDrones();return r},
  finishDroneTask:function(id,proof){var r=finishDroneTask(dst,id,proof);saveDrones();return r},
  droneTasks:function(){return dst},hearts:function(){return planetHearts(planets,factory)},
  heartPlan:function(pid){return heartPlan(planets,factory,pid,dst)},
  askHeart:function(pid,q){return askHeart(planets,factory,pid,q,dst)},
  heartFeed:function(){return heartFeed(planets,factory,dst)},
  brains:function(){return brainFleets(planets,factory,bst,Date.now())},
  brainTour:function(id){return brainTour(planets,factory,id)},
  brainState:function(){return bst},council:function(){var r=brainCouncil(planets,factory,cst,liveCiv(),Date.now(),{scrapers:((root.OC7&&root.OC7.X&&root.OC7.X.scrapers)||(root.OC7&&root.OC7.scrapers)||[])});saveCouncil();return r},
  councilState:function(){return cst},treasury:function(){return treasuryView(ensureTreasury(cst,planets,factory,Date.now()))},
  inject:function(o){var r=injectResources(cst,o,Date.now());saveCouncil();return r},
  atlasOrder:function(o){var r=atlasOrder(cst,o,Date.now());saveCouncil();return r},
  architectShell:function(){return architectShell()},trade:function(){var r=economyTrade(planets,factory,cst,{scrapers:((root.OC7&&root.OC7.X&&root.OC7.X.scrapers)||(root.OC7&&root.OC7.scrapers)||[])},Date.now());saveCouncil();return r},civilization:function(){return liveCiv()},layers:function(){return LAY},
  filter:function(){return liveFilter()},setFilter:function(id){setFilter(id,true);return FILTER},
  search:function(q){return searchFilters(liveFilter(),q)},
  highlight:function(){return HL},
  miniPlanet:function(pid){return miniPlanet(planets,factory,{index:liveFilter(),council:cst,core:fullCore(),dst:dst},pid)},
  miniPlanets:function(){return miniPlanets(planets,factory,{index:liveFilter(),council:cst,core:fullCore(),dst:dst})},
  trailWeather:function(){return trailWeather(planets,factory,{tinyBrains:tst})},
  senseTrail:function(who,pid){return senseTrail(planets,factory,{tinyBrains:tst},who,pid)},
  readTrail:function(who,pid){return readTrail(planets,factory,{tinyBrains:tst,core:fullCore()},who,pid)},
  purposeLedger:function(){return purposeLedger(planets,factory,{tinyBrains:tst,core:fullCore()})},
  socialMoon:function(){return SOCIAL.moon(factory)},
  transferEnergy:function(o){return transferEnergy(planets,factory,trailSignatures(planets,factory,{tinyBrains:tst,core:fullCore()}),root.__OC_ENERGY_STATE=root.__OC_ENERGY_STATE||{adjust:{},receipts:[]},o)},
  factory:function(){return factory},planets:function(){return planets},councilStateRaw:function(){return cst},
  tinyBrains:function(){return tst},
  deployTB:function(){var r=deployTinyBrain(planets,factory,tst,{core:fullCore(),civ:liveFilter().civ},Date.now());saveTB();filterCache=null;return r},
  moveTB:function(id,pid,o){var r=moveTinyBrain(planets,tst,id,pid,o,Date.now());saveTB();filterCache=null;return r},api:api};
 draw()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})(typeof window!=='undefined'?window:this);
