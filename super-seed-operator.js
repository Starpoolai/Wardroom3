/* Super Seed Shell operator screen — Dec 16, 2026 12:49 PM PST, local only.
   Owner exact: "And make sure you update my Super seed shell so I could have
   the same abilities and more. and eliminate bugs. orbitals. to spin. and
   when I'm in that super seed shell create me a special option dashboard
   with all my special options. A super seed shell viewer. screen. an
   operator screen. so I could be placed in the world and see and and
   interact with the things I need to interact with. and with especially
   with the other agents. I could give knowledge money or fouls. with
   anything I meet."
   Interpretation recorded plainly: "orbitals to spin" = Orbitals to spend
   AND the orbital cycle/spin abilities; "fouls" read as files.
   Inside OC he is only Supreme Grand Architect. Deterministic recorded
   answers and receipts only; never invented inhabitant speech or learning.
   Orbitals are internal simulation value, never real money. Static/local:
   no external send, publish, payment, fake rights/rehearsal/sales/proof,
   no truth deleted, drones get no brain or Spark. Phone test owed.
   Web ingredients checked Dec 16, 2026 12:50 PST America/Los_Angeles:
   oversized touch targets and confirmation for consequential actions,
   whole row is the target, focus return, voice+touch+sight together. */
(function(root){'use strict';
var KEY='OC7_SUPER_SEED_OPERATOR_V1',WHO='Supreme Grand Architect';
var PERSONAL=/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b|password|secret|api[ _-]?key/i;
function fnv(s){var h=0x811c9dc5;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}
 return ('0000000'+h.toString(16)).slice(-8)}
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){
 return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function create(env){
 env=env||{};
 var store=env.store||{load:function(){try{return JSON.parse(localStorage.getItem(KEY))}catch(e){return null}},
  save:function(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch(e){}}};
 var st=store.load()||{seq:0,gifts:[],packets:[]};
 if(!Array.isArray(st.gifts))st.gifts=[]; if(!Array.isArray(st.packets))st.packets=[];
 function save(){store.save(st)}
 function body(){var bs=(env.bodies&&env.bodies())||[];
  return bs.filter(function(b){return b.key==='super-seed'})[0]||null}
 function inShell(){var b=body();return !!(b&&b.occupant)}
 function refuse(why){return {ok:false,reason:why,executed:false}}
 function factory(){return (env.factory&&env.factory())||{}}
 function where(){var b=body();if(!b)return {known:false,text:'Super Seed Shell record UNKNOWN.'};
  var c=(env.cycle&&env.cycle())||{},p=(c.planets||{})[b.planetId],pl=c.planning||{};
  var phase=p?(p.phase==null?'the center does not orbit':'recorded phase '+p.phase+', period '+p.periodTicks+' ticks, fixed circle radius '+p.radius):'cycle UNKNOWN';
  return {known:true,planetId:b.planetId,station:b.station,state:b.state,travel:b.travel||null,
   occupied:!!b.occupant,phase:phase,
   bottleneck:pl.bottleneck?('Bottleneck lane '+(pl.bottleneck.lane||[]).join(' to ')+', '+pl.bottleneck.hqRoutesUsingIt+' HQ routes.'):'Bottleneck UNKNOWN.',
   text:'You are '+(b.occupant?'in the Super Seed Shell':'not in the Super Seed Shell')+' at '+b.station+
    ', planet '+b.planetId+'. Headquarters in the middle, every planet its own fixed circle; '+phase+'.'+
    (b.travel?' In recorded transit to '+b.travel.to+', ETA tick '+b.travel.etaTick+'.':'')}}
 function whoHere(){var b=body();if(!b)return [];
  var f=factory(),pid=b.planetId,w=(f.planetWork||{})[pid]||{},loc=(f.locals||{})[pid]||{};
  var out=(w.workers||[]).map(function(n){return {id:'agent:'+n,kind:'agent',name:n,
    record:'Recorded factory worker on '+pid+': '+(w.namedJob||'recorded work')+', status '+(w.status||'UNKNOWN')+'.'}});
  out.push({id:'heart:'+pid,kind:'Heart',name:pid+' Heart',record:'Planet Heart. Both planets decide a tree brush; Headquarters does not dictate everything.'});
  out.push({id:'natives:'+pid,kind:'natives',name:pid+' natives',record:'Natives with the job-tree mind. Locals filed '+(loc.filed||0)+' recorded topics here.'});
  out.push({id:'organizers:'+pid,kind:'Organizers',name:pid+' Organizers',record:'Two Organizers per active planet: clean, dedupe, taint, compress, route.'});
  out.push({id:'librarian:'+pid,kind:'librarian',name:pid+' librarian',record:'Baby planet library pointers; private contents never copied.'});
  out.push({id:'jobtree:'+pid,kind:'job tree',name:pid+' job tree',record:'Small temporary job tree on the planet. Thought tree detaches when far; the network does not break.'});
  out.push({id:'drones:'+pid,kind:'bounded drone pool',name:pid+' drone pool',record:'Bounded drones: direct only, no brain, no Spark, no conversation, no independent decisions.'});
  out.push({id:'station:'+pid,kind:'station',name:b.station,record:'Your recorded station on '+pid+'.'});
  if(b.shipPresence)out.push({id:'ship:presence',kind:'ship',name:'Recorded ship presence',record:'Ship presence snapshot from entry; live berth UNKNOWN here.'});
  return out}
 function meet(id){if(!inShell())return refuse('The operator screen works when you are in the Super Seed Shell.');
  var m=whoHere().filter(function(x){return x.id===id})[0];
  return m?{ok:true,executed:false,who:m,text:m.name+'. '+m.record+' Deterministic record, not invented speech.'}
          :refuse('That is not recorded here. Nothing invented.')}
 function ask(qid){if(!inShell())return refuse('Enter the Super Seed Shell first.');
  var c=(env.contact&&env.contact())||{},e=(c.exchanges||[]).filter(function(x){
   return x.question.questionId===qid})[0];
  return e?{ok:true,executed:false,question:e.question.text,answer:e.response.answer,
    sources:e.response.sources,at:c.at,text:e.response.answer}
   :refuse('UNKNOWN. No recorded Echo or Command HQ answer for that.')}
 function questions(){var c=(env.contact&&env.contact())||{};
  return (c.exchanges||[]).map(function(e){return {id:e.question.questionId,
   seat:e.question.seat,text:e.question.text}})}
 function receipt(kind,to,detail,extra){st.seq++;
  var r=Object.assign({id:'SSO-'+String(st.seq).padStart(4,'0'),kind:kind,from:WHO,to:to,
   detail:detail,tick:env.tick?env.tick():'UNKNOWN',ack:'recorded receipt; review gates still decide',
   truthDeleted:0},extra||{});
  r.hash=fnv(JSON.stringify(r));st.gifts.push(r);save();
  if(env.delta)try{env.delta('Super Seed operator: '+kind+' to '+to,[r.id])}catch(e){}
  return r}
 function giveKnowledge(to,text){if(!inShell())return refuse('Enter the Super Seed Shell first.');
  text=String(text||'').replace(/\s+/g,' ').trim();
  if(!to||!text)return refuse('A recipient and the knowledge words are needed.');
  if(PERSONAL.test(text))return refuse('Refused: no secrets or private details ride in OC packets.');
  var p={id:'SSO-KNOW-'+fnv(to+text),to:to,text:text.slice(0,600),state:'proposal through Echo and VERA review gates',
   limit:'A recorded lesson packet, not instant competence. Competence still needs proof.'};
  if(!st.packets.some(function(x){return x.id===p.id}))st.packets.push(p);
  var r=receipt('knowledge',to,p.text,{packet:p.id,state:p.state});
  return {ok:true,packet:p,receipt:r,text:'Knowledge packet '+p.id+' recorded for '+to+'. '+p.limit}}
 function giveOrbitals(to,amount){if(!inShell())return refuse('Enter the Super Seed Shell first.');
  amount=Math.round(Number(amount)||0);
  if(!to||!isFinite(amount)||amount<1)return refuse('A recipient and a positive finite Orbital amount are needed.');
  var issued=env.superAct?env.superAct({action:'issue_orbitals',amount:amount,confirmed:true,
   reason:'Super Seed operator gift to '+to}):null;
  if(!issued||!issued.ok)return refuse('Recorded Architect issuance refused: '+((issued&&issued.reason)||'UNKNOWN'));
  var r=receipt('orbitals',to,amount+' simulation Orbitals',
   {amount:amount,currency:'simulation Orbitals, never real money or revenue',
    issuance:issued.decision&&issued.decision.id});
  return {ok:true,receipt:r,text:amount+' simulation Orbitals recorded for '+to+
   ' by Architect issuance '+(r.issuance||'')+'. Internal simulation value only, never real money.'}}
 function files(){var f=factory();
  return (f.warehouse||[]).map(function(w){var names=Object.keys(w.files||{});
   return {sku:w.sku,title:w.title,planet:w.planet,rights:w.rights,scoreCapped:w.score_capped,
    pointer:'factory warehouse '+w.sku,file:names[0]||null,hash:names[0]?w.files[names[0]]:null}})}
 function giveFile(to,sku){if(!inShell())return refuse('Enter the Super Seed Shell first.');
  var f=files().filter(function(x){return x.sku===sku})[0];
  if(!to||!f)return refuse('A recipient and a recorded OC file are needed. No private local file enters public OC.');
  var r=receipt('file',to,f.title,{sku:f.sku,pointer:f.pointer,file:f.file,sha256:f.hash,
   rights:f.rights,taint:'recorded OC draft, capped '+f.scoreCapped+'; rights '+f.rights});
  return {ok:true,receipt:r,text:'File packet recorded for '+to+': '+f.title+', '+f.sku+
   ', pointer plus hash. Rights '+f.rights+'; a draft, not buyer-ready.'}}
 function act(action,input){if(!inShell())return refuse('Enter the Super Seed Shell first.');
  if(['publish','external_send','payment','clear_rights','buyer_ready','fabricate_proof','delete'].indexOf(action)>-1)
   return refuse('Honest gate: static local OC cannot publish, pay, send outside, fabricate rights, rehearsal, sales or proof, or delete truth.');
  var out=env.superAct&&env.superAct(Object.assign({action:action,confirmed:true},input||{}));
  return out||refuse('Shell action UNKNOWN.')}
 return {where:where,whoHere:whoHere,meet:meet,ask:ask,questions:questions,files:files,
  giveKnowledge:giveKnowledge,giveOrbitals:giveOrbitals,giveFile:giveFile,act:act,
  inShell:inShell,body:body,state:function(){return st},WHO:WHO};
}
var api={create:create,KEY:KEY};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OCSuperSeedOperator=api;
/* Browser seam: one deck button, one persistent panel outside the Suite,
   so Suite rerenders never wipe fields, scroll or focus here. */
if(typeof document!=='undefined'&&document.body){
 var data={factory:{},contact:{},cycle:{}};
 function grab(url,k){try{fetch(url,{cache:'no-store'}).then(function(r){return r.json()})
  .then(function(d){data[k]=d;if(panel&&panel.style.display!=='none')render()}).catch(function(){})}catch(e){}}
 grab('factory/state.json','factory');grab('factory/echo_hq_contact.json','contact');
 grab('factory/orbital_cycle_learning.json','cycle');
 function DB(){return root.OC7&&root.OC7.driverBodies}
 var op=create({bodies:function(){return DB()?DB().bodies():[]},
  superAct:function(x){return DB()&&DB().superAct(x)},
  factory:function(){return (root.OC7&&root.OC7.web&&root.OC7.web.factory&&root.OC7.web.factory().runs)?root.OC7.web.factory():data.factory},
  contact:function(){return data.contact},cycle:function(){return data.cycle},
  tick:function(){return root.OC&&root.OC.state?root.OC.state.tick:'UNKNOWN'},
  delta:function(reason,refs){return DB()&&DB().shellDelta('super-seed',{reason:reason,refs:refs})}});
 root.OC7=root.OC7||{};root.OC7.superSeedOperator=op;
 var panel=null,content=null,sel={to:'',sku:'',planet:'m2m',amount:'100',knowledge:''};
 function speak(t){if(root.OC7&&root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(t)}
 function btn(id,label,say,confirm){return '<button id="'+id+'" '+(confirm?'data-confirm="1" ':'')+
  'data-speak="'+esc(say)+'" style="display:block;width:100%;min-height:56px;margin:8px 0;'+
  'font-size:18px;text-align:left;padding:12px;white-space:normal">'+esc(label)+'</button>'}
 function render(){if(!content)return;var w=op.where(),here=op.whoHere();
  if(!sel.to&&here.length)sel.to=here[0].name;
  var fs=op.files();if(!sel.sku&&fs.length)sel.sku=fs[0].sku;
  var h='<h2 style="margin:4px 0">Super Seed Shell — Operator Screen</h2><p>'+esc(w.text)+'</p><p>'+esc(w.bottleneck||'')+'</p>';
  if(!op.inShell()){
   h+=btn('ssoEnter','Enter the Super Seed Shell','Enter the one Super Seed Shell where it is recorded. Tap again to do it.',1);
   h+='<p>The special options open when you are in the Shell.</p>';content.innerHTML=h;bind();return}
  h+='<h3>Who and what is here</h3>'+here.map(function(m,i){
    return btn('ssoMeet'+i,m.name+' — '+m.kind,m.name+'. '+m.record)}).join('');
  h+='<h3>Ask Echo and Command HQ</h3>'+op.questions().map(function(q,i){
    return btn('ssoAsk'+i,(q.seat==='echo'?'Echo: ':'HQ: ')+q.text,'Ask '+(q.seat==='echo'?'Ace Echo':'Command HQ')+': '+q.text)}).join('');
  h+='<h3>Give to anything you meet</h3><label>Recipient <select id="ssoTo" style="min-height:52px;font-size:18px;width:100%">'+
   here.map(function(m){return '<option '+(m.name===sel.to?'selected':'')+'>'+esc(m.name)+'</option>'}).join('')+'</select></label>';
  h+='<label>Knowledge words <input id="ssoKnow" value="'+esc(sel.knowledge)+'" style="min-height:52px;font-size:18px;width:100%"></label>';
  h+=btn('ssoGiveKnow','Give knowledge','Give the knowledge words in the box to '+sel.to+' as a recorded lesson packet through Echo and VERA review. Not instant competence. Tap again to do it.',1);
  h+='<label>Orbitals <input id="ssoAmt" type="number" value="'+esc(sel.amount)+'" style="min-height:52px;font-size:18px;width:100%"></label>';
  h+=btn('ssoGiveOrb','Give Orbitals','Give '+sel.amount+' simulation Orbitals to '+sel.to+' by recorded Architect issuance. Never real money. Tap again to do it.',1);
  h+='<label>Recorded OC file <select id="ssoSku" style="min-height:52px;font-size:18px;width:100%">'+
   fs.map(function(f){return '<option value="'+esc(f.sku)+'" '+(f.sku===sel.sku?'selected':'')+'>'+esc(f.title)+'</option>'}).join('')+'</select></label>';
  h+=btn('ssoGiveFile','Give file','Give recorded OC file '+sel.sku+' to '+sel.to+', pointer plus hash, rights stay UNKNOWN. Tap again to do it.',1);
  h+='<h3>Special options</h3><label>Fast travel to <select id="ssoPlanet" style="min-height:52px;font-size:18px;width:100%">'+
   Object.keys((data.factory.planetWork)||{command:1,m2m:1}).map(function(p){
    return '<option '+(p===sel.planet?'selected':'')+'>'+esc(p)+'</option>'}).join('')+'</select></label>';
  h+=btn('ssoTravel','Fast travel','Fast travel the Super Seed Shell to '+sel.planet+', recorded ETA, no fake arrival. Tap again to do it.',1);
  h+=btn('ssoUpgrade','One-touch upgrade the Shell','One-touch upgrade the Super Seed Shell. It never fakes proof, rights or competence. Tap again to do it.',1);
  h+=btn('ssoFleet','Command up to half the fleet','Command up to fifty percent of the total recorded fleet. The other half keeps the universe running. Tap again to do it.',1);
  h+=btn('ssoRelease','Release the fleet','Release the Architect fleet command. Tap again to do it.',1);
  h+=btn('ssoCreateFleet','Create a fleet','Create a recorded company fleet under ATLAS, existing caps and costs. Tap again to do it.',1);
  h+=btn('ssoInspect','Inspect the system','Inspect recorded system counts. Read only.');
  h+=btn('ssoLeave','Leave the Shell','Leave the Super Seed Shell. Seed-and-Delta is written and the Shell docks dormant. Tap again to do it.',1);
  h+='<p id="ssoOut" aria-live="polite"></p><p>Local only. Phone test owed. Orbitals are simulation value, never real money.</p>';
  content.innerHTML=h;bind()}
 function out(t){var e=document.getElementById('ssoOut');if(e)e.textContent=t;speak(t)}
 function on(id,fn){var e=document.getElementById(id);if(e)e.onclick=fn}
 function bind(){
  [['ssoTo','to'],['ssoSku','sku'],['ssoPlanet','planet'],['ssoAmt','amount'],['ssoKnow','knowledge']]
  .forEach(function(x){var e=document.getElementById(x[0]);if(e)e.onchange=function(){sel[x[1]]=e.value;render()}});
  on('ssoEnter',function(){var d=root.OC7.driver,cur=d&&d.current();
   if(!cur||cur.identity!=='johntrail'){if(cur){out('Another driver is in the seat. The Super Seed Shell is yours only.');return}
    d.start({identity:'johntrail'})}
   var r=DB().enter({bodyKey:'super-seed',expiryTicks:500});
   render();out(r.ok?op.where().text:(r.reason||'Entry refused.'))});
  op.whoHere().forEach(function(m,i){on('ssoMeet'+i,function(){out(op.meet(m.id).text||op.meet(m.id).reason)})});
  op.questions().forEach(function(q,i){on('ssoAsk'+i,function(){var r=op.ask(q.id);out(r.text||r.reason)})});
  on('ssoGiveKnow',function(){var e=document.getElementById('ssoKnow');sel.knowledge=e?e.value:sel.knowledge;
   var r=op.giveKnowledge(sel.to,sel.knowledge);out(r.text||r.reason)});
  on('ssoGiveOrb',function(){var r=op.giveOrbitals(sel.to,sel.amount);out(r.text||r.reason)});
  on('ssoGiveFile',function(){var r=op.giveFile(sel.to,sel.sku);out(r.text||r.reason)});
  on('ssoTravel',function(){var r=op.act('fast_travel',{planetId:sel.planet});render();
   out(r.ok?'Recorded fast transit to '+sel.planet+', ETA tick '+r.result.etaTick+'.':r.reason)});
  on('ssoUpgrade',function(){var r=op.act('one_touch_upgrade',{target:'shell|super-seed'});out(r.ok?'Shell upgrade recorded. Proof is not faked.':r.reason)});
  on('ssoFleet',function(){var r=op.act('command_fleet',{});out(r.ok?'Direct command recorded: '+r.result.ships+' ships, at most half.':r.reason)});
  on('ssoRelease',function(){var r=op.act('release_fleet',{});out(r.ok?'Fleet command released.':r.reason)});
  on('ssoCreateFleet',function(){var r=op.act('fleet',{});out(r.ok?'Recorded fleet created under ATLAS.':r.reason)});
  on('ssoInspect',function(){var r=op.act('inspect_all',{});out(r.ok?JSON.stringify(r.records):r.reason)});
  on('ssoLeave',function(){var r=DB().exit({bodyKey:'super-seed'});render();
   out(r.ok?'You left the Super Seed Shell. Seed-and-Delta written; it docks dormant.':(r.reason||'Exit refused.'))});
 }
 function mount(){if(panel)return;
  panel=document.createElement('section');panel.id='superSeedOperator';
  panel.setAttribute('data-oc-window','Super Seed Shell operator window');
  panel.setAttribute('data-oc-window-id','super-seed-operator');
  panel.style.cssText='display:none;position:fixed;inset:0;z-index:9998;overflow:auto;background:#0a1020;color:#f5e9c8;padding:16px;font-size:18px';
  var back=document.createElement('button');back.id='ssoBack';back.textContent='Back';
  back.style.cssText='min-height:56px;min-width:96px;font-size:18px;position:sticky;top:0';
  back.setAttribute('data-speak','Back. Close the operator screen and return where you were.');
  back.onclick=function(){close()};
  content=document.createElement('div');panel.appendChild(back);panel.appendChild(content);
  document.body.appendChild(panel);
  document.addEventListener('keydown',function(e){
   if(e.key==='Escape'&&panel.style.display!=='none')close()});
  var deck=document.getElementById('ocDeck')||document.body,b=document.createElement('button');
  b.id='ssoOpen';b.textContent='SUPER SEED SHELL';b.style.cssText='min-height:52px;font-size:16px;margin:4px';
  b.setAttribute('data-speak','Super Seed Shell operator screen. Your special options when you are in the Shell.');
  b.onclick=function(){panel.style.display='block';render();speak(op.where().text)};
  deck.appendChild(b)}
 function close(){if(root.OCWindowClose&&root.OCWindowClose.close)root.OCWindowClose.close(panel);
  else panel.style.display='none'}
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);else mount();
}
})(typeof window!=='undefined'?window:globalThis);
