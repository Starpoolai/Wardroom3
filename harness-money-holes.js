// Runtime tamper attacks against extracted index.html truth gate.
const fs=require('fs');let s=fs.readFileSync('index.html','utf8');
function fn(name,next){let a=s.indexOf('function '+name),b=s.indexOf(next,a);return s.slice(a,b)}
let code=fn('hash310','\nfunction ')+'\n'+fn('truthReadiness','function productDisplayState')+fn('productDisplayState','function cargoProductLabel')+fn('deckSales','function deckText');
let DUAL_PRODUCTS=[{id:'x',human:'catalog'}],TRUTH_MARKERS=[/TODO/];
function buildMachinePayload(){return {payload:{real:1}}}
function guardCheck(){return {blocked:false,hash:'g'}}
function uhState(){return {feedback:[{kind:'sale',recorded:true,reference:'fake'}]}}
let OC={state:{agents:[{name:'SEAL-1'}]}};
eval(code);
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
let body='Real useful recorded product body with enough original content for a buyer test.';
let files=[{name:'a.md',hash:'abc123',bytes:10}];
let goodHash=hash310(body+'|a.md:abc123');
function rec(hash,approvalHash,status){return {type:'x',body,status,agentId:'QUILL',truth:{rightsState:'CLEAR',rightsEvidence:'ref',files,packageHash:hash,maker:'QUILL',tests:[{passed:true,packageHash:hash,checker:'SEAL-1'}],license:'x',honestLimits:'x',ownerApproval:{name:'Johntrail',packageHash:approvalHash}}}}
t(truthReadiness(rec('fnv1a-deadbeef','fnv1a-deadbeef','sold')).state!=='buyer_ready','fabricated hash refused');
t(truthReadiness(rec(goodHash,'fnv1a-old')).state==='ready_for_review','old hash approval refused');
t(truthReadiness(rec(goodHash,goodHash)).state==='buyer_ready','exact hash chain passes local shape');
t(productDisplayState(rec(goodHash,goodHash,'sold'))==='buyer_ready','edited sold never stands');
t(productDisplayState(rec(goodHash,goodHash,'listed'))==='buyer_ready','edited listed never stands');
t(deckSales()===0,'edited sale feedback not real sale');
console.log(`money-holes runtime ${n-f}/${n}`);process.exit(f?1:0);
