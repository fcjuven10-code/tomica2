// お勉強アプリだけをオフラインで開けるようにする。ほかのページには手を出さない
const CACHE="benkyo-v1",FILES=["./お勉強.html","./benkyo-icon.png"].map(f=>new URL(f,self.location).href);
const VOICE=new URL("./voice/",self.location).href;
const FONT=/^https:\/\/fonts\.(googleapis|gstatic)\.com\//;
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith("benkyo-")&&n!==CACHE).map(n=>caches.delete(n)))).then(()=>clients.claim()))});
self.addEventListener("fetch",e=>{const url=e.request.url.split(/[?#]/)[0];
 if(e.request.method!=="GET"||!(FILES.includes(url)||url.startsWith(VOICE)||FONT.test(e.request.url)))return;
 const key=FONT.test(e.request.url)?e.request:url;
 // つながる時は新しい版、つながらない時は保存した版
 e.respondWith(fetch(e.request).then(r=>{if(r.ok||r.type==="opaque"){const copy=r.clone();e.waitUntil(caches.open(CACHE).then(c=>c.put(key,copy)))}return r})
  .catch(()=>caches.match(key).then(r=>r||Response.error())))});
