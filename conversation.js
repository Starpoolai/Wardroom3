/* OC Conversation + Meridian Table (Dec 15, 2026)
   Agents answer ONLY from recorded factory state. Unknown = said plainly,
   never invented. LLM seats are optional advisory; deterministic truth
   and SEAL-1 stay authoritative. Quiet Bridge packets: WHO WHERE NEED
   PROOF NEXT. No network except same-origin factory JSON. */
(function(root){
'use strict';
var SEATS={'ATLAS':'Command HQ, Meridian Table command seat',
 'Tova Meridian':'Command HQ planner, Meridian Table plan seat (0.5B standalone)',
 'ROUTE-1':'logistics, Meridian Table logistics seat',
 'SEAL-1':'independent checker, outside every brain',
 'ORACLE-X':'R&D old Spark, Granite Seat with Nia Compass',
 'Nia Compass':'R&D new agent, Granite Seat with ORACLE-X',
 'Ember Coda':'E-Book Nexus drafter (360M)',
 'Iceman':'circuit breaker seat, scoped freeze',
 'Ace Echo':'inspection and audit'};
function agents(f){f=f||{};var s={};
 Object.keys(SEATS).forEach(function(k){s[k]=1});
 Object.keys(f.planetWork||{}).forEach(function(p){((f.planetWork[p]||{}).workers||[])
  .forEach(function(w){s[w]=1})});
 (f.warehouse||[]).forEach(function(w){s[w.maker]=1;s[w.checker]=1});
 return Object.keys(s).filter(Boolean).sort()}
function homeOf(a,f){var h=null;Object.keys((f||{}).planetWork||{}).forEach(function(p){
 if((((f.planetWork[p]||{}).workers)||[]).indexOf(a)>=0)h=p});return h}
function answer(a,q,f,hq){
 f=f||{};q=String(q||'').toLowerCase();
 var wh=f.warehouse||[],mine=wh.filter(function(w){return w.maker===a}),
  checked=wh.filter(function(w){return w.checker===a}),home=homeOf(a,f),
  work=home?(f.planetWork||{})[home]:null,
  lessons=(f.peerLessons||[]).filter(function(x){return x.teacher===a||x.student===a}),
  blocked=Object.keys(f.planetWork||{}).filter(function(p){return /blocked/.test((f.planetWork[p]||{}).status||'')});
 function none(w){return a+': no recorded '+w+' in factory state run '+(f.runs||0)+'. I will not invent it.'}
 if(/who|you\b|seat|brain|headquarter|meridian/.test(q)){
  if(hq&&/meridian|headquarter|table/.test(q))return 'Meridian Table, Command HQ. '+
   hq.seat.params+' seat, three sitters: ATLAS command, Tova Meridian plan, ROUTE-1 logistics. '+
   'SEAL-1 checks outside. '+hq.commands.length+' recorded commands, '+
   hq.commands.filter(function(c){return /REJECT/.test(c.seal1.verdict)}).length+
   ' rejected. '+hq.seat.history;
  return a+'. '+(SEATS[a]||(home?'recorded worker on '+home:'recorded factory agent'))+
   '. Made '+mine.length+' checked drafts, checked '+checked.length+'.'}
 if(/job|work|made|product|doing/.test(q))return mine.length?a+': I made '+
  mine.map(function(w){return w.sku+' '+w.title+' (run '+w.run+', checked '+w.checker+', 79 capped, draft)'}).join('; ')+'.'
  :(work?a+': my planet job is '+(work.namedJob||work.status)+'. No draft under my name yet.':none('job'));
 if(/planet|home|where/.test(q))return home?a+': '+home+', status '+work.status+
  '. Named job: '+(work.namedJob||'recorded')+'. Workers: '+(work.workers||[]).join(', ')+
  '. Natives filed '+(((f.locals||{})[home]||{}).filed||0)+' topics.':none('home planet');
 if(/pipeline|ship|cargo|route|deliver/.test(q))return a+': warehouse '+wh.length+
  ' checked drafts. Cargo goes warehouse to Proving Ground, waiting on human rehearsal. '+
  'Native data packets go to Command. My recorded cargo: '+
  (mine.map(function(w){return w.sku}).join(', ')||'none')+'. Arrival is never a sale.';
 if(/lesson|learn|teach|mentor/.test(q))return lessons.length?a+': '+
  lessons.map(function(x){return 'run '+x.run+' '+x.teacher+' taught '+x.student+' '+x.taught.design+
   ', teach-back '+(x.teachBackPassed?'passed':'not passed')}).join('; ')+'.':none('lessons');
 if(/block|stuck|freeze|problem|audit/.test(q))return a+': blocked planets '+
  (blocked.join(', ')||'none')+'. Freezes '+((f.freezes||[]).length)+
  '. Every draft still owes human rehearsal, rights, owner approval. 0 sales.';
 if(/goal|together|why/.test(q))return a+': everybody together, real checked digital products, proof over motion. Run '+
  (f.runs||0)+', warehouse '+wh.length+', 0 buyer-ready, 0 sales.';
 if(/next/.test(q))return a+': next real gate is a human rehearsal of a checked draft; '+
  'Ace brings new recorded data for blocked planets on the hourly visit.';
 return a+': ask me job, planet, pipeline, cargo, lessons, blockers, goal, or next. I answer recorded state only.'}
/* Agents talking to each other: packets derived from recorded events only. */
function packets(f){f=f||{};var out=[];
 (f.peerLessons||[]).slice(-8).forEach(function(x){out.push({who:x.teacher+' → '+x.student,
  where:'learning pipeline',need:'teach '+x.taught.design,proof:x.sku+' teach-back '+x.teachBackPassed,
  next:'student builds under independent checker',kind:'mentor/peer'})});
 Object.keys(f.locals||{}).forEach(function(p){var l=f.locals[p],w=(((f.planetWork||{})[p]||{}).workers||[])[0]||'ATLAS';
  out.push({who:'locals:'+p+' → '+w,where:p+' station',need:'pick up native-processed information',
   proof:l.filed+' topics filed: '+(l.topics||[]).slice(0,3).join(', '),next:'Command shared awareness',kind:'natives'})});
 (f.debriefs||[]).slice(-3).forEach(function(d){out.push({who:'Ace Echo → ATLAS',where:'Command HQ',
  need:'debrief run '+(d.run||'?'),proof:JSON.stringify(d.made||d).slice(0,160),
  next:'Ace follow-up packet',kind:'audit'})});
 return out}
/* Meridian Table into ledger, history, lore, feed, radio, roster. Idempotent. */
function registerHQ(env,hq){
 if(!hq||!hq.seat)return {ok:false};
 var st=env.state=env.state||{};st.ledger=st.ledger||[];st.history=st.history||[];
 st.roster=st.roster||[];var added=[];
 if(!st.ledger.some(function(x){return x.id==='HQ-MERIDIAN-TABLE'})){
  st.ledger.push({id:'HQ-MERIDIAN-TABLE',kind:'hq-seat',name:hq.seat.name,params:hq.seat.params,
   sitters:hq.seat.sitters,outsideChecker:'SEAL-1',commands:hq.commands.map(function(c){
    return {at:c.at,verdict:c.seal1.verdict,hash:c.hash}}),
   note:'advisory only; model never in repo; Orbitals/dollars: none'});added.push('ledger')}
 if(!st.history.some(function(x){return x.id==='HQ-MERIDIAN-TABLE'})){
  st.history.push({id:'HQ-MERIDIAN-TABLE',text:hq.seat.history});added.push('history')}
 if(!st.roster.some(function(x){return x.name==='Meridian Table'})){
  st.roster.push({name:'Meridian Table',kind:'three-seat HQ brain',home:'Command HQ',
   sitters:['ATLAS','Tova Meridian','ROUTE-1'],checker:'SEAL-1'});added.push('roster')}
 var lore=env.lore,line='Meridian Table seated at Command HQ: ATLAS, Tova Meridian and ROUTE-1 '+
  'in one bigger brain, SEAL-1 checking outside. '+hq.commands.length+' recorded commands.';
 if(lore&&Array.isArray(lore.entries)&&!lore.entries.some(function(e){return e.id==='HQ-MERIDIAN-TABLE'})){
  lore.entries.unshift({id:'HQ-MERIDIAN-TABLE',tick:env.tick||0,kind:'hq-seat',text:line});added.push('lore')}
 if(env.radio&&Array.isArray(env.radio.dispatches)&&
    !env.radio.dispatches.some(function(d){return d.id==='HQ-MERIDIAN-TABLE'})){
  env.radio.dispatches.unshift({id:'HQ-MERIDIAN-TABLE',tick:env.tick||0,kind:'hq',text:line,spoken:false});added.push('radio')}
 if(added.length&&env.feed)env.feed('sys','🪑 '+line);
 return {ok:true,added:added,line:line}}
/* Dynamic owner chat: many grounded types, thread memory, no invented facts. */
var CHAT_TYPES=['greeting','how_are_you','mood','energy','identity','hq','job','latest_job','first_job','count_jobs','checked','planet','natives','topics','pipeline','cargo','warehouse','lessons','learned_today','taught','mentor','relationships','checker','blockers','freezes','audit','experiments','new_products','goal','dream','lore','story','opinion_best','opinion_weakest','recommend','priority','next','teach_me','quiz','quiz_answer','ask_owner','joke','thanks','goodbye','small_talk','run_time','skills','ace_role','data_gaps','sales','rights','rehearsal','quality','duplicates','who_busy','compare','followup_why','followup_more','followup_proof','thread_memory','trails','purpose','unknown'];
var VOICES=['direct','warm','checklist-first','quiet','bold','careful'];
function voiceOf(a){var h=0;String(a).split('').forEach(function(c){h=(h*31+c.charCodeAt(0))>>>0});return VOICES[h%VOICES.length]}
function ctx(a,f){f=f||{};var wh=f.warehouse||[],home=homeOf(a,f);
 return {a:a,f:f,wh:wh,mine:wh.filter(function(w){return w.maker===a}),
  checked:wh.filter(function(w){return w.checker===a}),home:home,
  work:home?(f.planetWork||{})[home]:null,lessons:(f.peerLessons||[]).filter(function(x){return x.teacher===a||x.student===a}),
  blocked:Object.keys(f.planetWork||{}).filter(function(p){return /blocked/.test((f.planetWork[p]||{}).status||'')}),
  skills:(f.workerSkills||{})[a]||null,last:f.lastRun||{}}}
function detect(q,s,a){
 q=q.toLowerCase();
 if(s&&s.quiz&&s.quiz[a]&&/^\s*\d+\s*$/.test(q))return 'quiz_answer';
 var R=[['followup_proof',/prove|proof|evidence|show me/],['followup_why',/^\s*why\b|why is that/],
 ['followup_more',/^\s*(more|and then|continue|go on|who else)/],['thread_memory',/remember|we talked|earlier|last question/],
 ['quiz',/quiz|test me/],['teach_me',/teach me|explain how|how do you make/],['ask_owner',/ask me|your question|question for me/],
 ['greeting',/^\s*(hi|hello|hey|yo)\b/],['how_are_you',/how are you|how you doing/],['mood',/mood|feel/],['energy',/energy|tired|rest/],
 ['joke',/joke|funny/],['thanks',/thank|good job/],['goodbye',/bye|later|good night/],['trails',/trail|scent|stone trail|word of mouth|stigmergy/],['purpose',/purpose ledger|drive and purpose/],['small_talk',/weather|coffee|music|day going/],
 ['dream',/dream|wish|hope/],['story',/story|tell me about a delivery|adventure/],['lore',/lore|history|origin/],
 ['opinion_best',/best|strongest|favorite|favourite/],['opinion_weakest',/weakest|worst|concern/],
 ['recommend',/recommend|suggest|should we/],['priority',/priority|most important/],['learned_today',/learned today|today.*learn|latest lesson/],
 ['taught',/who.*you teach|you taught/],['mentor',/mentor/],['relationships',/friend|relationship|who.*work with|team/],
 ['checker',/who checks|checker/],['latest_job',/latest|last job|just made/],['first_job',/first job|first.*made/],
 ['count_jobs',/how many.*(made|jobs|products)/],['checked',/you checked|checked by you/],['experiments',/experiment|r&d|research/],
 ['new_products',/new product|candidate|prototype/],['data_gaps',/missing data|data gaps|spec.only/],['sales',/sale|sold|money|buyer/],
 ['rights',/rights|license/],['rehearsal',/rehearsal|human test/],['quality',/quality|score|79/],['duplicates',/duplicate|copy/],
 ['who_busy',/busiest|who.*most/],['compare',/compare|versus| vs /],['skills',/skill|points|level/],['ace_role',/ace.role|like ace/],
 ['run_time',/what run|when.*run|last run/],['freezes',/freeze|iceman/],['audit',/audit|echo|health/],
 ['natives',/native|locals/],['topics',/topics|data.*filed/],['warehouse',/warehouse|shelf|shelves/],
 ['hq',/meridian|headquarter|table/],['lessons',/lesson|learn|teach/],['blockers',/block|stuck|problem/],
 ['cargo',/cargo|ship|deliver|convoy/],['pipeline',/pipeline|route/],['planet',/planet|home|where/],
 ['goal',/goal|together|purpose/],['next',/next/],['job',/job|work|made|product|doing/],['identity',/who|you\b|seat|brain/]];
 for(var i=0;i<R.length;i++)if(R[i][1].test(q))return R[i][0];return 'unknown'}
function dynamic(a,type,f,hq,s,q){
 var c=ctx(a,f),wh=c.wh,last=wh[wh.length-1],d=(f.debriefs||[])[(f.debriefs||[]).length-1]||{};
 function no(w){return 'No recorded '+w+' in run '+(f.runs||0)+'. I will not invent it.'}
 switch(type){
 case 'greeting':return 'Supreme Grand Architect. Run '+(f.runs||0)+', warehouse '+wh.length+'. What do you want to know?';
 case 'how_are_you':case 'mood':return 'Simulation mood from recorded load: '+(c.blocked.length?'focused, watching '+c.blocked.join(', '):'steady')+'. '+c.mine.length+' drafts under my name.';
 case 'energy':return 'Energy is simulated from work, not a body: '+(c.skills?c.skills.points+' skill points, '+c.skills.jobs+' jobs':'no skill record')+'; rest gates still apply.';
 case 'latest_job':return c.mine.length?JSON.stringify(c.mine[c.mine.length-1].sku+' '+c.mine[c.mine.length-1].title+', run '+c.mine[c.mine.length-1].run):no('draft by me');
 case 'first_job':return c.mine.length?c.mine[0].sku+' '+c.mine[0].title+', run '+c.mine[0].run+'.':no('draft by me');
 case 'count_jobs':return 'I made '+c.mine.length+'; warehouse holds '+wh.length+' checked drafts, 0 buyer-ready.';
 case 'checked':return 'I independently checked '+c.checked.length+(c.checked.length?': '+c.checked.map(function(w){return w.sku}).join(', '):'')+'.';
 case 'natives':return 'Natives filed '+Object.keys(f.locals||{}).reduce(function(x,k){return x+f.locals[k].filed},0)+' topics across '+Object.keys(f.locals||{}).length+' planets with recorded data.';
 case 'topics':return c.home&&f.locals&&f.locals[c.home]?f.locals[c.home].topics.join(', ')+'.':no('filed topics on my planet');
 case 'warehouse':return wh.length+' checked drafts, cap '+((f.lastRun||{}).cap||120)+', all 79 capped, 0 sales.';
 case 'learned_today':var l=(f.peerLessons||[]).filter(function(x){return x.run===f.runs});return l.length?'Run '+f.runs+': '+l.map(function(x){return x.teacher+' taught '+x.student+' '+x.taught.design}).join('; ')+'.':no('lessons this run');
 case 'taught':var tt=c.lessons.filter(function(x){return x.teacher===a});return tt.length?tt.map(function(x){return x.student+' '+x.taught.design}).join('; '):no('teaching by me');
 case 'mentor':return a==='Nia Compass'?'ORACLE-X mentors me; Granite Seat is advisory.':a==='ORACLE-X'?'I mentor Nia Compass at R&D.':(c.lessons.length?'Recorded lesson partners: '+c.lessons.map(function(x){return x.teacher+'/'+x.student}).join(', '):no('mentor record'));
 case 'relationships':var rel={};c.mine.forEach(function(w){rel[w.checker]=1});c.lessons.forEach(function(x){rel[x.teacher]=1;rel[x.student]=1});delete rel[a];return 'Recorded work ties: '+(Object.keys(rel).join(', ')||'none yet')+'.';
 case 'checker':return 'Maker never checks own work. My drafts were checked by '+(c.mine.map(function(w){return w.checker}).join(', ')||'nobody yet')+'. SEAL-1 stays outside HQ brain.';
 case 'freezes':return 'Active freezes '+((f.freezes||[]).length)+'. Iceman freezes the bad spot first; whole factory only if systemic.';
 case 'audit':return 'Ace Echo last run critical '+((f.lastRun||{}).echoCritical)+'; audits recorded '+(f.audits||[]).length+'. Warnings never become fake work.';
 case 'experiments':return (f.rndExperiments||[]).map(function(x){return x.id+' '+x.result+' ('+x.verdict+')'}).join('; ')||no('experiments');
 case 'new_products':return (f.rndPipeline||[]).map(function(x){return x.id+' '+x.name+', '+x.stage+', '+x.screenScore}).join('; ')||no('candidates');
 case 'dream':return 'In lore, my goal is '+(c.work?c.work.namedJob:'real checked work')+' done so well a human rehearsal passes. That is aspiration, not a claim.';
 case 'trails':return 'Trail Weather, founded Dec 15, 2026 by the Supreme Grand Architect. Recorded work leaves fast Scent Trails; repeated success across runs lays slow Stone Trails later workers inherit. My own trail reads full, my species reads more, outsiders notice direction, strength and age. Word of mouth rolls slowly and Echo or SEAL-1 must hash-check it. A minority explores without trails. Gates, audit and freezes are supreme; 0 sales.';
 case 'purpose':return 'Purpose Ledger: every system and thing has a drive, purpose, who it serves, success evidence, failure signal and gates. No decoration without a job. My job here is '+(c.work?c.work.namedJob:'recorded work')+'.';
 case 'lore':return 'Recorded only: Floor Awakening, pipeline web, Meridian Table, Trail Weather founded Dec 15, 2026, run '+(f.runs||0)+'. No invented past.';
 case 'story':return last?'Recorded story: run '+last.run+', '+last.maker+' made '+last.sku+' '+last.title+'; '+last.checker+' checked it 79 capped. It waits for human rehearsal, not a sale.':no('deliveries');
 case 'opinion_best':return 'Evidence opinion: independent checking is strongest; '+(f.rndExperiments&&f.rndExperiments[0]?f.rndExperiments[0].id+' held':'hashes recorded')+'.';
 case 'opinion_weakest':return 'Evidence opinion: missing recorded data. Only '+Object.keys(f.locals||{}).length+' of 17 planets have filed topics.';
 case 'recommend':return 'Bring real data to blocked/spec-only planets, then human-rehearse one draft. Do not make more noise first.';
 case 'priority':return 'Human rehearsal and real planet data outrank more drafts. Warehouse already '+wh.length+'.';
 case 'teach_me':return 'Lesson: natives file data, agent picks it up, maker builds, different checker hashes it, warehouse, rehearsal, rights, owner. Skip a gate and it is not buyer-ready.';
 case 'quiz':s.quiz=s.quiz||{};s.quiz[a]={answer:wh.length,q:'warehouse'};return 'Quiz: how many checked drafts are in the warehouse? Answer with a number.';
 case 'quiz_answer':var ok=+q===s.quiz[a].answer;delete s.quiz[a];return ok?'Correct. '+wh.length+', all drafts.':'Not recorded. Warehouse is '+wh.length+'.';
 case 'ask_owner':return 'My question, Supreme Grand Architect: which checked draft should a human rehearse first?';
 case 'joke':return 'Our warehouse has '+wh.length+' drafts and zero sales. Even the ships know arrival is not a paycheck.';
 case 'thanks':return 'Recorded. Proof next.';
 case 'goodbye':return 'I will be in the recorded state when you return.';
 case 'small_talk':return 'No weather or coffee sensors here. Recorded day: run '+(f.runs||0)+', '+wh.length+' drafts, '+c.blocked.length+' blocked planets.';
 case 'run_time':return 'Last recorded run '+(f.runs||0)+' at '+((f.lastRun||{}).at||'unknown')+'.';
 case 'skills':return c.skills?JSON.stringify(c.skills):no('skill points');
 case 'ace_role':return 'Ace-role trainees inspect, red-team, assign, check, teach. Never spend, publish, price, sell, or approve as owner. Latest: '+((f.lastRun||{}).aceRoleTrainee||'none')+'.';
 case 'data_gaps':return 'Planets with filed data: '+Object.keys(f.locals||{}).join(', ')+'. The rest need real recorded data.';
 case 'sales':return '0 sales, $0, 0 buyer-ready. Drafts only.';
 case 'rights':return 'Rights UNKNOWN on recorded drafts until cleared.';
 case 'rehearsal':return 'Human rehearsal not done. That caps every draft at 79.';
 case 'quality':return '79/100 capped means structure passed, usefulness not human-proved.';
 case 'duplicates':var e=(f.rndExperiments||[]).filter(function(x){return /duplicate/.test(x.hypothesis)})[0];return e?e.id+': '+JSON.stringify(e.measurement)+', '+e.result+'.':no('duplicate experiment');
 case 'who_busy':var b=Object.keys(f.workerSkills||{}).sort(function(x,y){return f.workerSkills[y].points-f.workerSkills[x].points})[0];return b?b+' leads recorded skill points with '+f.workerSkills[b].points+'.':no('skills');
 case 'compare':return 'Compare by recorded jobs, checks, lessons and blockers, not titles. I have '+c.mine.length+' made, '+c.checked.length+' checked.';
 case 'thread_memory':var th=((s.threads||{})[a]||[]);return th.length?'This thread: '+th.slice(-4).map(function(x){return x.type}).join(' → ')+'. Last you asked: '+th[th.length-1].q:'No earlier turn in this thread.';
 case 'followup_why':case 'followup_more':case 'followup_proof':
   var prev=(((s.threads||{})[a]||[]).slice(-1)[0]||{});
   return (prev.type?'On '+prev.type+': ':'')+'proof is factory run '+(f.runs||0)+', warehouse '+wh.length+
    ', lessons '+(f.peerLessons||[]).length+', blocked '+(c.blocked.join(', ')||'none')+'. Gates explain the rest.';
 default:return answer(a,q,f,hq).replace(new RegExp('^'+a+':?\\s*'),'')}}
function chat(s,a,q,f,hq){s=s||{};s.threads=s.threads||{};s.threads[a]=s.threads[a]||[];
 var type=detect(String(q||''),s,a),text=dynamic(a,type,f||{},hq,s,String(q||''));
 var out={agent:a,type:type,voice:voiceOf(a),text:a+' ('+voiceOf(a)+'): '+text,
  followups:['Why?','Prove it','More','Ask me a question']};
 s.threads[a].push({q:String(q||''),type:type,text:out.text});s.threads[a]=s.threads[a].slice(-30);
 return out}
/* Work chatter governor. Exact caps per factory run (hourly schedule):
   24 total = jobs 6 + cargo 6 + blockers 4 + lessons 4 + pickups 4;
   max 3 per agent, 4 per planet, same pair+kind once, no self-talk,
   no reply chains (events only), UI shows 12, automatic spoken 0. */
var CHATTER_CAPS={perRun:24,perAgent:3,perPlanet:4,ui:12,automaticSpoken:0,
 kinds:{jobs:6,cargo:6,blockers:4,lessons:4,pickups:4},scheduledRunsPerHour:1,
 maxPerHour:24,maxPerDay:576,replyChains:0,samePairKindPerRun:1};
function chatter(f){f=f||{};var cand=[],wh=f.warehouse||[];
 wh.filter(function(w){return w.run===f.runs}).concat(wh.slice(-6)).forEach(function(w){
  cand.push({kind:'jobs',from:w.maker,to:w.checker,planet:w.planet,key:'job'+w.sku,
   text:w.sku+' made, check hashes and gates'});
  cand.push({kind:'cargo',from:w.checker,to:'ROUTE-1',planet:w.planet,key:'cargo'+w.sku,
   text:w.sku+' checked draft to warehouse/Proving Ground, rehearsal owed'})});
 Object.keys(f.planetWork||{}).forEach(function(p){var w=f.planetWork[p];
  if(/blocked/.test(w.status||''))cand.push({kind:'blockers',from:(w.workers||[])[0]||'Ace Echo',
   to:'ATLAS',planet:p,key:'block'+p,text:p+' '+(w.blocked||w.status)})});
 (f.peerLessons||[]).slice(-8).forEach(function(x){cand.push({kind:'lessons',from:x.teacher,to:x.student,
  planet:(wh.filter(function(w){return w.sku===x.sku})[0]||{}).planet||'rnd',key:'lesson'+x.sku+x.student,
  text:'teach-back '+x.taught.design+' '+x.teachBackPassed})});
 Object.keys(f.locals||{}).forEach(function(p){cand.push({kind:'pickups',from:'locals:'+p,
  to:(((f.planetWork||{})[p]||{}).workers||[])[0]||'ATLAS',planet:p,key:'pickup'+p,
  text:f.locals[p].filed+' native topics ready for pickup'})});
 var out=[],seen={},pair={},byA={},byP={},byK={};
 cand.forEach(function(m){
  if(out.length>=CHATTER_CAPS.perRun||m.from===m.to||seen[m.key])return;
  var pk=m.from+'>'+m.to+':'+m.kind;
  if(pair[pk]||(byK[m.kind]||0)>=CHATTER_CAPS.kinds[m.kind]||
     (byA[m.from]||0)>=CHATTER_CAPS.perAgent||(byP[m.planet]||0)>=CHATTER_CAPS.perPlanet)return;
  seen[m.key]=1;pair[pk]=1;byK[m.kind]=(byK[m.kind]||0)+1;byA[m.from]=(byA[m.from]||0)+1;
  byP[m.planet]=(byP[m.planet]||0)+1;m.run=f.runs||0;m.workRelated=true;out.push(m)});
 return {caps:CHATTER_CAPS,messages:stagger(out),digest:out.length+' work packets this run; tap to hear, none auto-spoken'}}
/* Formula: evidence + experience + trust + disagreement -> outcome ahead.
   Never all at once: 3 concurrent, 8 staggered slots/hour, cooldowns. */
CHATTER_CAPS.concurrent=3;CHATTER_CAPS.slotsPerHour=8;CHATTER_CAPS.slotMinutes=7.5;
CHATTER_CAPS.cooldownMinutes={agent:20,planet:15,pair:60};
function stagger(messages){return messages.map(function(m,i){
 m.slot=Math.floor(i/CHATTER_CAPS.concurrent)%CHATTER_CAPS.slotsPerHour;
 m.minuteOffset=m.slot*CHATTER_CAPS.slotMinutes;m.concurrentCap=3;return m})}
function outcome(s,a,b,topic,f,opts){
 s=s||{};opts=opts||{};f=f||{};
 var ca=ctx(a,f),cb=ctx(b,f);
 var evidence=opts.evidence!=null?opts.evidence:Math.min(10,(f.warehouse||[]).length/3+(f.peerLessons||[]).length/5);
 var experience=opts.experience!=null?opts.experience:Math.min(10,(((ca.skills||{}).points||0)+((cb.skills||{}).points||0))/3);
 var ties=(f.peerLessons||[]).filter(function(x){return (x.teacher===a&&x.student===b)||(x.teacher===b&&x.student===a)}).length+
  (f.warehouse||[]).filter(function(w){return (w.maker===a&&w.checker===b)||(w.maker===b&&w.checker===a)}).length;
 var trust=opts.trust!=null?opts.trust:Math.min(10,3+ties*2);
 var disagreement=opts.disagreement!=null?opts.disagreement:0;
 var score=evidence+experience+trust-disagreement;
 var kind=disagreement>=8?'disagreeing':opts.adapt?'adapting':opts.learn?'learning':'conclusion';
 var unsafe=/spend|publish|price|sell|buyer-ready|approve as owner/i.test(opts.change||'');
 var rec={agents:[a,b],topic:topic,evidence:+evidence.toFixed(2),experience:+experience.toFixed(2),
  trust:trust,disagreement:disagreement,score:+score.toFixed(2),outcome:kind,
  checker:'SEAL-1',checkerVerdict:unsafe?'REJECT unsafe change':'ACCEPT recorded outcome',
  nextJobChange:unsafe?null:(opts.change||(kind==='adapting'?'bring recorded data before next draft':
   kind==='learning'?'teach-back before building':kind==='disagreeing'?'hold topic, Echo audit, Ace decides':
   'continue recorded queue')),run:f.runs||0};
 s.outcomes=s.outcomes||[];s.outcomes.push(rec);s.outcomes=s.outcomes.slice(-100);
 s.nextJobAdjustments=s.nextJobAdjustments||[];
 if(rec.nextJobChange)s.nextJobAdjustments.push({agents:rec.agents,change:rec.nextJobChange,checker:'SEAL-1'});
 return rec}

var api={SEATS:SEATS,agents:agents,answer:answer,packets:packets,registerHQ:registerHQ,CHAT_TYPES:CHAT_TYPES,chat:chat,detect:detect,voiceOf:voiceOf,chatter:chatter,CHATTER_CAPS:CHATTER_CAPS,outcome:outcome,stagger:stagger};
if(typeof module!=='undefined'&&module.exports){module.exports=api;return}

function boot(){
 if(!root.OC)return setTimeout(boot,300);
 var factory={},hq=null,st={};
 try{st=JSON.parse(localStorage.getItem('OC7_CONVERSATION')||'{}')}catch(e){}
 var btn=document.createElement('button');btn.textContent='💬 TALK TO AGENTS';
 btn.style.cssText='position:fixed;right:10px;bottom:74px;z-index:60;background:#07162e;color:#cfe9ff;border:1px solid #2b6aa5;border-radius:12px;padding:10px 12px;font:12px monospace';
 var panel=document.createElement('div');panel.id='ocTalkPanel';
 panel.style.cssText='display:none;position:fixed;right:10px;bottom:122px;z-index:61;width:min(360px,92vw);max-height:62vh;overflow:auto;background:rgba(4,10,24,.97);color:#d9ecff;border:1px solid #2b6aa5;border-radius:14px;padding:12px;font:13px sans-serif';
 document.body.appendChild(btn);document.body.appendChild(panel);
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 function speak(t){try{if(root.OC7&&root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(t);
  else speechSynthesis.speak(new SpeechSynthesisUtterance(t))}catch(e){}}
 function render(){
  var list=agents(factory);
  panel.innerHTML='<b>💬 AGENTS — recorded truth only</b><div style="opacity:.75;font-size:11px;margin:4px 0">LLM seats advisory. Unknown is said plainly.</div>'+
  (hq?'<div data-hq="1" style="border:1px solid #24507a;border-radius:10px;padding:8px;margin:6px 0">🪑 <b>Meridian Table</b> · Command HQ · ATLAS + Tova + ROUTE-1 · SEAL-1 outside · '+hq.commands.length+' commands</div>':'')+
  '<select id="ocTalkAgent" style="width:100%;padding:9px;margin:5px 0">'+
  list.map(function(a){return '<option>'+esc(a)+'</option>'}).join('')+'</select>'+
  ['Who are you?','Your job?','Your planet?','Pipelines and cargo?','Lessons?','Blockers?','Goal?','Next?','How are you?','Story?','Teach me','Quiz me','Ask me a question','Dream?','Recommend?','Why?','Prove it']
   .map(function(q){return '<button data-q="'+esc(q)+'" style="margin:3px;padding:7px 9px;border-radius:9px">'+esc(q)+'</button>'}).join('')+
  '<div style="display:flex;gap:5px;margin-top:6px"><input id="ocTalkQ" placeholder="Ask…" style="flex:1;padding:9px"><button id="ocTalkGo">ASK</button></div>'+
  '<div id="ocTalkOut" style="white-space:pre-wrap;margin:9px 0"></div>'+
  '<b>📻 Work chatter</b><div style="font-size:11px;opacity:.8">'+esc(chatter(factory).digest)+'. Max 3 at once, staggered, cooldowns.</div>'+chatter(factory).messages.slice(0,CHATTER_CAPS.ui).map(function(m){return '<div style="font-size:12px;padding:4px 0">slot '+m.slot+' · '+esc(m.from)+' → '+esc(m.to)+' · '+esc(m.kind)+': '+esc(m.text)+'</div>'}).join('')+'<b>📦 Quiet Bridge packets</b>'+packets(factory).slice(-8).map(function(p){
   return '<div style="border-top:1px solid #1c3a5c;padding:6px 0;font-size:12px"><b>'+esc(p.who)+'</b><br>WHERE '+esc(p.where)+' · NEED '+esc(p.need)+'<br>PROOF '+esc(p.proof)+'<br>NEXT '+esc(p.next)+'</div>'}).join('');
  function ask(q){var a=panel.querySelector('#ocTalkAgent').value,r=chat(st,a,q,factory,hq),t=r.text+'\n['+r.type+']';try{localStorage.setItem('OC7_CONVERSATION',JSON.stringify(st))}catch(e){}
   panel.querySelector('#ocTalkOut').textContent=t;speak(t)}
  panel.querySelectorAll('[data-q]').forEach(function(b){b.onclick=function(){ask(b.dataset.q)}});
  panel.querySelector('#ocTalkGo').onclick=function(){ask(panel.querySelector('#ocTalkQ').value)};
  var h=panel.querySelector('[data-hq]');if(h)h.onclick=function(){ask('Meridian Table headquarters')}}
 btn.onclick=function(){panel.style.display=panel.style.display==='none'?'block':'none';if(panel.style.display==='block')render()};
 Promise.all([fetch('factory/state.json',{cache:'no-store'}).then(function(r){return r.json()}),
  fetch('factory/hq.json',{cache:'no-store'}).then(function(r){return r.json()})])
 .then(function(x){factory=x[0];hq=x[1];
  var X=(root.OC7||{}).X||{};
  var r=registerHQ({state:st,lore:X.lore,radio:X.radio,feed:root.OC.feed,
   tick:(root.OC.state||{}).tick||0},hq);
  try{localStorage.setItem('OC7_CONVERSATION',JSON.stringify(st));
   if(X.lore)localStorage.setItem('OC7_LORE',JSON.stringify(X.lore));
   if(X.radio)localStorage.setItem('OC7_RADIO',JSON.stringify(X.radio))}catch(e){}
  root.OC7=root.OC7||{};root.OC7.talk={answer:function(a,q){return answer(a,q,factory,hq)},
   packets:function(){return packets(factory)},chat:function(a,q){return chat(st,a,q,factory,hq)},chatter:function(){return chatter(factory)},hq:function(){return hq},state:function(){return st},api:api};
  render()})
 .catch(function(){btn.textContent='💬 AGENTS — no factory state, nothing invented'})}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
})(typeof window!=='undefined'?window:this);
