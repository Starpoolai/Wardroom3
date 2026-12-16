const fs=require('fs'),W=require('./pipelines.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const html=fs.readFileSync('index.html','utf8'),factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const planets=[...html.matchAll(/\{id:'(\w+)',name:'([^']+)',color:/g)].slice(0,17).map(m=>({id:m[1],name:m[2]}));
const T0=1000000;
let cst=W.createState(),jobs=W.jobsFromFactory(factory);W.advance(cst,jobs,T0);
let bst=W.createBrainState();W.brainFleets(planets,factory,bst,T0);
const civ=W.civilizationIndex(planets,factory,cst,jobs,bst,W.createDroneState(),{},T0+180000);
let st=W.createCouncilState();
const r=W.brainCouncil(planets,factory,st,civ,T0);
console.log(r.messages.map(m=>m.who+': '+m.line).join('\n'));
console.log('TREASURY',JSON.stringify(W.treasuryView(r.treasury)));
t(r.knowledge.length===4&&new Set(r.knowledge.map(k=>k.indexDigest)).size===1,'all brains same index digest');
t(r.knowledge.every(k=>k.knows.counts.drones===civ.counts.drones&&k.knows.sales===0&&k.uses),'brains know+use index');
t(r.messages.length>=7&&r.messages.every(m=>m.private&&m.ownerVisible),'private channel owner visible');
t(st.deadlocks.length===1&&/Meridian/.test(st.deadlocks[0].thirdBrain),'third brain breaks deadlock '+st.deadlocks[0].thirdBrain);
t(/evidence\*3/.test(st.deadlocks[0].formula)&&st.deadlocks[0].scores.length===2&&/closed/.test(st.deadlocks[0].loop),'recorded formula loop closed');
t(/Native Data/.test(st.deadlocks[0].decision)&&st.deadlocks[0].checker.by==='SEAL-1','decision gated');
t(W.resolveDeadlock(st,{brains:['tova','ember'],rounds:2,evidenceDelta:0,incompatible:true,options:[{move:'x'}]},T0).deadlock===false,'2 rounds not deadlock');
const bad=W.resolveDeadlock(W.createCouncilState(),{brains:['tova','ember'],rounds:3,evidenceDelta:0,incompatible:true,issue:'x',options:[{move:'sell it now',evidence:9,gates:9,reversibility:9}]},T0);
t(/HOLD|REJECT/.test(bad.record.decision+bad.record.checker.verdict),'unsafe winner held');
t(st.atlasOrders.length===1&&st.atlasOrders[0].from.includes('ATLAS'),'ATLAS bounded order');
t(W.atlasOrder(st,{brain:'tova',order:'report'},T0+1000).refused,'cooldown: sometimes not constantly');
t(W.atlasOrder(st,{brain:'ember',order:'sell'},T0).refused,'ATLAS cannot sell');
t(W.atlasOrder(st,{brain:'super-seed',order:'report'},T0).refused,'ATLAS never commands Shell');
t(W.atlasOrder(st,{brain:'ember',order:'audit_visit',planet:'hollow'},T0).ok,'ATLAS audit order');
// shell
const sh=W.architectShell();
t(sh.id==='super-seed'&&/unlimited/.test(sh.orbitals)&&sh.unaffectedBy.length>=5,'shell unlimited unaffected');
for(const e of ['Iceman freeze','deadlock','economy','loop'])t(W.shellEffect(e).unaffected&&!W.shellEffect(e).applied,'shell unaffected '+e);
t(/never fakes/.test(sh.limit),'shell honest limit');
// treasury runway
const v=W.treasuryView(r.treasury);
t(v.runwayDays>=10&&v.runwayDays<=20,'10-20 days runway: '+v.runwayDays);
t(v.dailyBurn===v.opsPerRun*24&&/Daily burn/.test(v.speech)&&/never dollars/.test(v.speech),'daily burn shown');
t(Object.keys(r.treasury.planetBudgets).length===17&&Object.keys(r.treasury.fleetBudgets).length===4,'budgets');
t(r.treasury.sales===0&&r.treasury.transactions.every(x=>!/sale income(?! claimed)/.test(x.why)||/no sale|not/.test(x.why)),'no fake sales');
// idempotent per run
const bal=r.treasury.balance,msgs=st.messages.length;
W.brainCouncil(planets,factory,st,civ,T0+5000);
t(st.treasury.balance===bal&&st.messages.length===msgs,'idempotent same run');
// injections
t(W.injectResources(st,{by:'ATLAS',orbitals:500000},T0).refused,'brains/ATLAS never mint');
const inj=W.injectResources(st,{by:'Ace',orbitals:200000,what:'simulation Orbitals + recorded data packet',why:'extend runway'},T0+6000);
t(inj.ok&&inj.injection.by==='Ace'&&inj.view.runwayDays>v.runwayDays,'Ace injection recorded extends runway');
const inj2=W.injectResources(st,{by:'owner',kind:'data',what:'real recorded planet data files'},T0+7000);
t(inj2.ok&&inj2.injection.orbitals===0,'owner resource injection recorded');
t(st.treasury.transactions.filter(x=>/injection/.test(x.kind)).length===2,'injections in ledger');
// low warning, no silent minting
let low=W.createCouncilState();W.ensureTreasury(low,planets,factory,T0);
low.treasury.balance=low.treasury.dailyBurn*2;const f2={...factory,runs:factory.runs+1};
W.ensureTreasury(low,planets,f2,T0+3600000);
t(W.treasuryView(low.treasury).low&&low.feed.some(l=>/LOW TREASURY/.test(l)),'low warning');
t(!low.treasury.transactions.some(x=>x.kind==='architect_topup'),'no silent auto-minting');
// empty
t(W.brainCouncil(planets,{},W.createCouncilState(),null,T0).messages.length===0,'empty invents no talk');
// UI
const src=fs.readFileSync('pipelines.js','utf8');
t(src.includes("councilBtn.id='brainCouncil'")&&src.includes('ARCHITECT SHELL')&&src.includes('TREASURY '),'map UI markers');
t(src.includes('OC7_BRAIN_COUNCIL')&&src.includes('root.OC.feed'),'persist + feed');
t(st.lore.length>=1&&st.feed.length>=3,'lore feed');

// trade/treaties (live-core scraper shapes from index.html seed: 2 merchants, 2 scavengers)
let tst=W.createCouncilState();
const core={scrapers:[{name:'Marlo',cls:'merchant',planet:'command'},{name:'Vessa',cls:'merchant',planet:'social'},{name:'Rook',cls:'scavenger',planet:'hollow'},{name:'Pip',cls:'scavenger',planet:'rnd'}]};
const before=null;
const tr=W.brainCouncil(planets,factory,tst,civ,T0,core);
console.log('ECONOMY',JSON.stringify(tst.economy));
console.log(tst.treaties.concat(tst.trades).map(o=>o.from+' -> '+o.to+' '+(o.accepted?'ACCEPTED':'REFUSED '+o.reason)).join('\n'));
t(tst.treaties.length>=6&&tst.treaties.some(o=>o.accepted)&&tst.treaties.some(o=>!o.accepted),'brain-Heart treaties accept+refuse');
t(tst.treaties.some(o=>/Dropworld sealed/.test(o.reason||'')),'dropworld sealed refusal');
t(tst.trades.some(o=>/Heart/.test(o.from)&&o.accepted),'planet to planet recorded topics');
t(tst.trades.filter(o=>/merchant/.test(o.to)).every(o=>o.accepted),'merchants accepted');
t(tst.trades.filter(o=>/scavenger/.test(o.to)).every(o=>!o.accepted&&/analysis first/.test(o.reason)),'scavenger uninspected refused');
t(tst.economy.tradeOrbitals<=tst.economy.cap&&tst.economy.sales===0,'trade capped, no sales');
t(tst.economyLearning.lessons.length>=3&&Object.keys(tst.economyLearning.trust).length>=6,'learning trust+lessons');
t(tst.treaties.concat(tst.trades).every(o=>o.checker&&/never dollars/.test(o.currency)),'gated orbitals');
const bal2=tst.treasury.balance;W.economyTrade(planets,factory,tst,core,T0+1000);
t(tst.treasury.balance===bal2,'trade idempotent, no minting');
console.log(`council ${n-f}/${n}`);process.exit(f?1:0);
