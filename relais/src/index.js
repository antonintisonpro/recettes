// Relais de l'appli « Recettes » d'Antonin et Léa.
// Stocke les données partagées (liste de courses, idées de la semaine,
// historique des plats, recettes importées) dans une base D1.

import { sante } from "./sante.js";

const ORIGINS = ["https://antonintisonpro.github.io"];

const TABLES = {
  items: ["id", "name", "qty", "rayon", "done", "recipe", "who", "ts"],
  ideas: ["id", "week", "who", "recipe_id", "title", "note", "ts"],
  history: ["id", "recipe_id", "title", "kind", "persons", "who", "day", "ts"],
  imports: ["id", "data", "who", "ts"],
  favs: ["id", "who", "ts"],
};

function cors(req) {
  const o = req.headers.get("Origin") || "";
  const allow = ORIGINS.includes(o) || o.startsWith("http://localhost") ? o : ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": allow,
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type,X-Pin",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}

function json(req, data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...cors(req) },
  });
}

async function sha(txt) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("recettes:" + txt));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

let photosOk = false;
async function tablePhotos(env) {
  if (photosOk) return;
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS photos (id TEXT PRIMARY KEY, img TEXT NOT NULL, jour TEXT, ts INTEGER)").run();
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS ingphotos (id TEXT PRIMARY KEY, img TEXT NOT NULL, jour TEXT, ts INTEGER)").run();
  await env.DB.prepare("CREATE TABLE IF NOT EXISTS iacompte (jour TEXT, type TEXT, n INTEGER, PRIMARY KEY (jour, type))").run();
  photosOk = true;
}

// Compte chaque image demandée à l'IA (même si l'appli ne la renvoie jamais) : le plafond protège
// vraiment les 10 000 neurones gratuits du jour et en laisse pour les questions et les imports.
async function imageAutorisee(env, type, max) {
  const jour = new Date().toISOString().slice(0, 10);
  const r = await env.DB.prepare("INSERT INTO iacompte (jour,type,n) VALUES (?,?,1) ON CONFLICT(jour,type) DO UPDATE SET n=n+1 RETURNING n").bind(jour, type).first();
  return !r || r.n <= max;
}

async function getMeta(env, k) {
  const r = await env.DB.prepare("SELECT v FROM meta WHERE k=?").bind(k).first();
  return r ? r.v : null;
}

async function rev(env) {
  const r = await env.DB.prepare("SELECT v FROM changes WHERE k='rev'").first();
  return r ? r.v : 0;
}

async function bump(env) {
  await env.DB.prepare("UPDATE changes SET v=v+1 WHERE k='rev'").run();
}

async function checkPin(req, env) {
  const stored = await getMeta(env, "pin_hash");
  if (!stored) return "setup";
  const pin = req.headers.get("X-Pin") || "";
  return (await sha(pin)) === stored ? "ok" : "bad";
}

async function noterErreur(env, source, msg, ua, v) {
  try {
    await env.DB.batch([
      env.DB.prepare("INSERT INTO erreurs (ts, source, msg, ua, v) VALUES (?,?,?,?,?)").bind(Date.now(), source, String(msg).slice(0, 800), String(ua || "").slice(0, 200), String(v || "")),
      env.DB.prepare("DELETE FROM erreurs WHERE id NOT IN (SELECT id FROM erreurs ORDER BY id DESC LIMIT 300)"),
    ]);
  } catch {}
}

async function state(env) {
  const since = Date.now() - 1000 * 60 * 60 * 24 * 90;
  const [items, ideas, history, imports, favs] = await Promise.all([
    env.DB.prepare("SELECT * FROM items ORDER BY ts").all(),
    env.DB.prepare("SELECT * FROM ideas WHERE ts > ? ORDER BY ts").bind(since).all(),
    env.DB.prepare("SELECT * FROM history ORDER BY day DESC LIMIT 3000").all(),
    env.DB.prepare("SELECT * FROM imports ORDER BY ts DESC").all(),
    env.DB.prepare("SELECT * FROM favs").all(),
  ]);
  return {
    rev: await rev(env),
    items: items.results,
    ideas: ideas.results,
    history: history.results,
    imports: imports.results.map((r) => ({ ...r, data: safeParse(r.data) })),
    favs: favs.results,
  };
}

function safeParse(t) {
  try { return JSON.parse(t); } catch { return null; }
}

async function applyOps(env, ops) {
  const stmts = [];
  for (const op of ops.slice(0, 200)) {
    const cols = TABLES[op.table];
    if (!cols) continue;
    if (op.action === "delete" && op.id) {
      stmts.push(env.DB.prepare(`DELETE FROM ${op.table} WHERE id=?`).bind(String(op.id)));
    } else if (op.action === "upsert" && op.row && op.row.id) {
      const row = op.row;
      const use = cols.filter((c) => c in row);
      const vals = use.map((c) => {
        const v = row[c];
        if (v === null || v === undefined) return null;
        if (typeof v === "object") return JSON.stringify(v);
        return typeof v === "boolean" ? (v ? 1 : 0) : v;
      });
      const upd = use.filter((c) => c !== "id").map((c) => `${c}=excluded.${c}`).join(",");
      stmts.push(
        env.DB.prepare(
          `INSERT INTO ${op.table} (${use.join(",")}) VALUES (${use.map(() => "?").join(",")})` +
            (upd ? ` ON CONFLICT(id) DO UPDATE SET ${upd}` : " ON CONFLICT(id) DO NOTHING")
        ).bind(...vals)
      );
    } else if (op.action === "clear_done" && op.table === "items") {
      stmts.push(env.DB.prepare("DELETE FROM items WHERE done=1"));
    }
  }
  if (stmts.length) {
    await env.DB.batch(stmts);
    await bump(env);
  }
  return stmts.length;
}

// Transforme une fiche schema.org Recipe (importée depuis le raccourci iPhone)
// en recette au format de l'appli.
function normalizeImport(src, url) {
  let r = src;
  if (Array.isArray(r)) r = r.find((x) => /Recipe/.test(String(x && x["@type"]))) || r[0];
  if (r && r["@graph"]) r = r["@graph"].find((x) => /Recipe/.test(String(x["@type"])));
  if (!r || !r.name) return null;
  const img = Array.isArray(r.image) ? r.image[0] : r.image;
  const steps = [];
  const walk = (s) => {
    if (!s) return;
    if (typeof s === "string") steps.push(s);
    else if (Array.isArray(s)) s.forEach(walk);
    else if (s.itemListElement) walk(s.itemListElement);
    else if (s.text) steps.push(s.text);
  };
  walk(r.recipeInstructions);
  const yieldNum = parseInt(String(Array.isArray(r.recipeYield) ? r.recipeYield[0] : r.recipeYield || "4"), 10) || 4;
  const n = r.nutrition || {};
  const num = (v) => (v ? parseFloat(String(v).replace(",", ".")) || null : null);
  return {
    id: "imp-" + (url || r.name).replace(/[^a-z0-9]+/gi, "-").toLowerCase().slice(-60),
    titre: String(r.name).slice(0, 140),
    photo: typeof img === "string" ? img : img && img.url,
    source: url || null,
    portions: yieldNum,
    ingredients_bruts: (r.recipeIngredient || []).map(String).slice(0, 60),
    etapes: steps.map((s) => String(s).replace(/<[^>]+>/g, "").trim()).filter(Boolean).slice(0, 40),
    kcal_recette: num(n.calories),
    proteines_recette: num(n.proteinContent),
    categorie: /dessert|gâteau|gateau|tarte sucr|cookie|crème|creme|mousse|cake/i.test(
      [r.recipeCategory, r.name].join(" ")
    )
      ? "sucre"
      : "sale",
    importe: true,
  };
}

// Lit une page de recette (Marmiton, 750g, CuisineAZ…) et en extrait la fiche schema.org Recipe.
function decodeEntites(t) {
  return String(t).replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n)).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCharCode(parseInt(n, 16)))
    .replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&nbsp;/g, " ").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
}
async function recetteDepuisLien(lien) {
  let url;
  try { url = new URL(String(lien || "").trim()); } catch { throw new Error("Lien invalide"); }
  if (!/^https?:$/.test(url.protocol)) throw new Error("Lien invalide");
  const res = await fetch(url.toString(), {
    headers: {
      "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1",
      "Accept": "text/html,application/xhtml+xml", "Accept-Language": "fr-FR,fr;q=0.9",
    },
    redirect: "follow",
  });
  if (!res.ok) throw new Error(`Le site n'a pas laissé lire la page (erreur ${res.status}). Copie la recette et colle-la dans « Ajouter la description » ci-dessous`);
  const html = (await res.text()).slice(0, 3000000);
  const blocs = [...html.matchAll(/<script[^>]*application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)].map((m) => safeParse(m[1].trim()));
  const aplatir = (x) => (!x ? [] : Array.isArray(x) ? x.flatMap(aplatir) : x["@graph"] ? aplatir(x["@graph"]) : [x]);
  const fiche = blocs.flatMap(aplatir).find((x) => /Recipe/.test(String(x && x["@type"])));
  const rec = fiche && normalizeImport(fiche, res.url || url.toString());
  if (!rec) throw new Error("Pas de fiche recette lisible sur cette page. Copie la recette et colle-la dans « Ajouter la description » ci-dessous");
  rec.titre = decodeEntites(rec.titre);
  rec.ingredients_bruts = rec.ingredients_bruts.map((x) => decodeEntites(x).replace(/\s+/g, " ").trim());
  rec.etapes = rec.etapes.map((x) => decodeEntites(x).replace(/\s+/g, " ").trim());
  if (rec.photo && !/^https:\/\//.test(rec.photo)) rec.photo = null;
  return rec;
}

// ---------- Recette créée par l'IA à partir du frigo ----------
const MODES_IA = { mc: "Monsieur Cuisine (robot cuiseur Lidl)", air: "air fryer", four: "four", poele: "poêle ou cocotte", sans: "sans cuisson" };

function extraitJSON(t) {
  if (t && typeof t === "object") return t;
  const s = String(t || "");
  const a = s.indexOf("{"), b = s.lastIndexOf("}");
  if (a < 0 || b < 0) return null;
  return safeParse(s.slice(a, b + 1));
}

async function recetteIA(env, body) {
  const frigo = String(body.frigo || "").slice(0, 600);
  const mode = MODES_IA[body.mode] ? body.mode : "poele";
  const p = Math.min(12, Math.max(1, parseInt(body.personnes, 10) || 2));
  const cat = body.cat === "sucre" ? "sucré (dessert ou goûter)" : "salé (plat)";
  const envies = String(body.envies || "").slice(0, 200);
  const sys = `Tu es un cuisinier français. Tu inventes UNE recette simple, réaliste et bonne, en français, avec surtout les ingrédients donnés (tu peux ajouter des basiques : sel, poivre, huile, épices, oignon, ail, beurre, farine, lait, œufs).
Réponds UNIQUEMENT avec un objet JSON valide, sans texte autour, au format exact :
{"t":"titre","cat":"sale ou sucre","tps":minutes,"tags":["mot"],"img":"nom du plat en anglais","ing":[["Nom ingrédient",quantité_nombre,"unité","rayon"]],"prep":["étape"],"etapes":["étape de cuisson"]}
Unités autorisées : g, ml, pc, cs, cc, gousse, tranche, pincée. Rayons : f (fruits et légumes), v (viandes), c (crèmerie et œufs), e (épicerie), s (surgelés), b (boulangerie).
Les quantités sont pour ${p} personne(s). Pas de poisson cuit.`;
  const usr = `Ce que j'ai : ${frigo}
Type : ${cat}. Appareil de cuisson : ${MODES_IA[mode]}.${mode === "mc" ? " Écris les étapes au format Monsieur Cuisine : « durée / température / sens inverse / vitesse »." : ""}${envies ? " Envies : " + envies + "." : ""}`;
  const modeles = ["@cf/meta/llama-3.3-70b-instruct-fp8-fast", "@cf/meta/llama-3.1-8b-instruct-fast"];
  let r = null, derniere = null;
  for (const m of modeles) {
    try {
      const out = await env.AI.run(m, {
        messages: [{ role: "system", content: sys }, { role: "user", content: usr }],
        max_tokens: 1400, temperature: 0.6,
      });
      r = extraitJSON(out && (out.response ?? out));
      if (r && r.t && Array.isArray(r.ing) && r.ing.length) break;
      r = null;
    } catch (e) { derniere = e; }
  }
  if (!r) throw new Error("L'IA n'a pas réussi à créer la recette" + (derniere ? " (" + derniere.message + ")" : ""));
  const unites = ["g", "ml", "pc", "cs", "cc", "gousse", "tranche", "pincée"];
  const ing = r.ing.slice(0, 30).map((x) => {
    const [nom, q, u, ry] = Array.isArray(x) ? x : [x.nom || x.name, x.q || x.quantite, x.u || x.unite, x.rayon];
    return [String(nom || "").slice(0, 80), Number(q) || 1, unites.includes(u) ? u : "pc", "fvcesb".includes(ry) && ry ? ry : "e"];
  }).filter((x) => x[0]);
  return {
    id: "ia-" + Date.now().toString(36),
    t: String(r.t).slice(0, 120),
    cat: r.cat === "sucre" ? "sucre" : body.cat === "sucre" ? "sucre" : "sale",
    type: "ia", modes: [mode], p, tps: Number(r.tps) || null,
    img: String(r.img || r.t).slice(0, 80),
    tags: (Array.isArray(r.tags) ? r.tags : []).map(String).slice(0, 6).concat(["ia"]),
    ing,
    prep: (Array.isArray(r.prep) ? r.prep : []).map(String).slice(0, 12),
    c: { [mode]: (Array.isArray(r.etapes) ? r.etapes : []).map(String).slice(0, 15) },
    ia: true,
  };
}

// ---------- Recette vue sur Instagram / TikTok : texte collé ou dicté, et/ou capture d'écran ----------
async function texteDeCapture(env, dataUrl) {
  const b64 = String(dataUrl || "").split(",")[1];
  if (!b64) return "";
  const octets = [...Uint8Array.from(atob(b64), (c) => c.charCodeAt(0))];
  const modele = "@cf/meta/llama-3.2-11b-vision-instruct";
  const demande = { messages: [{ role: "user", content: "Recopie tout le texte visible sur cette image (titre, ingrédients avec quantités, étapes). Si c'est un plat sans texte, décris précisément le plat et ses ingrédients visibles. Réponds en français." }], image: octets, max_tokens: 900 };
  try {
    const r = await env.AI.run(modele, demande);
    return String(r.response || "");
  } catch (e) {
    if (/agree/i.test(String(e && e.message))) {
      await env.AI.run(modele, { prompt: "agree" }).catch(() => {});
      const r = await env.AI.run(modele, demande);
      return String(r.response || "");
    }
    throw e;
  }
}

// TikTok fournit officiellement le texte de la description d'une vidéo (oEmbed), sans connexion.
async function infosTikTok(lien) {
  try {
    let url = lien;
    if (/vm\.tiktok\.com|vt\.tiktok\.com|tiktok\.com\/t\//.test(url)) {
      const r = await fetch(url, { redirect: "manual", headers: { "User-Agent": "Mozilla/5.0" } });
      const loc = r.headers.get("location"); if (loc) url = loc.split("?")[0];
    }
    const r = await fetch("https://www.tiktok.com/oembed?url=" + encodeURIComponent(url), { headers: { "User-Agent": "Mozilla/5.0" } });
    if (!r.ok) return null;
    const j = await r.json();
    return { titre: String(j.title || ""), auteur: String(j.author_name || ""), vignette: /^https:\/\//.test(j.thumbnail_url || "") ? j.thumbnail_url : null };
  } catch { return null; }
}

async function recetteDepuisTexte(env, body) {
  let texte = String(body.texte || "").slice(0, 4000);
  let vignette = null;
  const lienBrut = String(body.lien || "") || (texte.match(/https:\/\/\S*tiktok\.com\S*/) || [""])[0];
  const lienYT = String(body.lien || "") || (texte.match(/https:\/\/\S*(youtube\.com|youtu\.be)\S*/) || [""])[0];
  if (/tiktok\.com/.test(lienBrut)) {
    const t = await infosTikTok(lienBrut.trim());
    if (t && t.titre) { texte += "\n\n[Description de la vidéo TikTok" + (t.auteur ? " de " + t.auteur : "") + "]\n" + t.titre.slice(0, 3000); vignette = t.vignette; }
  } else if (/youtube\.com|youtu\.be/.test(lienYT)) {
    try {
      const r = await fetch("https://www.youtube.com/oembed?format=json&url=" + encodeURIComponent(lienYT.trim()));
      if (r.ok) { const j = await r.json(); if (j.title) { texte += "\n\n[Titre de la vidéo YouTube]\n" + String(j.title).slice(0, 300) + "\n(Seul le titre est disponible : propose la recette classique correspondante.)"; vignette = /^https:\/\//.test(j.thumbnail_url || "") ? j.thumbnail_url : null; } }
    } catch {}
  }
  if (body.image) {
    let echec = null;
    const lu = await texteDeCapture(env, body.image).catch((e) => { echec = e; return ""; });
    if (lu) texte += "\n\n[Texte lu sur la capture d'écran]\n" + lu.slice(0, 3000);
    else {
      await noterErreur(env, "relais /api/ajout capture", echec ? String(echec.stack || echec) : "Capture lue mais aucun texte renvoyé", "", "");
      if (texte.replace(/https?:\/\/\S+/g, "").trim().length < 10) throw new Error("Colle la recette en texte : la capture d'écran n'a pas pu être lue" + (echec ? " (" + String(echec.message || echec).slice(0, 120) + ")" : ""));
    }
  }
  const utile = texte.replace(/https?:\/\/\S+/g, "").trim();
  if (utile.length < 10) throw new Error(/tiktok|instagram/i.test(texte + lienBrut) ? "La vidéo ne contient pas la recette en description. Fais une capture d'écran du moment où la recette s'affiche, ou dicte-la" : "Colle ou dicte la recette, ou ajoute une capture d'écran");
  const sys = `Tu transformes une recette vue sur un réseau social (texte brouillon, collé ou dicté, parfois lu sur une capture) en fiche recette propre, en français.
Garde les ingrédients et quantités indiqués ; si une quantité manque, mets une quantité raisonnable. Complète les étapes manquantes de façon réaliste. Indique les appareils possibles parmi : mc (Monsieur Cuisine), air (air fryer), four, poele, sans. Donne pour chaque appareil indiqué ses étapes de cuisson (format Monsieur Cuisine : « durée / température / sens inverse / vitesse »).
Réponds UNIQUEMENT avec un objet JSON valide :
{"t":"titre","cat":"sale ou sucre","p":nombre_de_portions,"tps":minutes,"tags":["mot"],"img":"nom du plat en anglais","ing":[["Nom",quantité_nombre,"unité","rayon"]],"prep":["étape commune"],"c":{"four":["étape"]}}
Unités : g, ml, pc, cs, cc, gousse, tranche, pincée. Rayons : f, v, c, e, s, b.`;
  const modeles = ["@cf/meta/llama-3.3-70b-instruct-fp8-fast", "@cf/meta/llama-3.1-8b-instruct-fast"];
  let r = null, derniere = null;
  for (const m of modeles) {
    try {
      const out = await env.AI.run(m, { messages: [{ role: "system", content: sys }, { role: "user", content: texte }], max_tokens: 1800, temperature: 0.3 });
      r = extraitJSON(out && (out.response ?? out));
      if (r && r.t && Array.isArray(r.ing) && r.ing.length) break;
      r = null;
    } catch (e) { derniere = e; }
  }
  if (!r) throw new Error("L'IA n'a pas réussi à lire la recette" + (derniere ? " (" + derniere.message + ")" : ""));
  const unites = ["g", "ml", "pc", "cs", "cc", "gousse", "tranche", "pincée"];
  const ing = r.ing.slice(0, 40).map((x) => {
    const [nom, q, u, ry] = Array.isArray(x) ? x : [x.nom || x.name, x.q || x.quantite, x.u || x.unite, x.rayon];
    return [String(nom || "").slice(0, 80), Number(q) || 1, unites.includes(u) ? u : "pc", "fvcesb".includes(ry) && ry ? ry : "e"];
  }).filter((x) => x[0]);
  const c = {};
  for (const k of ["mc", "air", "four", "poele", "sans"]) if (r.c && Array.isArray(r.c[k]) && r.c[k].length) c[k] = r.c[k].map(String).slice(0, 15);
  if (!Object.keys(c).length) c.poele = ["Cuire selon la recette d'origine."];
  const lien = /^https:\/\//.test(String(body.lien || "")) ? String(body.lien).slice(0, 300) : null;
  return {
    id: "ajout-" + Date.now().toString(36),
    t: String(r.t).slice(0, 120), cat: r.cat === "sucre" ? "sucre" : "sale", type: "ajoutée",
    modes: Object.keys(c), p: Math.min(12, Math.max(1, parseInt(r.p, 10) || 2)), tps: Number(r.tps) || null,
    img: String(r.img || r.t).slice(0, 80),
    tags: (Array.isArray(r.tags) ? r.tags : []).map(String).slice(0, 6).concat(["ajoutée"]),
    ing, prep: (Array.isArray(r.prep) ? r.prep : []).map(String).slice(0, 12), c,
    source: lien || (/^https:\/\//.test(lienBrut) ? lienBrut.slice(0, 300) : null), photo: body.image ? undefined : vignette || undefined, ia: true, ajout: true,
  };
}

export default {
  async fetch(req, env) {
    // Appli « Ma santé » : routes et base séparées (voir sante.js)
    if (new URL(req.url).pathname.startsWith("/sante/")) return sante(req, env);
    if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
    const url = new URL(req.url);
    const p = url.pathname;

    try {
      if (p === "/" || p === "/api/health") {
        const r = await rev(env);
        const err = await env.DB.prepare("SELECT COUNT(*) n FROM erreurs WHERE traitee=0").first().catch(() => ({ n: -1 }));
        return json(req, { ok: true, service: "recettes-relais", rev: r, base: "ok", erreurs_a_traiter: err ? err.n : -1 });
      }

      if (p === "/api/setup" && req.method === "POST") {
        const body = await req.json();
        const pin = String(body.pin || "");
        if (pin.length < 4) return json(req, { error: "Code trop court" }, 400);
        const existing = await getMeta(env, "pin_hash");
        if (existing) {
          return json(req, { ok: (await sha(pin)) === existing, existing: true });
        }
        await env.DB.prepare("INSERT INTO meta (k,v) VALUES ('pin_hash',?)").bind(await sha(pin)).run();
        return json(req, { ok: true, created: true });
      }

      if (p === "/api/log" && req.method === "POST") {
        const body = await req.json().catch(() => ({}));
        console.log("ERREUR APPLI", JSON.stringify(body).slice(0, 800));
        await noterErreur(env, "appli", body.msg, body.ua, body.v);
        return json(req, { ok: true });
      }

      // Photos de plats générées par l'IA (Workers AI, offre gratuite) : lecture publique, en cache
      const mIng = p.match(/^\/ing\/([a-z0-9-]{1,60})\.jpg$/);
      if (mIng && (req.method === "GET" || req.method === "HEAD")) {
        await tablePhotos(env);
        const r = await env.DB.prepare("SELECT img FROM ingphotos WHERE id=?").bind(mIng[1]).first();
        if (!r) return new Response("", { status: 404, headers: cors(req) });
        const bin = Uint8Array.from(atob(r.img), (c) => c.charCodeAt(0));
        return new Response(bin, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "public, max-age=31536000, immutable", ...cors(req) } });
      }
      const mPhoto = p.match(/^\/photo\/([a-z0-9-]{1,80})\.jpg$/);
      if (mPhoto && (req.method === "GET" || req.method === "HEAD")) {
        await tablePhotos(env);
        const r = await env.DB.prepare("SELECT img FROM photos WHERE id=?").bind(mPhoto[1]).first();
        if (!r) return new Response("", { status: 404, headers: cors(req) });
        const bin = Uint8Array.from(atob(r.img), (c) => c.charCodeAt(0));
        return new Response(bin, { headers: { "Content-Type": "image/jpeg", "Cache-Control": "public, max-age=31536000, immutable", ...cors(req) } });
      }

      const auth = await checkPin(req, env);
      if (auth === "setup") return json(req, { error: "setup" }, 428);
      if (auth !== "ok") return json(req, { error: "Code famille incorrect" }, 401);

      if (p === "/api/rev") return json(req, { rev: await rev(env) });
      if (p === "/api/state") return json(req, await state(env));

      if (p === "/api/ops" && req.method === "POST") {
        const body = await req.json();
        const n = await applyOps(env, Array.isArray(body.ops) ? body.ops : []);
        return json(req, { ok: true, applied: n, rev: await rev(env) });
      }

      if (p === "/api/import" && req.method === "POST") {
        const body = await req.json();
        let src = body.recipe;
        if (typeof src === "string") src = safeParse(src);
        const rec = normalizeImport(src, body.url);
        if (!rec) return json(req, { error: "Aucune fiche recette trouvée sur cette page" }, 422);
        await env.DB.prepare(
          "INSERT INTO imports (id,data,who,ts) VALUES (?,?,?,?) ON CONFLICT(id) DO UPDATE SET data=excluded.data, ts=excluded.ts"
        )
          .bind(rec.id, JSON.stringify(rec), String(body.who || ""), Date.now())
          .run();
        await bump(env);
        return json(req, { ok: true, titre: rec.titre });
      }

      if (p === "/api/question" && req.method === "POST") {
        const body = await req.json();
        const rc = body.recette || {};
        const sys = `Tu es un cuisinier français bienveillant qui aide pendant la préparation d'une recette. Réponds en français, de façon courte, concrète et pratique (2 à 6 phrases, ou une petite liste si utile). Si on te demande une substitution, propose-la avec les quantités. Pour un Monsieur Cuisine, donne les réglages au format « durée / température / vitesse ».
Recette : ${String(rc.titre || "").slice(0, 120)} pour ${parseInt(rc.personnes, 10) || 2} personne(s), appareil : ${String(rc.appareil || "").slice(0, 40)}.
Ingrédients : ${(rc.ingredients || []).slice(0, 40).map(String).join(" ; ").slice(0, 2000)}
Étapes : ${(rc.etapes || []).slice(0, 30).map((e, i) => i + 1 + ". " + e).join(" ").slice(0, 3000)}`;
        const msgs = (Array.isArray(body.messages) ? body.messages : []).slice(-8)
          .filter((m) => m && (m.role === "user" || m.role === "assistant") && m.content)
          .map((m) => ({ role: m.role, content: String(m.content).slice(0, 1000) }));
        if (!msgs.length || msgs[msgs.length - 1].role !== "user") return json(req, { error: "Question vide" }, 400);
        const flux = await env.AI.run("@cf/meta/llama-3.3-70b-instruct-fp8-fast", {
          messages: [{ role: "system", content: sys }, ...msgs], max_tokens: 600, temperature: 0.4, stream: true,
        });
        return new Response(flux, { headers: { "Content-Type": "text/event-stream; charset=utf-8", "Cache-Control": "no-cache", ...cors(req) } });
      }

      if (p === "/api/ingphoto" && req.method === "POST") {
        const b = await req.json();
        const id = String(b.id || "");
        if (!/^[a-z0-9-]{1,60}$/.test(id)) return json(req, { error: "id" }, 400);
        await tablePhotos(env);
        if (await env.DB.prepare("SELECT 1 FROM ingphotos WHERE id=?").bind(id).first()) return json(req, { ok: true, deja: true });
        // 2e temps : l'appli renvoie l'image réduite (légère) et on la garde
        if (b.image) {
          const img = String(b.image).replace(/^data:image\/jpeg;base64,/, "");
          if (img.length > 400000 || !/^[A-Za-z0-9+/=]+$/.test(img)) return json(req, { error: "image" }, 400);
          await env.DB.prepare("INSERT OR REPLACE INTO ingphotos (id,img,jour,ts) VALUES (?,?,?,?)").bind(id, img, new Date().toISOString().slice(0, 10), Date.now()).run();
          return json(req, { ok: true });
        }
        if (!(await imageAutorisee(env, "ing", 40))) return json(req, { error: "quota du jour atteint" }, 429);
        const nom = String(b.nom || id).slice(0, 80);
        const prompt = `Minimalist studio photograph of a single grocery ingredient: "${nom}" (French name). Realistic, the raw ingredient as bought, centered, isolated on a pure white background, soft natural shadow, high detail, square. No text, no label, no brand, no plate, no hands.`;
        let out;
        try { out = await env.AI.run("@cf/black-forest-labs/flux-1-schnell", { prompt, steps: 4 }); }
        catch (e) { if (/8007|NSFW/.test(String(e && e.message))) return json(req, { error: "image refusée par le filtre" }, 422); throw e; }
        if (!out || !out.image) return json(req, { error: "génération impossible" }, 502);
        return json(req, { ok: true, image: out.image });
      }

      if (p === "/api/photo" && req.method === "POST") {
        const b = await req.json();
        const id = String(b.id || "");
        if (!/^[a-z0-9-]{1,80}$/.test(id)) return json(req, { error: "id" }, 400);
        await tablePhotos(env);
        if (await env.DB.prepare("SELECT 1 FROM photos WHERE id=?").bind(id).first()) return json(req, { ok: true, deja: true });
        // 2e temps : l'appli renvoie l'image réduite (légère) et on la garde
        if (b.image) {
          const img = String(b.image).replace(/^data:image\/jpeg;base64,/, "");
          if (img.length > 400000 || !/^[A-Za-z0-9+/=]+$/.test(img)) return json(req, { error: "image" }, 400);
          await env.DB.prepare("INSERT OR REPLACE INTO photos (id,img,jour,ts) VALUES (?,?,?,?)").bind(id, img, new Date().toISOString().slice(0, 10), Date.now()).run();
          return json(req, { ok: true });
        }
        // garde-fou : 50 photos de plats + 40 ingrédients par jour (~77 et ~58 neurones par image, 10 000 offerts par jour)
        if (!(await imageAutorisee(env, "plat", 50))) return json(req, { error: "quota du jour atteint" }, 429);
        const titre = String(b.titre || "").slice(0, 120), ing = String(b.ingredients || "").slice(0, 200);
        const prompt = `Professional food photography of the French home-cooked dish "${titre}", made with ${ing}. Served on a plate on a rustic wooden table, natural daylight, appetizing, realistic, close-up three-quarter view, shallow depth of field. No text, no people, no hands.`;
        let out;
        try { out = await env.AI.run("@cf/black-forest-labs/flux-1-schnell", { prompt, steps: 6 }); }
        catch (e) { if (/8007|NSFW/.test(String(e && e.message))) return json(req, { error: "image refusée par le filtre" }, 422); throw e; }
        if (!out || !out.image) return json(req, { error: "génération impossible" }, 502);
        return json(req, { ok: true, image: out.image });
      }

      if (p === "/api/pin" && req.method === "POST") {
        const body = await req.json();
        const nouveau = String(body.nouveau || "");
        if (!/^\d{4}$/.test(nouveau)) return json(req, { error: "Le code doit faire 4 chiffres" }, 400);
        await env.DB.prepare("UPDATE meta SET v=? WHERE k='pin_hash'").bind(await sha(nouveau)).run();
        return json(req, { ok: true });
      }

      if (p === "/api/import-lien" && req.method === "POST") {
        const body = await req.json();
        const rec = await recetteDepuisLien(body.url);
        // Conversion par l'IA au format de l'appli (ingrédients chiffrés, appareils, calories, courses).
        // Si l'IA n'est pas disponible (quota du jour), on garde la recette telle quelle.
        try {
          const texte = `${rec.titre}\nPour ${rec.portions} personne(s).\nIngrédients :\n${rec.ingredients_bruts.join("\n")}\nÉtapes :\n${rec.etapes.map((e, i) => i + 1 + ". " + e).join("\n")}`;
          const conv = await recetteDepuisTexte(env, { texte, lien: rec.source });
          return json(req, { ok: true, recette: { ...conv, id: rec.id, t: rec.titre.replace(/\s*:\s*la meilleure recette.*$/i, "").slice(0, 120), cat: rec.categorie, p: conv.p || rec.portions, photo: rec.photo || undefined, photoSite: !!rec.photo, source: rec.source, tags: conv.tags.filter((x) => x !== "ajoutée").concat(["importée"]) } });
        } catch (e) {
          return json(req, { ok: true, recette: rec, brute: true });
        }
      }

      if (p === "/api/ajout" && req.method === "POST") {
        const body = await req.json();
        const rec = await recetteDepuisTexte(env, body);
        return json(req, { ok: true, recette: rec });
      }

      if (p === "/api/frigo" && req.method === "POST") {
        const body = await req.json();
        const rec = await recetteIA(env, body);
        return json(req, { ok: true, recette: rec });
      }

      return json(req, { error: "Introuvable" }, 404);
    } catch (e) {
      console.log("ERREUR RELAIS", p, String(e && e.stack || e));
      // Limite gratuite de l'IA atteinte (4006) ou IA momentanément saturée (3040) : pas un bug, on prévient sans remplir le journal
      if (/\b4006\b/.test(String(e && e.message))) return json(req, { error: "L'IA gratuite a atteint sa limite du jour, réessaie demain." }, 429);
      if (/\b3040\b/.test(String(e && e.message))) return json(req, { error: "L'IA est saturée, réessaie dans un instant." }, 503);
      if (!/Colle |La vidéo ne contient pas|Question vide/.test(String(e && e.message))) await noterErreur(env, "relais " + p, String(e && e.stack || e), req.headers.get("User-Agent"), "");
      return json(req, { error: String(e && e.message || "Erreur du relais"), detail: String(e && e.message) }, 500);
    }
  },
};
