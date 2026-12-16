/* OC Window Close — one central system feature. Dec 16, 2026 10:04 AM PST.
   "Little windows that pop open need X buttons to get to go back to close
   the window" Every custom popup / little window / panel / drawer / expanded
   card gets the same big X in the top corner. One tap closes it, goes back
   to the view underneath, returns focus, and speaks. Interface otherwise
   unchanged. Native browser alert/prompt/confirm keep the browser's own
   OK/Cancel controls; pages cannot add buttons inside those. */
(function(root){
'use strict';
var WINDOWS=[
 {id:'pSheet',label:'planet window'},
 {id:'filterPanel',label:'filter window'},
 {id:'civPanel',label:'civilization index window'},
 {id:'councilPanel',label:'brains and treasury window'},
 {id:'edgePanel',label:'edge run window'},
 {id:'ocTalkPanel',label:'talk to agents window'},
 {id:'ocStorageWarning',label:'storage warning'},
 {id:'ocVoiceText',label:'exact words window'}];
var SUBWINDOWS=['pulse-sense','overlap','cinematic','mini-planet'];
function labelOf(el){
 if(el.dataset&&el.dataset.ocWindow)return el.dataset.ocWindow;
 var w=WINDOWS.filter(function(x){return x.id===el.id})[0];
 if(w)return w.label;
 if(el.tagName==='DETAILS')return 'expanded text window';
 return 'window'}
function visible(el){
 if(el.tagName==='DETAILS')return !!el.open;
 if(el.style&&el.style.display==='none')return false;
 try{return !root.getComputedStyle||root.getComputedStyle(el).display!=='none'}catch(e){return true}}
function speak(t){
 try{if(root.OC7&&root.OC7.voice&&root.OC7.voice.tap)return root.OC7.voice.tap(t)}catch(e){}
 try{if(root.speechSynthesis&&root.SpeechSynthesisUtterance)
  root.speechSynthesis.speak(new root.SpeechSynthesisUtterance(t))}catch(e){}}
function capture(el){
 if(el._ocPrev||!visible(el)||!root.document)return;
 var v=root.document.querySelector?root.document.querySelector('.view.on'):null;
 var a=root.document.activeElement;
 el._ocPrev={view:v?v.id:null,focus:a&&a.id?a.id:null}}
function restore(el){
 var p=el._ocPrev;el._ocPrev=null;if(!p||!root.document)return;
 if(p.view&&root.document.querySelectorAll){
  root.document.querySelectorAll('.view').forEach(function(x){
   if(x.classList)x.classList.toggle('on',x.id===p.view)});
  root.document.querySelectorAll('nav button').forEach(function(b){
   if(b.classList&&b.dataset)b.classList.toggle('on','v-'+b.dataset.v===p.view)})}
 if(p.focus){var f=root.document.getElementById(p.focus);
  if(f&&f.focus)try{f.focus()}catch(e){}}}
function close(el,quiet){
 var label=labelOf(el);
 if(typeof el._ocClose==='function')el._ocClose();
 else if(el.tagName==='DETAILS')el.open=false;
 else if(el.style)el.style.display='none';
 restore(el);
 if(!quiet)speak('Closed the '+label+'. Back to where you were.');
 return {ok:true,closed:label,visible:visible(el)}}
function install(el){
 if(!el||!root.document)return null;
 capture(el);
 var kids=el.children?Array.prototype.slice.call(el.children):[];
 var old=kids.filter(function(x){return x.className==='oc-window-x'})[0];
 if(old)return old;
 var label=labelOf(el),b=root.document.createElement('button');
 b.type='button';b.className='oc-window-x';b.textContent='✕';
 b.setAttribute('aria-label','Close the '+label+' and go back');
 b.setAttribute('title','Close and go back');
 b.setAttribute('data-self-speak','1');
 b.setAttribute('data-speak','Close the '+label+' and go back.');
 /* Big phone target, top corner, sticky so scrolling never loses it.
    It takes its own row first, so it never covers the opening text. */
 b.style.cssText='position:sticky;top:0;z-index:999;display:block;'+
  'width:52px;height:52px;min-width:52px;min-height:52px;margin:0 0 8px auto;'+
  'padding:0;border-radius:14px;background:#ffd700;color:#081226;'+
  'border:3px solid #ffffff;font:900 28px/1 system-ui,sans-serif;'+
  'box-shadow:0 2px 10px rgba(0,0,0,.55);cursor:pointer;touch-action:manipulation';
 b.onclick=function(e){
  if(e){if(e.preventDefault)e.preventDefault();if(e.stopPropagation)e.stopPropagation()}
  return close(el)};
 if(el.tagName==='DETAILS'){
  var s=el.querySelector?el.querySelector('summary'):null;
  if(s&&s.nextSibling)el.insertBefore(b,s.nextSibling);
  else if(s)el.appendChild(b);else el.insertBefore(b,el.firstChild)}
 else el.insertBefore(b,el.firstChild);
 return b}
function scan(){
 if(!root.document)return [];
 var found=[];
 WINDOWS.forEach(function(w){var el=root.document.getElementById(w.id);
  if(el){install(el);found.push(w.id)}});
 if(root.document.querySelectorAll){
  root.document.querySelectorAll('[data-oc-window],details').forEach(function(el){
   install(el);found.push((el.dataset&&el.dataset.ocWindowId)||el.id||el.tagName)})}
 return found}
function boot(){
 scan();
 if(root.MutationObserver&&root.document&&root.document.body){
  var queued=false;
  new root.MutationObserver(function(){
   if(queued)return;queued=true;
   setTimeout(function(){queued=false;scan()},0)
  }).observe(root.document.body,{childList:true,subtree:true,
   attributes:true,attributeFilter:['style','class','open']})}
 if(root.document&&root.document.addEventListener)
  root.document.addEventListener('keydown',function(e){
   if(e.key!=='Escape')return;
   var open=WINDOWS.map(function(w){return root.document.getElementById(w.id)})
    .filter(function(el){return el&&visible(el)});
   if(open.length)close(open[open.length-1])})}
var api={WINDOWS:WINDOWS,SUBWINDOWS:SUBWINDOWS,install:install,close:close,
 scan:scan,visible:visible,labelOf:labelOf,boot:boot,
 honest:'custom OC windows only; native alert prompt confirm keep browser OK Cancel; phone test owed'};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}
root.OCWindowClose=api;
if(root.document&&root.document.readyState==='loading')
 root.document.addEventListener('DOMContentLoaded',boot);else boot();
})(typeof window!=='undefined'?window:globalThis);
