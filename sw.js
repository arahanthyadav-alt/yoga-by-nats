/* Yoga by Nats service worker: makes the site installable and the breathing tool work offline.
   Pages: network first (always fresh when online), cached copy when offline.
   Fonts, styles and images: cache first. Other sites (YouTube, stats, Google) are never cached. */
const CACHE = "ybn-v17";
const CORE = ["./", "index.html", "breathe/", "assets/page.css", "manifest.webmanifest",
  "fonts/jost-300.woff2", "fonts/jost-400.woff2", "fonts/jost-500.woff2", "fonts/jost-600.woff2", "fonts/marcellus-400.woff2",
  "logo-navy.webp", "logo-light.webp", "logo-navy-sm.webp", "logo-light-sm.webp", "mark-navy.webp", "mark-light.webp",
  "favicon.png", "icon-192.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return;
  if (req.mode === "navigate") {
    e.respondWith(fetch(req).then(res => {
      const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res;
    }).catch(() => caches.match(req).then(r => r || caches.match("./"))));
    return;
  }
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return res;
  })));
});
