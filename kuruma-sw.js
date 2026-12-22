const C="kuruma-v1";
const CORE=["kuruma.html","kuruma-icon.png","kuruma.webmanifest"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).catch(()=>{}).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("kuruma-")&&k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  const r=e.request;
  if(r.method!=="GET")return;
  const u=new URL(r.url);
  if(u.origin!==location.origin)return;
  if(/\/voice\//.test(u.pathname)){
    /* 声: 先に保存分を出して、裏で新しいものに入れ替える */
    e.respondWith(caches.open(C).then(c=>c.match(r).then(m=>{
      const f=fetch(r).then(res=>{if(res.ok)c.put(r,res.clone());return res}).catch(()=>m);
      return m||f;
    })));
    return;
  }
  /* ページ本体: 新しい版を優先。つながらないときだけ保存分 */
  e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(C).then(ch=>ch.put(r,c)).catch(()=>{});return res}).catch(()=>caches.match(r,{ignoreSearch:true})));
});
