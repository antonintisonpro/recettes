// Service worker des « Journées de Marceau » : l'appli s'ouvre même sans réseau.
const VERSION = "marceau-v7";
const COQUILLE = ["./", "./index.html", "./data.js?v=1", "./manifest.json", "./icon-180.png", "./icon-192.png", "./icon-512.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith("marceau-") && k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const local = url.origin === location.origin && url.pathname.includes("/marceau/");
  const police = url.hostname.endsWith("googleapis.com") || url.hostname.endsWith("gstatic.com");
  if (!local && !police) return;
  e.respondWith(
    fetch(req.mode === "navigate" ? new Request(req.url, { cache: "no-cache" }) : req)
      .then((r) => { if (r.ok || r.type === "opaque") { const c = r.clone(); caches.open(VERSION).then((x) => x.put(req, c)); } return r; })
      .catch(() => caches.match(req).then((m) => m || (req.mode === "navigate" ? caches.match("./index.html") : new Response("", { status: 504 }))))
  );
});
