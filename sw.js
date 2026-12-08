// Service worker : l'appli s'ouvre et fonctionne sans réseau (en magasin).
const VERSION = "recettes-v18";
const COQUILLE = [
  "./", "./index.html", "./app.js?v=13", "./style.css?v=10", "./config.js?v=8",
  "./data/recettes.json", "./data/nutrition.json", "./manifest.json",
  "./icon-180.png", "./icon-192.png", "./icon-512.png",
];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", (e) => {
  e.waitUntil(
    caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== VERSION && k !== "photos").map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);

  // Le relais (données partagées, IA) : jamais en cache, l'appli gère le hors-ligne.
  if (url.hostname.endsWith("workers.dev")) return;

  // Photos Wikimedia : depuis le cache d'abord.
  if (url.hostname.endsWith("wikimedia.org")) {
    if (url.pathname.includes("/w/api.php")) return;
    e.respondWith(
      caches.open("photos").then(async (c) => {
        const hit = await c.match(req);
        if (hit) return hit;
        try { const r = await fetch(req); c.put(req, r.clone()); return r; } catch { return new Response("", { status: 504 }); }
      })
    );
    return;
  }

  // Fichiers de l'appli : réseau d'abord (pour les mises à jour), cache si pas de réseau.
  if (url.origin === location.origin) {
    e.respondWith(
      fetch(req).then((r) => {
        if (r.ok) { const copie = r.clone(); const cle = url.pathname.endsWith(".json") ? url.origin + url.pathname : req; caches.open(VERSION).then((c) => c.put(cle, copie)); }
        return r;
      }).catch(async () => {
        const c = await caches.open(VERSION);
        return (await c.match(req)) || (await c.match(url.origin + url.pathname)) || (await c.match(req, { ignoreSearch: true })) || (req.mode === "navigate" ? c.match("./index.html") : new Response("", { status: 504 }));
      })
    );
  }
});
