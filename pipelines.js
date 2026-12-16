/* OC Ultimate Pipelines — the web (Dec 15, 2026)
   Planets + station + dock + spaceport each, one warehouse hub, five lane
   kinds (data, jobs, cargo, teaching, audit). Ships exist ONLY for recorded
   factory drafts being transported to their next real gate, plus the core
   recorded flights the core already draws. Transport runs on page-open time,
   arrivals are recorded, and arrival never performs the human rehearsal,
   rights check, approval, or sale. No ambient/fake ships. */
(function(root){
'use strict';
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
   status:drafts?'working':(work.status||'waiting'),recorded:drafts,workers:work.workers||[]});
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
  hearts:heartFeed(planets,f,dst),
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
 'warehouses','blocked','trade','hearts','stations','traveling','specialties','tinybrains','markers'];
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
  x.speech=x.name+'. Current spot: '+x.spot+' ('+((x.at||{}).basis||'recorded')+'). '+x.speech;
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
 /* Shell + Treasury */
 var shell=architectShell();
 push('shell',{id:'super-seed',name:shell.name,planet:shell.planet,
  at:at(shell.planet,shell.station,[64,-46]),
  speech:'SEEDKEEPER host. Unaffected by freeze, deadlock, loops and the economy. Unlimited repeatable simulation Orbitals. '+shell.limit});
 if(cst.treasury){var v=treasuryView(cst.treasury);
  push('shell',{id:'orbital-treasury',name:'Orbital Treasury',planet:'command',
   at:at('command','the treasury vault at Command HQ',[96,18]),
   speech:v.speech+' Owner or Ace can inject more resources, recorded.'})}
 var primary={};Object.keys(items).forEach(function(k){if(k!=='blocked'&&k!=='traveling')
  items[k].forEach(function(x){primary[x.id]=1})});
 var counts={all:{count:Object.keys(primary).length,unit:'tracked things (blocked and traveling are views, not double counted)'},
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
  shell:{count:items.shell.length,unit:cst.treasury?'the Architect Shell and the Orbital Treasury':'the Architect Shell; treasury loads with recorded state'}};
 var presets=FILTER_PRESETS.map(function(p){return {id:p.id,label:p.label,icon:p.icon,layers:p.layers.slice(),
   count:counts[p.id].count,unit:counts[p.id].unit,
   speech:p.label+': '+counts[p.id].count.toLocaleString()+' '+counts[p.id].unit+'.'}});
 return {run:f.runs||0,at:now,civ:civ,presets:presets,counts:counts,items:items,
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

var api={TB_LORE:TB_LORE,createTinyBrainState:createTinyBrainState,tinyBrainNeeds:tinyBrainNeeds,tinyBrainCoverage:tinyBrainCoverage,deployTinyBrain:deployTinyBrain,moveTinyBrain:moveTinyBrain,PLANET_GOV:PLANET_GOV,PLANET_SPECIALTIES:PLANET_SPECIALTIES,planetGovernment:planetGovernment,planetSpecialties:planetSpecialties,miniPlanet:miniPlanet,miniPlanets:miniPlanets,FILTER_LAYERS:FILTER_LAYERS,FILTER_PRESETS:FILTER_PRESETS,applyFilter:applyFilter,trackedPeople:trackedPeople,filterIndex:filterIndex,searchFilters:searchFilters,TRADE:TRADE,economyTrade:economyTrade,COUNCIL:COUNCIL,TREASURY:TREASURY,brainKnowledge:brainKnowledge,createCouncilState:createCouncilState,ensureTreasury:ensureTreasury,opsPerRun:opsPerRun,treasuryView:treasuryView,injectResources:injectResources,architectShell:architectShell,shellEffect:shellEffect,resolveDeadlock:resolveDeadlock,atlasOrder:atlasOrder,brainCouncil:brainCouncil,councilSpeech:councilSpeech,CIV_LAYERS:CIV_LAYERS,civilizationIndex:civilizationIndex,BRAINS:BRAINS,BRAIN_CFG:BRAIN_CFG,brainStop:brainStop,brainTour:brainTour,brainJobs:brainJobs,createBrainState:createBrainState,brainFleets:brainFleets,brainSpeech:brainSpeech,CAP:CAP,droneCensus:droneCensus,DRONE_CFG:DRONE_CFG,droneStations:droneStations,createDroneState:createDroneState,taskDrones:taskDrones,finishDroneTask:finishDroneTask,dronesBusy:dronesBusy,NATIVE_DRONES:NATIVE_DRONES,HEART:HEART,planetHearts:planetHearts,heartPlan:heartPlan,askHeart:askHeart,heartFeed:heartFeed,nodes:nodes,lanes:lanes,jobsFromFactory:jobsFromFactory,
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
   (cst.feed||[]).slice(before).forEach(function(l){try{root.OC.feed('sys',l)}catch(e){}})})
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
  filterCache={at:now,index:idx};return idx}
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
  speak(x.speech+(x.at&&x.at.kind==='unknown'?' No map pin, because no record names the place.':' Gold pin on the map.'))}
 function itemButton(x){var b=document.createElement('button');
  b.textContent='📍 '+x.name+' — '+x.spot;
  b.style.cssText='display:block;width:100%;text-align:left;margin:3px 0;padding:8px;border-radius:8px;background:#0a1a33;color:#d8f2ff;border:1px solid #24507a;font:12px monospace';
  b.onclick=function(){if(x.category==='planets'){miniPid=x.planet;renderFilter();
     speak(miniPlanet(planets,factory,{index:liveFilter(),council:cst,core:fullCore(),dst:dst},x.planet).speech)}
    else pickItem(x)};return b}
 function renderFilter(){
  var idx=liveFilter();filterPanel.innerHTML='';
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
  factory:function(){return factory},planets:function(){return planets},councilStateRaw:function(){return cst},
  tinyBrains:function(){return tst},
  deployTB:function(){var r=deployTinyBrain(planets,factory,tst,{core:fullCore(),civ:liveFilter().civ},Date.now());saveTB();filterCache=null;return r},
  moveTB:function(id,pid,o){var r=moveTinyBrain(planets,tst,id,pid,o,Date.now());saveTB();filterCache=null;return r},api:api};
 draw()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})(typeof window!=='undefined'?window:this);
