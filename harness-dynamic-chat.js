const C=require('./conversation.js'),f=require('./factory/state.json'),hq=require('./factory/hq.json');
let n=0,fail=0;const t=(name,c)=>{n++;if(!c){fail++;console.log('FAIL',name)}};
const Q={greeting:'hello',how_are_you:'how are you',mood:'your mood',energy:'energy',identity:'who are you',hq:'Meridian Table',job:'your job',latest_job:'latest job',first_job:'first job',count_jobs:'how many made',checked:'you checked',planet:'your planet',natives:'natives',topics:'topics',pipeline:'pipeline',cargo:'cargo',warehouse:'warehouse',lessons:'lessons',learned_today:'learned today',taught:'you taught',mentor:'mentor',relationships:'relationships',checker:'who checks',blockers:'blockers',freezes:'freeze',audit:'audit',experiments:'experiments',new_products:'new product',goal:'goal',dream:'dream',lore:'lore',story:'story',opinion_best:'best',opinion_weakest:'weakest',recommend:'recommend',priority:'priority',next:'next',teach_me:'teach me',quiz:'quiz me',ask_owner:'ask me',joke:'joke',thanks:'thanks',goodbye:'bye',small_talk:'weather',run_time:'last run',skills:'skills',ace_role:'ace role',data_gaps:'missing data',sales:'sales',rights:'rights',rehearsal:'rehearsal',quality:'quality',duplicates:'duplicates',who_busy:'busiest',compare:'compare',followup_why:'why',followup_more:'more',followup_proof:'prove it',thread_memory:'remember',unknown:'zqx'};
let s={},seen=new Set();
for(const [type,q] of Object.entries(Q)){let r=C.chat(s,'ORACLE-X',q,f,hq);seen.add(r.type);t(type+'='+r.type,r.type===type&&r.text.length>15)}
let s2={};C.chat(s2,'ATLAS','quiz me',f,hq);let qa=C.chat(s2,'ATLAS',String(f.warehouse.length),f,hq);seen.add(qa.type);
t('quiz_answer',qa.type==='quiz_answer'&&/Correct/.test(qa.text));
t('types>30',C.CHAT_TYPES.length===61&&seen.size>=60);
t('thread',s.threads['ORACLE-X'].length===30);
t('voices vary',new Set(C.agents(f).map(C.voiceOf)).size>=4);
let ch=C.chatter(f);console.log('chatter actual',ch.messages.length,ch.caps);
t('caps',ch.messages.length<=24&&ch.caps.concurrent===3&&ch.caps.automaticSpoken===0);
t('staggered',ch.messages.every(m=>m.slot>=0&&m.slot<8)&&Math.max(...ch.messages.map(m=>ch.messages.filter(x=>x.slot===m.slot).length))<=3);
t('kinds caps',Object.entries(ch.caps.kinds).every(([k,v])=>ch.messages.filter(m=>m.kind===k).length<=v));
t('no self/loops',ch.messages.every(m=>m.from!==m.to&&m.workRelated));
// large synthetic governor
let big=JSON.parse(JSON.stringify(f));big.warehouse=[];for(let i=0;i<200;i++)big.warehouse.push({sku:'S'+i,title:'T'+i,planet:'p'+i%17,maker:'A'+i%30,checker:'B'+i%30,run:f.runs});
t('big capped 24',C.chatter(big).messages.length<=24);
let o={},examples=[
 C.outcome(o,'ATLAS','ROUTE-1','queue',f,{}),
 C.outcome(o,'ORACLE-X','Nia Compass','experiment',f,{learn:true}),
 C.outcome(o,'Ace Echo','ATLAS','missing data',f,{adapt:true,change:'bring recorded data before next draft'}),
 C.outcome(o,'ORACLE-X','SEAL-1','assumption',f,{disagreement:9})];
console.log(JSON.stringify(examples,null,1));
t('four outcomes',examples.map(x=>x.outcome).join()==='conclusion,learning,adapting,disagreeing');
t('next job changes',o.nextJobAdjustments.length===4);
t('unsafe rejected',C.outcome(o,'ATLAS','ROUTE-1','x',f,{adapt:true,change:'sell it'}).checkerVerdict.startsWith('REJECT'));
console.log(`${n-fail}/${n} dynamic; types ${C.CHAT_TYPES.length}, proved ${seen.size}`);
process.exit(fail?1:0);
