/* Social Media Moon — owner Dec 15, 2026.
   A moon of the Social Media Hub for the public profile
   @lasvegas.ai.trustdesk. PUBLIC OC IS NOT THE INBOX.
   Ace's private bridge is the only place that may touch Instagram
   notifications, messages, likes, comments or the profile. This module
   accepts an allowlisted snapshot and drops everything else: safe status,
   counts and generic tasks only. No DM text, names, handles of other
   people, message/thread IDs, tokens, cookies or draft text can cross.
   Profile connected to Ace; messages are a separate connection, currently
   false. No frequent polling, no bulk export, OC never sends or posts. */
(function(root){'use strict';
var GATES=(typeof module!=='undefined'&&module.exports)?require('./social-reply-gates.js'):((root.OC7||{}).socialReplyGates);
var PROFILE='@lasvegas.ai.trustdesk',PLANET='social',
COUNTS=['notificationsUnread','messagesUnread','messageRequests','commentsNew',
 'likesNew','followersNew','inboxThreads','leads','drafts','awaitingApproval','profilePosts'],
POLICY={bridge:'Ace private bridge only; public GitHub OC has no Instagram credentials',
 check:'on an Ace visit or owner request, at most once an hour; no frequent polling',
 scope:'small recent check only, no bulk export or full-history scrape',
 public:'safe status, counts and generic tasks only',
 private:'message text, people, threads, drafts and tokens stay with Ace',
 send:'Ace connector only, exact owner-approved text and confirmed recipient; OC never sends',
 post:'no post, bio, like, follow or comment without verified confirmation and owner tap',
 replies:'ONLY replies, never message anyone first; five topics, five approved patterns each, one per reply, no repeat to the same person; off topic gets no reply; no purchase, price, identity or internal information'},
AGENTS=[
 {name:'AEO-1',seat:'search and organize',job:'asks the private bridge for small recent searches; organizes counts, leads and task lanes'},
 {name:'VANTA',seat:'reply and content drafts',job:'drafts replies and social content privately with Ace; OC sees draft counts only'},
 {name:'MUSE-9',seat:'comments, likes and persona',job:'sorts comment and like counts and drafts persona-safe responses'},
 {name:'SEAL-1',seat:'independent checker',job:'checks claims, privacy and the exact-approval gate; never drafts and approves the same item'}];
function count(x){return Number.isInteger(x)&&x>=0&&x<=1000000?x:null}
function iso(x){return typeof x==='string'&&/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:?\d{2})$/.test(x)&&!isNaN(Date.parse(x))?x:null}
function sanitize(input){
 input=(input&&typeof input==='object')?input:{};
 var c=(input.connections&&typeof input.connections==='object')?input.connections:{},
  raw=(input.counts&&typeof input.counts==='object')?input.counts:{},counts={};
 COUNTS.forEach(function(k){counts[k]=count(raw[k])});
 /* Strict allowlist by construction. Unknown/private keys are not copied. */
 return {schema:'oc-social-moon-safe/1',profile:PROFILE,planet:PLANET,
  connections:{profile:c.profile===true?true:c.profile===false?false:true,
   messages:c.messages===true},
  checkedAt:iso(input.checkedAt),counts:counts}}
function shown(x){return x===null||x===undefined?'unknown':x}
function tasks(s){
 var c=s.counts,out=[];
 function add(id,agent,kind,status,why){out.push({id:'social:'+id,agent:agent,kind:kind,status:status,why:why,privateContentInOC:false})}
 if(!s.connections.messages)add('messages-connection','Ace','connect Instagram messages separately','blocked',
  'profile connection does not include messages; no DM access is claimed');
 if(c.notificationsUnread>0)add('notifications','AEO-1','organize notifications','ready private bridge',c.notificationsUnread+' unread by count only');
 if(s.connections.messages&&(c.messagesUnread>0||c.messageRequests>0))
  add('messages','VANTA','search recent messages and draft replies','ready private bridge',
   shown(c.messagesUnread)+' unread and '+shown(c.messageRequests)+' requests by count only');
 if(c.commentsNew>0||c.likesNew>0)add('comments-likes','MUSE-9','organize comments and likes','ready private bridge',
  shown(c.commentsNew)+' comments and '+shown(c.likesNew)+' likes by count only');
 if(c.leads>0)add('leads','AEO-1','organize leads','ready private bridge',c.leads+' leads by count only');
 if(c.drafts>0||c.awaitingApproval>0)add('approval','SEAL-1','check drafts for owner approval','waiting owner',
  shown(c.drafts)+' drafts, '+shown(c.awaitingApproval)+' awaiting exact approval');
 if(!out.length)add('quiet','AEO-1','quiet watch','standby','no safe count says work is waiting; nothing invented');
 return out}
function sendGate(snapshot,approval){
 var s=sanitize(snapshot);approval=approval||{};var reasons=[];
 if(!s.connections.messages)reasons.push('Instagram messages are not connected');
 if(approval.exactTextApprovedByOwner!==true)reasons.push('exact text not owner-approved');
 if(approval.recipientConfirmedByAce!==true)reasons.push('recipient not confirmed in the private bridge');
 if(approval.checkerPassed!==true)reasons.push('independent checker has not passed it');
 return {allowedForAceConnector:!reasons.length,ocCanSend:false,reasons:reasons,
  note:'Booleans only here. Exact text and recipient never enter public OC.'}}
function moon(factory){
 var f=factory||{},s=sanitize(f.socialMoonSnapshot||f.socialMoon||{}),t=tasks(s),c=s.counts;
 var rec={run:f.runs||0,origin:'Dec 15, 2026, Supreme Grand Architect; no earlier past invented',
  name:'Social Media Moon',planet:PLANET,profile:PROFILE,connections:s.connections,
  checkedAt:s.checkedAt,counts:c,tasks:t,agents:AGENTS,policy:POLICY,
  sendGate:sendGate(s,{}),replyGates:GATES?GATES.summary():null,
  purpose:'let the civilization see and organize social work without exposing the inbox',
  history:'Raised Dec 15, 2026 as a moon of the Social Media Hub: Ace private bridge, safe counts in OC, owner exact approval before any message.',
  limit:'Safe counts only; reply drafting runs in Ace private bridge and every send needs owner exact approval. No notification, DM, like or lead is invented.'};
 rec.speech='Social Media Moon, '+PROFILE+'. Profile '+(s.connections.profile?'connected to Ace':'not connected')+
  '; messages '+(s.connections.messages?'connected':'not connected')+'. Last private check '+(s.checkedAt||'unknown')+
  '. Notifications '+shown(c.notificationsUnread)+', messages '+shown(c.messagesUnread)+
  ', comments '+shown(c.commentsNew)+', likes '+shown(c.likesNew)+', leads '+shown(c.leads)+
  ', drafts '+shown(c.drafts)+'. Counts and generic tasks only. OC never sends.';
 rec.receipts=[
  {name:'Social Media Moon',station:'Social Media Hub moon',action:'safe status, counts and generic tasks',
   input:'Ace private-bridge allowlisted snapshot',output:rec.speech,
   status:s.checkedAt?'active':'standby',reason:s.checkedAt?'':'no safe checked snapshot yet; nothing invented'},
  {name:'Ace Private Social Bridge',station:'outside public OC',action:'small recent Instagram check on Ace visit or owner request',
   input:'Ace connector only',output:'allowlisted counts only',status:s.checkedAt?'active':'standby',
   reason:s.checkedAt?'':'not checked in this record; no frequent polling'}]
  .concat(AGENTS.map(function(a){var mine=t.filter(function(x){return x.agent===a.name});
   return {name:a.name+' Social Moon',station:'Social Media Moon '+a.seat,action:a.job,
    input:'safe counts and private-bridge task lane',output:mine.map(function(x){return x.kind}).join('; ')||null,
    status:mine.some(function(x){return x.status!=='standby'})?'active':'standby',
    reason:mine.length?'':'no recorded social task this run'}}));
 return rec}
var api={replyGates:GATES,PROFILE:PROFILE,PLANET:PLANET,COUNTS:COUNTS,POLICY:POLICY,AGENTS:AGENTS,
 sanitize:sanitize,tasks:tasks,sendGate:sendGate,moon:moon};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.socialMoon=api;
})(typeof window!=='undefined'?window:globalThis);
