// Service worker de « Ma santé » : la coquille de l'appli s'ouvre même sans réseau.
// Les données de santé ne sont jamais mises en cache ici : elles restent sur le relais.
const VERSION = "sante-v11";
const COQUILLE = ["./", "./index.html", "./manifest.json", "./icon-180.png", "./icon-192.png", "./icon-512.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith("sante-") && k !== VERSION).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== location.origin || !url.pathname.includes("/sante/")) return;
  e.respondWith(
    fetch(req.mode === "navigate" ? new Request(req.url, { cache: "no-cache" }) : req)
      .then((r) => { if (r.ok) { const c = r.clone(); caches.open(VERSION).then((x) => x.put(req, c)); } return r; })
      .catch(() => caches.match(req).then((m) => m || caches.match("./index.html")))
  );
});
