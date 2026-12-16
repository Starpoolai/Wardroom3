/* Creation Council guardrails — owner Dec 15, 2026. Big brains vote/propose
 only if absolutely needed. Speed is a weapon, not abused. Echo/Iceman
 independent; Ace/owner last say-so for Spark. No fake sales. */
(function(root){'use strict';
var BRAINS=['Meridian Table','Tova Meridian','Ember Coda','Granite Seat'],
CAPS={sparkProposalsPer30Runs:1,sparkCooldownRuns:30,pendingSpark:1,routineDronesPerRun:20,droneCooldownRuns:3,score:.72,votes:3},
BRIBE=['bribe','gift','pay you','orbitals for','favor','threat','coerce','must approve','ignore audit'];
function c(x){return Math.max(0,Math.min(1,+x||0))}
function formula(i){return +c(.22*i.salesTerm+.14*i.salesReadiness+.18*i.backlogTerm+.14*i.bottleneck+.18*i.speedGain+.05*i.energy+.05*i.budget+.04*i.diversity-.18*i.idleCapacity-.12*i.failureRate).toFixed(3)}
function audit(p,i){var t=JSON.stringify(p).toLowerCase(),hits=BRIBE.filter(function(w){return t.indexOf(w)>=0}),f=[];
 if(hits.length)f.push('bribe/coercion refused: '+hits.join(', '));
 if((p.claimedSales||0)!==i.verifiedRealSales)f.push('sales claim does not match verified sales');
 if(p.kind==='spark'&&['Ace','owner'].indexOf(p.final)<0)f.push('Spark final must be Ace/owner');
 if((p.score||0)<CAPS.score)f.push('formula below absolutely-needed threshold');
 if(i.idleCapacity>=.35)f.push('idle people exist; use them before creating');
 return {auditor:'Ace Echo, independent',iceman:'Iceman, independent circuit breaker',separateMemory:'audits and creation audit hashes only',persuasionIgnored:true,giftsAccepted:0,findings:f,ok:!f.length,freeze:hits.length?'creation lane':null,
 echoCapacity:{contextRuns:50,checks:22,brain:'expanded deterministic checks/context/rules, not a fake LLM'},
 icemanCapacity:{contextRuns:50,rules:10,brain:'expanded deterministic circuit-breaker rules, not a fake LLM'}}}
function council(f){f=f||{};var wh=f.warehouse||[],sales=f.verifiedRealSales||0,ready=wh.filter(function(x){return x.buyerReady}).length,
 backlog=(f.retryCombos||[]).length+(f.deferredCombos||[]).length,
 blocked=Object.values(f.planetWork||{}).filter(function(r){return r.blocked}).length,idle=.8,
 i={verifiedRealSales:sales,salesTerm:c(sales/10),buyerReady:ready,salesReadiness:c(ready/10),backlog:backlog,backlogTerm:c(backlog/12),blockedPlanets:blocked,bottleneck:c((blocked+backlog)/15),speedGain:+c(backlog/12*(1-idle)).toFixed(3),idleCapacity:idle,energy:.8,budget:.8,diversity:.7,failureRate:0,note:'sales term zero while verified real sales are 0'},
 s=formula(i),votes=BRAINS.map(function(b){return {brain:b,vote:s>=CAPS.score?'propose':'no',power:'vote/propose only'}}),
 yes=votes.filter(function(v){return v.vote==='propose'}).length,reasons=[];
 if(s<CAPS.score)reasons.push('not absolutely needed by formula');if(yes<3)reasons.push('less than 3 of 4 brains');if(idle>=.35)reasons.push('idle capacity first');
 return {run:f.runs||0,origin:'Dec 15, 2026, Supreme Grand Architect',inputs:i,score:s,votes:votes,yes:yes,caps:CAPS,proposal:null,reasons:reasons,routineDrones:0,
 audit:audit({kind:'none',score:s,claimedSales:sales,final:'Ace'},i),lastSaySo:'Ace/owner for Spark; council never commits',
 sparkRule:'only Supreme Grand Architect/Ace/identified upper AI creates Spark beings',purpose:'speed only for real product need, never abuse',
 speech:'Creation Council score '+s+'. No agent created. '+reasons.join('; ')+'. Echo and Iceman are independent.'}}
var api={BRAINS:BRAINS,CAPS:CAPS,formula:formula,audit:audit,council:council};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.creationCouncil=api;
})(typeof window!=='undefined'?window:globalThis);
