/* Natural Explorers — Dec 15, 2026 (owner). Some workers, agents and
   natives are natural explorers: 1% of each species sometimes explores
   and finds random data if not actively working. Idle only, never steal
   active jobs. Small species plainly: 1% of 17 is 0.17, so the fraction
   carries across runs — about one explorer every six runs, never a fake
   whole person every run. Approved public/recorded data only, source
   hashes, Right/Left Hands, energy cost, trails and word of mouth. */
(function(root){'use strict';
var CHIP=(typeof module!=='undefined'&&module.exports)?require('./climate-chip.js'):((root.OC7||{}).climateChip);
function quota(n,run){ // exact 1% over time, carry the fraction
 return Math.floor((run+1)*n/100)-Math.floor(run*n/100)}
function explore(populations,sources,run,opts){
 opts=opts||{};var cost=opts.energyCost||3,out=[],species=[];
 (populations||[]).forEach(function(p){
  var members=p.members||[],q=quota(members.length,run||0);
  var idle=members.filter(function(m){return !m.active&&(m.energy===undefined||m.energy>=cost)});
  var picked=idle.slice().sort(function(a,b){
   return CHIP.hash(run+':explore:'+a.id)-CHIP.hash(run+':explore:'+b.id)}).slice(0,q);
  species.push({species:p.species,population:members.length,onePercent:members.length/100,
   quotaThisRun:q,idle:idle.length,picked:picked.length,
   plain:members.length<100?'1% of '+members.length+' is '+(members.length/100)+
    ', so the fraction carries across runs; sometimes one, often none':'1% of '+members.length});
  picked.forEach(function(m){
   var seed=run+':natural-explorer:'+m.id;
   var pool=(sources||[]).filter(function(s){return s&&(s.url||s.recorded)});
   var src=pool.length?pool[CHIP.hash(seed)%pool.length]:null;
   var climate=CHIP.generate({category:'workers',planet:m.planet||'command',id:m.id,run:run,
     recorded:src&&src.recorded?[src.recorded]:[],publicSources:src&&src.url?[src]:[]},seed);
   out.push({id:m.id,species:p.species,planet:m.planet||null,run:run,seed:seed,
    wasIdle:true,activeJobStolen:false,energyCost:cost,energy:'◉'+cost+' Orbitals, never dollars',
    found:src?{title:src.title||src.recorded,url:src.url||null,planet:src.planet||null,
      sourceHash:CHIP.hash(JSON.stringify(src)).toString(16),
      approved:true} : null,
    honest:src?'random approved/recorded data only':'no approved source pool; found nothing, none invented',
    climate:climate,hands:climate.hands,
    trail:{deposit:src?'scent on '+(m.planet||'command')+' data trail':'none',advisory:true,gatesDecide:true},
    wordOfMouth:src?{origin:m.planet||'command',text:m.id+' found '+(src.title||src.recorded),
      sourceHash:CHIP.hash(JSON.stringify(src)).toString(16),check:'Echo/SEAL-1 before acting; rumor never fact'}:null,
    speech:m.id+', natural explorer of the '+p.species+', was idle so explored for ◉'+cost+
     '. '+(src?'Found '+(src.title||src.recorded)+'.':'Found nothing approved.')+
     ' No active job stolen.'})})});
 return {run:run,rate:.01,species:species,explorers:out,
  lore:'Origin Dec 15, 2026, Supreme Grand Architect: 1% of each species sometimes explores if not actively working.',
  speech:out.length+' natural explorers this run at 1% of each species, fractions carried for small species. Idle only, approved data, source hashes, energy paid.'}}
var api={explore:explore,quota:quota};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.naturalExplorers=api;
})(typeof window!=='undefined'?window:this);
