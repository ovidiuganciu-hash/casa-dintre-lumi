// Network first for the page itself, cache first for hashed assets. Everything is cached on first visit.
const CACHE = 'casa-3.0.0';
self.addEventListener('install', e => { e.waitUntil((async () => {
  const c = await caches.open(CACHE); const html = await (await fetch('./', { cache: 'reload' })).text();
  const js = [...html.matchAll(/(?:src|href)="(\.\/[^"]+)"/g)].map(m => m[1]);
  await c.addAll(['./', ...new Set(js)]); self.skipWaiting(); })()); });
self.addEventListener('activate', e => e.waitUntil((async () => { for (const k of await caches.keys()) if (k !== CACHE) await caches.delete(k); await self.clients.claim(); })()));
self.addEventListener('message', e => { if (e.data?.precache) e.waitUntil(caches.open(CACHE).then(c => c.addAll(e.data.precache))); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  const put = res => { if (res.ok && res.status === 200) { const k = res.clone(); caches.open(CACHE).then(c => c.put(r, k)); } return res; };
  if (r.mode === 'navigate') e.respondWith(fetch(r).then(put).catch(async () => (await caches.match(r, { ignoreVary: true })) || caches.match('./', { ignoreVary: true })));
  else e.respondWith(caches.match(r, { ignoreVary: true }).then(h => h || fetch(r).then(put)));
});
