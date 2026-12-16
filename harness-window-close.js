/* OC Window Close harness: every custom window open -> big X -> back.
   Minimal DOM (no headless browser in this environment); phone test owed. */
'use strict';
const fs=require('fs'),path=require('path');
let spoken=[];
class El{
 constructor(tag){this.tagName=tag.toUpperCase();this.children=[];this.dataset={};
  this.style={};this.attrs={};this.id='';this.className='';this.textContent='';
  this._cls=new Set();const s=this;
  this.classList={toggle(c,on){on?s._cls.add(c):s._cls.delete(c)},
   contains(c){return s._cls.has(c)},add(c){s._cls.add(c)}}} 
 get firstChild(){return this.children[0]||null}
 get nextSibling(){if(!this.parent)return null;const i=this.parent.children.indexOf(this);return this.parent.children[i+1]||null}
 setAttribute(k,v){this.attrs[k]=v} getAttribute(k){return this.attrs[k]}
 appendChild(c){c.parent=this;this.children.push(c);return c}
 insertBefore(c,ref){c.parent=this;const i=ref?this.children.indexOf(ref):-1;
  i<0?this.children.push(c):this.children.splice(i,0,c);return c}
 querySelector(s){return this.children.find(x=>x.tagName===s.toUpperCase())||null}
 focus(){global.document.activeElement=this}
}
let els=[],views=[],navs=[],extras=[];
function make(tag,id){const e=new El(tag);e.id=id||'';els.push(e);return e}
const map=make('section','v-map');map._cls.add('view');map._cls.add('on');views.push(map);
const feed=make('section','v-feed');feed._cls.add('view');views.push(feed);
['map','feed'].forEach(v=>{const b=make('button','nav-'+v);b.dataset.v=v;navs.push(b)});
const opener=make('button','opener');
global.document={body:make('body'),activeElement:opener,readyState:'complete',
 createElement:t=>new El(t),
 getElementById:id=>els.find(e=>e.id===id)||null,
 querySelector:s=>s==='.view.on'?views.find(v=>v._cls.has('on')):null,
 querySelectorAll:s=>s==='.view'?views:s==='nav button'?navs:extras,
 addEventListener(){}};
global.OC7={voice:{tap:t=>spoken.push(t)}};
const W=require('./window-close.js');
let c=[];const t=(n,x)=>c.push([n,!!x]);
const xOf=el=>el.children.find(x=>x.className==='oc-window-x');
// every registered overlay: open -> X -> closed, view + focus back
W.WINDOWS.forEach(w=>{
 const el=make('div',w.id);el.appendChild(new El('div'));el.style.display='block';
 global.document.activeElement=opener;W.scan();
 const x=xOf(el);
 t(w.id+' big X top',x&&x.textContent==='✕'&&el.children[0]===x&&
   /52px/.test(x.style.cssText)&&/sticky/.test(x.style.cssText)&&
   /Close/.test(x.attrs['aria-label'])&&x.attrs['data-self-speak']==='1');
 feed._cls.add('on');map._cls.delete('on'); // view moved while open
 x.onclick({preventDefault(){},stopPropagation(){}});
 t(w.id+' X closes + back',el.style.display==='none'&&map._cls.has('on')&&
   !feed._cls.has('on')&&global.document.activeElement===opener);
 // rerender wipes children (innerHTML='') -> scan puts exactly one X back
 el.children=[];el.style.display='block';W.scan();W.scan();
 t(w.id+' rerender one X',el.children.filter(y=>y.className==='oc-window-x').length===1);
 xOf(el).onclick();
});
// sub-windows inside filter: X runs their own go-back, not just hide
[['pulse-sense','Pulse Sense window'],['overlap','overlap window'],
 ['cinematic','cinematic filter window'],['mini-planet','filter window']].forEach(([id,label])=>{
 const el=new El('div');el.dataset.ocWindow=label;el.dataset.ocWindowId=id;
 let back=0;el._ocClose=()=>back++;extras=[el];W.scan();
 const x=xOf(el);x&&x.onclick();
 t(id+' X goes back',x&&back===1)});
extras=[];
// expanded details card
const d=new El('details');d.open=true;d.appendChild(new El('summary'));
d.appendChild(new El('pre'));extras=[d];W.scan();
t('details X',xOf(d)&&d.children[1]===xOf(d));
xOf(d).onclick();t('details X closes',d.open===false);extras=[];
t('speaks close',spoken.some(s=>/Closed the .*Back to where you were/.test(s)));
t('escape/native honest',/native alert/.test(W.honest));
// source audit: ids exist in shipped code, sub-windows marked, script loaded
const src=['index.html','pipelines.js','conversation.js','edge-run.js']
 .map(f=>fs.readFileSync(path.join(__dirname,f),'utf8')).join('\n');
t('all ids in code',W.WINDOWS.every(w=>src.includes(w.id)));
t('subwindows marked',W.SUBWINDOWS.every(id=>src.includes(id)));
t('script loaded',src.includes('<script src="window-close.js"></script>'));
t('fixed panels audited',(src.match(/position:fixed/g)||[]).length===3);
// exact-words regression (live fc0b421): 30-36px cap + flex shrink in the
// scrolling deck clipped it to a thin yellow line and squashed the 52px X
const vt=(src.match(/#ocVoiceText\{[^}]+\}/g)||[]);
const px=(s,k)=>{const m=s.match(new RegExp(k+':(\\d+)px'));return m?+m[1]:0};
t('exact words not shrunk',/flex:0 0 auto/.test(vt[0])&&/z-index:5/.test(vt[0]));
t('exact words full X + text',vt.length===2&&vt.every(s=>px(s,'min-height')>=112&&
 px(s,'max-height')>=152)&&!/max-height:(30|36)px/.test(src));
t('exact words scrolled into view',/box\.scrollIntoView\(\{block:'nearest'\}\)/.test(src));
c.forEach(([n,ok])=>console.log((ok?'PASS ':'FAIL ')+n));
console.log(c.filter(x=>x[1]).length+'/'+c.length);
process.exit(c.every(x=>x[1])?0:1);
