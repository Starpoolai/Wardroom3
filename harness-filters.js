const fs=require('fs'),W=require('./pipelines.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
const tg=JSON.parse(fs.readFileSync('/home/hatch/workspace/goals/wardroom3-orbital-command-digital-products/files/two-groups-2026-12-15/two-groups.json','utf8'));
const core={agents:tg.roster.groupA_old,newWorkers:tg.roster.groupB_new||tg.roster.groupB||[],
 scrapers:[{name:'Marlo',cls:'merchant',planet:'command'},{name:'Vessa',cls:'merchant',planet:'social'},
  {name:'Rook',cls:'scavenger',planet:'hollow'},{name:'Pip',cls:'scavenger',planet:'rnd'}]};
const T0=1000000;
let st=W.createState(),jobs=W.jobsFromFactory(factory);W.advance(st,jobs,T0);
let bst=W.createBrainState();W.brainFleets(planets,factory,bst,T0);
const civ0=W.civilizationIndex(planets,factory,st,jobs,bst,W.createDroneState(),core,T0+180000);
let cst=W.createCouncilState();W.brainCouncil(planets,factory,cst,civ0,T0,core);
const ctx={st,jobs,bst,dst:W.createDroneState(),core,council:cst,now:T0+180000};
const idx=W.filterIndex(planets,factory,ctx),c=idx.civ.counts;
console.log('FILTERS',idx.presets.map(p=>p.label+' '+p.count).join(' · '));
console.log('TRACKED items',Object.entries(idx.items).map(([k,v])=>k+' '+v.length).join(' · '));
// isolation: every preset, exactly one layer on
t(idx.presets.length===19,'19 presets');
for(const p of W.FILTER_PRESETS){
 const a=W.applyFilter(p.id),on=Object.keys(a.layers).filter(k=>a.layers[k]);
 if(p.id==='all')t(on.length===W.FILTER_LAYERS.length,'all = every layer');
 else t(on.length===1&&on[0]===p.layers[0],p.id+' isolates only '+p.layers[0]+' (got '+on+')');
 t(Object.keys(a.layers).length===W.FILTER_LAYERS.length,p.id+' decides every layer, none left on by accident');
}
t(W.applyFilter('nope').id==='all'&&/Nothing invented/.test(W.applyFilter('nope').speech),'unknown filter honest');
// counts match civilizationIndex
const K=idx.counts;
t(K.planets.count===c.planets&&K.drones.count===c.drones&&K.ships.count===c.ships&&K.brains.count===c.brainFleets,'counts planets/drones/ships/brains = civ');
t(K.pipelines.count===c.pipelines&&K.warehouses.count===c.warehouses&&K.blocked.count===c.pipelinesBlocked,'counts pipelines/warehouses/blocked = civ');
t(K.hearts.count===c.planetHearts&&K.stations.count===c.stations+c.docks+c.ports&&K.traveling.count===c.traveling,'counts hearts/stations/traveling = civ');
t(K.natives.count===17&&/29 recorded topics|recorded topics filed/.test(K.natives.unit)&&K.natives.unit.includes(c.nativesFiledTopics),'natives groups + filed topics');
t(idx.items.drones.reduce((a,x)=>a+(x.count||0),0)===c.drones,'drone pools sum exactly to census '+c.drones);
t(K.trade.count===cst.trades.length+cst.treaties.length,'trade count = council records');
t(K.shell.count===2&&K.all.count>250,'shell+treasury, all tracked '+K.all.count);
// everything tracked, current spot + basis + speech on every thing
const expect={planets:17,ships:c.ships,brains:4,natives:17,pipelines:51,warehouses:19+factory.warehouse.length,hearts:17,stations:51,
 blocked:c.pipelinesBlocked,traveling:c.traveling,trade:K.trade.count,shell:2};
for(const [k,v] of Object.entries(expect))t(idx.items[k].length===v,k+' items '+idx.items[k].length+'='+v);
for(const [k,list] of Object.entries(idx.items)){
 t(list.every(x=>x.spot&&x.at&&x.at.basis&&x.speech.includes('Current spot:')&&x.recorded),k+': every thing has current spot, basis, speech');
 t(new Set(list.map(x=>x.id)).size===list.length,k+': no duplicate tracked thing');
 t(list.every(x=>!/\$\d|buyer-ready: true|sales: [1-9]/.test(x.speech)),k+': no dollars or fake proof');
}
t(idx.items.drones.some(x=>x.at.kind==='unknown'&&/no spot is invented/.test(x.speech)),'unknown spot said plainly, not invented');
t(idx.items.ships.some(x=>x.at.kind==='route')&&idx.items.ships.every(x=>/recorded|queued|docked/.test(x.at.basis)),'ships on page-open routes');
t(idx.items.brains.every(x=>/separate fleet/.test(x.speech)),'brains separate fleets tracked');
t(idx.items.stations.filter(x=>/^station:/.test(x.id)).length===17&&idx.items.stations.filter(x=>/^port:/.test(x.id)).length===17,'stations+docks+spaceports');
// agents all over: old + new + factory, merged, never double counted
const names=new Set(idx.items.workers.map(x=>x.name));
const roster=new Set([...idx.civ.people.factory,...idx.civ.people.core,...idx.civ.people.newWorkers].map(x=>x.name));
t(K.workers.count===roster.size&&names.size===roster.size,'workers merged by name: '+names.size);
t(idx.civ.people.core.every(a=>names.has(a.name)),'all '+c.coreAgents+' old core agents tracked');
t(idx.civ.people.newWorkers.every(a=>names.has(a.name)),'all '+c.newWorkers+' new workers tracked');
t(idx.civ.people.factory.every(a=>names.has(a.name)),'all '+c.factoryAgents+' factory agents tracked');
t(idx.items.workers.every(x=>x.at.planet||x.at.kind==='route'),'every worker has a place in these records');
t(idx.items.workers.some(x=>/home seat/.test(x.at.basis))&&idx.items.workers.some(x=>/factory work assignment, not live GPS/.test(x.at.basis)),'home seat vs assignment said plainly');
t(new Set(idx.items.workers.map(x=>x.at.planet)).size>=12,'workers all over the map: '+new Set(idx.items.workers.map(x=>x.at.planet)).size+' planets');
console.log('WORKERS',idx.items.workers.slice(0,6).map(x=>x.name+' — '+x.spot+' ('+x.at.basis+')').join('\n'));
// live movement beats assignment
const core2={...core,flights:[{agent:{name:'NOVA-7'},from:'command',to:'assay',progress:.5}]};
const idx2=W.filterIndex(planets,factory,{...ctx,core:core2});
const nova=idx2.items.workers.find(x=>x.name==='NOVA-7');
t(nova.at.kind==='route'&&nova.at.progress===.5&&/live core flight/.test(nova.at.basis)&&/50% of the way/.test(nova.spot),'live core flight is the current spot: '+nova.spot);
t(idx2.counts.traveling.count===c.traveling+1,'traveling count moves with recorded flight');
// blocked + trade from recorded state
const blocked=W.planetPipelines(planets,factory).filter(x=>/blocked/.test(x.status)).map(x=>x.id);
t(JSON.stringify(idx.items.blocked.map(x=>x.id))===JSON.stringify(blocked),'blocked = recorded blocked pipelines exactly');
t(idx.items.blocked.some(x=>x.id==='patternry-goods')&&idx.items.blocked.every(x=>/blocked/.test(x.speech)),'physical block plain');
t(idx.items.trade.some(x=>x.accepted)&&idx.items.trade.some(x=>!x.accepted&&/REFUSED/.test(x.speech)),'trade accepts + refusals');
t(idx.items.trade.every(x=>/simulation Orbitals, never dollars/.test(x.speech)&&/No minting, no sale/.test(x.speech)),'trade Orbitals only');
t(/Orbitals/.test(idx.items.shell[1].speech)&&/zero sales|0 sales/.test(idx.items.shell[1].speech),'treasury honest');
// search planet + agent + anything + no match
let r=W.searchFilters(idx,'hollow');
t(r.results[0].id==='planet:hollow'&&r.results[0].spot,'search planet exact first: '+r.results[0].name+' — '+r.results[0].spot);
r=W.searchFilters(idx,'QUILL');
t(r.results[0].name==='QUILL'&&r.results[0].category==='workers','search old/factory agent: '+r.results[0].spot);
r=W.searchFilters(idx,'Sable Route');
t(r.results[0].name==='Sable Route'&&/New Group B/.test(r.results[0].speech),'search new worker');
r=W.searchFilters(idx,'Tova');
t(r.results.some(x=>x.category==='brains'),'search big brain');
r=W.searchFilters(idx,'warehouse');
t(r.results.some(x=>x.id==='warehouse'),'search warehouse');
r=W.searchFilters(idx,'zzqq-no-such-person');
t(r.results.length===0&&/Nothing invented/.test(r.speech),'no match honest');
t(W.searchFilters(idx,'').results.length===0,'empty search invents nothing');
// empty state
const empty=W.filterIndex(planets,{},{now:T0});
t(empty.counts.ships.count===0&&empty.counts.brains.count===0&&empty.counts.workers.count===0&&empty.counts.trade.count===0,'empty records invent no ships/brains/workers/trade');
t(empty.items.natives.every(x=>/nothing invented/.test(x.speech)),'empty shelves honest');
// UI wiring
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes("filterBtn.id='filterMap'")&&src.includes('SEE MAP')&&src.includes('CLEAR / RESET'),'filter button, see map, clear/reset');
t(src.includes('Search planet, agent')&&src.includes('Gold pin on the map')&&src.includes('drawTracked(g,scale,now)'),'search box + map highlight + tracked draw');
t(src.includes('!LAY.stations')&&src.includes('if(LAY.markers)')&&src.includes('if(LAY.blocked)')&&src.includes('if(LAY.trade)'),'stations/markers/blocked/trade truly gated');
t(src.includes("max-height:66%")&&src.includes('CIV_LAYERS.forEach'),'phone panel, old civ toggles kept');
t(src.includes('setFilter:function')&&src.includes('search:function'),'OC7.web filter seam');
console.log(`filters ${n-f}/${n}`);process.exit(f?1:0);
