const CACHE='nobitex-v7912-shell-v1';
const SHELL=['./','./index.html','./mobile-index.html','./manifest.webmanifest','./icon.svg','./native-bridge.js','./nobitex-account.js','./vendor-lightweight-charts.js','./trading-session-core.js','./app.js','./pwa-register.js','./VERSION.txt'];
const assets=new Set(SHELL.map(path=>new URL(path,self.registration.scope).pathname));
self.addEventListener('install',event=>{
  event.waitUntil(caches.open(CACHE).then(cache=>cache.addAll(SHELL)).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',event=>{
  event.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>/^nobitex-v\d+-shell-v\d+$/.test(k)&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch',event=>{
  const req=event.request,url=new URL(req.url);
  // Only the named UI assets may be served offline. Never answer API requests with HTML.
  if(req.method!=='GET'||url.origin!==location.origin||!assets.has(url.pathname))return;
  event.respondWith((async()=>{
    const cache=await caches.open(CACHE);
    try{
      const response=await fetch(req);
      if(response.ok&&!url.search)await cache.put(req,response.clone()).catch(()=>{});
      return response;
    }catch(error){
      const stored=await cache.match(req,{ignoreSearch:true});
      if(stored)return stored;
      throw error;
    }
  })());
});
