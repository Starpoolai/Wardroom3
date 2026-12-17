const fs=require('fs'),vm=require('vm');
let spoken=[],store={},listeners={};
function el(tag){return{tag,children:[],style:{},textContent:'',value:'',width:900,height:650,
 appendChild(c){this.children.push(c);return c},
 querySelector(s){return this._q[s]},
 getContext(){return{fillRect(){},beginPath(){},moveTo(){},lineTo(){},stroke(){},arc(){},fill(){},fillText(){}}}}}
let body=el('body'), say=el('div'), payload=el('input'); payload.value='test ingredients';
let document={body,createElement(t){let e=el(t); if(t==='div'){let b=el('div'),c=el('canvas'); e._q={'#oc3d-b':b,'#oc3d-c':c}; e._b=b;} return e},
 addEventListener(k,f){listeners[k]=f}, getElementById(id){return id==='oc3d-say'?say:id==='oc3d-payload'?payload:null}};
let ctx={console,document,window:{},SpeechSynthesisUtterance:function(s){this.text=s},
 speechSynthesis:{cancel(){},speak(u){spoken.push(u.text)}},
 localStorage:{getItem:k=>store[k]||null,setItem:(k,v)=>store[k]=v},Math,JSON};
ctx.window=ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync((process.argv[2]||__dirname)+'/spatial-3d.js','utf8'),ctx);
listeners.DOMContentLoaded();
let launch=body.children.find(x=>x.textContent==='3D UNIVERSE');
let n=0,f=0; const t=(name,ok)=>{n++; if(!ok){f++;console.log('FAIL',name)}};
t('launch exists',!!launch);
launch.onclick(); t('speak-first no open yet',body.children.length===1&&/Tap again/.test(spoken.at(-1)));
launch.onclick(); let panel=body.children.find(x=>x.id==='oc3d'); t('opens second tap',!!panel);
let btns=panel._b.children; const B=l=>btns.find(x=>x.textContent===l); const tap2=l=>{B(l).onclick();B(l).onclick()};
t('X and Back present',!!B('X close')&&!!B('Back'));
tap2('Follow planet'); t('follow speaks',/Following/.test(spoken.at(-1)));
tap2('RANDOM'); t('random before mode refused',/Pick SHOWER or STRIKE first/.test(spoken.at(-1)));
tap2('Meteor STRIKE'); tap2('PICK PLANET'); tap2('E-Book Nexus');
let recs=JSON.parse(store.OC3D_METEOR_CRISIS||'[]');
t('strike recorded crisis/history/lore',recs.length===1&&recs[0].kind==='STRIKE'&&recs[0].targets[0]==='ebook'&&recs[0].currentCrisis&&recs[0].history&&recs[0].lore&&recs[0].payload==='test ingredients');
tap2('Meteor SHOWER'); tap2('RANDOM'); recs=JSON.parse(store.OC3D_METEOR_CRISIS);
t('shower random 3 targets no HQ/dropworld',recs.length===2&&recs[1].targets.length===3&&!recs[1].targets.includes('command')&&!recs[1].targets.includes('dropworld'));
tap2('Meteor STRIKE'); tap2('PICK PLANET'); tap2('Command HQ'); recs=JSON.parse(store.OC3D_METEOR_CRISIS);
t('HQ not a meteor planet target',recs.length===2);
tap2('X close'); t('X closes',panel.style.display==='none');
ctx.OC3D.open(); t('reopens',panel.style.display==='block');
tap2('Back'); t('Back closes',panel.style.display==='none');
t('HQ origin',JSON.stringify(ctx.OC3D.pos(ctx.OC3D.planets[0],4605))==='[0,0,0]');
t('height exists',ctx.OC3D.planets.some(p=>Math.abs(ctx.OC3D.pos(p,4605)[2])>10));
console.log(`3d-flow ${n-f}/${n}`); process.exit(f?1:0);
