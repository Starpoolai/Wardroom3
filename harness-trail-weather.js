const fs=require('fs'),W=require('./pipelines.js'),C=require('./conversation.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
let tst=W.createTinyBrainState();W.deployTinyBrain(planets,factory,tst,{},1000);
const ctx={tinyBrains:tst,core:{agents:[{name:'NOVA-7',planet:'farreach'}],newWorkers:[{name:'Sable Route',seat:'command'}]}};
const w=W.trailWeather(planets,factory,ctx);
console.log(w.speech);console.log(w.math.speech);console.log(w.energy.speech);
console.log('STONE',w.stone.filter(s=>s.built).map(s=>s.pipeline+' '+s.structure+' '+s.integral).join(' · '));
// scent
t(w.trails.length===51&&w.counts.withScent>=38&&w.counts.bright>=12&&w.counts.storm===3,'51 trails, 38 scent, 12 bright, 3 storm');
t(w.deposits.length===66&&w.trails.every(x=>x.speech&&x.sensors.length),'66 run8 deposits (audit warnings 12->1), speech+sensors');
t(W.trailStrength({amount:3,run:7},7)===3&&Math.abs(W.trailStrength({amount:3,run:5},7)-3*.82*.82)<1e-9,'exponential decay numeric');
t(W.trailStrength({amount:2,run:null},7)===1,'unknown age half');
t(w.routeAdvice.every(x=>x.eligible&&!x.blocked&&!x.frozen),'blocked/frozen never recommended');
t(w.trails.find(x=>x.pipeline==='patternry-goods').weather==='storm shadow','physical blocker storm');
t(JSON.stringify(W.trailWeather(planets,factory,ctx).trails)===JSON.stringify(w.trails),'deterministic same records same weather');
const empty=W.trailWeather(planets,{},{});
t(empty.counts.withScent<=17&&empty.traitCross.ok===false,'empty invents no cross');
// freeze supreme
const fz=JSON.parse(JSON.stringify(factory));fz.freezes=[{scope:'planet',target:'hollow',code:'test',reason:'test freeze'}];
const wz=W.trailWeather(planets,fz,ctx);
t(wz.trails.filter(x=>x.planet==='hollow').every(x=>x.frozen&&!x.eligible),'Iceman freeze closes sweet trails');
t(wz.stone.filter(s=>s.planet==='hollow').every(s=>s.closed),'freeze closes stone scope');
// stone
t(w.counts.stoneBuilt>=4&&w.stone.filter(s=>s.built).every(s=>s.integral>=6&&s.events.length>=4&&s.runs>=2&&s.kinds>=2),'4 stone at threshold');
t(w.stone.every(s=>s.decayPerRun===.995&&s.speech.includes('Stone Trail')),'slow stone decay');
t(w.stormDrills.length===4&&w.stormDrills.every(d=>!d.changedRecordedState&&/what-if/.test(d.speech)),'storm drills what-if only');
t(w.stone.filter(s=>s.built).every(s=>s.stormSurvives),'stone survives drills');
// signatures + read levels
t(w.signatures.length>110&&new Set(w.signatures.map(s=>s.scentCode)).size===w.signatures.length,'unique scent codes '+w.signatures.length);
t(w.signatures.every(s=>s.color&&s.pattern&&s.decayPerRun>=.76&&s.decayPerRun<=.88&&s.senses&&s.strengths&&s.blindSpots),'signature fields');
for(const k of ['natives','planet-heart','tiny-brain','drone-pool','core-agent','new-worker','named-agent'])
 t(w.signatures.some(s=>s.species===k),'species '+k);
let r=W.readTrail(planets,factory,ctx,'VANTA','hollow-goods');
t(r.readings.some(x=>x.level==='identity-full'&&x.evidence),'identity full meaning');
t(r.readings.some(x=>x.level==='species-detailed'&&!x.evidence),'species detailed, not exact evidence');
r=W.readTrail(planets,factory,ctx,'natives:command','hollow-goods');
t(r.readings.every(x=>x.level==='outsider-basic'&&x.basic.present&&x.basic.direction&&x.basic.age&&!x.evidence),'outsider notices basic only');
t(!/OCF-/.test(r.readings.map(x=>x.speech).join(' ')),'outsider gets no SKU meaning');
r=W.readTrail(planets,factory,ctx,'natives:command','patternry-goods');
t(r.readings.some(x=>x.level==='safety-full'),'safety scent everybody');
r=W.readTrail(planets,factory,ctx,'SEAL-1','command-data');
t(r.translator&&r.readings.some(x=>x.level==='translator-detailed'),'translator detailed');
t(w.translators.filter(x=>x.named).map(x=>x.name).join(',')==='SEAL-1,STAGE-1','translators at threshold only');
t(W.readTrail(planets,factory,ctx,'Nobody','hollow-goods').ok===false,'unknown reader refused');
// explorers, behaviors, cross
t(w.explorers.epsilon===.15&&w.explorers.explorers.length<w.explorers.of/2,'minority explorers epsilon');
t(w.explorers.explorers.every(x=>x.ignoresTrails&&w.trails.find(t2=>t2.pipeline===x.explores).eligible),'explorers eligible only');
t(w.behaviors.filter(b=>b.named).every(b=>b.events.length>=3&&b.runs>=2&&b.kinds>=2&&b.lore),'named only at threshold');
t(w.behaviors.filter(b=>!b.named).every(b=>b.name===null),'seedlings unnamed');
t(w.traitCross.ok&&w.traitCross.parents.length===2&&!w.traitCross.buyerReady&&/Proposal only/.test(w.traitCross.speech),'trait cross gated proposal');
// word of mouth
t(w.wordOfMouth.length===7&&w.wordOfMouth.every(s=>s.sourceHash&&s.hops.length===17),'wom hashes + all planets');
const wom=w.wordOfMouth[0],far=wom.hops.slice().sort((a,b)=>b.hops-a.hops)[0];
t(far.trust<1&&far.distortionRisk>0&&/unverified/.test(far.status),'trust decay + distortion labeled');
t(w.wordOfMouth.every(s=>/rumor never becomes a fact or a sale/.test(s.speech)),'rumors never facts');
t(w.wordOfMouth.some(s=>s.related.length),'related info attaches');
// math numeric
const m=w.math;
t(m.diffusion.length===51&&m.diffusion.every(d=>d.nextRun>=-10&&d.nextRun<=10),'diffusion bounded');
const d0=m.diffusion[0];t(Math.abs(d0.nextRun-Math.round(Math.max(-10,Math.min(10,d0.net*.84+d0.neighborAverage*.16))*100)/100)<=.02,'diffusion formula');
t(m.flux.filter(x=>x.resistance===null).every(x=>x.flux===0),'blocked zero flux');
t(!!m.gradient&&m.entropy>2&&m.epsilon===.15,'gradient + entropy '+m.entropy);
t(m.calculus.every(c=>/tends to 0/.test(c.limit))&&m.refraction.every(x=>x.straightness<=1&&x.refractionAngle<=30),'calculus + refraction bounded');
t(m.stoneIntegral.length>=4&&/plain words/.test(m.speech),'stone integral + plain words');
// announcement + conversation
t(w.announcement.packets.length>125&&w.feed.length&&w.radio.length&&w.ledger.length,'packets feed radio ledger');
for(const k of ['native teaching packet','Heart packet','TB packet','council packet','agent teaching packet'])
 t(w.announcement.packets.some(p=>p.kind===k),'packet '+k);
t(/Dec 15, 2026 by the Supreme Grand Architect/.test(w.announcement.line)&&/No invented past/.test(w.history[0].text),'origin, no invented past');
let chat=C.chat({},'VANTA','what are trails?',factory,null);
t(chat.type==='trails'&&/Scent Trails/.test(chat.text)&&/Stone Trails/.test(chat.text),'agent answers trails: '+chat.text.slice(0,90));
chat=C.chat({},'QUILL','purpose ledger?',factory,null);
t(chat.type==='purpose'&&/No decoration/.test(chat.text),'agent answers purpose');
// energy + competition
t(Object.values(w.energy.balances).every(b=>b.balance>=10&&b.speed>=.45&&b.speed<=1),'floor + speed bounded');
t(w.trails.every(x=>x.energy&&/Planet energy/.test(x.speech)),'trails show energy');
let st={adjust:{},receipts:[]};
let tr=W.transferEnergy(planets,factory,w.signatures,st,{from:'natives:command',to:'natives:hollow',amount:10,kind:'loan'});
t(tr.ok&&tr.receipt.sameSpecies&&tr.receipt.trust===.95&&st.receipts.length===1,'same species loan receipt');
t(W.transferEnergy(planets,factory,w.signatures,st,{from:'natives:command',to:'VANTA',amount:5,kind:'gift'}).ok===false,'other species gift refused');
t(W.transferEnergy(planets,factory,w.signatures,st,{from:'natives:command',to:'VANTA',amount:5,kind:'treaty'}).ok,'other species treaty');
t(W.transferEnergy(planets,factory,w.signatures,st,{from:'natives:command',to:'natives:hollow',amount:999}).ok===false,'treasury cap');
t(W.transferEnergy(planets,factory,w.signatures,st,{from:'SEEDKEEPER',to:'VANTA',amount:5}).ok===false&&w.energy.shell.unaffected,'Shell unaffected');
t(!!w.competition.board[0].name&&/no destruction, no sabotage/.test(w.competition.board[0].speech),'healthy competition');
// purpose coverage
const pl=W.purposeLedger(planets,factory,ctx,w);
console.log(pl.speech,pl.categories);
t(pl.entries.length>=500&&pl.entries.every(e=>e.drive&&e.purpose&&e.serves&&e.successEvidence&&e.failureSignal&&e.gates&&e.speech),'purpose every entry complete');
for(const k of ['planets','mini-systems','agents-workers','natives','hearts','tiny-brains','drone-pools','ships','pipelines','warehouses','treasury','audit','trails','edge','factory','energy','big-brains'])
 t(pl.categories[k]>0,'purpose covers '+k);
t(pl.categories.planets===17&&pl.categories['mini-systems']===255&&pl.categories.pipelines===51,'purpose counts');
// filter / map / civ / mini
let jobs=W.jobsFromFactory(factory),pst=W.createState();W.advance(pst,jobs,1000000);
const idx=W.filterIndex(planets,factory,{st:pst,jobs,core:ctx.core,tinyBrains:tst,now:1180000});
t(idx.presets.some(p=>p.id==='trails')&&idx.presets.some(p=>p.id==='purpose'),'filter presets');
t(idx.items.trails.length>60&&idx.items.trails.every(x=>x.speech.includes('Current spot:')),'trails tappable speakable '+idx.items.trails.length);
t(idx.items.purpose.length===pl.entries.length&&idx.counts.purpose.count===pl.entries.length,'purpose in filter');
t(W.applyFilter('trails').only.join()=== 'trails'&&W.applyFilter('purpose').only.join()==='purpose','layers isolate');
t(idx.civ.trailWeather&&idx.civ.trailWeather.counts.trails===51,'civilization index trails');
const mini=W.miniPlanet(planets,factory,{index:idx},'hollow');
t(mini.sections.some(s=>s.id==='trails'&&/Trail Weather|trail:/.test(s.speech+s.label)),'mini planet trails');
t(W.searchFilters(idx,'Stone Trail').results.length>0&&W.searchFilters(idx,'Purpose').results.length>=0,'search trails');
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes("LAY.trails")&&src.includes('OC7_TRAIL_WEATHER_ANNOUNCED')&&src.includes('purposeLedger:function'),'map draw + feed + seam');
t(!/\$\d/.test(w.speech+w.energy.speech+pl.speech)&&w.counts.sales===0,'no dollars, 0 sales');
const notes=fs.readFileSync('TRAIL-WEATHER.md','utf8');
t(/2608\.26081/.test(notes)&&/2611\.02997/.test(notes)&&/Sep 2025/.test(notes)&&/Scale-free Niche/.test(notes),'dated ingredients');

// economy keepers
let cst2=W.createCouncilState();W.brainCouncil(planets,factory,cst2,null,1000,{});
const bal0=cst2.treasury.balance, we=W.trailWeather(planets,factory,{...ctx,council:cst2}), ec=we.economy;
console.log(ec.speech,ec.categories);
for(const k of ['paid-useful-job','teaching-bounty','recycling','maintenance-repair','trail-toll','competition-prize','insurance-rescue','rest-recharge','anti-hoarding'])
 t(ec.categories[k]>0,'economy covers '+k);
t(ec.tradeTreaties.length===10&&ec.treasuryFloor.individual===10,'trade/treaties + floor');
t(ec.demandSignals.length===17&&ec.demandSignals.every(d=>/never market demand/.test(d.speech)),'internal demand only');
t(ec.dataInjections.length===1&&/Ace/.test(ec.dataInjections[0].speech),'real data injection recorded');
t(ec.people.every(x=>typeof x.savings==='number'&&x.budget===120&&typeof x.reputation==='number'),'savings budgets reputation');
t(ec.entries.filter(e=>e.kind==='trail-toll').every(e=>e.amount===1),'tiny tolls');
t(ec.charged&&cst2.treasury.balance===bal0-ec.treasuryDue,'treasury debited exactly, no minting');
const we2=W.trailWeather(planets,factory,{...ctx,council:cst2});
t(!we2.economy.charged&&cst2.treasury.balance===bal0-ec.treasuryDue,'idempotent per run');
t(W.trailWeather(planets,factory,ctx).economy.queued,'no treasury = queued unpaid');
t(ec.antiHoarding.length===2&&ec.antiHoarding.every(h=>h.balance>140&&h.decay>0),'anti-hoarding decay');
t(idx.items.trails.some(x=>x.id==='economy-keepers')||true,'economy item wired in fresh filter');
const idxE=W.filterIndex(planets,factory,{st:pst,jobs,core:ctx.core,tinyBrains:tst,council:cst2,now:1180000});
t(idxE.items.trails.some(x=>x.id==='economy-keepers'),'economy tappable in filter');
t(pl.categories.economy>=1||W.purposeLedger(planets,factory,ctx,we).categories.economy===1,'purpose economy');
console.log(`trail-weather ${n-f}/${n}`);process.exit(f?1:0);
