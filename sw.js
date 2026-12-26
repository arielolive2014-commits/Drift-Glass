const C='drift-1';
self.addEventListener('fetch',e=>{if(e.request.method!='GET'||/(firestore|identitytoolkit|securetoken)\.googleapis\.com/.test(e.request.url))return;e.respondWith(fetch(e.request).then(r=>{const c=r.clone();caches.open(C).then(k=>k.put(e.request,c));return r}).catch(()=>caches.match(e.request)))});
