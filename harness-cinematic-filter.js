const fs=require('fs'),P=require('./pipelines.js'),d=JSON.parse(fs.readFileSync('./factory/swarm_24_more.json'));
let n=0;function t(c,m){n++;if(!c)throw Error(m)}
t(P.universalFilter(d.filter.publicIndex,'system=cargo planet=assay').count>0,'cargo filter');
t(P.universalFilter(d.filter.publicIndex,'planet=dropworld').count===0,'sealed omitted');
t(!P.parseUniversalFilter('eval=1').ok,'safe parser');
t(P.cinematicActions(d).length>=10,'actions');
t(P.temperatureWord(36)==='Cold and exact'&&P.temperatureWord(82)==='Hot and creative','temperature');
const js=fs.readFileSync('./pipelines.js','utf8'),html=fs.readFileSync('./index.html','utf8');
t(js.includes('CINEMATIC DISPLAY FILTER')&&js.includes("OC7_CINEMATIC_FILTER"),'selectable saved');
t(js.includes('cinematicOn&&moreData'),'on only draw');
t(js.includes('Normal display, same interface'),'off normal');
t(js.includes('WHOLE SYSTEM TEMPERATURE')&&js.includes('ICEMAN'),'dial iceman');
t(!html.includes('CINEMATIC DISPLAY FILTER'),'index unchanged');
console.log('cinematic-filter '+n+'/'+n);
