/* OC Climate Chip — shrunk UTCC, Dec 15, 2026 (owner).
   Every tap is a combination of UTCC; he does not have to pick. Every tap
   or run generates a FRESH seeded combination (recorded seed, reproducible),
   weighted by recorded context, trails and energy, and it produces a
   physical factory job/draft lane. Climate influences, gates decide.
   UTCC remains its own worldwide product; this is only a shrunk OC chip.
   No Trust Desk branding. Deterministic per seed, no network. */
(function(root){'use strict';
var CHARACTERS=[{name:'Porter',level:'Beginner',how:'step by step, plain words'},
 {name:'Klik',level:'Experienced',how:'exact settings and checklists'},
 {name:'Tailor',level:'Seasoned Expert',how:'deep, master work'}];
var SKINS=['Boss','Secretary','Pilot','Construction','Chef','DJ','Musician'];
var TONES=['Professional','Uplifting','Expressive','Critical','Playful','Careful','Action'];
var VOICES=['Natural','Deep','Bright','Warm','Radio','Robot','Whisper'];
var HOT={social:78,influencer:82,ebook:74,pleasure:76,veil:70,rnd:68,patternry:72,printforge:66};
var COLD={assay:36,proving:38,command:44,almanac:40,market:46,m2m:42,dropworld:32,hollow:50,farreach:54};
var SKIN_W={planets:'Boss',workers:'Construction',natives:'Chef',pipelines:'Pilot',ships:'Pilot',
 drones:'Construction',brains:'Boss',hearts:'Secretary',warehouses:'Secretary',trails:'Pilot',
 stations:'Pilot',specialties:'Construction',tinybrains:'Secretary',trade:'Boss',shell:'Boss',
 blocked:'Construction',traveling:'Pilot',purpose:'Secretary',products:'Construction',factory:'Construction'};
var TASKS={planets:'run the planet factory',workers:'make or check the next draft',
 natives:'file real data and teach',pipelines:'move data, goods or learning',ships:'carry sealed cargo',
 drones:'carry, scan and escort',brains:'plan, tour and recommend',hearts:'coordinate the planet',
 warehouses:'custody and rehearsal queue',trails:'sense scent and stone',stations:'route lanes',
 specialties:'deep domain work',tinybrains:'help the uncovered planet',trade:'trade and treaties',
 shell:'owner direction',blocked:'unblock or freeze small',traveling:'finish the recorded leg',
 purpose:'prove the job',products:'finish the checked draft lane',factory:'produce checked drafts'};
var TOOLS={Boss:['ledger','council table','seal'],Secretary:['index','calendar','packet'],
 Pilot:['route chart','manifest','radio'],Construction:['schema','bench','checker'],
 Chef:['ingredients','recipe','shelf'],DJ:['signal board','feed','tempo'],
 Musician:['score','voice','story']};
function hash(s){var h=2166136261;s=String(s);for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function rng(seed){var a=hash(seed);return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);
 t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function weighted(r,items,weights){var total=weights.reduce(function(a,b){return a+b},0),x=r()*total;
 for(var i=0;i<items.length;i++){x-=weights[i];if(x<=0)return items[i]}return items[items.length-1]}
var MATH=[['linear_algebra','Linear Algebra','blend styles and vectors'],['probability','Probability','predict the next note or beat'],['calculus','Differential Calculus','gradients refine the work'],['sde','Noise-to-Form SDE','static becomes form, procedural'],['fourier','Fourier Analysis','sound and texture frequencies'],['geometry','Geometry and Topology','meshes, seams and curvature'],['entropy','Information Entropy','novelty without noise'],['optimization','Optimization','best fit under constraints'],['graph','Graph Theory','routes, stories and pipelines'],['projective','Projective and Ray Math','camera, depth and light']];
var MATH_PLANET={veil:['linear_algebra','sde','entropy'],influencer:['projective','fourier','linear_algebra'],rnd:['calculus','probability','sde'],patternry:['geometry','calculus'],printforge:['geometry','optimization'],pleasure:['fourier','probability'],almanac:['probability','entropy'],command:['optimization','graph'],farreach:['graph','optimization'],ebook:['graph','entropy'],m2m:['entropy','linear_algebra'],assay:['entropy','calculus'],proving:['calculus','probability'],market:['optimization','probability'],social:['fourier','linear_algebra'],hollow:['geometry','projective'],dropworld:['entropy','graph']};
function mathAbility(r,ctx,planet){var counts=ctx.mathCounts||{},fav=MATH_PLANET[planet]||[];
 var w=MATH.map(function(m){return (fav.indexOf(m[0])>=0?5:1)/(1+(counts[m[0]]||0))}); // diversity: crowded math gets quieter
 var primary=weighted(r,MATH,w),rest=MATH.filter(function(m){return m[0]!==primary[0]});
 var secondary=weighted(r,rest,rest.map(function(m){return 1/(1+(counts[m[0]]||0))}));
 return {primary:{id:primary[0],name:primary[1],does:primary[2],level:1,XP:0,
   training:'teach-back exams and recorded checked work raise the level; ambient motion never does',
   physicalEffect:'routed first to '+primary[2]+' jobs; checker and gates still decide'},
  secondary:{id:secondary[0],name:secondary[1],does:secondary[2],level:0},
  diversity:'seeded, planet-weighted, crowded abilities weighted down so not all agents are the same',
  speech:'Special math ability: '+primary[1]+', level 1, '+primary[2]+'. Secondary '+secondary[1]+'.'}}
function validate(c,ctx){var bad=[];
 if(ctx.blocked&&c.temperature>60)bad.push('hot climate on a blocked or frozen lane');
 if((ctx.planet==='assay'||ctx.planet==='proving')&&c.temperature>72)bad.push('audit planet too hot to check honestly');
 if(ctx.category==='drones'&&c.character.name==='Tailor')bad.push('mindless drones never get the deep-thinker seat');
 if(c.tone==='Playful'&&ctx.category==='blocked')bad.push('playful tone on a blocker');
 if(ctx.energy!==undefined&&ctx.energy<20&&c.temperature>80)bad.push('low Orbital battery cannot run hot');
 return {ok:!bad.length,rejected:bad}}
function generate(ctx,seedInput,override){
 ctx=ctx||{};var cat=ctx.category||'factory',planet=ctx.planet||'command';
 var seed=String(seedInput||((ctx.run||0)+':'+(ctx.id||cat)+':'+(ctx.tap||0)));
 var r=rng(seed),rejected=[],c=null,attempt=0;
 var base=HOT[planet]||COLD[planet]||58;
 if(ctx.blocked)base=34; if(ctx.trailNet)base+=Math.max(-8,Math.min(10,ctx.trailNet));
 if(ctx.energy!==undefined&&ctx.energy<20)base-=12;
 while(attempt<16){attempt++;
  var cw=cat==='brains'||cat==='shell'?[1,3,8]:cat==='drones'?[8,3,0.01]:
    cat==='natives'?[5,4,2]:cat==='workers'||cat==='specialties'?[2,6,4]:[3,5,3];
  var skinW=SKINS.map(function(s){return s===SKIN_W[cat]?6:1});
  var toneW=TONES.map(function(t){return ctx.blocked?(t==='Careful'?8:t==='Critical'?5:1):
    base>68?(t==='Expressive'||t==='Uplifting'?5:1):(t==='Professional'||t==='Careful'?5:1)});
  c={character:weighted(r,CHARACTERS,cw),skin:weighted(r,SKINS,skinW),
   tone:weighted(r,TONES,toneW),voice:VOICES[Math.floor(r()*7)],
   temperature:Math.max(30,Math.min(99,Math.round(base+(r()*24-12))))};
  var v=validate(c,ctx);if(v.ok)break;rejected.push({attempt:attempt,combo:c.character.name+'/'+c.skin+'/'+c.tone+'/'+c.temperature,why:v.rejected});
  c=null}
 if(!c)c={character:CHARACTERS[1],skin:SKIN_W[cat]||'Construction',tone:'Careful',voice:'Natural',temperature:40};
 if(override){ // owner may override later, never must pick; gates still decide
  if(override.temperature)c.temperature=Math.max(30,Math.min(99,override.temperature));
  ['skin','tone','voice'].forEach(function(k){if(override[k])c[k]=override[k]});
  if(override.character)c.character=CHARACTERS.filter(function(x){return x.name===override.character})[0]||c.character}
 var temp=c.temperature,hot=temp>=68,cold=temp<=48;
 var lane=(ctx.designs&&ctx.designs.length)?ctx.designs[Math.floor(r()*ctx.designs.length)]:
   {designId:planet+'_'+cat+'_lane',planet:planet,name:(TASKS[cat]||'factory work')};
 var out={chip:'OC Climate Chip (shrunk UTCC)',seed:seed,seedHash:hash(seed).toString(16),
  reproducible:true,auto:true,mustPick:false,category:cat,planet:planet,
  character:c.character,skin:c.skin,tone:c.tone,voice:c.voice,temperature:temp,
  temperatureWord:cold?'cold and exact':hot?'hot and creative':'balanced',
  task:TASKS[cat]||'factory work',tools:TOOLS[c.skin]||TOOLS.Construction,
  hands:hands(ctx,c,planet,cat,temp),mathAbility:mathAbility(r,ctx,planet),
  physical:{routing:cold?'direct checked lane':hot?'explorer lane with trail advice':'strongest eligible trail',
   speed:+(cold?0.85:hot?1.15:1).toFixed(2),checkingPasses:cold?3:2,
   job:{station:planet+' '+(cat==='products'?'specialty factory':cat+' station'),
    lane:lane.designId||lane,action:TASKS[cat]||'factory work',
    input:'recorded context, trails and energy',output:'checked draft lane or recorded standby with reason'}},
  rejectedCombos:rejected,learned:rejected.length?'bad combinations rejected and recorded; weights learn from failures':'first combination passed the climate rules',
  gates:'recorded truth, independent checker, similarity gate, Echo audit, Iceman freeze, human rehearsal, rights and owner approval',
  rule:'Climate influences. Gates decide. Gates never melt.',
  lore:'Origin Dec 15, 2026, Supreme Grand Architect: every tap a UTCC combination, nobody has to pick, randomized generative and it just produces. UTCC stays its own product.'};
 out.speech='Climate auto, seed '+out.seedHash+': '+c.character.name+' '+c.character.level+', '+c.skin+
  ' skin, '+c.tone+' tone, '+temp+' degrees '+out.temperatureWord+', '+c.voice+' voice. Task: '+out.task+
  '. It produces the '+out.physical.job.lane+' lane at '+out.physical.job.station+
  '. '+out.mathAbility.speech+' You did not have to pick. Climate influences, gates decide.';
 return out}
function hands(ctx,c,planet,cat,temp){
 var rec=(ctx.recorded||[]).slice(0,8),pub=(ctx.publicSources||[]).filter(function(x){return x&&x.url}).slice(0,4);
 var right={hand:'Right Hand',job:'retrieve only',order:['recorded OC/private library first','approved public data for this combination'],
  recordedFound:rec,publicFound:pub,receipt:{recorded:rec.length,public:pub.length,
   honest:rec.length||pub.length?'only listed records were retrieved':'nothing retrieved; no retrieval invented'},
  query:planet+' '+cat+' '+(TASKS[cat]||'factory work')};
 var index={};rec.concat(pub.map(function(x){return x.title||x.url})).forEach(function(x,i){
  String(x).toLowerCase().split(/[^a-z0-9]+/).filter(function(w){return w.length>3}).forEach(function(w){(index[w]=index[w]||[]).push(i)})});
 var left={hand:'Left Hand',job:'index and cue only',indexTerms:Object.keys(index).length,index:index,
  cues:{persona:c.character.name+' '+c.character.level+', '+c.skin+', '+c.tone,
   timing:temp>=68?'explore first, check before filing':temp<=48?'check first, move exact':'make, check, teach',
   trails:ctx.trailNet!==undefined?'trail net '+ctx.trailNet+'; private signal first':'no trail record supplied',
   tools:TOOLS[c.skin]||TOOLS.Construction,level:c.character.how},
  receipt:{indexed:rec.length+pub.length,terms:Object.keys(index).length}};
 return {right:right,left:left,speech:'Right Hand found '+rec.length+' recorded and '+pub.length+
  ' approved public items. Left Hand indexed '+left.receipt.terms+' terms and cued persona, timing, trails and tools.'}}
var api={MATH:MATH,mathAbility:mathAbility,generate:generate,hands:hands,validate:validate,hash:hash,CHARACTERS:CHARACTERS,SKINS:SKINS,TONES:TONES,VOICES:VOICES,
 purpose:{drive:'climate without picking',purpose:'every tap and run generates a seeded UTCC combination that produces a factory lane',
  serves:'the Supreme Grand Architect and every inhabitant',successEvidence:'recorded seed, lane receipt, checked draft or honest standby',
  failureSignal:'bad combo, similarity, audit or freeze',gates:'gates never melt'}};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.climateChip=api;
})(typeof window!=='undefined'?window:this);
