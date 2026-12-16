const fs=require('fs'),W=require('./pipelines.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
// founding records verified in code, not assumed
t(/soldiers:6000/.test(html),'6000 mass soldiers in code');
t(/droneGuards:12/.test(html),'12 guards/station');
t((html.match(/name:'\w+ Pilot Station'|name:'New Worlds Pilot Station'/g)||[]).length>=4,'4 pilot stations');
t(/massSoldiers:6000\+/.test(html),'mass = 6000 + generated');
const jobs=W.jobsFromFactory(factory),c=W.droneCensus(jobs);
t(c.cargoShips===factory.warehouse.length&&c.dataShips===Object.keys(factory.locals).length,'recorded ships');
t(c.pipelineEscorts===c.cargoShips*2+c.dataShips,'escorts cargo2 data1 = '+c.pipelineEscorts);
t(c.stationGuards===48&&c.massSoldiers===6000&&c.generatedStaffDrones===0&&c.shellEscorts===0,'fresh core');
t(c.droneStations===2040&&c.perPlanet>=100,'120x17 stations');
t(c.total===6000+48+2040+1020+c.pipelineEscorts,'total '+c.total);
t(W.droneCensus([]).total===9108,'empty factory invents no escorts');
const live=W.droneCensus(jobs,{massSoldiers:7000,stationGuards:48,workerDrones:2,droneSoldiers:3,shellEscorts:3});
t(live.total===7000+48+2040+1020+5+3+c.pipelineEscorts,'live state updates, no double count');
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes("droneBtn.id='droneCount'")&&src.includes('droneBtn.onclick'),'visible tappable button');
t(src.includes('OC7.creation.counts')&&src.includes('OC7.bank.fleet')&&src.includes('driverBodies.bodies'),'reads recorded state');

const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
const ds=W.droneStations(planets);
t(ds.length===17&&ds.every(d=>d.drones>=100&&d.lore&&/never destroy/i.test(d.lore)),'stations every planet+lore');
let dst=W.createDroneState();
['carry','scan','repair','escort','relay','build help','traffic','rescue'].forEach((k,i)=>{
 const r=W.taskDrones(dst,planets,{planet:planets[i].id,agent:'ATLAS',task:k,count:10,purpose:k+' recorded job'});
 t(r.ok,'task '+k)});
t(!W.taskDrones(dst,planets,{planet:'command',agent:'ATLAS',task:'destroy',count:5}).ok,'destruction refused');
t(!W.taskDrones(dst,planets,{planet:'command',agent:'ATLAS',task:'carry',count:5,purpose:'attack ship'}).ok,'hidden attack refused');
t(!W.taskDrones(dst,planets,{planet:'command',agent:'ATLAS',task:'carry',count:999}).ok||W.dronesBusy(dst,'command')<=120,'capacity');
t(!W.taskDrones(dst,planets,{planet:'command',task:'carry',count:1}).ok,'named agent required');
const first=dst.tasks[0];t(W.finishDroneTask(dst,first.id,'delivered, checker proof owed').ok,'return recorded');
t(src.includes('DRONE_CFG.drawDots')&&src.includes('OC7_DRONE_STATIONS'),'phone cluster+persist');

t(c.nativeDrones===1020&&c.nativePerPlanet===60,'native drones own pool');
const hearts=W.planetHearts(planets,factory);
t(hearts.length===17&&hearts.every(h=>/tiny deterministic/.test(h.brain)&&h.taskDrones===120&&h.nativeDrones===60),'17 hearts');
t(/Planet Heart < Granite.*Tova.*Meridian/.test(hearts[0].hierarchy),'smaller than big brains');
const plans=planets.map(p=>W.heartPlan(planets,factory,p.id,dst));
t(plans.every(x=>x.ok&&x.priority&&x.pipelines.length===3&&x.feed),'heart plans coordinate');
t(plans.some(x=>x.priority==='natives_need_data'),'empty data honest');
t(/native drones/.test(W.askHeart(planets,factory,'command','how many drones?',dst).answer),'heart chat drones');
t(W.askHeart(planets,factory,'rnd','who are you?',dst).answer.includes('Heart'),'heart chat who');
t(W.heartFeed(planets,factory,dst).length===17,'heart feed');
console.log(JSON.stringify({hearts:hearts.length,priorities:[...new Set(plans.map(x=>x.priority))],census:c,tasks:dst.tasks.length,refusals:dst.refusals.length},null,1));console.log(`drones ${n-f}/${n}`);process.exit(f?1:0);
