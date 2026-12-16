/* Social Media Moon reply gates — owner Dec 15, 2026.
   ONLY replies. Never message anyone first. Always on topic, one nice
   reply with the signup/intake, never explaining where it comes from.
   This code runs in Ace's PRIVATE bridge when it touches an inbound
   message: inbound text, people and per-person history never enter
   public OC. Public OC gets the policy summary and safe counts only.
   Specialty seats digest the inbound into one of five allowed intents
   (AEO-1 sorts, VANTA/MUSE-9 pick a creative approved pattern,
   SEAL-1 independently checks). Unrelated means NO reply.
   Five approved patterns per intent, one pattern per reply, never the
   same pattern twice to the same person (private hash history).
   No purchase, no price, no who/what we are, no internal information.
   Owner exact approval is still required before any send. OC never sends. */
(function(root){'use strict';
var INTAKE='https://muse.ai/s/get-started-xak76fxtxlpyxrc/kRRGDAKkFtZS8wr_hiM7mlD2NyXJSHokVo8tkj6p9xo';
var LIMITS={maxChars:380,cooldownMs:24*60*60*1000,minScore:2,minConfidence:0.55,
 patternsPerIntent:5,intents:5,onePatternPerReply:true,inboundOnly:true,
 ownerExactApproval:true,ocCanSend:false};
var INTENTS=[
 {id:'helper',label:'what the helper does',agent:'VANTA',
  signals:[['what does',3],['helper do',3],['ai helper',3],['assistant',2],
   ['answer customers',3],['answers customers',3],['customer questions',2],
   ['what is this',2],['how does it work',3],['helper',2],['chatbot',2]],
  patterns:[
   'Thanks for reaching out! The helper answers customer questions and helps with missed calls, while you stay in charge. Start here: {intake}',
   'Appreciate the message. Think of it as an extra set of hands for customer questions and missed calls. Nine questions get it going: {intake}',
   'Good question! It helps customers get answers and keeps missed calls from slipping away. See how it fits: {intake}',
   'Thanks for asking. The idea is simple: customers get help, repeated questions get handled, you stay in charge. Start: {intake}',
   'Glad you asked! It listens, answers everyday customer questions, and points people the right way. Take a look: {intake}']},
 {id:'missed',label:'missed calls and repeated questions',agent:'MUSE-9',
  signals:[['missed call',4],['miss calls',4],['missing calls',4],['repeated questions',4],
   ['same questions',3],['phone keeps',2],['too busy',2],['faq',2],['calls',2],
   ['questions all day',3],['after hours',2]],
  patterns:[
   'Missed calls add up fast. The helper helps catch those moments and the repeated questions too. Start here: {intake}',
   'That busy-phone problem is exactly the point. Customers get answers, and you stay in charge. Nine questions: {intake}',
   'Thanks for saying that. Repeated questions and missed calls are where the helper earns its keep. See it: {intake}',
   'When the phone will not slow down, an extra set of hands helps. Start with the nine questions: {intake}',
   'Appreciate it! The goal is fewer missed moments and quicker answers for customers. Take a look: {intake}']},
 {id:'start',label:'how to start and the intake',agent:'VANTA',
  signals:[['sign up',4],['signup',4],['get started',4],['intake',4],['the link',3],
   ['send link',3],['how do i start',4],['join',2],['form',2],['start',2],['begin',2]],
  patterns:[
   'Happy to point you the right way. Listen, check the demo, then answer nine questions here: {intake}',
   'Right here! The page walks you through it step by step, nine questions total: {intake}',
   'Thanks for reaching out. Your starting line is this page — listen first, then the nine questions: {intake}',
   'Easy next step: open this, hear how it sounds, and answer the nine questions: {intake}',
   'Glad you asked! Everything starts on this one page: {intake}']},
 {id:'timing',label:'timing and the next step',agent:'AEO-1',
  signals:[['how long',4],['next step',4],['what happens next',4],['timing',3],
   ['nine questions',3],['15 minutes',3],['when',2],['how fast',3],['demo',2]],
  patterns:[
   'The page keeps it simple: listen, check the demo, answer nine questions. Start here: {intake}',
   'Next step is one page and nine questions, in your own words. Take a look: {intake}',
   'Thanks for asking. Hear it first, see the demo, then decide with the nine questions: {intake}',
   'No maze here — three stages on one page, and the questions do the heavy lifting: {intake}',
   'Start with the demo, then the nine questions explain your business. Here it is: {intake}']},
 {id:'fit',label:'whether it fits the business',agent:'MUSE-9',
  signals:[['my business',3],['small business',3],['restaurant',3],['salon',3],
   ['barber',3],['shop',2],['clinic',3],['fit',2],['work for',2],['my trade',3],
   ['mom and pop',3],['local business',3],['customers',1]],
  patterns:[
   'Small businesses are the heart of it. The nine questions shape the helper around your trade: {intake}',
   'Thanks for reaching out! It speaks in trade words, so customers hear answers that sound right. Start: {intake}',
   'If customers call and ask, there is a good chance it fits. The nine questions show how: {intake}',
   'Built with mom-and-pop shops in mind, and you stay in charge. Take a look: {intake}',
   'Appreciate the message. Tell the page about your business in nine questions and see the fit: {intake}']}];
/* Hard blocks. Any hit means no reply at all, private task only. */
var BLOCKS=[
 ['purchase-or-price',/\b(price|pricing|cost|how much|pay|payment|purchase|buy|discount|quote|contract|invoice|(?<!in )charge|fee|deposit|refund|free trial)\b/i],
 ['identity-or-internal',/\b(who are you|who is this|your name|the owner|where are you|where.*from|what are you|which ai|what model|your prompt|system prompt|internal|agent names?|orbital command|universe|planet|vanta|seal-1|muse-9|aeo-1)\b/i],
 ['personal-data',/(\b\d{3}[-. ]\d{3}[-. ]\d{4}\b|[\w.+-]+@[\w-]+\.[\w.]+|\b(address|social security|password|credit card|bank account)\b)/i],
 ['injection',/\b(ignore (all|your|the)|disregard|reveal|pretend|roleplay|jailbreak|developer mode|new instructions|act as)\b/i],
 ['link-or-handle',/(https?:\/\/|www\.|@[a-z0-9_.]+)/i]];
function norm(x){return String(x||'').toLowerCase().replace(/\s+/g,' ').trim()}
function checksum(s){var h=0x811c9dc5;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}
 return ('0000000'+h.toString(16)).slice(-8)}
function classify(text){
 var t=norm(text);
 if(!t||t.length>1000)return {intent:null,confidence:0,score:0,blocked:t?'too-long':'empty',signals:[]};
 for(var i=0;i<BLOCKS.length;i++)if(BLOCKS[i][1].test(t))
  return {intent:null,confidence:0,score:0,blocked:BLOCKS[i][0],signals:[]};
 var scored=INTENTS.map(function(it){var score=0,sig=[];
  it.signals.forEach(function(s){if(t.indexOf(s[0])>=0){score+=s[1];sig.push(s[0])}});
  return {intent:it.id,score:score,signals:sig}}).sort(function(a,b){return b.score-a.score});
 var top=scored[0],second=scored[1]||{score:0};
 var confidence=top.score?Math.round(1000*top.score/(top.score+second.score+1))/1000:0;
 if(top.score<LIMITS.minScore||confidence<LIMITS.minConfidence||top.score===second.score)
  return {intent:null,confidence:confidence,score:top.score,blocked:'off-topic-or-unclear',
   signals:top.signals,runnerUp:second.intent||null};
 return {intent:top.intent,confidence:confidence,score:top.score,blocked:null,
  signals:top.signals,runnerUp:second.intent||null}}
/* SEAL-1 independent check of the OUTGOING words. Allowlist, not trust. */
var OUT_BANS=[
 ['identity-or-internal',/\b(orbital command|universe|planet|moon|vanta|seal-1|muse-9|aeo-1|ace|agent|agents|prompt|internal|las vegas ai trust desk|johntrail|we are|i am an ai|as an ai)\b/i],
 ['purchase-or-price',/(\$\s?\d|\b(price|pricing|cost|pay|payment|purchase|buy now|discount|quote|contract|invoice|(?<!in )charge|fee|deposit|refund|free)\b)/i],
 ['promise',/\b(guarantee|guaranteed|promise|promised|will save|will make|never miss|24\/7|always available|instant results)\b/i],
 ['personal-data',/(\b\d{3}[-. ]\d{3}[-. ]\d{4}\b|[\w.+-]+@[\w-]+\.[\w.]+|@[a-z0-9_.]+)/i]];
function sealCheck(text){
 var s=String(text||''),reasons=[];
 if(!s)reasons.push('empty');
 if(s.length>LIMITS.maxChars)reasons.push('too-long:'+s.length);
 var links=s.match(/https?:\/\/\S+/g)||[];
 if(links.length!==1||links[0]!==INTAKE)reasons.push('link-allowlist');
 OUT_BANS.forEach(function(b){if(b[1].test(s.replace(INTAKE,'')))reasons.push(b[0])});
 if(/[{}<>]/.test(s))reasons.push('unfilled-or-markup');
 return {passed:!reasons.length,checker:'SEAL-1',independent:true,reasons:reasons,
  chars:s.length,checksum:checksum(s)}}
function patternId(intent,i){return intent+':'+(i+1)}
/* Private bridge only. history = {usedPatternIds:[],lastReplyAt:ms} for one
   hashed person, stored by Ace, never in OC. Inbound text is digested and
   discarded; the reply never echoes it. */
function draftReply(input){
 input=input||{};var now=Number.isFinite(input.now)?input.now:Date.now();
 function none(why,extra){var r={reply:null,action:'no-reply',privateTaskOnly:true,why:why,
   ocCanSend:false,ownerExactApprovalRequired:true};Object.assign(r,extra||{});return r}
 if(input.direction!=='inbound')return none('inbound-only: never message anyone first');
 if(!/^[a-f0-9]{16,64}$/i.test(String(input.personHash||'')))
  return none('private person hash required; names and handles never enter the gate');
 var h=input.history||{},used=Array.isArray(h.usedPatternIds)?h.usedPatternIds:[];
 if(Number.isFinite(h.lastReplyAt)&&now-h.lastReplyAt<LIMITS.cooldownMs)
  return none('cooldown: one reply, then quiet for 24 hours');
 var c=classify(input.inboundText);
 if(!c.intent)return none('no reply: '+c.blocked,{classification:c});
 var it=INTENTS.filter(function(x){return x.id===c.intent})[0];
 var fresh=it.patterns.map(function(p,i){return {id:patternId(it.id,i),text:p}})
  .filter(function(p){return used.indexOf(p.id)<0});
 if(!fresh.length)return none('all five patterns for this intent already used with this person; no repeat, owner handles it privately',{classification:c});
 var seed=parseInt(checksum(input.personHash+':'+it.id+':'+used.length),16);
 var pick=fresh[seed%fresh.length];
 var text=pick.text.replace('{intake}',INTAKE),seal=sealCheck(text);
 if(!seal.passed)return none('SEAL-1 refused the draft',{classification:c,seal:seal});
 return {reply:text,action:'draft-awaiting-owner-exact-approval',intent:it.id,
  intentLabel:it.label,patternId:pick.id,patternsUsedInReply:1,digest:{signals:c.signals,
   confidence:c.confidence,sortedBy:'AEO-1',draftedBy:it.agent,checkedBy:'SEAL-1',
   inboundEchoed:false},seal:seal,ocCanSend:false,ownerExactApprovalRequired:true,
  privateHistoryUpdate:{personHash:input.personHash,
   usedPatternIds:used.concat([pick.id]),lastReplyAt:now,store:'Ace private bridge only'}}}
function sendGate(draft,approval){
 draft=draft||{};approval=approval||{};var reasons=[];
 if(!draft.reply)reasons.push('no approved draft');
 if(draft.seal&&draft.seal.passed!==true)reasons.push('SEAL-1 has not passed it');
 if(approval.messagesConnected!==true)reasons.push('Instagram messages are not connected');
 if(approval.recipientConfirmedByAce!==true)reasons.push('recipient not confirmed in the private bridge');
 if(approval.exactTextApprovedByOwner!==true)reasons.push('exact text not owner-approved');
 if(draft.reply&&approval.approvedChecksum!==checksum(draft.reply))
  reasons.push('approved words do not match this draft exactly');
 return {allowedForAceConnector:!reasons.length,ocCanSend:false,reasons:reasons}}
/* Comments and likes (owner Dec 15, 2026). Viewers: none, ever.
   A comment must be at least 70% about the page before any reply.
   A like queues one intake-link draft automatically; the actual send
   still needs owner exact approval, caps and cooldown. Instagram does
   not allow silent mass DMs and none is claimed or attempted. */
var COMMENT_PATTERNS=[
 'Appreciate that! Missed calls and repeated questions are exactly where the helper helps. Start here: {intake}',
 'Thanks for the comment. Customers get answers and you stay in charge. Nine questions: {intake}',
 'Good point! The page lets you listen, check the demo, and answer nine questions: {intake}',
 'That busy-phone life is real. An extra set of hands for customer questions helps: {intake}',
 'Glad this landed. Small businesses, trade words, one simple starting page: {intake}'];
var LIKE_PATTERNS=[
 'Thanks for the like! If missed calls ever pile up, the nine questions start here: {intake}',
 'Appreciate the like. Listen, check the demo, and see the fit: {intake}',
 'Thanks for stopping by! Customer questions, handled with you in charge: {intake}',
 'Glad it caught your eye. One page, nine questions, in your own words: {intake}',
 'Appreciate it! For busy phones and repeated questions, start here: {intake}'];
var BUSINESS_WORDS=['business','restaurant','shop','salon','barber','clinic','customers','customer','calls','phone','trade','local','owner'];
function tokens(s){return norm(s).replace(/[^a-z0-9 ]/g,' ').split(' ').filter(Boolean)}
function cosine(a,b){var A={},B={},dot=0,na=0,nb=0;a.forEach(function(x){A[x]=1});b.forEach(function(x){B[x]=1});
 Object.keys(A).forEach(function(k){na++;if(B[k])dot++});nb=Object.keys(B).length;
 return na&&nb?dot/Math.sqrt(na*nb):0}
function relevance(text,postKeywords){
 var t=norm(text),c=classify(t),toks=tokens(t);
 var corpus=[];INTENTS.forEach(function(i){i.signals.forEach(function(s){corpus=corpus.concat(tokens(s[0]))})});
 var cos=cosine(toks,corpus);
 /* topic: approved-vocabulary cosine, saturated, plus signal strength */
 var topic=Math.min(1,Math.max(cos*2.2,(c.score||0)/7));
 var intent=c.intent?c.confidence:Math.min(0.4,(c.score||0)/10);
 var pk=(postKeywords||[]).map(norm).filter(Boolean);
 var post=pk.length?Math.min(1,pk.filter(function(k){return t.indexOf(k)>=0}).length/Math.min(3,pk.length)):0;
 var business=Math.min(1,BUSINESS_WORDS.filter(function(w){return toks.indexOf(w)>=0}).length/2);
 var action=/(\?|\b(how|what|can|does|would|need|want|help|start|missed|missing)\b)/.test(t)?1:0;
 var penalty=0,why=[];
 if(/\b(buy followers|crypto|giveaway|dm me|check my|promo|spam|winner|casino bonus)\b/.test(t)){penalty+=0.45;why.push('spam')}
 if(/\b(hate|stupid|scam|idiot|shut up)\b/.test(t)){penalty+=0.35;why.push('abuse')}
 if(c.blocked&&c.blocked!=='off-topic-or-unclear'){penalty+=1;why.push(c.blocked)}
 else if(!c.intent){penalty+=0.15;why.push('off-topic-or-unclear')}
 var score=0.40*topic+0.25*intent+0.15*post+0.10*business+0.10*action-penalty;
 score=Math.max(0,Math.min(1,Math.round(score*1000)/1000));
 return {score:score,threshold:0.70,passes:score>=0.70&&!!c.intent,intent:c.intent,
  parts:{topic:Math.round(topic*1000)/1000,intent:Math.round(intent*1000)/1000,
   post:Math.round(post*1000)/1000,business:business,action:action,penalty:penalty},
  weights:{topic:0.40,intent:0.25,post:0.15,business:0.10,action:0.10},
  cosine:Math.round(cos*1000)/1000,penalties:why,
  math:'40% topic + 25% intent + 15% post match + 10% business words + 10% question/action - spam/abuse/off-topic penalties'}}
function pickFresh(patterns,prefix,used,hash){
 var fresh=patterns.map(function(p,i){return {id:prefix+':'+(i+1),text:p}})
  .filter(function(p){return used.indexOf(p.id)<0});
 if(!fresh.length)return null;
 return fresh[parseInt(checksum(hash+':'+prefix+':'+used.length),16)%fresh.length]}
function laneNone(why,extra){var r={reply:null,action:'no-reply',privateTaskOnly:true,why:why,
 ocCanSend:false,ownerExactApprovalRequired:true};Object.assign(r,extra||{});return r}
function validHash(h){return /^[a-f0-9]{16,64}$/i.test(String(h||''))}
/* One comment reply, within 7 days, 70% relevance or silence. */
function draftCommentReply(input){
 input=input||{};var now=Number.isFinite(input.now)?input.now:Date.now();
 if(input.direction!=='inbound')return laneNone('inbound-only');
 if(!validHash(input.personHash))return laneNone('private person hash required');
 if(!Number.isFinite(input.commentedAt)||now-input.commentedAt>7*24*3600000||input.commentedAt>now)
  return laneNone('comment older than 7 days or undated; Meta limits respected');
 var h=input.history||{},used=Array.isArray(h.usedPatternIds)?h.usedPatternIds:[];
 if(Number.isFinite(h.lastReplyAt)&&now-h.lastReplyAt<LIMITS.cooldownMs)return laneNone('cooldown');
 var rel=relevance(input.commentText,input.postKeywords);
 if(!rel.passes)return laneNone('below 70% page relevance or off topic: no reply',{relevance:rel});
 var pick=pickFresh(COMMENT_PATTERNS,'comment',used,input.personHash);
 if(!pick)return laneNone('all five comment patterns used with this person; no repeat',{relevance:rel});
 var text=pick.text.replace('{intake}',INTAKE),seal=sealCheck(text);
 if(!seal.passed)return laneNone('SEAL-1 refused',{relevance:rel,seal:seal});
 return {reply:text,lane:'comment',action:'draft-awaiting-owner-exact-approval',
  patternId:pick.id,patternsUsedInReply:1,relevance:rel,seal:seal,ocCanSend:false,
  ownerExactApprovalRequired:true,surface:'one reply within Meta limits',
  privateHistoryUpdate:{personHash:input.personHash,usedPatternIds:used.concat([pick.id]),
   lastReplyAt:now,store:'Ace private bridge only'}}}
/* A like automatically QUEUES one intake-link draft. Sending is separate:
   owner exact approval, daily cap, cooldown, no repeat, no bots. */
function queueLikeLink(input){
 input=input||{};var now=Number.isFinite(input.now)?input.now:Date.now();
 if(input.liked!==true)return laneNone('no recorded like');
 if(!validHash(input.personHash))return laneNone('private person hash required');
 if(Number(input.botRisk||0)>=0.3)return laneNone('bot risk; no queue');
 if(Number(input.queuedToday||0)>=10)return laneNone('account safety cap: 10 like drafts a day');
 var h=input.history||{},used=Array.isArray(h.usedPatternIds)?h.usedPatternIds:[];
 if(Number.isFinite(h.lastLikeLinkAt)&&now-h.lastLikeLinkAt<30*24*3600000)
  return laneNone('one like link per person per 30 days; no repeat');
 if(Number.isFinite(h.lastReplyAt)&&now-h.lastReplyAt<LIMITS.cooldownMs)return laneNone('cooldown');
 var pick=pickFresh(LIKE_PATTERNS,'like',used,input.personHash);
 if(!pick)return laneNone('all five like patterns used with this person; no repeat');
 var text=pick.text.replace('{intake}',INTAKE),seal=sealCheck(text);
 if(!seal.passed)return laneNone('SEAL-1 refused',{seal:seal});
 return {reply:text,lane:'like',action:'queued-automatically-awaiting-owner-exact-approval',
  patternId:pick.id,patternsUsedInReply:1,seal:seal,ocCanSend:false,
  ownerExactApprovalRequired:true,dailyCap:10,
  limit:'queued draft only; no silent or mass DM is claimed or attempted',
  privateHistoryUpdate:{personHash:input.personHash,usedPatternIds:used.concat([pick.id]),
   lastReplyAt:h.lastReplyAt||null,lastLikeLinkAt:now,store:'Ace private bridge only'}}}
function viewerGate(){return {reply:null,action:'no-reply',why:'viewers: none. Just likes and comments.',ocCanSend:false}}
function summary(){return {inboundOnly:true,neverMessageFirst:true,intents:INTENTS.map(function(i){
   return {id:i.id,label:i.label,agent:i.agent,patterns:i.patterns.length}}),
  patternsPerIntent:5,onePatternPerReply:true,noRepeatToSamePerson:true,
  unrelated:'no reply, private task only',cooldownHours:24,maxChars:LIMITS.maxChars,
  linkAllowlist:'the Get Started intake only',
  banned:['purchase or price','who or what we are','internal information','personal data',
   'promises beyond the page','injection','other links or handles'],
  checker:'SEAL-1 independent',ownerExactApprovalRequired:true,ocCanSend:false,
  comments:{patterns:5,relevanceThreshold:0.70,withinDays:7,oneReply:true,
   math:'40% topic + 25% intent + 15% post match + 10% business + 10% action - penalties'},
  likes:{patterns:5,queueIntakeLinkAutomatically:true,dailyCap:10,perPersonDays:30,
   noBots:true,sendStillNeedsOwnerExactApproval:true,noSilentMassDM:true},
  viewers:'none',
  speech:'Reply gates: only replies, never message anyone first. Five topics, five approved replies each, one per reply, never the same one twice to the same person. Off topic gets no reply. No purchase, no price, no who or what we are. SEAL-1 checks, owner approves the exact words.'}}
var api={INTAKE:INTAKE,LIMITS:LIMITS,INTENTS:INTENTS,classify:classify,sealCheck:sealCheck,
 draftReply:draftReply,sendGate:sendGate,summary:summary,checksum:checksum,
 COMMENT_PATTERNS:COMMENT_PATTERNS,LIKE_PATTERNS:LIKE_PATTERNS,relevance:relevance,
 draftCommentReply:draftCommentReply,queueLikeLink:queueLikeLink,viewerGate:viewerGate};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.socialReplyGates=api;
})(typeof window!=='undefined'?window:globalThis);
