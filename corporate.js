/* OC Corporate Model — Dec 15, 2026 (owner). Not a drone factory or a
   simple pipeline: corporate scale. Planet companies, executives, councils,
   departments, managers, hiring/training/promotion, budgets and Orbital
   P&L, R&D, marketing, sales readiness, legal/rights, HR/rest, procurement,
   logistics, quality, customer feedback, mergers/treaties, quarterly plans.
   Diversity and balance floors; no planet or species domination.
   Physical receipts, gates supreme, 0 fake sales, Orbitals never dollars. */
(function(root){'use strict';
var CHIP=(typeof module!=='undefined'&&module.exports)?require('./climate-chip.js'):((root.OC7||{}).climateChip);
var DEPTS=['Executive Council','R&D','Production','Quality','Logistics','Procurement',
 'Marketing','Sales Readiness','Legal & Rights','HR & Rest','Finance','Customer Feedback','Training'];
function entropy(counts){var n=counts.reduce(function(a,b){return a+b},0);if(!n)return 0;
 return -counts.filter(Boolean).reduce(function(a,c){var p=c/n;return a+p*Math.log2(p)},0)}
function balance(name,counts,floor){var n=counts.reduce(function(a,b){return a+b},0),
 top=n?Math.max.apply(null,counts)/n:0;
 return {check:name,total:n,distinct:counts.filter(Boolean).length,topShare:+top.toFixed(3),
  entropyBits:+entropy(counts).toFixed(3),floor:floor,
  ok:!n||top<=1-floor,action:top>1-floor?'rebalance: route work, budget and voice to the quiet side':'balanced'}}
function corporate(planets,f,ctx){
 f=f||{};ctx=ctx||{};var run=f.runs||0,receipts=[];
 var companies=planets.map(function(p){
  var w=(f.planetWork||{})[p.id]||{},loc=(f.locals||{})[p.id]||{},
   drafts=(f.warehouse||[]).filter(function(x){return x.planet===p.id}),
   lessons=(f.peerLessons||[]).filter(function(x){return drafts.some(function(d){return d.sku===x.sku})}),
   workers=w.workers||[],budget=3000+(loc.filed||0)*40,
   expenses=400+drafts.length*90+(loc.filed||0)*10,internal=drafts.length*150+(loc.filed||0)*25+lessons.length*40;
  var depts=DEPTS.map(function(d,i){
   var active=d==='Production'?drafts.length>0:d==='R&D'?p.id==='rnd'||!!loc.filed:
    d==='Legal & Rights'||d==='Quality'||d==='Finance'||d==='Executive Council'?true:
    d==='Marketing'?['social','influencer','market'].indexOf(p.id)>=0:
    d==='Customer Feedback'?false:d==='Sales Readiness'?drafts.length>0:!!loc.filed||drafts.length>0;
   var r={run:run,company:p.id,department:d,station:p.name+' '+d,
    manager:workers[i%Math.max(1,workers.length)]||'seat open plainly, natives hold it',
    status:active?'active':'standby',reason:active?'':'no recorded work this run; never fake motion',
    input:'recorded data, drafts, trails, budget',
    output:d==='Legal & Rights'?'rights UNKNOWN held, no sale':d==='Customer Feedback'?'no customers yet, none invented':
     d==='Sales Readiness'?'rehearsal queue only, 0 sales':d==='Quality'?'independent checks, similarity gate':
     d==='Finance'?'Orbital P&L':'recorded department work'};
   receipts.push(r);return r});
  return {planet:p.id,name:p.name+' Company',division:p.name+' Division',
   executives:{heart:p.name+' Heart',council:'native mini council',command:'ATLAS bounded, natives control'},
   departments:depts,managers:workers,
   people:{hiring:'open seats only, owner/Ace creates Sparks',training:lessons.length+' recorded peer lessons',
    promotion:'teach-back + checked work + helping, never popularity alone',rest:'HR rest and recharge, low battery slows'},
   finance:{budgetOrbitals:budget,expensesOrbitals:expenses,internalCreditsOrbitals:internal,
    netOrbitals:internal-expenses,realSales:0,realDollars:0,note:'simulation Orbitals only; internal credits are not sales'},
   quarterly:{quarter:Math.floor(run/90)+1,plan:'more distinct checked drafts, human rehearsal, rights, balanced budgets',
    targets:{drafts:drafts.length+3,blocked:0,salesClaimed:0}},
   mergersTreaties:'treaty proposals only through councils; merger needs native consent and owner tap',
   status:w.status||'recorded',drafts:drafts.length,filed:loc.filed||0}});
 // Diversity + balance, recorded only
 var sigs=ctx.signatures||[],by=function(k){var m={};sigs.forEach(function(s){m[s[k]]=(m[s[k]]||0)+1});return Object.values(m)};
 var climates=planets.map(function(p){return CHIP.generate({category:'planets',planet:p.id,id:p.id,run:run},run+':corp:'+p.id)});
 var countBy=function(list,k){var m={};list.forEach(function(x){m[k(x)]=(m[k(x)]||0)+1});return Object.values(m)};
 var checks=[
  balance('species diversity',by('species'),.15),
  balance('planet draft balance',companies.map(function(c){return c.drafts}),.5),
  balance('planet budget balance',companies.map(function(c){return c.finance.budgetOrbitals}),.7),
  balance('skill/department balance',DEPTS.map(function(d){return receipts.filter(function(r){return r.department===d&&r.status==='active'}).length}),.3),
  balance('age/tenure (draft run)',countBy(f.warehouse||[],function(w){return w.run}),.2),
  balance('temperature diversity',countBy(climates,function(c){return c.temperature<=48?'cold':c.temperature>=68?'hot':'balanced'}),.15),
  balance('tone diversity',countBy(climates,function(c){return c.tone}),.15),
  balance('voice balance',countBy(climates,function(c){return c.voice}),.1),
  balance('workload balance',companies.map(function(c){return c.drafts+c.filed}),.5),
  balance('energy/budget voice',companies.map(function(c){return c.finance.budgetOrbitals}),.7)];
 return {run:run,model:'corporate scale, not a drone factory or simple pipeline',
  companies:companies,departments:DEPTS,receipts:receipts,
  active:receipts.filter(function(r){return r.status==='active'}).length,
  standby:receipts.filter(function(r){return r.status==='standby'}).length,
  diversityBalance:checks,
  domination:checks.filter(function(c){return !c.ok}).map(function(c){return c.check+': '+c.action}),
  gates:'recorded truth, independent checker, similarity, Echo, Iceman, human rehearsal, rights, owner approval',
  lore:'Origin Dec 15, 2026, Supreme Grand Architect: way more dynamic, corporate model scale, diversity and balance.',
  speech:companies.length+' planet companies, '+DEPTS.length+' departments each, '+receipts.length+
   ' physical receipts. Diversity and balance checked; no planet or species domination allowed. Orbital P&L only, 0 sales.'}}
var api={corporate:corporate,DEPTS:DEPTS,balance:balance};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.corporate=api;
})(typeof window!=='undefined'?window:this);
