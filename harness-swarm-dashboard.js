const fs=require('fs'),P=require('./pipelines.js'),d=JSON.parse(fs.readFileSync('./factory/master_orchestrator.json'));
let n=0;function t(c,m){n++;if(!c)throw Error(m)}
let g=P.dashboardGraph(d,{status:'active'});
t(g.nodes.length===10&&g.nodes.some(x=>x.opacity===.15),'spotlight dim not hide');
t(P.commandPalette('status:active agent:QUILL ship:assay crate:hearth').ok,'palette');
t(!P.commandPalette('eval(1)').ok,'safe palette');
t(P.AGENT_STATE_COLORS.error==='#e11d48','state colors');
t(g.ships.length===16&&g.checkpoints.length===7,'ships checkpoints');
const js=fs.readFileSync('./pipelines.js','utf8'),html=fs.readFileSync('./index.html','utf8');
t(js.includes('SLEEK SWARM DASHBOARD')&&js.includes('cinematic ON only'),'cinematic only');
t(js.includes('backdrop-filter:blur(10px)')&&js.includes('micro HUD'),'glass hud');
t(!html.includes('SLEEK SWARM DASHBOARD'),'index unchanged');
console.log('swarm-dashboard '+n+'/'+n);
