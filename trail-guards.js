/* Trail Guards — Dec 15, 2026. Ingredients (dated): herding cascades/private
signal (Scaling Out AI 31.9, crawled Dec 2026; Bikhchandani et al.),
congestion costs (Eyster et al.), RepuNet direct+gossip reputation (AAMAS
2026, rev. Jan 29 2026), ALIGN gossip reciprocity (Feb-May 2026). Our recipe:
trails advise, recorded truth/gates decide. Deterministic, no network. */
(function(root){'use strict';
function privateFirst(agent,options,memory){ // decide BEFORE seeing trail
 var mem=(memory||{})[agent]||{}; if(!Object.keys(mem).length)return {ok:false,why:'no individual memory/heuristic; traces alone are noise'};
 var scored=options.map(function(o){return {id:o,score:mem[o]||0}}).sort(function(a,b){return b.score-a.score});
 return {ok:true,agent:agent,privateSignal:scored[0],ranked:scored,seenTrail:false}}
function combine(priv,trails,congestion){ if(!priv.ok)return priv;
 return {ranked:priv.ranked.map(function(r){var t=(trails||{})[r.id]||0,c=(congestion||{})[r.id]||0;
  return {id:r.id,private:r.score,trail:t,congestion:c,score:r.score+Math.min(t,2)-c*c*0.5}}).sort(function(a,b){return b.score-a.score}),
  note:'private first, trail capped, congestion damped quadratically'}}
function gridlock(flows){return Object.keys(flows||{}).filter(function(k){return flows[k].flow>flows[k].capacity&&flows[k].throughput<flows[k].capacity*0.5})
 .map(function(k){return {lane:k,gridlock:true,action:'dampen trail, reroute explorers'}})}
function diversityFloor(choices,floor){floor=floor||0.2;var n=choices.length,counts={};
 choices.forEach(function(c){counts[c]=(counts[c]||0)+1});var top=Math.max.apply(null,Object.values(counts).concat([0]));
 return {distinct:Object.keys(counts).length,topShare:n?top/n:0,ok:!n||top/n<=1-floor,action:top/n>1-floor?'explorers forced off dominant trail':'none'}}
function circuitBreaker(trail){var wrong=(trail.failures||0)>=3&&(trail.failures>(trail.successes||0));
 return {tripped:wrong,trail:trail.id,action:wrong?'Iceman freeze trail until Echo clean audit':'open'}}
function reputation(direct,gossip){ // direct weighs 3x gossip, gossip source-hashed only
 var d=direct||[],g=(gossip||[]).filter(function(x){return x.sourceHash});
 var avg=function(a){return a.length?a.reduce(function(s,x){return s+(x.score!==undefined?x.score:x)},0)/a.length:0};
 return {direct:avg(d),gossip:avg(g),combined:(3*avg(d)+avg(g))/4,gossipUsed:g.length}}
function energyCommons(pool,draw,quota){quota=quota||20;
 if(draw>quota)return {ok:false,why:'over commons quota '+quota};
 var left=pool-draw;return {ok:left>=0,left:left,renewal:'paid jobs/tolls/rest only, no silent minting',
  stress:left<pool*0.2?'deep-discharge: slow, rest required':'normal'}}
function citationRewards(trails){return (trails||[]).map(function(t){
 return {id:t.id,citations:t.citations||0,reward:Math.round(Math.sqrt(t.citations||0)*10),why:'foundational trail, sqrt so giants cannot eat all'}})}
function abProof(on,off){return {trailsOn:on,trailsOff:off,delta:{success:on.success-off.success,time:on.time-off.time},
 verdict:on.success>off.success?'trails helped in this recorded test':'trails did NOT prove help; keep testing, do not claim'}}
var api={privateFirst:privateFirst,combine:combine,gridlock:gridlock,diversityFloor:diversityFloor,
 circuitBreaker:circuitBreaker,reputation:reputation,energyCommons:energyCommons,citationRewards:citationRewards,abProof:abProof};
if(typeof module!=='undefined'&&module.exports)module.exports=api; root.OC7=root.OC7||{};root.OC7.trailGuards=api;
})(typeof window!=='undefined'?window:this);
