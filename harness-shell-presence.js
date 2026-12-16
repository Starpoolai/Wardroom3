const fs=require('fs'),S=require('./shell-presence.js');
let n=0,f=0;const t=(c,m)=>{n++;if(!c){f++;console.log('FAIL',m)}};
const store=()=>{let data=null,lines=[];return{load:()=>data,save:v=>{data=JSON.parse(JSON.stringify(v))},
 feed:x=>lines.unshift(x),feedLines:()=>lines.slice(),lines}};
/* live local move -> comm-feed event with who/from/to/sector/time, UNKNOWN stays UNKNOWN */
let st=store(),sh=S.create(st);
let at=Date.parse('2026-12-15T23:20:03-08:00');
let r=sh.move({panel:'CHAT'},{from:{panel:'FEED'},at});
t(r.ok&&st.lines.length===1,'move writes one feed event');
t(/Ace Shell moved FEED panel/.test(st.lines[0])&&/CHAT panel/.test(st.lines[0]),'who + from/to in feed');
t(/sector UNKNOWN/.test(st.lines[0])&&/distance UNKNOWN/.test(st.lines[0]),'UNKNOWN stays UNKNOWN');
t(/Dec 15, 2026/.test(st.lines[0])&&/11:20:03 PM PST/.test(st.lines[0]),'real timestamp in feed: '+st.lines[0]);
t(/sent by Supreme Grand Architect/.test(st.lines[0])&&/no shared live room/.test(st.lines[0]),'secrecy line + honest limit');
t(sh.presence().to.panel==='CHAT'&&/CHAT/.test(sh.presenceLabel()),'presence follows move');
t(/Ace Shell is at CHAT/.test(sh.presenceText()),'speakable presence text');
/* planet sector derived only when known */
let r2=sh.move({panel:'MAP',planet:'Dropworld'},{at:at+1000});
t(r2.ok&&/Dropworld/.test(st.lines[0])&&/sector outer/.test(st.lines[0]),'Dropworld sector outer');
t(/CHAT panel/.test(st.lines[0]),'from defaults to last presence');
/* duplicate move id refused, no second feed line */
let before=st.lines.length;
t(!sh.move({panel:'MAP'},{id:r.entry.id,at:at+2000}).ok&&st.lines.length===before,'duplicate move deduped');
/* replay packet: validates, route exact, labelled recorded not live */
let pkt=S.replayPacket(),v=S.validatePacket(pkt);
t(v.ok&&pkt.moves.length===7,'replay packet validates, 7 moves / 8 stops');
let route=pkt.moves.map(m=>m.route).join(' | ');
t(/MAP panel/.test(route)&&/Dropworld/.test(route)&&/SUITE \/ DASHBOARD/.test(route)&&
  /Command HQ/.test(route)&&/AUGER-1/.test(route)&&/sector core/.test(route),'recorded route stops present');
t(pkt.moves.every(m=>m.at==null&&/11:12–11:15 PM PST/.test(m.window)&&/UNKNOWN/.test(m.window)),
  'exact step times UNKNOWN, window only');
t(pkt.moves.every(m=>m.distance===null),'distances not invented');
let st2=store(),sh2=S.create(st2),imp=sh2.importPacket(pkt);
t(imp.ok&&imp.added===7,'replay imports 7 moves');
t(/REPLAY packet 2026-12-15-2312 — recorded history, not live/.test(st2.lines[0]),'header on top, labelled replay');
t(/MAP panel/.test(st2.lines[1])&&/Dropworld/.test(st2.lines[1]),'feed reads route in order');
t(st2.lines.slice(1).every(l=>/REPLAY \(recorded, not live\)/.test(l)),'every replay line labelled');
t(sh2.presence().to.panel==='FEED'&&sh2.presence().replay===true,'presence ends at FEED, marked replay');
let linesBefore=st2.lines.length,imp2=sh2.importPacket(S.replayPacket());
t(imp2.ok&&imp2.duplicate&&imp2.added===0&&st2.lines.length===linesBefore,'replay dedupes on re-import');
/* dedupe survives lost local store if feed header remains */
let st3=store();st3.feed(st2.lines[0]);let sh3=S.create(st3);
t(sh3.importPacket(S.replayPacket()).duplicate===true,'feed header alone dedupes replay');
/* malformed / tampered / personal packets refused */
t(!S.validatePacket(null).ok&&!S.validatePacket({}).ok,'malformed packet refused');
t(!S.validatePacket({...pkt,who:'Someone Else'}).ok,'wrong who refused');
t(!S.validatePacket({...pkt,sentBy:'Someone Else'}).ok,'wrong sender refused');
let tampered=JSON.parse(JSON.stringify(pkt));tampered.moves[0].to={panel:'OPS'};
t(!S.validatePacket(tampered).ok,'tampered packet checksum refused');
let personal=JSON.parse(JSON.stringify(pkt));delete personal.checksum;
personal.moves[0].route='mail me at a@b.com';
t(!S.validatePacket(personal).ok,'personal details in packet refused');
let many=JSON.parse(JSON.stringify(pkt));delete many.checksum;
many.moves=Array.from({length:33},(_,i)=>({id:'m'+i,from:{panel:'MAP'},to:{panel:'FEED'},at}));
t(!S.validatePacket(many).ok,'over-cap packet refused (finite)');
let dup=JSON.parse(JSON.stringify(pkt));delete dup.checksum;dup.moves[1].id=dup.moves[0].id;
t(!S.validatePacket(dup).ok,'duplicate move ids in packet refused');
t(!sh.move({panel:'NOPE'},{at}).ok,'unknown panel move refused');
/* local comm note seam */
let note=sh.note('Holding at CHAT, monitoring FEED.',{at});
t(note.ok&&/COMM NOTE \(local only\)/.test(st.lines[0])&&/nothing was sent outside/.test(st.lines[0]),
  'local note lands in feed, labelled local');
t(!sh.note('call 702-555-0100',{at}).ok,'phone number in note refused');
t(!sh.note('x'.repeat(141),{at}).ok,'over-long note refused');
/* no personal details anywhere produced */
let all=JSON.stringify([st.lines,st2.lines,sh.presenceText(),sh2.presenceText(),pkt]);
t(!/johntrail|\bdavis\b|@gmail|702[-. ]\d{3}/i.test(all),'no personal details in output');
/* finite: caps + no timers/network in source */
t(S.caps.maxMoves===32&&S.caps.maxLog===120&&S.caps.maxNote===140,'caps declared');
let src=fs.readFileSync(__dirname+'/shell-presence.js','utf8');
t(!/setInterval|setTimeout|fetch\(|XMLHttpRequest|WebSocket/.test(src),'no timers, no network, no loop');
/* index.html hook: exactly one script tag, deck/feed untouched otherwise */
let html=fs.readFileSync(__dirname+'/index.html','utf8');
t((html.match(/shell-presence\.js/g)||[]).length===1,'one script hook in index.html');
t(html.indexOf('shell-presence.js')>html.indexOf('edge-run.js'),'loaded after existing modules');
console.log(`shell-presence ${n-f}/${n}`);process.exit(f?1:0);
