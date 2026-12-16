/* Shell Presence + Comm Feed — Dec 15, 2026, local only.
   Why: on the Dec 15 ~11:12-11:15 PM PST live visit there was no Shell
   button/avatar and Ace's moves never appeared in FEED. This piece adds a
   visible, tappable, speakable Ace Shell presence line in the deck, writes
   every Shell move into the existing comm feed (OC.feed -> state.feed,
   shown in FEED and FEED+), and can replay a recorded presence packet as
   labelled history. Honest limits: this device only. There is NO shared
   live room and NO live sync — a phone cannot watch Ace move in another
   browser until a server/relay is approved and built. Inside OC secrecy:
   who is only "Ace Shell", sent by only "Supreme Grand Architect", no
   personal details are accepted, stored, or spoken. Finite: no timers,
   capped packet/log/note sizes, unknown facts stay UNKNOWN. */
(function(root){'use strict';
var WHO='Ace Shell',SENT_BY='Supreme Grand Architect';
var STORE_KEY='OC7_SHELL_PRESENCE_V1';
var MAX_MOVES=32,MAX_LOG=120,MAX_NOTE=140,MAX_STR=80;
var SECTOR={command:'core',social:'inner',ebook:'inner',rnd:'inner',pleasure:'inner',
 influencer:'middle',market:'middle',m2m:'middle',veil:'remote',farreach:'remote',
 hollow:'remote',assay:'outer',proving:'outer',almanac:'outer',patternry:'outer',
 printforge:'outer',dropworld:'outer'}; /* factory/LOCATION.md, Dec 15 2026 */
var PANELS={MAP:1,AGENTS:1,CHAT:1,FEED:1,OPS:1,SUITE:1};
var PLANET_ID={'command hq':'command','dropworld':'dropworld','social media hub':'social',
 'e-book nexus':'ebook','r&d laboratory':'rnd','pleasure planet':'pleasure',
 'ai influencer world':'influencer','consumer market':'market','m2m exchange':'m2m',
 'the veil':'veil','far reach':'farreach','the hollow':'hollow','the assay':'assay',
 'the proving ground':'proving','the almanac':'almanac','the patternry':'patternry',
 'the print forge':'printforge'};
function isObj(v){return !!v&&typeof v==='object'&&!Array.isArray(v)}
function cleanStr(v,max){if(typeof v!=='string')return null;var s=v.replace(/\s+/g,' ').trim();
 return s&&s.length<=(max||MAX_STR)?s:null}
/* Personal details are refused, never stored or spoken. */
var PERSONAL=/[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|\b\d{3}[-. ]\d{3}[-. ]\d{4}\b|johntrail|\bward\b|\bdavis\b/i;
function hasPersonal(v){try{return PERSONAL.test(JSON.stringify(v))}catch(e){return true}}
function fnv(s){var h=0x811c9dc5;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0}
 return ('0000000'+h.toString(16)).slice(-8)}
function loc(raw){
 if(!isObj(raw))return null;
 var panel=cleanStr(raw.panel,20),planet=cleanStr(raw.planet),sector=cleanStr(raw.sector,20),
     near=cleanStr(raw.near),label=cleanStr(raw.label);
 if(panel&&panel!=='UNKNOWN'&&!PANELS[panel])return null;
 if(!panel&&!planet&&!label)return null;
 /* Sector is derived only from a known planet id; otherwise UNKNOWN. */
 if(planet){var pid=PLANET_ID[planet.toLowerCase()]||planet.toLowerCase();
  if(SECTOR[pid])sector=SECTOR[pid]}
 return {panel:panel||'UNKNOWN',planet:planet||'UNKNOWN',sector:sector||'UNKNOWN',
         near:near||null,label:label||null}}
function locText(l){var parts=[];
 if(l.label)parts.push(l.label);
 if(l.panel!=='UNKNOWN')parts.push(l.panel+' panel');
 if(l.planet!=='UNKNOWN')parts.push(l.planet);
 if(l.near)parts.push('near '+l.near);
 if(!parts.length)parts.push('UNKNOWN place');
 return parts.join(' · ')+' · sector '+l.sector}
function fmtTime(ms){ /* real local time, labelled; never a sim clock */
 var d=new Date(ms);if(isNaN(d.getTime()))return 'UNKNOWN time';
 try{return d.toLocaleString('en-US',{timeZone:'America/Los_Angeles',month:'short',day:'numeric',
  year:'numeric',hour:'numeric',minute:'2-digit',second:'2-digit',hour12:true})+' PST'}catch(e){
  return d.toISOString()}}
function validMove(m){
 if(!isObj(m))return null;
 var id=cleanStr(m.id,60),from=loc(m.from),to=loc(m.to);
 if(!id||!from||!to)return null;
 var at=null,windowLabel=null;
 if(m.at!=null){at=typeof m.at==='number'?m.at:Date.parse(m.at);
  if(!isFinite(at)||at<=0)return null}
 else{windowLabel=cleanStr(m.window,120);if(!windowLabel)return null} /* recorded window, exact step time UNKNOWN */
 var distance=(typeof m.distance==='number'&&isFinite(m.distance)&&m.distance>=0)?m.distance:null;
 var route=cleanStr(m.route,120)||(locText(from)+' → '+locText(to));
 return {id:id,from:from,to:to,at:at,window:windowLabel,route:route,
         distance:distance==null?'UNKNOWN':distance}}
function checksum(packet){return fnv(JSON.stringify([packet.packetId,packet.who,packet.sentBy,
 (packet.moves||[]).map(function(m){return[m.id,m.from,m.to,m.at||m.window,m.route,m.distance]})]))}
function validatePacket(p){
 if(!isObj(p))return{ok:false,why:'packet is not an object'};
 if(p.kind!=='oc-shell-presence-packet'||p.version!==1)return{ok:false,why:'unknown packet kind or version'};
 if(p.who!==WHO)return{ok:false,why:'who must be exactly Ace Shell'};
 if(p.sentBy!==SENT_BY)return{ok:false,why:'sentBy must be exactly Supreme Grand Architect'};
 if(hasPersonal(p))return{ok:false,why:'personal details refused'};
 var packetId=cleanStr(p.packetId,60);if(!packetId)return{ok:false,why:'missing packetId'};
 if(!Array.isArray(p.moves)||!p.moves.length||p.moves.length>MAX_MOVES)
  return{ok:false,why:'moves must be 1..'+MAX_MOVES};
 var moves=[],seen={};
 for(var i=0;i<p.moves.length;i++){var m=validMove(p.moves[i]);
  if(!m)return{ok:false,why:'malformed move '+(i+1)};
  if(seen[m.id])return{ok:false,why:'duplicate move id '+m.id};
  seen[m.id]=1;moves.push(m)}
 var out={kind:p.kind,version:1,packetId:packetId,who:WHO,sentBy:SENT_BY,
          recorded:p.recorded===true,moves:moves};
 if(p.checksum!=null&&p.checksum!==checksum(out))
  return{ok:false,why:'checksum mismatch — packet changed after recording, refused'};
 out.checksum=checksum(out);
 return{ok:true,packet:out}}
/* The actual Dec 15, 2026 ~11:12-11:15 PM PST route, recorded history only.
   Exact per-step times and distances were not measured: UNKNOWN, not invented. */
function replayPacket(){
 var W='Dec 15, 2026, 11:12–11:15 PM PST (exact step time UNKNOWN)';
 var stops=[{panel:'MAP'},{panel:'MAP',planet:'Dropworld'},{panel:'FEED'},{panel:'CHAT'},
  {panel:'AGENTS'},{panel:'SUITE',label:'SUITE / DASHBOARD'},
  {panel:'MAP',planet:'Command HQ',near:'AUGER-1'},{panel:'FEED'}];
 var moves=[];
 for(var i=1;i<stops.length;i++)moves.push({id:'replay-2026-12-15-2312-'+i,
  from:stops[i-1],to:stops[i],window:W,distance:null,
  route:locText(loc(stops[i-1]))+' → '+locText(loc(stops[i]))});
 var p={kind:'oc-shell-presence-packet',version:1,packetId:'2026-12-15-2312',
        who:WHO,sentBy:SENT_BY,recorded:true,moves:moves};
 p.checksum=checksum(validatePacket(p).packet);
 return p}
/* ── store: injected for tests; browser uses localStorage + OC.feed ── */
function memoryStore(){var data=null,feedLines=[];
 return{load:function(){return data},save:function(v){data=JSON.parse(JSON.stringify(v))},
        feed:function(text){feedLines.unshift(text)},feedLines:function(){return feedLines.slice()}}}
function browserStore(){
 return{load:function(){try{var v=JSON.parse(root.localStorage.getItem(STORE_KEY)||'null');
    return isObj(v)?v:null}catch(e){return null}},
  save:function(v){try{root.localStorage.setItem(STORE_KEY,JSON.stringify(v))}catch(e){}},
  feed:function(text){if(root.OC&&root.OC.feed){root.OC.feed('sys',text);
    if(root.OC.saveState)try{root.OC.saveState()}catch(e){}}},
  feedLines:function(){try{return ((root.OC&&root.OC.state&&root.OC.state.feed)||[])
    .map(function(e){return String(e.text||'')})}catch(e){return[]}}}}
function create(store){
 store=store||memoryStore();
 var st=store.load();
 if(!isObj(st)||!Array.isArray(st.log))st={presence:null,log:[],packets:[]};
 st.log=st.log.slice(-MAX_LOG);if(!Array.isArray(st.packets))st.packets=[];
 function persist(){st.log=st.log.slice(-MAX_LOG);store.save(st)}
 function already(id){return st.log.some(function(e){return e.id===id})}
 function moveLine(m,replay){
  var when=m.at!=null?fmtTime(m.at):m.window;
  return (replay?'▶ REPLAY (recorded, not live) · ':'♠️ COMM FEED · ')+
   WHO+' moved '+locText(m.from)+' → '+locText(m.to)+
   ' · '+when+' · route '+m.route+' · distance '+m.distance+
   ' · sent by '+SENT_BY+' · local only, no shared live room'}
 function record(m,replay,writeFeed){
  if(already(m.id))return{ok:false,duplicate:true,why:'already recorded: '+m.id};
  var entry={id:m.id,who:WHO,sentBy:SENT_BY,from:m.from,to:m.to,at:m.at,window:m.window,
             route:m.route,distance:m.distance,replay:!!replay};
  st.log.push(entry);st.presence=entry;persist();
  if(writeFeed!==false)store.feed(moveLine(m,replay));
  return{ok:true,entry:entry}}
 function move(to,opts){ /* one live local move; real timestamp required */
  opts=opts||{};
  var from=opts.from||(st.presence?st.presence.to:{panel:'UNKNOWN',planet:'UNKNOWN',sector:'UNKNOWN'});
  var at=opts.at!=null?opts.at:Date.now();
  var m=validMove({id:opts.id||('shell-'+at+'-'+st.log.length),from:from,to:to,at:at,
                   route:opts.route,distance:opts.distance});
  if(!m)return{ok:false,why:'malformed move refused'};
  if(hasPersonal(m))return{ok:false,why:'personal details refused'};
  return record(m,false)}
 function importPacket(p){
  var v=validatePacket(p);if(!v.ok)return v;
  var pkt=v.packet;
  var header='▶ REPLAY packet '+pkt.packetId+' — recorded history, not live. '+
   WHO+' route below was recorded earlier; nobody is claiming it was seen live. '+
   'Local only, no shared live room.';
  var seenHeader=store.feedLines().some(function(t){return t.indexOf('REPLAY packet '+pkt.packetId)>-1});
  if(st.packets.indexOf(pkt.packetId)>-1||seenHeader){
   if(st.packets.indexOf(pkt.packetId)<0){st.packets.push(pkt.packetId);persist()}
   return{ok:true,duplicate:true,added:0,why:'replay packet already recorded: '+pkt.packetId}}
  var added=0,fresh=[];
  pkt.moves.forEach(function(m){if(!already(m.id))fresh.push(m)});
  /* Write newest-first feed in reverse so FEED reads header, then route in order. */
  fresh.slice().reverse().forEach(function(m){
   var r=record(m,pkt.recorded,false);if(r.ok){added++;store.feed(moveLine(m,pkt.recorded))}});
  if(fresh.length)st.presence=st.log[st.log.length-1]&&
   st.log.filter(function(e){return e.id===fresh[fresh.length-1].id})[0]||st.presence;
  store.feed(header);
  st.packets.push(pkt.packetId);persist();
  return{ok:true,added:added,packetId:pkt.packetId}}
 function note(text,opts){ /* local comm note seam; nothing leaves this device */
  opts=opts||{};
  var s=cleanStr(typeof text==='string'?text:'',MAX_NOTE);
  if(!s)return{ok:false,why:'empty or over '+MAX_NOTE+' characters'};
  if(hasPersonal(s))return{ok:false,why:'personal details refused'};
  var at=opts.at!=null?opts.at:Date.now();
  if(!isFinite(at)||at<=0)return{ok:false,why:'bad timestamp'};
  var line='💬 COMM NOTE (local only) · '+WHO+': '+s+' · '+fmtTime(at)+
   ' · main chat is the text line; nothing was sent outside this device';
  store.feed(line);
  return{ok:true,line:line}}
 function presence(){return st.presence?JSON.parse(JSON.stringify(st.presence)):null}
 function presenceText(){
  var p=st.presence;
  if(!p)return WHO+' has no recorded location on this device yet. Tap REPLAY to load the '+
   'recorded December 15 route into FEED. Local only — there is no shared live room yet.';
  var when=p.at!=null?fmtTime(p.at):p.window;
  return WHO+' is at '+locText(p.to)+'. Last move '+(p.replay?'recorded, replay: ':'')+when+
   '. Sent by '+SENT_BY+'. Local only — no shared live room yet, so this device cannot '+
   'watch Ace move in another browser until a server or relay is approved.'}
 function presenceLabel(){
  var p=st.presence;
  if(!p)return '♠️ ACE SHELL · no location recorded on this device';
  var when=p.at!=null?fmtTime(p.at):'Dec 15, 11:12–11:15 PM PST recorded';
  return '♠️ ACE SHELL · '+locText(p.to)+' · '+when+(p.replay?' · REPLAY':'')}
 return{move:move,importPacket:importPacket,note:note,presence:presence,
        presenceText:presenceText,presenceLabel:presenceLabel,
        log:function(){return JSON.parse(JSON.stringify(st.log))},
        packets:function(){return st.packets.slice()}}}
var api={create:create,validatePacket:validatePacket,replayPacket:replayPacket,
 loc:loc,locText:locText,fmtTime:fmtTime,checksum:checksum,
 WHO:WHO,SENT_BY:SENT_BY,STORE_KEY:STORE_KEY,
 caps:{maxMoves:MAX_MOVES,maxLog:MAX_LOG,maxNote:MAX_NOTE}};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
/* ── browser seam: one presence row in the deck, nothing else touched ── */
if(typeof document!=='undefined'&&document.getElementById){
 var shell=create(browserStore());
 root.OC7=root.OC7||{};root.OC7.shellPresence=shell;
 root.OC7.shellPresencePacket=replayPacket;
 var mount=function(){
  var deck=document.getElementById('ocDeck');
  if(!deck||document.getElementById('ocShellPresence'))return;
  /* Recorded route into FEED once (deduped); labelled replay, never live. */
  try{shell.importPacket(replayPacket())}catch(e){}
  var row=document.createElement('div');row.id='ocShellPresence';
  row.style.cssText='display:flex;gap:6px;align-items:center;margin-top:4px';
  var btn=document.createElement('button');btn.id='ocShellBtn';
  btn.setAttribute('data-self-speak','1'); /* handler speaks exact live text, like nav */
  btn.style.cssText='flex:1;min-width:0;font-size:9px;padding:3px 7px;border-radius:5px;'+
   'background:rgba(180,79,255,.12);border:1px solid #b44fff;color:#e6ccff;'+
   'white-space:normal;text-align:left;line-height:1.25;font-weight:600';
  var replay=document.createElement('button');replay.id='ocShellReplay';
  replay.textContent='▶ REPLAY';
  replay.setAttribute('data-confirm','1'); /* speak-first: first tap speaks, second does it */
  replay.setAttribute('data-speak','Replay the recorded Ace Shell route from December 15, '+
   '11:12 to 11:15 PM Pacific into FEED. Recorded history, not live. If it is already '+
   'recorded, nothing is added twice.');
  replay.style.cssText='font-size:9px;padding:3px 7px;border-radius:5px;'+
   'background:rgba(0,229,255,.1);border:1px solid #00e5ff;color:#00e5ff;white-space:nowrap;font-weight:600';
  var paint=function(){btn.textContent=shell.presenceLabel();
   btn.setAttribute('aria-label',shell.presenceText());
   btn.setAttribute('data-speak',shell.presenceText())};
  paint();
  btn.onclick=function(){paint();
   if(root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(shell.presenceText())};
  replay.onclick=function(){
   var r=shell.importPacket(replayPacket());paint();
   var msg=r.duplicate?'That recorded route is already in FEED. Nothing was added twice.':
    'Recorded route added to FEED. Open FEED to hear each move. It is replay, not live.';
   if(root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(msg)};
  row.appendChild(btn);row.appendChild(replay);
  var noteRow=document.createElement('div');noteRow.id='ocShellNote';
  noteRow.style.cssText='display:flex;gap:6px;align-items:center;margin-top:4px';
  var input=document.createElement('input');input.id='ocShellNoteText';
  input.placeholder='Local comm note… (this device only)';
  input.setAttribute('data-speak','Local comm note box. Type a short note and tap NOTE. '+
   'It goes into FEED on this device only. Nothing is sent outside. Main chat stays the text line.');
  input.style.cssText='flex:1;min-width:0;font-size:10px;padding:5px 7px';
  var noteBtn=document.createElement('button');noteBtn.id='ocShellNoteBtn';
  noteBtn.textContent='NOTE';noteBtn.setAttribute('data-confirm','1');
  noteBtn.setAttribute('data-speak','Add the typed note to FEED on this device only. '+
   'Nothing is sent outside this device.');
  noteBtn.style.cssText=replay.style.cssText;
  noteBtn.onclick=function(){
   var r=shell.note(input.value);
   if(r.ok)input.value='';
   var msg=r.ok?'Local note added to FEED. Nothing was sent outside this device.':
    'Note refused: '+r.why+'.';
   if(root.OC7.voice&&root.OC7.voice.tap)root.OC7.voice.tap(msg)};
  noteRow.appendChild(input);noteRow.appendChild(noteBtn);
  deck.appendChild(row);deck.appendChild(noteRow)};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount);
 else mount()}
})(typeof window!=='undefined'?window:this);
