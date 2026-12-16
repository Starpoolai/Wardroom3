const fs=require('fs'),W=require('./pipelines.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
t(W.BRAINS.length===4,'4 big brains');
t(W.brainFleets(planets,{},W.createBrainState(),0).length===0,'empty invents no fleet');
let st=W.createBrainState();const T0=1000000;
let org=W.brainFleets(planets,factory,st,T0);
t(org.length===4&&org.every(x=>x.brains.length===1&&x.separateFleet),'each separate fleet, never together');
t(new Set(org.map(x=>x.brain)).size===4,'4 distinct brains');
t(org.every(x=>x.escortShips>=6&&x.droneGuards>=36&&x.flagship===1),'whole fleet + drone guards');
t(org.filter(x=>x.home==='command').reduce((a,x)=>a+x.droneGuards,0)<=120,'command drone pool respected');
t(org.every(x=>x.coordinators.transport&&x.coordinators.guards&&x.reason),'named coordinators + recorded job');
t(/rehearsal queue/.test(org[0].reason)||org[0].phase==='organizing','meridian job');
let fly=W.brainFleets(planets,factory,st,T0+180000);
console.log(fly.map(x=>[x.name,x.phase,x.from,x.to,Math.round(x.progress*100)+'%','+'+x.escortShips,x.droneGuards+' drones'].join(' ')).join('\n'));
t(fly.some(x=>x.phase==='flying'),'fleets flying');
t(st.chatter.length>=10&&st.chatter.some(c=>/SEAL-1/.test(c.who))&&st.chatter.some(c=>/never destroy/.test(c.line)),'organizing chatter');
t(st.history.length>=4&&st.history.every(h=>h.lore&&/separate fleet/.test(h.record)),'history/lore recorded');
// tours: every planet, separate
for(const id of ['tova','granite']){
 const tour=W.brainTour(planets,factory,id);
 t(tour.length===17&&new Set(tour.map(s=>s.planet)).size===17,id+' tours every planet');
 t(tour.every(s=>s.recommendation&&s.upgrade&&s.pipelineShift.move&&s.checker.by==='SEAL-1'&&s.evidence),id+' rec+upgrade+shift+checker every stop');
 t(tour.some(s=>/HOLD physical/.test(s.checker.verdict)),id+' physical held');
 t(tour.every(s=>/no spend/.test(s.checker.gates)),id+' gates');
}
t(W.brainTour(planets,factory,'tova')[1].planet!==W.brainTour(planets,factory,'granite')[1].planet,'tour orders separate');
// simulate whole tour: never same destination together at samples, shifts applied
let together=0,samples=0;
for(let m=0;m<=90;m++){const fl=W.brainFleets(planets,factory,st,T0+m*60000);
 const tv=fl.find(x=>x.brain==='tova'),gr=fl.find(x=>x.brain==='granite');samples++;
 if(tv&&gr&&tv.to===gr.to&&/visiting/.test(tv.phase)&&/visiting/.test(gr.phase))together++;}
t(together===0,'touring brains never visiting same planet together ('+samples+' samples)');
console.log('shifts applied',Object.keys(st.pipelineShifts).length,'history',st.history.length,'chatter',st.chatter.length);
t(Object.keys(st.pipelineShifts).length>=10,'pipeline shifts recorded on visits');
t(Object.values(st.pipelineShifts).every(s=>s.checker&&s.shift.move),'shifts checker-gated');
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes("brainBtn.id='brainFleets'")&&src.includes('CINEMATIC BIG-BRAIN'),'visible cinematic button+map');
t(src.includes('drawDroneDots')&&src.includes('OC7_BRAIN_FLEETS')&&src.includes('hits.push({x:x,y:y,r:42'),'phone caps persist tappable');
t(!/buyerReady:true|sales:[1-9]/.test(src.split('BIG-BRAIN')[1]||''),'no fake proof/sales');

// civilization index
const tg=JSON.parse(fs.readFileSync('/home/hatch/workspace/goals/wardroom3-orbital-command-digital-products/files/two-groups-2026-12-15/two-groups.json','utf8'));
const core={agents:tg.roster.groupA_old,newWorkers:tg.roster.groupB_new||tg.roster.groupB||[]};
let cst=W.createState(),cjobs=W.jobsFromFactory(factory);W.advance(cst,cjobs,T0);W.advance(cst,cjobs,T0+180000);
let cbst=W.createBrainState();W.brainFleets(planets,factory,cbst,T0);
const civ=W.civilizationIndex(planets,factory,cst,cjobs,cbst,W.createDroneState(),core,T0+180000);
console.log('CIV',JSON.stringify(civ.counts));
t(civ.counts.planets===17&&civ.counts.pipelines===51&&civ.counts.lanes===149,'civ map counts');
t(civ.counts.drones===W.droneCensus(cjobs,core,planets).total&&civ.droneLocations.length===18,'drone locations spread + reserve');
t(civ.droneLocations.slice(0,17).every(d=>d.taskDrones===120&&d.nativeDrones===60&&d.free>=0),'drones every planet, guards subset');
t(civ.counts.newWorkers===19,'19 new workers '+civ.counts.newWorkers);
t(civ.counts.coreAgents===35,'35 old agents');
t(civ.warehouses.length===19&&civ.warehouses[0].drafts===factory.warehouse.length,'warehouse locations');
t(civ.counts.traveling>4&&civ.travel.some(x=>x.brain),'travel recorded');
t(civ.layers.length===7&&Object.keys(civ.legend).length>=10,'layers legend');
t(src.includes("civBtn.id='civIndex'")&&src.includes('CIV_LAYERS.forEach'),'phone index panel toggles');
t(civ.counts.sales===0&&civ.counts.buyerReady===0,'honest zero');
console.log(`brain-fleets ${n-f}/${n}`);process.exit(f?1:0);
