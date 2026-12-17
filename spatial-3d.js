/* OC 3D universe screen Dec 16 2026. Phone-light canvas, no library.
HQ middle, fixed tilted circles, height and depth. Speak-first big buttons,
X/Back always, existing interface still reachable. Not phone-verified. */
(function(){'use strict';
var P=[{"id": "command", "name": "Command HQ", "hex": "#00e5ff", "r": 0.0, "a": 0, "w": 0.0, "i": 0, "o": 0}, {"id": "social", "name": "Social Media Hub", "hex": "#ff4fd8", "r": 90.0, "a": 0.4, "w": 0.027, "i": 12, "o": 47}, {"id": "ebook", "name": "E-Book Nexus", "hex": "#4f8dff", "r": 140.0, "a": 2.1, "w": 0.0204, "i": 19, "o": 94}, {"id": "rnd", "name": "R&D Laboratory", "hex": "#ffb020", "r": 190.0, "a": 4.0, "w": 0.0162, "i": 9, "o": 141}, {"id": "pleasure", "name": "Pleasure Planet", "hex": "#9c27b0", "r": 235.0, "a": 3.0, "w": 0.0138, "i": 16, "o": 188}, {"id": "influencer", "name": "AI Influencer World", "hex": "#b44fff", "r": 280.0, "a": 5.3, "w": 0.0126, "i": 6, "o": 235}, {"id": "market", "name": "Consumer Market", "hex": "#22e58c", "r": 325.0, "a": 1.2, "w": 0.009600000000000001, "i": 13, "o": 282}, {"id": "m2m", "name": "M2M Exchange", "hex": "#ff5533", "r": 370.0, "a": 3.4, "w": 0.0072, "i": 20, "o": 329}, {"id": "veil", "name": "The Veil", "hex": "#7a5cff", "r": 420.0, "a": 1.8, "w": 0.0054, "i": 10, "o": 16}, {"id": "farreach", "name": "Far Reach", "hex": "#00c8b0", "r": 460.0, "a": 4.6, "w": 0.0042, "i": 17, "o": 63}, {"id": "hollow", "name": "The Hollow", "hex": "#ff5c8a", "r": 500.0, "a": 2.9, "w": 0.003, "i": 7, "o": 110}, {"id": "assay", "name": "The Assay", "hex": "#ffd700", "r": 540.0, "a": 1.0, "w": 0.0024000000000000002, "i": 14, "o": 157}, {"id": "proving", "name": "The Proving Ground", "hex": "#ff8c42", "r": 580.0, "a": 3.5, "w": 0.0021, "i": 21, "o": 204}, {"id": "almanac", "name": "The Almanac", "hex": "#b0ff70", "r": 620.0, "a": 5.0, "w": 0.0018, "i": 11, "o": 251}, {"id": "patternry", "name": "The Patternry", "hex": "#ffcf5c", "r": 660.0, "a": 1.35, "w": 0.00162, "i": 18, "o": 298}, {"id": "printforge", "name": "The Print Forge", "hex": "#5cc8ff", "r": 688.0, "a": 1.55, "w": 0.00156, "i": 8, "o": 345}],yaw=.6,tilt=1.0,tick=4605,armed=null,panel=null,follow=null,meteorMode=null,meteorPick=null;
function pos(p,t){if(!p.r)return[0,0,0];var u=p.a+p.w*t,O=p.o*Math.PI/180,i=p.i*Math.PI/180;
 return[p.r*(Math.cos(O)*Math.cos(u)-Math.sin(O)*Math.sin(u)*Math.cos(i)),
 p.r*(Math.sin(O)*Math.cos(u)+Math.cos(O)*Math.sin(u)*Math.cos(i)),p.r*Math.sin(u)*Math.sin(i)]}
function speak(s){try{var u=new SpeechSynthesisUtterance(s);speechSynthesis.cancel();speechSynthesis.speak(u)}catch(e){} var el=document.getElementById('oc3d-say');if(el)el.textContent=s}
function draw(){var c=document.getElementById('oc3d-c');if(!c)return;var x=c.getContext('2d'),W=c.width,H=c.height;
 x.fillStyle='#050914';x.fillRect(0,0,W,H);var items=[];
 function proj(v){if(follow){var f0=pos(follow,tick);v=[v[0]-f0[0],v[1]-f0[1],v[2]-f0[2]]}var X=v[0]*Math.cos(yaw)-v[1]*Math.sin(yaw),Y=v[0]*Math.sin(yaw)+v[1]*Math.cos(yaw);
  var U=Y*Math.cos(tilt)+v[2]*Math.sin(tilt),D=Y*Math.sin(tilt)-v[2]*Math.cos(tilt),s=(Math.min(W,H)/1500)*(1600/(1600+D));
  return[W/2+X*s,H/2-U*s,D,s]}
 P.forEach(function(p){if(p.r){for(var k=0;k<48;k++){var a=pos(p,k*80),b=pos(p,(k+1)*80);items.push({d:proj(a)[2],f:function(){var A=proj(a),B=proj(b);x.strokeStyle=p.hex+'55';x.beginPath();x.moveTo(A[0],A[1]);x.lineTo(B[0],B[1]);x.stroke()}})}}
  var v=pos(p,tick);items.push({d:proj(v)[2]-1,f:function(){var A=proj(v);x.fillStyle=p.hex;x.beginPath();x.arc(A[0],A[1],Math.max(5,14*A[3]),0,7);x.fill();x.fillStyle='#fff';x.font='13px sans-serif';x.fillText(p.name,A[0]+8,A[1])}})});
 items.sort(function(a,b){return b.d-a.d}).forEach(function(i){i.f()})}
function btn(label,fn){var b=document.createElement('button');b.textContent=label;
 b.style.cssText='min-height:56px;margin:4px;padding:10px 14px;font-size:18px;border-radius:12px';
 b.onclick=function(){if(armed!==label){armed=label;speak(label+'. Tap again to do it.');return}armed=null;fn()};return b}
function meteorRecord(targets){var payload=(document.getElementById('oc3d-payload')||{}).value||'labelled operator payload not set';
 if(/password|secret|api[ _-]?key|@\w+\.(com|net|org)/i.test(payload)){speak('Refused. No secrets or private data in a meteor payload.');return}
 if(targets.some(function(p){return p.id==='command'||p.id==='dropworld'})){speak('Refused. Headquarters is the middle, not a planet. Dropworld stays sealed.');return}
 var rec={kind:meteorMode,targets:targets.map(function(p){return p.id}),payload:payload.slice(0,500),
  costOrbitals:meteorMode==='SHOWER'?120:40,currentCrisis:true,history:true,lore:true,
  affected:['satellites','space stations','docks','cargo ships','drone pools','moons/programs','agents in transit'],
  gates:'Echo/VERA review, rights UNKNOWN, truth and cargo never destroyed',tick:tick};
 try{var k='OC3D_METEOR_CRISIS',a=JSON.parse(localStorage.getItem(k)||'[]');a.push(rec);localStorage.setItem(k,JSON.stringify(a))}catch(e){}
 speak(meteorMode+' recorded as history, lore and current crisis on '+targets.map(function(p){return p.name}).join(', ')+'. Little damage, repair needed. Data bank stays on the planet. Cost '+rec.costOrbitals+' Orbitals.');
 meteorMode=null;meteorPick=null}
function open(){if(panel){panel.style.display='block';draw();return}
 panel=document.createElement('div');panel.id='oc3d';
 panel.style.cssText='position:fixed;inset:0;z-index:99999;background:#050914;color:#fff;overflow:auto;padding:10px';
 panel.innerHTML='<h2>3D Universe. Headquarters in the middle.</h2><div id="oc3d-say" style="font-size:19px"></div><canvas id="oc3d-c" width="900" height="650" style="width:100%;touch-action:none"></canvas><label>Meteor payload, information only, no secrets <input id="oc3d-payload" style="font-size:18px;width:90%"></label><div id="oc3d-b"></div>';
 document.body.appendChild(panel);var b=panel.querySelector('#oc3d-b');
 [['Top view',function(){tilt=0;draw();speak('Top view')}],
  ['Side view',function(){tilt=1.5;draw();speak('Side view. Height shows.')}],
  ['Tilted view',function(){tilt=1;yaw+=.7;draw();speak('Tilted view')}],
  ['Inside Headquarters',function(){tilt=1.2;yaw=0;draw();speak('Inside Headquarters, the middle.')}],
  ['Move time',function(){tick+=300;draw();speak('Time moved. Planets orbit in 3D.')}],
  ['Follow planet',function(){var i=follow?P.indexOf(follow):0;follow=P[(i+1)%P.length];draw();speak('Following '+follow.name)}],
  ['Meteor STRIKE',function(){meteorMode='STRIKE';speak('Strike picked. Now pick RANDOM or PICK PLANET.')}],
  ['Meteor SHOWER',function(){meteorMode='SHOWER';speak('Shower picked. It affects things around the planet. Now pick RANDOM or PICK PLANET.')}],
  ['RANDOM',function(){if(!meteorMode){speak('Pick SHOWER or STRIKE first.');return}var seed=20261216+tick,pool=P.slice(1),t=pool[seed%pool.length];meteorRecord(meteorMode==='SHOWER'?[t,pool[(seed+5)%pool.length],pool[(seed+10)%pool.length]]:[t])}],
  ['PICK PLANET',function(){if(!meteorMode){speak('Pick SHOWER or STRIKE first.');return}meteorPick=true;speak('Tap the planet to strike that one.')}],
  ['Back',function(){panel.style.display='none'}],['X close',function(){panel.style.display='none'}]
 ].forEach(function(v){b.appendChild(btn(v[0],v[1]))});
 P.forEach(function(p){b.appendChild(btn(p.name,function(){if(meteorMode&&meteorPick){meteorRecord([p]);return}var v=pos(p,tick);
   var close=P.filter(function(q){return q!==p}).sort(function(a,c){function d(q){var w=pos(q,tick);return Math.hypot(v[0]-w[0],v[1]-w[1],v[2]-w[2])}return d(a)-d(c)})[0];
   speak(p.name+'. Height '+Math.round(v[2])+' OC units. Closest is '+close.name+'.')}))});
 var c=panel.querySelector('#oc3d-c'),last=null;
 c.onpointerdown=function(e){last=[e.clientX,e.clientY]};
 c.onpointermove=function(e){if(!last)return;yaw+=(e.clientX-last[0])*.01;tilt=Math.max(0,Math.min(1.6,tilt+(e.clientY-last[1])*.01));last=[e.clientX,e.clientY];draw()};
 c.onpointerup=function(){last=null};draw();speak('3D Universe. Headquarters in the middle. Planets have height and depth.')}
document.addEventListener('DOMContentLoaded',function(){var b=btn('3D UNIVERSE',open);
 b.style.cssText+=';position:fixed;right:10px;bottom:76px;z-index:99998;background:#123;color:#fff';document.body.appendChild(b)});
window.OC3D={pos:pos,planets:P,open:open};
})();
