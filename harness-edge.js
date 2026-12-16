// New floor workers merged into old named workers, Dec 15 2026. Unplugged: fetch stub counts, no model.
const fs = require('fs');
const html = fs.readFileSync(__dirname + '/index.html', 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);

const store = {};
const localStorageStub = {
  getItem: k => (k in store ? store[k] : null),
  setItem: (k, v) => { store[k] = String(v); },
  removeItem: k => { delete store[k]; }
};
function makeEl() {
  const ctx2d = new Proxy({}, {
    get: (t, k) => { if (k === 'canvas') return {}; return () => ({}); },
    set: () => true
  });
  return {
    innerHTML: '', textContent: '', value: '', style: {}, dataset: {},
    width: 800, height: 600,
    getContext: () => ctx2d,
    classList: { add(){}, remove(){}, toggle(){}, contains(){return false} }, contains(){return true},
    addEventListener(){}, appendChild(){}, querySelector(){ return makeEl(); },
    querySelectorAll(){ return []; }, setAttribute(){}, getAttribute(){ return null; },
    focus(){}, click(){}, remove(){}
  };
}
const elById = {};
const documentStub = {
  hidden: false, body: makeEl(), head: makeEl(),
  getElementById: (id) => { if(!elById[id]){elById[id]=makeEl();elById[id].id=id} return elById[id] }, activeElement:null,
  querySelector: () => makeEl(), querySelectorAll: () => [],
  createElement: () => makeEl(), addEventListener(){}
};
const spoken = [];
let currentUtt = null, fetchCalls = 0;
class FakeUtterance {
  constructor(text){ this.text = text; this.rate = 1; this.pitch = 1; this.onend = null; this.onerror = null; }
}
const windowStub = {
  localStorage: localStorageStub, setInterval: () => 0, clearInterval(){},
  setTimeout: () => 0, requestAnimationFrame: () => 0, addEventListener(){},
  fetch: async () => { fetchCalls++; return { json: async () => ({}) }; },
  location: { href: 'https://starpoolai.github.io/Wardroom3/' },
  speechSynthesis: {
    speak(u){ spoken.push(u); currentUtt = u; },
    cancel(){ if (currentUtt && currentUtt.onerror) { const u = currentUtt; currentUtt = null; u.onerror({ error: 'canceled' }); } },
    getVoices(){ return []; }
  },
  console
};
windowStub.window = windowStub;
windowStub.document = documentStub;
const sandbox = {
  window: windowStub, document: documentStub, localStorage: localStorageStub, console,
  location: { hash: '', href: 'https://starpoolai.github.io/Wardroom3/' },
  setInterval: () => 0, clearInterval(){}, setTimeout: () => 0,
  requestAnimationFrame: () => 0, fetch: windowStub.fetch,
  SpeechSynthesisUtterance: FakeUtterance, alert:()=>{}, confirm:()=>false, prompt:()=>null,
  crypto: require('crypto').webcrypto, TextEncoder, TextDecoder,
  Blob: class{constructor(p,o){this.parts=p;this.type=o&&o.type}},
  URL:{createObjectURL:()=>'blob:test',revokeObjectURL(){}}
};
sandbox.globalThis = sandbox;
const vm = require('vm');
vm.createContext(sandbox);
for (const s of scripts) vm.runInContext(s, sandbox);
sandbox.OC7 = sandbox.window.OC7;
sandbox.OC = sandbox.window.OC;

const OC = sandbox.window.OC, OC7 = sandbox.window.OC7, X = OC7.X;



let pass=0,fail=0;function check(n,c){c?pass++:fail++;console.log((c?'  PASS — ':'  FAIL — ')+n)}
const E=OC7.edge;
// recorded failure for log-to-rule: real goods then audit cap records
OC7.twoGroups.curriculum.teachAll({usagePercent:33});
const s=E.status(),rt=E.redTeam();
console.log('COMPACT',JSON.stringify({o:s.compact.originalBytes,c:s.compact.compactBytes,saved:s.compact.savedPercent}),'RAG',JSON.stringify(s.rag),'CTX',JSON.stringify(s.context),'ADAPTERS',s.adapters,s.adapterBytes);
check('red team 15 items honest',rt.length===15&&rt.some(x=>/seam only/.test(x.verdict))&&rt.some(x=>/not bought/.test(x.verdict)));
check('compact smaller',s.compact.compactBytes<s.compact.originalBytes&&s.compact.savedPercent>30);
// equivalence original vs compact
let eq=0,tot=0;const probes=['experiment log hypothesis research','ebook guide workbook book','handoff cards owner','hash ledger file','content calendar posting','provenance passport','intake kit business','shot list camera'];
probes.forEach(q=>{tot++;if(OC7.floor.predict('routing',q).label===E.predict('routing',q).label)eq++});
[['repair',['missing_limits']],['repair',['private']],['checker_precheck',['has_provenance','has_how_to_use','json_ok','has_limits','maker_not_checker','hashes_ok','deep_enough']]].forEach(([t,f])=>{tot++;if(OC7.floor.predict(t,f).label===E.predict(t,f).label)eq++});
console.log('EQUIV',eq+'/'+tot);
check('compact equivalence',eq===tot);
const rag=E.search('experiment hypothesis checks');
console.log('RAG HITS',rag.hits.map(h=>h.id+':'+h.score).join(','));
check('offline RAG cited',rag.hits.length>0&&rag.hits.every(h=>h.id&&h.text)&&rag.fetch===0);
check('RAG no invention',E.search('zzzzqqqq').hits.length===0);
check('context cache 34',E.context().count===34&&E.context().coreHash);
check('17 planet adapters',E.adapters().length===17&&E.adapters().every(a=>a.hash&&a.bytes>0&&a.designs.length===2));
const dv=E.draftVerify('experiment log hypothesis research test');
console.log('DRAFT',JSON.stringify(dv));
check('draft and verify',dv.draft&&dv.checks.length===5);
check('spend blocked',E.draftVerify('sell this now').state==='blocked_at_operator_gate');
const lr=E.logToRule();console.log('LOG RULES',lr.rules.length,lr.rules.map(r=>r.count).join(','));
check('log to rule recorded',lr.rules.length>0&&lr.rules.every(r=>r.examples.length));
check('webgpu download refused',E.webgpu({downloadModel:true}).state==='download_refused'&&E.webgpu().downloaded===false);
const b=E.bundle();
check('sneakernet bundle',b.hash&&b.files.length===4&&b.adapters.length===17);
const fs2=require('fs'),base=__dirname+'/';
check('PWA files',JSON.parse(fs2.readFileSync(base+'manifest.webmanifest','utf8')).short_name==='OC'&&/oc-edge-v2/.test(fs2.readFileSync(base+'sw.js','utf8'))&&/workflow_dispatch/.test(fs2.readFileSync(base+'.github/workflows/edge-distill.yml','utf8')));
check('html card',/EDGE OFFLINE/.test(E.html()));
check('fetch 0',fetchCalls===0);
(async()=>{const idb=await E.saveRag();console.log('IDB',JSON.stringify(idb));
check('indexeddb seam fallback',!!idb.state);
const proof={pass,fail,status:{compact:{originalBytes:s.compact.originalBytes,compactBytes:s.compact.compactBytes,savedPercent:s.compact.savedPercent,hash:s.compact.hash},rag:s.rag,context:s.context,adapters:s.adapters,adapterBytes:s.adapterBytes},equivalence:eq+'/'+tot,ragHits:rag.hits.map(h=>h.id),draftVerify:dv,logRules:lr,bundle:b,redTeam:rt,indexedDB:idb,fetchCalls};
if(process.env.EDGE_WRITE){const out=process.env.EDGE_OUT||(__dirname+'/edge-out');
 fs2.mkdirSync(out+'/sneakernet',{recursive:true});
 fs2.writeFileSync(out+'/edge-proof.json',JSON.stringify(proof,null,2));
 ['index.html','manifest.webmanifest','sw.js','icon.svg'].forEach(f=>fs2.copyFileSync(base+f,out+'/sneakernet/'+f));
 const crypto=require('crypto');const sums=['index.html','manifest.webmanifest','sw.js','icon.svg'].map(f=>crypto.createHash('sha256').update(fs2.readFileSync(out+'/sneakernet/'+f)).digest('hex')+'  '+f).join('\n');
 fs2.writeFileSync(out+'/sneakernet/SHA256SUMS',sums+'\n');
 fs2.writeFileSync(out+'/EDGE-OFFLINE.md','# OC edge offline — red-teamed\n\n'+rt.map(x=>'- **'+x.item+'** ('+x.verdict+'): '+x.oc).join('\n')+'\n\nCompact trees '+s.compact.originalBytes+' -> '+s.compact.compactBytes+' bytes (-'+s.compact.savedPercent+'%), equivalence '+eq+'/'+tot+'. Offline RAG '+s.rag.docs+' cited chunks, '+s.rag.terms+' terms. Context cache '+s.context.count+' packets. '+s.adapters+' planet adapters. PWA + service worker local; GitHub Actions prepared, manual only, NOT pushed or run. WebLLM seam only, no download. Sneakernet folder with SHA256SUMS. Fetch 0 in proof. Drafts only, 0 sales, nothing spent/pushed/published.\n');}
console.log(pass+'/'+(pass+fail));process.exit(fail?1:0)})();
