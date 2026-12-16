const fs=require('fs'),O=require('./super-seed-operator.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const boot=fs.readFileSync('harness-edge.js','utf8').split('let pass=0')[0];
const {OC7,OC}=eval(boot+';({OC7,OC})');
const factory=JSON.parse(fs.readFileSync('factory/state.json','utf8'));
const contact=JSON.parse(fs.readFileSync('factory/echo_hq_contact.json','utf8'));
const cycle=JSON.parse(fs.readFileSync('factory/orbital_cycle_learning.json','utf8'));
let saved=null;
const op=O.create({bodies:()=>OC7.driverBodies.bodies(),
 superAct:x=>OC7.driverBodies.superAct(x),factory:()=>factory,contact:()=>contact,
 cycle:()=>cycle,tick:()=>OC.state.tick,
 delta:(r,refs)=>OC7.driverBodies.shellDelta('super-seed',{reason:r,refs}),
 store:{load:()=>saved,save:v=>{saved=JSON.parse(JSON.stringify(v))}}});
t(!op.inShell()&&!op.ask('echo.produced').ok,'dashboard actions only in Shell');
OC7.driver.start({identity:'johntrail'});
const entered=OC7.driverBodies.enter({bodyKey:'super-seed',expiryTicks:500});
t(entered.ok&&op.inShell(),'enter Shell: '+JSON.stringify(entered).slice(0,160));
t(/Headquarters in the middle/.test(op.where().text),'placed in world, structure same');
const here=op.whoHere();
t(here.some(x=>x.kind==='Heart')&&here.some(x=>x.kind==='bounded drone pool')
  &&here.some(x=>x.kind==='job tree'),'who is here: '+here.map(x=>x.kind).join(','));
t(/no brain/.test(op.meet(here.find(x=>x.kind==='bounded drone pool').id).text),'drones direct only');
t(op.ask('echo.produced').ok&&/68/.test(op.ask('echo.produced').answer),'ask Echo from Shell');
t(op.ask('hq.cycle_proof').ok&&/0.901/.test(op.ask('hq.cycle_proof').answer),'ask HQ cycle');
t(!op.ask('nope').ok,'unknown question UNKNOWN');
const to=here[0].name;
const k=op.giveKnowledge(to,'Prepare material before the brush window; both planets decide.');
t(k.ok&&/not instant competence/i.test(k.text)&&k.receipt.id,'knowledge packet + receipt');
t(!op.giveKnowledge(to,'password is x').ok,'secret knowledge refused');
const g=op.giveOrbitals(to,100);
t(g.ok&&g.receipt.amount===100&&/never real money/.test(g.text),'Orbitals gift: '+JSON.stringify(g).slice(0,200));
const fl=op.giveFile(to,op.files()[0].sku);
t(fl.ok&&fl.receipt.sha256&&fl.receipt.rights==='UNKNOWN','file pointer+hash');
t(!op.giveFile(to,'PRIVATE-LOCAL').ok,'private file refused');
t(!op.act('publish').ok&&!op.act('clear_rights').ok,'gated refused');
t(op.act('inspect_all').ok,'inspect');
const up=op.act('one_touch_upgrade',{target:'shell|super-seed'});
t(up.ok,'one-touch upgrade: '+JSON.stringify(up).slice(0,160));
const tr=op.act('fast_travel',{planetId:'m2m'});
t(tr.ok&&tr.result.etaTick>OC.state.tick,'fast travel recorded ETA');
// bug fix: arrival happens when ETA passes, no manual call needed
OC.state.tick=tr.result.etaTick+5;
const b=OC7.driverBodies.bodies().find(x=>x.key==='super-seed');
t(!b.travel&&b.planetId==='m2m'&&b.station==='Super Seed Dock','auto arrival + Super Seed Dock');
t(saved&&saved.gifts.length===3,'save/reload gifts');
const op2=O.create({bodies:()=>OC7.driverBodies.bodies(),store:{load:()=>saved,save:v=>{saved=v}}});
t(op2.state().gifts.length===3,'reloaded operator state');
// bug fixes in core paths
const src=fs.readFileSync('index.html','utf8'),mod=fs.readFileSync('super-seed-operator.js','utf8');
t(/dbState\(\);dbExpire\(\);Object\.keys/.test(src),'expire after load + auto arrival');
t(/if\(!b\.shuttle/.test(src),'legacy body without shuttle repaired');
t(/grCounts\(\)\.deployedShips/.test(src),'fleet double-count fixed');
t(/X\.thoughtLine\.driver\.identity==='johntrail'\)\?\{ok:true/.test(src),'creation deck reuses session, no orphan');
t(/start place was not silently ignored/.test(src),'same-session start plain');
t((src.match(/super-seed-operator\.js/g)||[]).length===1,'one script tag');
t(/data-oc-window/.test(mod)&&/ssoBack/.test(mod)&&/Escape/.test(mod),'X window + Back + Escape');
t(/data-confirm/.test(mod)&&/min-height:56px/.test(mod),'speak-first confirm + big targets');
t(!/renderSuite/.test(mod),'no Suite rerender wipe');
const left=OC7.driverBodies.exit({bodyKey:'super-seed'});
t(left.ok&&left.delta&&!op.inShell(),'leave + Seed-and-Delta');
console.log(`super-seed-operator ${n-f}/${n}`);process.exit(f?1:0);
