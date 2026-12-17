const fs=require('fs'),vm=require('vm'),path=require('path');
const dir=process.argv[2]||__dirname;
let spoken=[],listeners={};
function el(tag){const e={tag,children:[],style:{},textContent:'',value:'',attrs:{},
 appendChild(c){this.children.push(c);return c},
 removeChild(c){this.children=this.children.filter(x=>x!==c);return c},
 setAttribute(k,v){this.attrs[k]=v}};
 Object.defineProperty(e,'firstChild',{get(){return this.children[0]||null}});return e}
let body=el('body');
let document={body,createElement:el,addEventListener(k,f){listeners[k]=f}};
let data=JSON.parse(fs.readFileSync(path.join(dir,'self-running-snapshot.json'),'utf8'));
let state=JSON.parse(fs.readFileSync(path.join(dir,'factory/state.json'),'utf8'));
let ctx={console,document,SpeechSynthesisUtterance:function(s){this.text=s},
 speechSynthesis:{cancel(){},speak(u){spoken.push(u.text)}},Math,JSON,Error,
 localStorage:{getItem:k=>k==='OC7_PRODUCTION'?JSON.stringify({tickets:[]}):null},
 fetch:()=>Promise.reject(new Error('harness uses injected snapshot'))};
ctx.window=ctx;ctx.OC_SELF_RUNNING_DATA=data;ctx.OC_RECORDED_STATE=state;vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(dir,'self-running-panel.js'),'utf8'),ctx);
let n=0,f=0;const t=(name,ok)=>{n++;if(!ok){f++;console.log('FAIL',name)}};
const all=(e=body)=>[e,...e.children.flatMap(c=>all(c))];
const B=label=>all().find(x=>x.tag==='button'&&x.textContent===label);
const has=s=>all().some(x=>String(x.textContent).includes(s));
const tap2=b=>{b.onclick();b.onclick()};
listeners.DOMContentLoaded();
let launch=B('SELF-RUNNING / DESIGNS');t('big launch visible',!!launch&&/position:fixed/.test(launch.style.cssText)&&/min-height:64px/.test(launch.style.cssText));
launch.onclick();t('first tap speaks exactly, no open',spoken.at(-1)==='SELF-RUNNING / DESIGNS. Tap again to do it.'&&!all().find(x=>x.id==='oc-self-running'));
launch.onclick();let panel=all().find(x=>x.id==='oc-self-running');
t('second tap opens',!!panel&&panel.style.display==='block');
t('local not cloud/phone/live',has('Local machine snapshot only')&&has('not phone')&&has('not a claim about the live warehouse'));
t('local run16 68 labelled',has('run 16')&&has('68 local drafts'));
t('snapshot PST ticks',has(data.snapshotAt)&&/PST/.test(data.snapshotAt)&&has('Ticks recorded '+data.runtime.tickCount));
t('recorded truth run17 71 source time',state.runs===17&&state.warehouse.length===71&&has('Source: factory/state.json')&&has('Run 17')&&has(state.lastRun.at)&&has('Warehouse 71 recorded drafts')&&has(data.snapshotAt));
t('recorded capped not buyer-ready',state.warehouse.every(w=>w.score_capped===79&&w.rights==='UNKNOWN'&&!w.buyerReady)&&has('capped 79')&&has('not buyer-ready')&&has('0 sales'));
t('browser shelf 0 separate explained',has('separate localStorage')&&has('OC7_PRODUCTION')&&has('0 tested drafts')&&has('does not erase the recorded warehouse'));
t('run17 packets named',state.lastRun.made.every(x=>has(x)));
t('big X and Back',!!B('✕ X close')&&!!B('← Back')&&/min-height:68px/.test(B('✕ X close').style.cssText));
let ch=B('9 channels');ch.onclick();t('nav speak-first',spoken.at(-1)==='9 channels. Tap again to do it.');
ch.onclick();t('9 channels shown',data.channels.length===9&&data.channels.every(c=>has(c.name)));
tap2(B('160 topics by planet'));
t('160 topics 16 planets',data.topics.length===16&&data.topics.reduce((a,p)=>a+p.topics.length,0)===160&&has('160 filed topics'));
tap2(all().find(x=>x.tag==='button'&&x.textContent.startsWith('ebook: 10')));
t('planet topics listed',data.topics.find(p=>p.planet==='ebook').topics.every(x=>has(x)));
tap2(B('512 designs'));
t('512 counts',data.designs.length===512&&has('512 explicit designs')&&has('named agent: 97')&&has('cargo ship: 128'));
tap2(B('Key seats'));t('key seats',data.keySeats.length===8&&has('VERA Threshold')&&has('Command HQ'));
tap2(B('Search designs'));
let input=all().find(x=>x.id==='ocsr-search');input.value='VERA Threshold';
tap2(B('SEARCH DESIGNS'));t('search finds who',has('designs found')&&has('VERA Threshold'));
t('search by planet/job',ctx.OCSelfRunning.search('printforge').length>0&&ctx.OCSelfRunning.search('librarian').length>0);
tap2(B('Approval packet OCF-D664499A'));
t('approval gates',has('OCF-D664499A')&&has('Cap 79')&&has('Rights UNKNOWN')&&has('Human rehearsal not done')&&has('0 sales'));
t('panel cannot approve',has('cannot approve, price, publish or sell'));
let x=B('✕ X close');x.onclick();t('X speak-first stays open',panel.style.display==='block');
x.onclick();t('X second tap closes',panel.style.display==='none');
ctx.OCSelfRunning.open();tap2(B('← Back'));t('Back closes',panel.style.display==='none');
t('compact summary',fs.statSync(path.join(dir,'self-running-snapshot.json')).size<600000);
t('design index fields',data.designs.every(x=>x.who&&x.job&&x.planet&&x.speakable));
console.log(`self-running-panel ${n-f}/${n}`);process.exit(f?1:0);
