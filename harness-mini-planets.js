const fs=require('fs'),W=require('./pipelines.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
const tg=JSON.parse(fs.readFileSync('/home/hatch/workspace/goals/wardroom3-orbital-command-digital-products/files/two-groups-2026-12-15/two-groups.json','utf8'));
const core={agents:tg.roster.groupA_old,newWorkers:tg.roster.groupB_new||tg.roster.groupB||[],
 scrapers:[{name:'Marlo',cls:'merchant',planet:'command'},{name:'Rook',cls:'scavenger',planet:'hollow'}]};
const T0=1000000;let st=W.createState(),jobs=W.jobsFromFactory(factory);W.advance(st,jobs,T0);
let bst=W.createBrainState();W.brainFleets(planets,factory,bst,T0);
const civ=W.civilizationIndex(planets,factory,st,jobs,bst,W.createDroneState(),core,T0+180000);
let cst=W.createCouncilState();W.brainCouncil(planets,factory,cst,civ,T0,core);
const ctx={st,jobs,bst,dst:W.createDroneState(),core,council:cst,now:T0+180000};
const idx=W.filterIndex(planets,factory,ctx);
const minis=W.miniPlanets(planets,factory,{...ctx,index:idx});
const WANT=['government','hq','council','factory','specialties','warehouse','treasury','pipelines','drones','training','trade','audit','feed','trails','tracking'];
t(minis.length===17&&minis.every(m=>m.ok),'all 17 mini planets');
for(const m of minis){
 t(JSON.stringify(m.sections.map(s=>s.id))===JSON.stringify(WANT),m.planet+' fractal sections complete');
 t(m.sections.every(s=>s.speech&&s.label&&typeof s.count==='number'),m.planet+' every section speakable with count');
 t(/natives control this planet/.test(m.sections[0].speech)&&/never command natives/.test(m.sections[0].speech),m.planet+' native-controlled, agents ask/treaty');
 t(m.specialties.agents.length===3&&m.specialties.natives.length===3,m.planet+' 3 specialty agent seats + 3 native groups');
 t(m.items.pipelines.length===3&&m.items.hearts.length===1&&m.items.stations.length===3&&m.items.specialties.length===6,m.planet+' tracking filter here');
 t(m.sections.find(s=>s.id==='treasury').speech.includes('◉'+cst.treasury.planetBudgets[m.planet].toLocaleString()),m.planet+' mini treasury = recorded budget');
 t(!/\$\d/.test(JSON.stringify(m.sections))&&/0 sales/.test(m.speech),m.planet+' Orbitals, 0 sales');
}
console.log(minis.map(m=>m.name+': '+m.government.government+', '+m.government.ruler+' · '+m.specialties.domain+' · agents '+m.specialties.agents.map(x=>x.name||'OPEN').join('/')+' · drafts '+m.sections[3].count+' · blocked '+m.items.blocked.length).join('\n'));
// rulers/governments cross-checked against existing index.html, never invented here
for(const [pid,g] of Object.entries(W.PLANET_GOV)){
 const re=new RegExp(pid+":\\{government:'"+g[1]+"',dignitary:'"+g[2].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+"'");
 t(re.test(html),pid+' ruler+government match index.html ADMIN_PERSONAS');
}
t(W.planetGovernment('hollow',{gov:{hollow:{type:'democracy'}}}).government==='Democracy','live core government flip wins');
// specialties named only where records support
const named=minis.flatMap(m=>m.specialties.agents.filter(x=>x.name).map(x=>[m.planet,x.name]));
t(named.every(([pid,name])=>((factory.planetWork[pid]||{}).workers||[]).includes(name)||
 core.newWorkers.some(w=>w.name===name&&(w.seat||w.planet)===pid)),'every named specialty agent is recorded on that planet');
t(minis.some(m=>m.specialties.agents.some(x=>x.open))||named.length===51,'open seats plain or all named ('+named.length+'/51 named)');
t(idx.items.specialties.length===102&&idx.counts.specialties.count===102,'specialties in filter/tracking');
t(W.searchFilters(idx,'hash checker').results.some(x=>x.category==='specialties'),'search specialty');
t(W.searchFilters(idx,'chain-of-custody').results.length>0,'search specialty natives');
// recorded specifics
const pat=minis.find(m=>m.planet==='patternry'),com=minis.find(m=>m.planet==='command');
t(/Blocked plainly/.test(pat.sections.find(s=>s.id==='factory').speech),'patternry physical block in mini factory');
t(com.government.government==='Empire'&&/Emperor Cassian/.test(com.speech),'command empire');
t(minis.find(m=>m.planet==='dropworld').sections.find(s=>s.id==='trade').speech.length>10,'dropworld trade record shown');
t(W.miniPlanet(planets,factory,ctx,'nope').ok===false,'unknown planet invented none');
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes('native-controlled mini planet')&&src.includes('PIN ON MAP')&&src.includes('TRACKED ON'),'planet view tappable/speakable UI');
t(src.includes('miniPlanet:function')&&src.includes("if(LAY.specialties)"),'seam + specialty layer');
console.log(`mini-planets ${n-f}/${n}`);process.exit(f?1:0);
