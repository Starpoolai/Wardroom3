// OC edge service worker v2. Same-origin GET only. Network-first so a new
// push is not hidden by stale cache; cached page + recorded state are the
// offline fallback. Needs HTTPS or localhost; file:// has no service worker.
const CACHE='oc-edge-v2';
const CORE=['./','./index.html','./manifest.webmanifest','./icon.svg','./pipelines.js','./conversation.js','./edge-run.js','./factory/state.json','./data/ace-feeder-2026-12-15.json'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>Promise.allSettled(CORE.map(u=>c.add(u)))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==self.location.origin)return;
  e.respondWith(fetch(e.request).then(r=>{
    if(r.ok){const copy=r.clone();caches.open(CACHE).then(c=>c.put(e.request,copy));}
    return r;
  }).catch(()=>caches.match(e.request).then(r=>r||caches.match('./index.html'))));
});
