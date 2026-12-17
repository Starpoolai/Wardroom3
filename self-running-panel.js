/* OC SELF-RUNNING / DESIGNS panel, Dec 16 2026. Additive, speak-first.
   Recorded LOCAL machine snapshot only (local run 16, 68 local drafts):
   not cloud, not phone, not live runtime, not a live warehouse claim. Panel also reads
   factory/state.json recorded truth and explains the separate browser localStorage shelf.
   Public-safe compact summary; existing interface otherwise unchanged.
   Not phone-verified. Cap 79, rights UNKNOWN, rehearsal not done, 0 sales. */
(function(){'use strict';
var armed=null,panel=null,say=null,content=null,data=null,recorded=null,searchInput=null;
function speak(s){try{var u=new SpeechSynthesisUtterance(s);speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){}
 if(say)say.textContent=s}
function btn(label,fn,big){var b=document.createElement('button');b.type='button';b.textContent=label;b.setAttribute('data-self-speak','1');
 b.style.cssText='display:block;width:100%;text-align:left;min-height:'+(big?68:60)+'px;margin:6px 0;'+
  'padding:14px 16px;font-size:'+(big?21:19)+'px;line-height:1.35;border-radius:14px;'+
  'background:#12213d;color:#ffffff;border:2px solid #00e5ff;cursor:pointer;touch-action:manipulation';
 b.onclick=function(){if(armed!==b){armed=b;speak(label+'. Tap again to do it.');return}armed=null;fn()};
 return b}
function clear(){armed=null;while(content.firstChild)content.removeChild(content.firstChild)}
function head(text){var h=document.createElement('h3');h.textContent=text;
 h.style.cssText='font-size:26px;margin:18px 0 8px;color:#ffd700';content.appendChild(h)}
function item(label,detail){content.appendChild(btn(label,function(){speak(detail||label)}))}
function runtimeText(){var r=data.runtime;
 return 'Snapshot taken '+data.snapshotAt+'. '+data.label+' Ticks recorded '+r.tickCount+
  '. Last tick '+r.lastTick+' at '+r.lastTickAt+', '+r.lastChannel+', status '+r.lastStatus+
  ', OC tick '+r.ocTick+'. One tick every '+r.intervalSeconds+' seconds. Errors '+r.errors+
  '. Duplicate ticks refused '+r.duplicatesRefused+'. Violations refused '+r.violationsRefused+
  '. '+r.honest+' Cap 79. Rights UNKNOWN. Human rehearsal not done. 0 buyer-ready. 0 sales.'}
function localShelf(){try{var v=JSON.parse(localStorage.getItem('OC7_PRODUCTION')||'null');
  return ((v&&v.tickets)||[]).filter(function(t){return t.heartbeat&&t.state==='tested_draft'}).length}
 catch(e){return null}}
function recordedText(){if(!recorded)return 'Recorded factory truth could not load from '+
  'factory/state.json. Nothing invented. The local snapshot below is older and separate.';
 var w=recorded.warehouse||[],lr=recorded.lastRun||{};
 return 'Recorded factory truth. Source: factory/state.json in this site. Run '+recorded.runs+
  ', last run recorded at '+(lr.at||'time not recorded')+'. Warehouse '+w.length+
  ' recorded drafts. Every recorded draft is capped 79, rights UNKNOWN, human rehearsal '+
  'not done, not buyer-ready. 0 buyer-ready. 0 sales. Last run made '+
  ((lr.made||[]).join(', ')||'none listed')+'.'}
function shelfText(){var n=localShelf();
 return 'Why the counts can differ. This browser or phone shelf is separate localStorage '+
  'state on this device only (OC7_PRODUCTION tested-draft tickets), not the recorded '+
  'factory warehouse. This device shelf now: '+(n===null?'could not be read':n+' tested drafts')+
  '. 0 tested drafts there does not erase the recorded warehouse in factory/state.json, '+
  'and the recorded drafts are still capped 79, not buyer-ready. The self-running snapshot '+
  'below is also separate: local machine snapshot taken '+data.snapshotAt+', run '+
  data.localFactory.run+', '+data.localFactory.drafts+' local drafts at that time.'}
function showRuntime(){clear();head('Recorded truth and local snapshot');
 item(recordedText());item(shelfText());
 item(runtimeText());item('Local factory in this snapshot: run '+data.localFactory.run+', '+
  data.localFactory.drafts+' local drafts. '+data.localFactory.label+'.');
 speak(recordedText()+' '+shelfText())}
function showChannels(){clear();head('9 local channels');
 data.channels.forEach(function(c){
  var t=c.name+'. Sent '+c.sent+', acknowledged '+c.acked+', returned '+c.returned+
   ', bounced '+c.bounced+', refused '+c.refused+'. Last tick '+c.lastTick+' at '+c.lastAt+
   ': '+c.who+' to '+c.to+', where '+c.where+', status '+c.status+'. '+c.kind+'.';
  item(t)});
 speak('9 local channels. Tap a channel to hear it exactly. Tap it again to hear it in full.')}
function showTopics(){clear();head('160 topics by planet');
 item('160 filed topics. 16 active planets, 10 each. '+data.topicCounts.keptRecordedWeb+
  ' recorded web topics kept, '+data.topicCounts.addedFromSpecs+
  ' from recorded ingredient specs. Dropworld 0. Recorded material only; a fact is rechecked before use.');
 data.topics.forEach(function(p){
  content.appendChild(btn(p.planet+': '+p.filed+' filed topics ('+p.keptRecordedWeb+
   ' recorded web kept, '+p.addedFromSpecs+' from recorded ingredient specs)',function(){
   clear();head(p.planet+': 10 topics');
   p.topics.forEach(function(t,i){item((i+1)+'. '+t)});
   content.appendChild(btn('Back to all planets',showTopics,true));
   speak(p.planet+'. 10 filed topics shown.')}))});
 speak('160 topics by planet. Pick a planet.')}
function designButton(x){item(x.who+' — '+x.planet+' — '+x.category.replace(/_/g,' ')+'. '+x.job,x.speakable)}
function showDesigns(){clear();head('512 explicit designs');
 var c=data.designCounts;
 item('512 explicit designs. '+c.activeAgents+' active named agents, including '+
  c.organizersInsideAgents+' Organizers. '+c.natives+' natives on '+c.planets+
  ' planets. '+c.topics+' topics. Structural quality only, not a human verdict: threshold '+
  data.designQuality.threshold+', lowest '+data.designQuality.min+', highest '+
  data.designQuality.max+', average '+data.designQuality.averageScore+', duplicates '+
  data.designQuality.duplicates+'.');
 Object.keys(c.byCategory).forEach(function(k){
  content.appendChild(btn(k.replace(/_/g,' ')+': '+c.byCategory[k],function(){
   clear();head(k.replace(/_/g,' ')+': '+c.byCategory[k]);
   data.designs.filter(function(x){return x.category===k}).forEach(designButton);
   content.appendChild(btn('Back to design counts',showDesigns,true));
   speak(k.replace(/_/g,' ')+'. '+c.byCategory[k]+' designs shown.')}))});
 data.designLimits.forEach(function(t){item('Honest limit. '+t)});
 speak('512 explicit designs. Pick a kind, or use Search designs.')}
function showKeySeats(){clear();head('Key seats');data.keySeats.forEach(designButton);
 speak('Key seats. Echo, ATLAS, Tova Meridian, ROUTE-1, SEAL-1, VERA Threshold, MARLO Outway, and Command HQ.')}
function search(q){q=String(q||'').toLowerCase().trim();if(!q)return [];
 return data.designs.filter(function(x){return (x.who+' '+x.job+' '+x.planet+' '+
  x.category+' '+x.role+' '+x.speakable).toLowerCase().indexOf(q)>=0})}
function showSearch(){clear();head('Search 512 designs');
 searchInput=document.createElement('input');searchInput.id='ocsr-search';
 searchInput.setAttribute('aria-label','Search designs by who, job, planet or kind');
 searchInput.setAttribute('placeholder','Who, job, planet or kind');
 searchInput.style.cssText='display:block;width:100%;min-height:64px;font-size:21px;padding:12px;box-sizing:border-box';
 content.appendChild(searchInput);
 content.appendChild(btn('SEARCH DESIGNS',function(){
  var q=searchInput.value,hits=search(q),shown=hits.slice(0,40);
  clear();head(hits.length+' designs found');
  item(hits.length+' designs found for '+(q||'nothing typed')+'. Showing '+shown.length+
   (hits.length>shown.length?'. Type more words to narrow it.':'.'));
  shown.forEach(designButton);
  content.appendChild(btn('Search again',showSearch,true));
  speak(hits.length+' designs found. Showing '+shown.length+'.')},true));
 speak('Search 512 designs by who, job, planet or kind. Type, then tap Search designs twice.')}
function showApproval(){clear();head('Human approval packet');
 var a=data.approval;
 item(a.sku+'. '+a.title+'. '+a.version+'. Status '+a.status+', queued '+a.queuedAt+'. '+a.text);
 item('This panel cannot approve, price, publish or sell anything. The owner tap, a human rights check, and a human rehearsal are still needed.');
 speak(a.sku+'. Cap 79. Rights UNKNOWN. Human rehearsal not done. 0 sales.')}
function build(){
 panel=document.createElement('div');panel.id='oc-self-running';
 panel.style.cssText='position:fixed;inset:0;z-index:99999;background:#050914;color:#ffffff;overflow:auto;padding:12px;font-size:19px';
 var top=document.createElement('div');
 top.style.cssText='position:sticky;top:0;background:#050914;padding:6px 0;z-index:2';
 var x=btn('✕ X close',function(){panel.style.display='none';speak('Closed. Back to where you were.')},true);
 var back=btn('← Back',function(){panel.style.display='none';speak('Back to where you were.')},true);
 [x,back].forEach(function(b){b.style.cssText+=';display:inline-block;width:48%;min-height:68px;font-size:24px;text-align:center;background:#ffd700;color:#081226'});
 top.appendChild(back);top.appendChild(x);panel.appendChild(top);
 var h=document.createElement('h2');h.textContent='SELF-RUNNING / DESIGNS';
 h.style.cssText='font-size:30px;margin:10px 0';panel.appendChild(h);
 say=document.createElement('div');say.id='ocsr-say';
 say.style.cssText='font-size:20px;line-height:1.4;margin:10px 0';panel.appendChild(say);
 var nav=document.createElement('div');panel.appendChild(nav);
 [['Local runtime snapshot',showRuntime],['9 channels',showChannels],
  ['160 topics by planet',showTopics],['512 designs',showDesigns],
  ['Key seats',showKeySeats],['Search designs',showSearch],
  ['Approval packet OCF-D664499A',showApproval]
 ].forEach(function(v){nav.appendChild(btn(v[0],function(){
   if(!data){speak('Snapshot still loading. Nothing invented.');return}v[1]()},true))});
 content=document.createElement('div');panel.appendChild(content);
 document.body.appendChild(panel)}
function open(){if(!panel)build();panel.style.display='block';
 if(window.OC_RECORDED_STATE)recorded=window.OC_RECORDED_STATE;
 if(data){showRuntime();return}
 if(window.OC_SELF_RUNNING_DATA){data=window.OC_SELF_RUNNING_DATA;showRuntime();return}
 speak('Loading recorded factory truth and the local machine snapshot.');
 Promise.all([fetch('self-running-snapshot.json').then(function(r){
   if(!r.ok)throw new Error('snapshot '+r.status);return r.json()}),
  fetch('factory/state.json').then(function(r){return r.ok?r.json():null})
   .catch(function(){return null})])
 .then(function(v){data=v[0];recorded=v[1];showRuntime()})
 .catch(function(){speak('The local snapshot could not load. Nothing invented. Existing Orbital Command still works. Use Back or X close.')})}
document.addEventListener('DOMContentLoaded',function(){
 var b=btn('SELF-RUNNING / DESIGNS',open,true);
 b.id='ocsr-open';
 b.style.cssText+=';position:fixed;right:10px;bottom:148px;z-index:99998;width:auto;max-width:92vw;min-height:64px;background:#12365e;color:#ffffff;text-align:center';
 document.body.appendChild(b)});
window.OCSelfRunning={open:open,search:search,
 data:function(){return data},setData:function(d){data=d}};
})();
