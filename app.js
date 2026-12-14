{
// ---------- Outils ----------
const $ = (s) => document.querySelector(s);
const $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const norm = (s) => String(s || "").toLowerCase().replace(/œ/g, "oe").normalize("NFD").replace(/[̀-ͯ]/g, "");
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
const LS = {
  get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
};
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
function toast(msg) { const t = $("#toast"); t.textContent = msg; t.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => (t.hidden = true), 2400); }
const fmt = (x, d = 0) => (x == null ? "–" : Number(x).toFixed(d).replace(".", ","));

const MODES = { mc: "Monsieur Cuisine", air: "Air fryer", four: "Four", poele: "Poêle / cocotte", sans: "Sans cuisson" };
const RAYONS = { f: "Fruits et légumes", v: "Viandes et charcuterie", c: "Crèmerie et œufs", b: "Boulangerie", e: "Épicerie", s: "Surgelés", x: "Divers" };
const ORDRE_RAYONS = ["f", "v", "c", "b", "e", "s", "x"];
const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
const ICO = {
  coeur: '<svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
  check: '<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
};

// ---------- Icônes d'ingrédients (Fluent Emoji 3D, licence MIT) ----------
const ICONES = [
  [/mais (en boite|doux)|^mais/, "ear-of-corn"], [/lait de coco|noix de coco/, "coconut"], [/beurre de cacahuete|cacahuete/, "peanuts"],
  [/poulet|volaille|dinde|canard|pintade|ailes?\b|cuisses?\b|pilons?/, "poultry-leg"],
  [/lardon|bacon|jambon|chorizo|bresaola|coppa|pancetta/, "bacon"],
  [/saucisse|merguez|chipolata|knack|strasbourg/, "meat-on-bone"],
  [/boeuf|steak|veau|porc|agneau|rumsteck|paleron|travers|roti|filet mignon|cotes?\b|chair a saucisse|os a moelle|bavette|hache|kebab|gigot/, "cut-of-meat"],
  [/saumon|thon|cabillaud|colin|poisson|sardine|maquereau|truite|merlu/, "fish"], [/crevette|gambas/, "shrimp"],
  [/oeuf|jaune d/, "egg"], [/patate douce|potiron|courge|butternut|citrouille/, "roasted-sweet-potato"],
  [/pommes? de terre|grenaille|gnocchi|frites|puree/, "potato"],
  [/oignon|echalote/, "onion"], [/^ail\b|gousses? d.ail|ail en poudre/, "garlic"], [/carotte|navet|panais|radis|betterave/, "carrot"],
  [/tomate|coulis|ketchup|passata/, "tomato"], [/poivron/, "bell-pepper"], [/piment|chili|espelette|cajun|harissa|tabasco|sriracha/, "hot-pepper"],
  [/champignon/, "mushroom"], [/courgette|concombre|cornichon/, "cucumber"], [/aubergine/, "eggplant"], [/brocoli|chou/, "broccoli"],
  [/haricots verts|petits pois|pois gourmand|edamame|feves/, "pea-pod"], [/haricots|lentilles|pois chiches|flageolet/, "beans"],
  [/salade|epinard|endive|roquette|romaine|poireau|mache|blette|celeri|fenouil|asperge/, "leafy-green"], [/avocat/, "avocado"],
  [/citron|lime/, "lemon"], [/olive/, "olive"], [/gingembre/, "ginger-root"],
  [/basilic|persil|coriandre|ciboulette|thym|laurier|herbes|menthe|aneth|estragon|romarin|bouquet garni|origan|sauge/, "herb"],
  [/nouilles|ramen|vermicelle/, "steaming-bowl"], [/^riz|quinoa|boulgour|ble\b/, "cooked-rice"],
  [/spaghetti|pates|coquillettes|macaroni|penne|tagliatelle|lasagne|fusilli|farfalle|linguine/, "spaghetti"],
  [/galette|tortilla|wrap|pate a pizza|naan|pita|crepe/, "flatbread"], [/pate brisee|pate feuilletee|pate sablee/, "pie"],
  [/pain|baguette|crouton|brioche|burger|bun/, "bread"],
  [/farine|maizena|semoule|flocons|avoine|levure|chapelure|panko|sarrasin|fecule/, "sheaf-of-rice"],
  [/beurre/, "butter"],
  [/yaourt|skyr|fromage blanc|petit suisse|compote/, "bowl-with-spoon"],
  [/emmental|parmesan|cheddar|mozzarella|reblochon|feta|fromage|comte|chevre|raclette|mascarpone|ricotta|gruyere|burrata|boursin|kiri/, "cheese-wedge"],
  [/lait|creme/, "glass-of-milk"], [/sucre|edulcorant|cassonade/, "ice"], [/miel|sirop d.erable/, "honey-pot"],
  [/chocolat|cacao|pepites/, "chocolate-bar"], [/banane/, "banana"], [/^pommes?\b(?! de)/, "red-apple"], [/poire/, "pear"],
  [/fruits rouges|fraise|framboise/, "strawberry"], [/myrtille/, "blueberries"], [/ananas/, "pineapple"], [/mangue/, "mango"],
  [/orange|clementine|mandarine/, "tangerine"], [/peche|abricot|nectarine/, "peach"], [/raisin/, "grapes"], [/kiwi/, "kiwi-fruit"],
  [/noix|amande|noisette|chataigne|pistache|pignon/, "chestnut"], [/^vin\b/, "wine-glass"], [/cafe/, "hot-beverage"],
  [/bouillon|fond de/, "pot-of-food"], [/biscuit|speculoos|boudoir/, "cookie"],
  [/sauce|moutarde|vinaigr|pesto|soja|mayonnaise|capres|gelatine|whey|concentre|huile|nuoc|tahini|houmous/, "jar"],
  [/sel\b|poivre|muscade|cumin|curry|curcuma|cannelle|epice|ras el hanout|garam|tandoori|paprika|vanille|girofle|genievre|sesame|masala/, "salt"],
];
const ICONE_RAYON = { f: "leafy-green", v: "cut-of-meat", c: "glass-of-milk", b: "bread", e: "jar", s: "ice", x: "jar" };
function iconeDe(nom, rayon) {
  const n = norm(nom);
  for (const [re, f] of ICONES) if (re.test(n)) return f;
  return ICONE_RAYON[rayon || rayonDe(nom)] || "jar";
}
// Photo réelle de l'ingrédient (fond blanc, créée une fois par l'IA puis partagée) ; en attendant, l'icône
const VIDES_ING = /\b(rapee?s?|en boite|au naturel|surgele(e|s)?|frais|fraiche|legere|entier|demi.ecreme|en poudre|bien mures?|de la veille|cuit|sans peau|en tranches?|bio|\d+ ?%|grosses?|petite?s?|moyens?|nouveaux|concasse(e|s)?)\b/g;
function cleIng(nom) {
  let n = norm(nom).replace(/\(.*?\)/g, " ").replace(VIDES_ING, " ").replace(/[^a-z ]/g, " ").trim().split(/\s+/).filter((w) => w && !/^(de|du|des|la|le|les|au|aux|a|en|et|d|l)$/.test(w)).slice(0, 4).map((w) => (w.length > 3 ? w.replace(/(s|x)$/, "") : w)).join("-");
  return n.slice(0, 60) || "ingredient";
}
const ingOk = LS.get("ingOk", {}), ingKo = LS.get("ingKo", {}), ingVu = new Set(), fileIng = [];
let ingTourne = false;
async function tournerIng() {
  if (ingTourne) return; ingTourne = true;
  while (fileIng.length) {
    const [k, nom] = fileIng.shift();
    try {
      let ok = (await fetch(API("/ing/" + k + ".jpg"), { method: "HEAD" })).ok;
      if (!ok && pin && navigator.onLine && !ingKo[k] && !quotaIAEpuise()) {
        const st = await genererImage("/api/ingphoto", { id: k, nom }, 220, 0.82);
        if (st === 429) { fileIng.length = 0; break; }
        if (st === 422) { ingKo[k] = 1; LS.set("ingKo", ingKo); }
        ok = st === 200;
      }
      if (ok) { ingOk[k] = 1; LS.set("ingOk", ingOk); $$(`img[data-k="${k}"]`).forEach((im) => { im.src = API("/ing/" + k + ".jpg"); im.classList.add("reel"); }); }
    } catch {}
  }
  ingTourne = false;
}
function srcIng(nom, rayon) {
  const k = cleIng(nom);
  if (ingOk[k]) return [API("/ing/" + k + ".jpg"), k, true];
  if (!ingVu.has(k)) { ingVu.add(k); fileIng.push([k, nom]); setTimeout(tournerIng, 300); }
  return ["ing/" + iconeDe(nom, rayon) + ".png", k, false];
}
const imgIco = (nom, rayon, cls = "ico") => { const [u, k, r] = srcIng(nom, rayon); return `<img class="${cls}${r ? " reel" : ""}" data-k="${k}" src="${u}" alt="" loading="lazy">`; };

// ---------- État ----------
let RECETTES = [];
let NUT = null;
let S = LS.get("etat", { rev: -1, items: [], ideas: [], history: [], imports: [], favs: [] });
S.favs = S.favs || [];
let moi = LS.get("moi", null);
let pin = LS.get("pin", null);
const F = { q: "", tri: "pert", cache: false, sel: { plat: [], viande: [], accomp: [], mode: [], temps: [], cat: [] } };
let semaineOffset = 0, moisOffset = 0;
let modeSelect = false;
const choisies = new Set();
let selN = LS.get("personnes", 2);
const iaTemp = {};

// ---------- Remontée d'erreurs (pour diagnostiquer à distance) ----------
const dejaSignale = new Set();
function signaler(msg, silencieux) {
  if (dejaSignale.has(msg) || dejaSignale.size > 30) return; dejaSignale.add(msg);
  if (!silencieux) try { toast("Erreur : " + String(msg).slice(0, 120)); } catch {}
  try { fetch((window.RELAIS || "") + "/api/log", { method: "POST", headers: { "Content-Type": "application/json", "X-Pin": LS.get("pin", "") || "" }, body: JSON.stringify({ msg: String(msg).slice(0, 500), ua: navigator.userAgent, v: "11" }) }).catch(() => {}); } catch {}
}
window.addEventListener("error", (e) => signaler((e.message || "erreur") + " @" + (e.lineno || "?")));
window.addEventListener("unhandledrejection", (e) => signaler("promesse : " + (e.reason && e.reason.message || e.reason)));

// ---------- Réseau ----------
const API = (p) => (window.RELAIS || "").replace(/\/$/, "") + p;
async function api(p, body) {
  const r = await fetch(API(p), {
    method: body ? "POST" : "GET",
    headers: { "Content-Type": "application/json", "X-Pin": pin || "" },
    body: body ? JSON.stringify(body) : undefined,
  });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) { const e = new Error(j.error || "Erreur"); e.status = r.status; throw e; }
  return j;
}
function setSync(c) { $("#sync").className = "sync " + c; }
async function charger(force) {
  if (!pin) return;
  try {
    if (attente.length) { await envoyer(); if (attente.length) return; }
    const { rev } = await api("/api/rev");
    if (force || rev !== S.rev) {
      const neuf = await api("/api/state"); neuf.favs = neuf.favs || [];
      if (attente.length) return;
      S = neuf; LS.set("etat", S); idxHisto = null;
      rendreTout();
    }
    majReseau();
  } catch (e) {
    majReseau(); setSync("err");
    if (e.status === 401 || e.status === 428) { pin = null; LS.set("pin", null); ouvrirSetup(); }
  }
}
// File d'attente des modifications : gardée sur le téléphone tant que le réseau manque.
let attente = LS.get("attente", []);
let envoiEnCours = false;
function ops(liste) {
  for (const o of liste) appliquerLocal(o);
  attente.push(...liste);
  LS.set("attente", attente); LS.set("etat", S); idxHisto = null;
  rendreTout();
  envoyer();
}
async function envoyer() {
  if (envoiEnCours || !attente.length || !pin) return majReseau();
  envoiEnCours = true;
  const lot = attente.slice(0, 150);
  try {
    const r = await api("/api/ops", { ops: lot });
    attente = attente.slice(lot.length); LS.set("attente", attente);
    S.rev = r.rev; LS.set("etat", S);
    envoiEnCours = false;
    if (attente.length) return envoyer();
  } catch { envoiEnCours = false; }
  majReseau();
}
function majReseau() {
  const horsLigne = !navigator.onLine || (attente.length && !envoiEnCours);
  setSync(horsLigne ? "err" : "ok");
  const b = $("#bandeau-hl");
  if (b) {
    b.hidden = !horsLigne;
    b.textContent = attente.length
      ? `Hors connexion : ${attente.length} modification${attente.length > 1 ? "s" : ""} en attente, envoi automatique au retour du réseau.`
      : "Hors connexion : tu peux utiliser la liste, elle se synchronisera au retour du réseau.";
  }
}
window.addEventListener("online", () => { envoyer(); charger(); });
window.addEventListener("offline", majReseau);
function appliquerLocal(o) {
  const t = S[o.table];
  if (!t) return;
  if (o.action === "delete") S[o.table] = t.filter((r) => r.id !== o.id);
  else if (o.action === "upsert") { const i = t.findIndex((r) => r.id === o.row.id); if (i >= 0) t[i] = { ...t[i], ...o.row }; else t.push(o.row); }
  else if (o.action === "clear_done") S.items = t.filter((r) => !r.done);
}
setInterval(() => { if (document.visibilityState === "visible" && !qEnCours) charger(); }, 5000);
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") charger(); });

// ---------- Nutrition (même calcul que scripts/nutrition.py) ----------
let regles = null;
function cleAlim(nom) {
  if (!NUT) return [null, 0];
  regles = regles || NUT.regles.map(([m, k, pc]) => [new RegExp(m), k, pc]);
  const n = norm(nom);
  for (const [re, k, pc] of regles) if (re.test(n)) return [k, pc];
  return [null, 0];
}
const CLES_NUT = ["kcal", "prot", "gluc", "sucres", "lip", "ags", "fib", "sel"];
function poidsRecette(r) { let g = 0; for (const [nom, q, u] of r.ing || []) g += grammes(nom, q, u) || 0; return g; }
function ajouter100(r) {
  // Valeurs pour 100 g de plat (poids cru des ingrédients), déduites des valeurs par personne
  if (!r.n || "c100" in r.n || !NUT) return r.n;
  const poids = r.ing ? poidsRecette(r) : 0, f = poids > 0 ? ((r.p || 1) * 100) / poids : 0;
  r.n.c100 = f ? Object.fromEntries(CLES_NUT.map((k) => [k, +((r.n[k] || 0) * f).toFixed(k === "kcal" ? 0 : k === "sel" ? 2 : 1)])) : null;
  return r.n;
}
function nutrition(r) {
  if (r.n) return ajouter100(r);
  if (!NUT || !r.ing) return null;
  const sp = {}; for (const [k, u, v] of NUT.special) sp[k + "|" + u] = v;
  const tot = [0, 0, 0, 0, 0, 0, 0, 0];
  for (const [nom, q, u] of r.ing) {
    const [k, piece] = cleAlim(nom); if (!k) continue;
    const g = u === "pc" ? q * piece : q * (sp[k + "|" + u] ?? NUT.unite[norm(u)] ?? 0);
    const v = NUT.alim[k]; for (let i = 0; i < 8; i++) tot[i] += (v[i] * g) / 100;
  }
  const p = r.p || 1, x = tot.map((t) => t / p);
  r.n = { kcal: Math.round(x[0]), prot: +x[1].toFixed(1), gluc: +x[2].toFixed(1), sucres: +x[3].toFixed(1), lip: +x[4].toFixed(1), ags: +x[5].toFixed(1), fib: +x[6].toFixed(1), sel: +x[7].toFixed(2) };
  r.kcal = r.n.kcal; r.prot = Math.round(r.n.prot);
  return ajouter100(r);
}

// ---------- Classement viande / accompagnement / type de plat ----------
// Poids approximatif d'un ingrédient en grammes (même logique que la nutrition)
function grammes(nom, q, u) {
  if (!NUT) return u === "g" || u === "ml" ? q : u === "pc" ? q * 100 : q * 15;
  const [k, piece] = cleAlim(nom);
  if (u === "pc") return q * (piece || 100);
  const sp = (NUT.special.find(([kk, uu]) => kk === k && uu === u) || [])[2];
  return q * (sp ?? NUT.unite[norm(u)] ?? 0);
}
const VIANDES = [
  ["poulet", /poulet|volaille|pintade|ailes de poulet|pilons/], ["dinde", /dinde/], ["boeuf", /boeuf|steak|rumsteck|paleron|bavette|hache|gite/],
  ["porc", /porc|lardon|jambon|saucisse|chorizo|travers|chair a saucisse|bacon|knack|strasbourg/], ["veau", /veau/],
  ["agneau", /agneau|gigot|merguez/], ["thon", /thon/], ["poisson", /saumon|cabillaud|colin|poisson|crevette|truite|merlu|gambas/],
];
const PAS_VIANDE = /bouillon|cube|fond de|sauce|jus de|graisse|os a moelle/;
const ACCOMP = [
  ["riz", /^riz/], ["pates", /pates|spaghetti|coquillettes|macaroni|lasagne|nouilles|gnocchi|penne|tagliatelle|fusilli/],
  ["pdt", /pommes? de terre|grenaille|patate/], ["semoule", /semoule|quinoa|boulgour/],
  ["legumineuses", /lentilles|pois chiches|haricots rouges|haricots blancs/],
];
const PLATS = [
  ["quiche", "Quiches", /quiche/], ["tarte", "Tartes salées", /tarte|tartelette|pissaladiere|feuillete/],
  ["gratin", "Gratins", /gratin|parmentier|hachis|lasagne|tartiflette|moussaka/], ["soupe", "Soupes", /soupe|veloute|potage|minestrone|gaspacho/],
  ["salade", "Salades et bowls", /salade|bowl|poke|taboule/], ["pates", "Pâtes", /pates|spaghetti|tagliatelle|coquillettes|penne|carbonara|bolognaise|macaroni|gnocchi|one.pot|lasagne|ravioli/],
  ["riz", "Riz et risottos", /risotto|riz|paella|biryani/], ["wrap", "Burgers, wraps, tacos", /burger|wrap|tacos|fajita|sandwich|croque|quesadilla|kebab|pita|panini|burrito/],
  ["curry", "Currys", /curry|tikka|masala|colombo|tandoori|korma|dahl|butter chicken/], ["mijote", "Plats mijotés", /bourguignon|blanquette|pot.au.feu|daube|mijot|tajine|navarin|carbonnade|cocotte|ragout|chili|choucroute|cassoulet|potee|osso/],
  ["pizza", "Pizzas et flams", /pizza|flammekueche|flam/], ["oeufs", "Œufs et omelettes", /omelette|oeuf|frittata|shakshuka|tortilla espagnole/],
  ["crepe", "Crêpes et galettes", /crepe|galette/], ["cake", "Cakes salés", /cake|muffin/], ["grill", "Viandes grillées et rôties", /brochette|grill|roti|escalope|steak|cote|filet|cordon|nugget|pane|croustillant|airfryer|air fryer/],
];
function profil(r) {
  if (r._pf) return r._pf;
  const noms = (r.ing || []).map((i) => norm(i[0]));
  const p = r.p || 4;
  let v = [];
  if (r.importe) {
    const txt = norm((r.bruts || []).join(" ") + " " + r.t);
    v = VIANDES.filter(([, re]) => re.test(txt)).map(([k]) => k);
  } else {
    const poids = {};
    for (const [nom, q, u] of r.ing || []) {
      const n = norm(nom); if (PAS_VIANDE.test(n)) continue;
      for (const [k, re] of VIANDES) if (re.test(n)) { poids[k] = (poids[k] || 0) + grammes(nom, q, u) / p; break; }
    }
    const max = Math.max(0, ...Object.values(poids));
    const titre = norm(r.t);
    v = Object.keys(poids).filter((k) => poids[k] >= 25 && (poids[k] >= max * 0.35 || VIANDES.find(([kk]) => kk === k)[1].test(titre)));
  }
  const oeufs = (r.ing || []).filter((i) => /^(gros )?oeufs?$/.test(norm(i[0]))).reduce((s, i) => s + i[1], 0) / p;
  if (r.cat === "sale" && (oeufs >= 1.5 || (/oeuf|omelette/.test(norm(r.t)) && oeufs > 0))) v.push("oeufs");
  if (!v.length && r.cat === "sale") v.push("vege");
  const a = ACCOMP.filter(([, re]) => noms.some((n) => re.test(n))).map(([k]) => k);
  const legumes = noms.filter((n) => /courgette|poivron|brocoli|haricots verts|carotte|chou|aubergine|epinard|poireau|endive|potiron|champignon|tomate/.test(n)).length;
  if (legumes >= 2 || r.type === "soupe") a.push("legumes");
  const t = norm(r.t + " " + (r.type || ""));
  const pl = r.cat === "sucre" ? ["dessert"] : PLATS.filter(([, , re]) => re.test(t)).map(([k]) => k);
  return (r._pf = { v, a, pl });
}
// Ingrédients "principaux" (pour la recherche) : ceux qui pèsent dans l'assiette
function principaux(r) {
  if (r._pr) return r._pr;
  const p = r.p || 4;
  const l = (r.ing || []).filter(([nom, q, u]) => {
    const n = norm(nom);
    if (/^(gros )?oeufs?$/.test(n)) return q / p >= 1.5;
    if (PAS_VIANDE.test(n)) return false;
    return grammes(nom, q, u) / p >= 50;
  }).map((i) => norm(i[0]));
  return (r._pr = l.join(" | "));
}

// ---------- Saison (légumes de France, mois 1-12) ----------
const SAISON = [
  [/asperge/, [4, 5, 6]], [/aubergine/, [6, 7, 8, 9]], [/courgette/, [5, 6, 7, 8, 9]], [/poivron/, [6, 7, 8, 9]],
  [/^tomates?$|tomates? cerises?|tomates? fraiches?/, [6, 7, 8, 9]], [/concombre/, [5, 6, 7, 8, 9]], [/haricots verts(?!.*surgel)/, [6, 7, 8, 9]],
  [/petits pois(?!.*surgel)/, [5, 6, 7]], [/^mais(?!.*boite)/, [7, 8, 9]], [/radis/, [4, 5, 6, 7]], [/fenouil/, [6, 7, 8, 9, 10]],
  [/poireau/, [9, 10, 11, 12, 1, 2, 3, 4]], [/chou|choucroute/, [9, 10, 11, 12, 1, 2, 3]], [/endive/, [10, 11, 12, 1, 2, 3, 4]],
  [/navet|panais|topinambour|celeri/, [10, 11, 12, 1, 2, 3]], [/potiron|courge|butternut|citrouille/, [9, 10, 11, 12, 1]],
  [/epinard/, [3, 4, 5, 9, 10, 11]], [/brocoli/, [6, 7, 8, 9, 10, 11]], [/patate douce/, [10, 11, 12, 1, 2, 3]],
  [/fraise/, [5, 6, 7]], [/peche|abricot|nectarine|melon/, [6, 7, 8]], [/pommes?$|poires?$/, [9, 10, 11, 12, 1, 2, 3]],
];
const PLAT_HIVER = /soupe|veloute|gratin|tartiflette|raclette|fondue|choucroute|pot.au.feu|bourguignon|blanquette|daube|mijot|hachis|parmentier|cassoulet|potee|lasagne|chili|carbonnade|curry|risotto/;
const PLAT_ETE = /salade|gaspacho|taboule|poke|bowl|grill|brochette|wrap|froid|carpaccio|tartare/;
function scoreSaison(r) {
  if (r._ss != null) return r._ss;
  const m = new Date().getMonth() + 1;
  let s = 0;
  for (const [nom] of r.ing || []) {
    const n = norm(nom); if (/concasse|coulis|concentre|boite|surgel|seche|sechee|compote/.test(n)) continue;
    for (const [re, mois] of SAISON) if (re.test(n)) { s += mois.includes(m) ? 1 : -2; break; }
  }
  const t = norm(r.t), hiver = [11, 12, 1, 2, 3].includes(m), ete = [6, 7, 8].includes(m);
  if (PLAT_HIVER.test(t)) s += hiver ? 2 : ete ? -1 : 0;
  if (PLAT_ETE.test(t)) s += ete ? 2 : hiver ? -1 : 0;
  return (r._ss = s);
}
function hashJour(id, graine) { let h = 2166136261; for (const c of id + "|" + (graine || today())) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return (h >>> 0) / 4294967296; }

// ---------- Ce qu'on n'aime pas ----------
const AIME_PAS = [
  ["champignons", /champignon/], ["poivrons", /poivron/], ["aubergines", /aubergine/], ["courgettes", /courgette/],
  ["brocoli, chou-fleur", /brocoli|chou-fleur/], ["chou, choucroute", /^chou\b(?!-fleur)|choucroute/], ["épinards", /epinard/], ["poireaux", /poireau/],
  ["endives", /endive/], ["navets", /navet/], ["potiron, courge", /potiron|courge|butternut/], ["petits pois", /petits pois/],
  ["lentilles", /lentille/], ["pois chiches", /pois chiche/], ["haricots rouges", /haricots rouges/], ["olives", /olive(s)?$|olives? (vertes|noires)/],
  ["câpres", /capre/], ["coriandre", /coriandre/], ["lait de coco", /lait de coco/], ["curry, épices indiennes", /curry|garam|tandoori|tikka|masala|curcuma/],
  ["piment, plats épicés", /piment|chili|harissa|cajun/], ["fromages forts", /reblochon|roquefort|bleu|maroilles|munster|raclette/], ["chèvre", /chevre/],
  ["porc, lardons, charcuterie", /porc|lardon|jambon|chorizo|saucisse|travers|bacon/], ["veau", /veau/], ["agneau", /agneau|merguez/],
  ["thon", /thon/], ["saumon, poisson", /saumon|cabillaud|colin|poisson|truite/], ["crevettes", /crevette|gambas/], ["os à moelle, abats", /os a moelle|foie|abat|rognon/],
  ["oignon", /oignon|echalote/], ["ail", /^ail\b|gousses? d.ail|ail en poudre/], ["vin dans les plats", /^vin\b/], ["crème", /creme/],
];
let aimePasCache = null;
function aimePasRe() {
  if (aimePasCache) return aimePasCache;
  const k = LS.get("aimePas", []);
  const libre = norm(LS.get("exclus", "")).split(/[,;]+/).map((x) => x.trim()).filter((x) => x.length > 1);
  return (aimePasCache = [...AIME_PAS.filter(([n]) => k.includes(n)).map(([, re]) => re), ...libre.map((x) => new RegExp(x.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")))]);
}
function evitee(r) {
  const res = aimePasRe(); if (!res.length) return false;
  const noms = (r.ing || []).map((i) => norm(i[0])).concat((r.bruts || []).map(norm));
  return res.some((re) => noms.some((n) => re.test(n)));
}

// ---------- Photos (Wikimedia Commons, libres de droits) ----------
const photos = LS.get("photos", {});
const enCours = {};
const urlOk = (u) => /^https:\/\//.test(u || "") || /^data:image\/(jpeg|png|webp);base64,/.test(u || "");
function photoPour(r) {
  // Recette importée d'un site (Marmiton…) : sa vraie photo. Sinon, photo créée par l'IA.
  if ((r.importe || r.photoSite) && /^https:\/\//.test(r.photo || "")) return Promise.resolve({ url: r.photo });
  return photoIA(r);
}
// L'IA crée une grande image : on la réduit sur le téléphone avant de la garder (photos légères)
function reduire64(b64, max, q) {
  return new Promise((ok, ko) => {
    const im = new Image();
    im.onload = () => { const k = Math.min(1, max / Math.max(im.width, im.height)); const c = document.createElement("canvas"); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k); c.getContext("2d").drawImage(im, 0, 0, c.width, c.height); ok(c.toDataURL("image/jpeg", q)); };
    im.onerror = ko; im.src = "data:image/jpeg;base64," + b64;
  });
}
// Quota gratuit d'IA du jour épuisé (le relais répond 429) : plus aucune demande d'image avant le lendemain
// (le quota de Cloudflare repart à minuit UTC), au lieu de redemander à chaque vignette affichée.
const jourUTC = () => new Date().toISOString().slice(0, 10);
const quotaIAEpuise = () => LS.get("iaQuota", "") === jourUTC();
let fileImages = Promise.resolve();
function genererImage(ep, corps, max, q) {
  // Une seule génération à la fois : dès qu'un 429 arrive, les suivantes s'arrêtent sans appeler le relais
  const t = fileImages.then(() => genererImage1(ep, corps, max, q)).catch(() => 500);
  fileImages = t.then(() => {}, () => {});
  return t;
}
async function genererImage1(ep, corps, max, q) {
  if (quotaIAEpuise()) return 429;
  const post = (b) => fetch(API(ep), { method: "POST", headers: { "Content-Type": "application/json", "X-Pin": pin }, body: JSON.stringify(b) });
  const r = await post(corps);
  if (r.status === 429) { LS.set("iaQuota", jourUTC()); return 429; }
  if (!r.ok) return r.status;
  const j = await r.json(); if (j.deja) return 200;
  if (!j.image) return 500;
  // Le relais refuse les images de plus de 400 000 caractères : on recompresse si besoin pour ne pas perdre l'image créée
  let petit = await reduire64(j.image, max, q);
  if (petit.length > 380000) petit = await reduire64(j.image, Math.round(max * 0.8), 0.7);
  const st = (await post({ id: corps.id, image: petit })).status;
  if (st !== 200) signaler("photo IA non enregistrée " + ep + " " + st, true);
  return st;
}
// Pas de vraie photo vérifiée : photo du plat créée par l'IA (une seule fois, puis gardée par le relais)
const iaEnCours = {}, photoKo = LS.get("photoKo", {});
function photoIA(r) {
  const url = API("/photo/" + r.id + ".jpg");
  if (LS.get("photoIA2", {})[r.id]) return Promise.resolve({ url });
  if (iaEnCours[r.id]) return iaEnCours[r.id];
  return (iaEnCours[r.id] = fetch(url, { method: "HEAD" }).then(async (x) => {
    if (!x.ok) {
      if (!pin || !navigator.onLine || quotaIAEpuise() || photoKo[r.id]) return null;
      const st = await genererImage("/api/photo", { id: r.id, titre: r.t, ingredients: resumeIng(r) || (r.bruts || []).slice(0, 4).join(", ") }, 900, 0.8);
      if (st === 422) { photoKo[r.id] = 1; LS.set("photoKo", photoKo); }
      if (st !== 200) return null;
    }
    const m = LS.get("photoIA2", {}); m[r.id] = 1; LS.set("photoIA2", m);
    return { url, ia: true };
  }).catch(() => null));
}
const io = new IntersectionObserver((ents) => {
  for (const e of ents) if (e.isIntersecting) { io.unobserve(e.target); poserPhoto(e.target); }
}, { rootMargin: "300px" });
function appliquerImage(el, url) {
  // On ne pose l'image qu'une fois chargée : si elle échoue, la vignette reste propre (initiale + couleur)
  const im = new Image();
  im.onload = () => { if (el.isConnected) { el.style.backgroundImage = `url("${url.replace(/"/g, "%22")}")`; el.classList.add("chargee"); } };
  im.onerror = () => { el.classList.add("sans-photo"); signaler("photo KO " + url.slice(0, 160), true); };
  im.src = url;
}
function poserPhoto(el) {
  const r = trouver(el.dataset.id); if (!r) return;
  photoPour(r).then((p) => { if (p && urlOk(p.url)) appliquerImage(el, p.url); else el.classList.add("sans-photo"); });
}

// ---------- Recettes ----------
function importees() {
  return (S.imports || []).map((x) => x.data).filter(Boolean).map((d) => {
    if (d.ing) return { ...d, garde: true };
    return {
      id: d.id, t: d.titre, cat: d.categorie || "sale", type: "importée", modes: ["source"], p: d.portions || 4,
      tps: null, kcal: d.kcal_recette && d.portions ? Math.round(d.kcal_recette / d.portions) : null,
      prot: d.proteines_recette && d.portions ? Math.round(d.proteines_recette / d.portions) : null,
      tags: ["importée"], photo: d.photo, source: d.source, bruts: d.ingredients_bruts || [], etapes: d.etapes || [], importe: true,
    };
  });
}
let cacheToutes = null;
function toutes() {
  if (cacheToutes) return cacheToutes;
  cacheToutes = importees().concat(RECETTES);
  cacheToutes.forEach(nutrition);
  return cacheToutes;
}
function trouver(id) { return iaTemp[id] || toutes().find((r) => r.id === id); }
function texteRecherche(r) {
  return r._txt || (r._txt = norm([r.t, (r.tags || []).join(" "), (r.ing || []).map((i) => i[0]).join(" "), (r.bruts || []).join(" ")].join(" ")));
}
let idxHisto = null;
function histo() {
  if (idxHisto) return idxHisto;
  idxHisto = {};
  for (const h of S.history || []) {
    const e = idxHisto[h.recipe_id] || (idxHisto[h.recipe_id] = { last: "", n: 0 });
    e.n++; if ((h.day || "") > e.last) e.last = h.day;
  }
  return idxHisto;
}
function joursDepuis(day) { return Math.round((new Date(today()) - new Date(day)) / 86400000); }
function dateLongue(day) { const [y, m, d] = day.split("-").map(Number); return `${d} ${MOIS[m - 1]}${y !== new Date().getFullYear() ? " " + y : ""}`; }
function ilYa(day) { const j = joursDepuis(day); return j <= 0 ? "aujourd'hui" : j === 1 ? "hier" : `il y a ${j} jours`; }
const estFav = (id) => (S.favs || []).some((f) => f.id === id);
const faiteAujourdhui = (id) => (S.history || []).find((h) => h.recipe_id === id && h.day === today());

function carteHTML(r) {
  // Présentation en lignes façon Jow : photo ronde, titre, ingrédients principaux, boutons
  const h = histo()[r.id];
  const n = r.n || {};
  const c = n.c100;
  return `<div class="carte jm ${choisies.has(r.id) ? "choisie" : ""}" data-id="${esc(r.id)}" role="button" tabindex="0">
    <div class="photo jm-ph" data-id="${esc(r.id)}">${esc((r.t || "?")[0])}<span class="sel-coche">${choisies.has(r.id) ? "✓" : ""}</span></div>
    <div class="jm-c"><b>${esc(r.t)}</b>
      <small>${esc(r.ing ? resumeIng(r) : (r.bruts || []).slice(0, 4).join(", "))}</small>
      <span class="jm-meta">${r.tps ? `⏱ ${r.tps} min` : ""}${c ? ` · 🔥 ${c.kcal} kcal/100 g` : ""}${c ? ` · 💪 ${fmt(c.prot)} g` : ""}${r.ia ? " · IA" : ""}</span>
      ${h ? `<span class="jm-fait">Faite ${ilYa(h.last)}</span>` : ""}
      <div class="jm-b c-act2">
        <button class="fav ${estFav(r.id) ? "on" : ""}" data-fav="${esc(r.id)}" aria-label="Favori">${estFav(r.id) ? "♥" : "♡"} Favori</button>
        <button class="fait ${faiteAujourdhui(r.id) ? "on" : ""}" data-fait="${esc(r.id)}" aria-label="Je l'ai faite aujourd'hui">✓ ${faiteAujourdhui(r.id) ? "Faite" : "Faite ?"}</button>
      </div>
    </div></div>`;
}
function poserGrille(el, liste, vide) {
  el.innerHTML = liste.length ? liste.map(carteHTML).join("") : vide ? `<p class="vide">${vide}</p>` : "";
  el.querySelectorAll(".photo").forEach((p) => io.observe(p));
}

function filtrer() {
  const mots = norm(F.q).split(/\s+/).filter(Boolean).map((m) => (m.length > 3 ? m.replace(/[sx]$/, "") : m));
  // le mot doit commencer un mot (« oeuf » ne doit pas trouver « boeuf »)
  const motsRe = mots.map((m) => new RegExp("(^|[^a-z])" + m.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")));
  const mois = today().slice(0, 7);
  const H = histo();
  const G = F.sel;
  const pert = {};
  let l = toutes().filter((r) => {
    if (evitee(r)) return false;
    if (G.cat.length && !G.cat.some((c) => (c === "ajout" ? r.ajout || r.importe || r.ia : r.cat === c))) return false;
    if (G.mode.length && !G.mode.some((m) => (r.modes || []).includes(m))) return false;
    const pf = profil(r);
    if (G.viande.length && !G.viande.some((x) => pf.v.includes(x))) return false;
    if (G.accomp.length && !G.accomp.some((x) => pf.a.includes(x))) return false;
    if (G.plat.length && !G.plat.some((x) => pf.pl.includes(x))) return false;
    if (G.temps.length) { const t = r.tps || 0; if (!G.temps.some((x) => (x === "999" ? t > 45 : t && t <= +x))) return false; }
    if (F.cache && H[r.id] && H[r.id].last.startsWith(mois)) return false;
    if (mots.length) {
      // Recherche : le mot doit être dans le titre/les tags, ou être un ingrédient principal de la recette
      const titre = norm(r.t + " " + (r.tags || []).join(" ") + " " + (r.type || ""));
      const princ = r.importe ? norm((r.bruts || []).join(" ")) : principaux(r);
      let score = 0;
      for (const m of motsRe) {
        if (m.test(titre)) score += 3;
        else if (m.test(princ)) score += 1;
        else return false;
      }
      pert[r.id] = score;
    }
    return true;
  });
  const v = (x, d) => (x == null ? d : x);
  const n = (r) => r.n || {};
  // Ordre par défaut : plats de saison d'abord, mélangés différemment chaque jour ; plats faits récemment à la fin
  const rang = (r) => {
    const s = scoreSaison(r), h = H[r.id], recent = h && joursDepuis(h.last) < 6;
    return (recent ? 3 : 0) + (s > 0 ? 0 : s === 0 ? 1 : 2) + hashJour(r.id);
  };
  const tri = {
    pert: mots.length ? (a, b) => pert[b.id] - pert[a.id] || rang(a) - rang(b) : (a, b) => rang(a) - rang(b),
    tps: (a, b) => v(a.tps, 1e9) - v(b.tps, 1e9),
    kcal: (a, b) => v(n(a).kcal, 1e9) - v(n(b).kcal, 1e9),
    prot: (a, b) => v(n(b).prot, -1) - v(n(a).prot, -1),
    ratio: (a, b) => v(n(b).prot, 0) / v(n(b).kcal, 1e9) - v(n(a).prot, 0) / v(n(a).kcal, 1e9),
    gluc: (a, b) => v(n(a).gluc, 1e9) - v(n(b).gluc, 1e9),
    lip: (a, b) => v(n(a).lip, 1e9) - v(n(b).lip, 1e9),
    ancien: (a, b) => (H[a.id] ? H[a.id].last : "0").localeCompare(H[b.id] ? H[b.id].last : "0"),
  }[F.tri];
  if (tri) l = l.slice().sort(tri);
  return l;
}
function rendreRecettes() {
  const l = filtrer();
  $("#nb").textContent = l.length + (l.length > 1 ? " recettes" : " recette");
  poserGrille($("#liste-recettes"), l, "Aucune recette ne correspond. Enlève un filtre ou essaie d'autres mots.");
  if ($("#f-ok")) $("#f-ok").textContent = `Voir les ${l.length} recettes`;
}
function rendreFavoris() {
  const ids = new Set((S.favs || []).map((f) => f.id));
  poserGrille($("#liste-favoris"), toutes().filter((r) => ids.has(r.id)), "Pas encore de favori. Touche le cœur sur une recette.");
}
function rendreIA() {
  const l = toutes().filter((r) => r.ia);
  $("#frigo-h-garde").hidden = !l.length;
  poserGrille($("#liste-ia"), l, "");
}

// ---------- Actions recette ----------
function basculerFav(id) {
  if (estFav(id)) ops([{ table: "favs", action: "delete", id }]);
  else { ops([{ table: "favs", action: "upsert", row: { id, who: moi, ts: Date.now() } }]); toast("Ajoutée aux favoris"); }
}
function basculerFait(r, n) {
  const h = faiteAujourdhui(r.id);
  if (h) { ops([{ table: "history", action: "delete", id: h.id }]); toast("Retirée du suivi d'aujourd'hui"); }
  else { ops([{ table: "history", action: "upsert", row: { id: uid(), recipe_id: r.id, title: r.t, kind: r.cat, persons: n || LS.get("personnes", 2), who: moi, day: today(), ts: Date.now() } }]); const b = bilanJour(); toast(`Notée · aujourd'hui ${b.kcal}/${b.obj.kcal} kcal, ${b.prot}/${b.obj.prot} g prot.`); }
}

// ---------- Fiche recette ----------
let fiche = null;
function arrondir(x, unite) {
  if (["g", "ml"].includes(unite)) return x >= 100 ? Math.round(x / 10) * 10 : Math.round(x / 5) * 5 || Math.round(x);
  if (["cs", "cc"].includes(unite)) return Math.max(0.25, Math.round(x * 4) / 4);
  return Math.max(0.5, Math.round(x * 2) / 2);
}
function fmtQte(q, u) {
  const n = String(q).replace(".", ",");
  if (!u || u === "pc") return n;
  if (["g", "ml"].includes(u)) return n + " " + u;
  if (u === "cs") return n + " c. à soupe"; if (u === "cc") return n + " c. à café";
  return n + " " + u + (q > 1 && !/s$/.test(u) ? "s" : "");
}
function ingredientsPour(r, n) {
  if (r.importe) {
    const k = n / (r.p || 4);
    return r.bruts.map((t) => ({ nom: t.replace(/^(\d+(?:[.,]\d+)?)/, (m) => String(Math.round(parseFloat(m.replace(",", ".")) * k * 10) / 10).replace(".", ",")), qte: null, u: null, rayon: "x", brut: true }));
  }
  const k = n / r.p;
  return r.ing.map(([nom, q, u, rayon]) => ({ nom, qte: arrondir(q * k, u), u, rayon }));
}
function tableNut(r, n) {
  const x = (nutrition(r) || {}).c100;
  if (!x) return r.kcal ? `<p class="note">Valeurs pour 100 g indisponibles pour cette recette (le site d'origine ne donne que ${r.kcal} kcal par personne).</p>` : `<p class="note">Pas de valeurs disponibles pour cette recette.</p>`;
  const L = [["Énergie", x.kcal, "kcal", 0], ["Protéines", x.prot, "g", 1], ["Glucides", x.gluc, "g", 1], ["dont sucres", x.sucres, "g", 1, 1], ["Lipides", x.lip, "g", 1], ["dont acides gras saturés", x.ags, "g", 1, 1], ["Fibres", x.fib, "g", 1], ["Sel", x.sel, "g", 2]];
  return `<table class="nut"><thead><tr><th></th><th>pour 100 g</th></tr></thead><tbody>
    ${L.map(([lab, v, u, d, sub]) => `<tr class="${sub ? "sub" : ""}"><td>${lab}</td><td>${fmt(v, d)} ${u}</td></tr>`).join("")}
  </tbody></table><p class="note">Estimation pour 100 g de plat, calculée à partir des ingrédients crus (valeurs moyennes de référence). Si la recette n'indique pas d'accompagnement, il n'est pas compté.</p>`;
}
function ouvrirFiche(id) {
  const r = trouver(id); if (!r) return;
  const pref = LS.get("appareil", "");
  // mode de cuisson : celui choisi dans les filtres, sinon l'appareil préféré, sinon le premier
  const choixF = (F.sel.mode || []).find((m) => (r.modes || []).includes(m));
  fiche = { r, n: LS.get("personnes", 2), mode: choixF || ((r.modes || []).includes(pref) ? pref : (r.modes || [])[0]), qa: [] };
  rendreFiche();
  $("#fiche").hidden = false;
  document.body.style.overflow = "hidden";
}
function fermerFiche() { $("#fiche").hidden = true; document.body.style.overflow = ""; fiche = null; }
function qaHTML() {
  return fiche.qa.map((m) => `<div class="qa-${m.role}">${esc(m.content)}${m.role === "assistant" && m.enCours ? '<span class="curseur"></span>' : ""}</div>`).join("");
}
function etapesDe(r, mode) { return r.importe ? r.etapes : [...(r.prep || []), ...((r.c && r.c[mode]) || [])]; }
// Ingrédients cités dans une étape (pour les petites icônes à droite, comme sur Marmiton)
const MOTS_VIDES = new Set(["blanc", "blancs", "petit", "petits", "gros", "grosse", "frais", "fraiche", "rape", "rapee", "boite", "naturel", "nature", "legere", "entier", "demi", "ecreme", "surgeles", "surgele", "poudre", "fondu", "cuit", "cuite", "huile", "sans", "peau", "hauts", "cuisse", "filet", "tranches", "feuilles", "pate", "sauce", "jus", "fond", "aux", "des", "les", "une", "avec"]);
function motsCles(nom) { return norm(nom).replace(/[^a-z ]/g, " ").split(/\s+/).filter((w) => w.length > 2 && !MOTS_VIDES.has(w)).map((w) => w.replace(/[sx]$/, "")); }
function icoEtape(r, txt) {
  if (r.importe || !r.ing) return "";
  const t = norm(txt), vus = new Set(), out = [];
  for (const [nom, , , ry] of r.ing) {
    const k = motsCles(nom); if (!k.length || !k.some((w) => t.includes(w))) continue;
    const f = cleIng(nom); if (vus.has(f)) continue; vus.add(f); out.push(imgIco(nom, ry, ""));
    if (out.length === 3) break;
  }
  return out.join("");
}
function rendreFiche() {
  if (!fiche) return;
  const { r, n, mode } = fiche;
  const scroller = $("#fiche .fiche-int"), y = scroller ? scroller.scrollTop : 0;
  const ings = ingredientsPour(r, n);
  const etapes = etapesDe(r, mode);
  const h = histo()[r.id];
  const fav = estFav(r.id), fait = faiteAujourdhui(r.id);
  const nonGardee = r.ia && !r.garde;
  const x = nutrition(r) || {};
  const pf = profil(r);
  const choixMode = (r.modes || []).length > 1 && !r.importe
    ? `<div class="tabs-mode">${r.modes.map((m) => `<button data-m="${m}" class="${m === mode ? "on" : ""}">${esc(MODES[m])}</button>`).join("")}</div>` : "";
  const portions = `<div class="portions"><button id="moins" aria-label="Moins">−</button><strong>${n}</strong><button id="plus" aria-label="Plus">+</button><span>${n > 1 ? "personnes" : "personne"}</span></div>`;
  $("#fiche-contenu").innerHTML = `
    <div class="f-hero photo" id="f-photo" data-id="${esc(r.id)}">${esc((r.t || "?")[0])}</div>
    <div class="f-page">
      <h2 class="f-nom">${esc(r.t)}</h2>
      <p class="credit" id="f-credit">${r.ajout ? "Ajoutée depuis un réseau social et mise au propre par l'IA : vérifie les quantités." : r.ia ? "Créée par l'IA." : ""}</p>
      <div class="f-infos">
        ${r.tps ? `<div><span>Temps</span><b>${r.tps} min</b></div>` : ""}
        ${MODES[mode] && !r.importe ? `<div><span>Cuisson</span><b>${esc(MODES[mode].replace("Poêle / cocotte", "Poêle"))}</b></div>` : ""}
        ${x.c100 ? `<div><span>Pour 100 g</span><b>${x.c100.kcal} kcal</b></div>` : ""}
        ${x.c100 ? `<div><span>Protéines /100 g</span><b>${fmt(x.c100.prot)} g</b></div>` : ""}
      </div>
      <div class="f-actions">
        ${nonGardee ? `<button id="b-garder" class="on">＋<span>Garder</span></button><button id="b-autre">↻<span>${r.ajout ? "Refaire" : "Autre idée"}</span></button>`
          : `<button id="b-fav" class="${fav ? "on" : ""}">${fav ? "♥" : "♡"}<span>Favori</span></button><button id="b-fait" class="${fait ? "on vert" : ""}">✓<span>${fait ? "Faite" : "Je l'ai faite"}</span></button>`}
        <button id="b-courses">🛒<span>Courses</span></button>
        <button id="b-semaine">📅<span>Semaine</span></button>
      </div>
      ${nonGardee ? "" : `<p class="derniere ${h ? "" : "jamais"}">${h ? `Dernière fois le ${dateLongue(h.last)} (${ilYa(h.last)}) · faite ${h.n} fois` : "Jamais faite pour l'instant"}</p>`}
      ${choixMode ? `<h3 class="f-h3">Je le cuisine au…</h3>${choixMode}` : ""}

      <div class="f-h3 ligne"><h3>Ingrédients</h3>${portions}</div>
      <div class="ing-grille">${ings.map((i) => i.brut
        ? `<div class="ing-c brut"><div class="ing-img">${imgIco(i.nom, "x", "")}</div><p>${esc(i.nom)}</p></div>`
        : `<div class="ing-c"><div class="ing-img">${imgIco(i.nom, i.rayon, "")}</div><p><b>${esc(fmtQte(i.qte, i.u))}</b><br>${esc(i.nom)}</p></div>`).join("")}</div>
      <button class="secondaire large" id="b-courses2">🛒 Ajouter ces ingrédients aux courses</button>

      <h3 class="f-h3">Préparation</h3>
      <div class="etapes-m">${etapes.map((e, i) => `<div class="etape ${!r.importe && i >= (r.prep || []).length ? "cuisson" + (fiche.flash ? " flash" : "") : ""}"><div class="etape-t"><h4>Étape ${i + 1}${!r.importe && i === (r.prep || []).length && MODES[mode] ? ` <span class="badge-mode">${esc(MODES[mode])}</span>` : ""}</h4><span class="etape-ico">${icoEtape(r, e)}</span></div><p>${esc(e)}</p></div>`).join("")}</div>
      <button class="principal large" id="b-suivre">▶ Cuisiner (étapes en grand, écran allumé)</button>

      <h3 class="f-h3">Valeurs nutritionnelles</h3>
      ${tableNut(r, n)}

      <h3 class="f-h3">Une question sur la recette ?</h3>
      <p class="aide">L'IA connaît la recette et répond tout de suite.</p>
      <div id="qa-fil">${qaHTML()}</div>
      <form id="qa-form" class="ajout"><input id="qa-txt" placeholder="Ex. je peux remplacer la crème ?" autocomplete="off"><button>Demander</button></form>

      ${r.source && /^https:\/\//.test(r.source) ? `<p class="credit">Source : <a href="${esc(r.source)}" target="_blank" rel="noopener">voir la vidéo / recette d'origine</a></p>` : ""}
      ${(r.ajout || r.importe || (r.ia && r.garde)) ? `<button class="lien-code" id="b-suppr">Supprimer cette recette</button>` : ""}
      <p class="credit petit">Icônes d'ingrédients : Fluent Emoji (Microsoft, licence MIT).</p>
    </div>`;
  if (scroller) scroller.scrollTop = y;
  fiche.flash = false;
  const ph = $("#f-photo");
  photoPour(r).then((p) => {
    if (!p || !urlOk(p.url) || !fiche || fiche.r !== r || !ph.isConnected) return ph.classList.add("sans-photo");
    appliquerImage(ph, p.url);
    if (p.commons && p.page && !r.ia && $("#f-credit")) $("#f-credit").innerHTML = `Photo : <a href="${esc(p.page)}" target="_blank" rel="noopener">Wikimedia Commons</a>`;
    else if (/\/photo\//.test(p.url) && $("#f-credit") && !$("#f-credit").textContent) $("#f-credit").textContent = "Photo d'illustration créée par l'IA.";
  });
  const on = (id, f) => $$("#" + id).forEach((b) => (b.onclick = f));
  on("moins", () => { fiche.n = Math.max(1, fiche.n - 1); LS.set("personnes", fiche.n); rendreFiche(); });
  on("plus", () => { fiche.n = Math.min(20, fiche.n + 1); LS.set("personnes", fiche.n); rendreFiche(); });
  $$(".tabs-mode button").forEach((b) => (b.onclick = () => {
    if (fiche.mode === b.dataset.m) return;
    fiche.mode = b.dataset.m; fiche.flash = true; rendreFiche();
    toast("Étapes de cuisson adaptées : " + MODES[fiche.mode]);
    const c = $(".etape.cuisson"); if (c) c.scrollIntoView({ behavior: "smooth", block: "center" });
  }));
  on("b-courses", () => ajouterCourses([r], n)); on("b-courses2", () => ajouterCourses([r], n));
  on("b-semaine", () => { ops([{ table: "ideas", action: "upsert", row: { id: uid(), week: cleSemaine(0), who: moi, recipe_id: nonGardee ? "" : r.id, title: r.t, note: `${n} pers.`, ts: Date.now() } }]); toast("Ajoutée aux idées de la semaine"); });
  on("b-fav", () => { basculerFav(r.id); rendreFiche(); });
  on("b-fait", () => { basculerFait(r, n); rendreFiche(); });
  on("b-suivre", () => ouvrirPas());
  on("b-suppr", () => {
    if ($("#b-suppr").dataset.ok !== "1") { $("#b-suppr").dataset.ok = "1"; $("#b-suppr").textContent = "Touche encore pour confirmer la suppression"; return; }
    ops([{ table: "imports", action: "delete", id: r.id }]); cacheToutes = null; fermerFiche(); toast("Recette supprimée");
  });
  on("b-garder", () => {
    const data = { ...r }; delete data._pf; delete data._txt; delete data._pr; delete data._ss; delete data.n;
    ops([{ table: "imports", action: "upsert", row: { id: r.id, data, who: moi, ts: Date.now() } }]);
    delete iaTemp[r.id]; cacheToutes = null; toast("Recette gardée");
    const g = trouver(r.id); if (g) { fiche.r = g; rendreFiche(); }
  });
  on("b-autre", () => { fermerFiche(); if (r.ajout) ouvrirAjout(); else genererIA(); });
  if ($("#qa-form")) $("#qa-form").onsubmit = (e) => { e.preventDefault(); poserQuestion($("#qa-txt").value.trim()); };
}

// ---------- Mode pas à pas (fenêtre dédiée) ----------
let pas = null, verrouEcran = null;
async function garderEcranAllume(oui) {
  try {
    if (oui && "wakeLock" in navigator && !verrouEcran) { verrouEcran = await navigator.wakeLock.request("screen"); verrouEcran.addEventListener("release", () => (verrouEcran = null)); }
    if (!oui && verrouEcran) { await verrouEcran.release(); verrouEcran = null; }
  } catch {}
}
function ouvrirPas() {
  if (!fiche) return;
  pas = { etapes: etapesDe(fiche.r, fiche.mode) };
  if (!pas.etapes.length) return toast("Pas d'étapes pour cette recette");
  rendrePas(); $("#pas").hidden = false; $("#pas .fiche-int").scrollTop = 0; garderEcranAllume(true);
}
function fermerPas() { $("#pas").hidden = true; pas = null; garderEcranAllume(false); }
function rendrePas() {
  // Toutes les étapes sur une seule page, sans rien à cocher (comme Marmiton) ; l'écran reste allumé
  const { etapes } = pas, r = fiche.r;
  const ings = ingredientsPour(r, fiche.n);
  const qtes = (txt) => { txt = norm(txt); return ings.filter((g) => !g.brut && motsCles(g.nom).some((m) => txt.includes(m))); };
  $("#pas-contenu").innerHTML = `
    <div class="pas-haut"><strong>${esc(r.t)}</strong><span class="aide">${fiche.n} pers.${fiche.mode && MODES[fiche.mode] ? " · " + esc(MODES[fiche.mode]) : ""} · l'écran reste allumé</span></div>
    <div class="etapes-m grand">${etapes.map((e, k) => { const q = qtes(e); return `<div class="etape">
      <div class="etape-t"><h4>Étape ${k + 1}</h4><span class="etape-ico">${icoEtape(r, e)}</span></div>
      <p>${esc(e)}</p>${q.length ? `<div class="pas-ing">${q.map((g) => `<span>${esc(g.nom)} : <b>${esc(fmtQte(g.qte, g.u))}</b></span>`).join("")}</div>` : ""}</div>`; }).join("")}</div>
    <button class="principal vert large" id="pas-fin">✓ Recette terminée</button>`;
  $("#pas-fin").onclick = () => {
    fermerPas();
    if (!(r.ia && !r.garde) && !faiteAujourdhui(r.id)) basculerFait(r, fiche.n);
    toast("Bon appétit ! Recette notée comme faite"); rendreFiche();
  };
}
$("#pas").onclick = (e) => { if (e.target.id === "pas") fermerPas(); };
$("#fermer-pas").onclick = fermerPas;


// ---------- Question à l'IA (réponse en direct) ----------
let qEnCours = false;
async function poserQuestion(q) {
  if (!q || qEnCours || !fiche) return;
  const { r, n, mode } = fiche;
  const recette = {
    titre: r.t, personnes: n, appareil: MODES[mode] || mode || "",
    ingredients: ingredientsPour(r, n).map((i) => (i.brut ? i.nom : `${i.nom} : ${fmtQte(i.qte, i.u)}`)),
    etapes: r.importe ? r.etapes : [...(r.prep || []), ...((r.c && r.c[mode]) || [])],
  };
  fiche.qa.push({ role: "user", content: q });
  const rep = { role: "assistant", content: "", enCours: true };
  fiche.qa.push(rep);
  qEnCours = true;
  const fil = () => { const f = $("#qa-fil"); if (f) { f.innerHTML = qaHTML(); } };
  fil(); if ($("#qa-txt")) $("#qa-txt").value = "";
  try {
    const res = await fetch(API("/api/question"), {
      method: "POST", headers: { "Content-Type": "application/json", "X-Pin": pin || "" },
      body: JSON.stringify({ recette, messages: fiche.qa.filter((m) => m !== rep).slice(-8).map(({ role, content }) => ({ role, content })) }),
    });
    if (!res.ok || !res.body) throw new Error("relais");
    const lecteur = res.body.getReader(), dec = new TextDecoder();
    let tampon = "";
    for (;;) {
      const { value, done } = await lecteur.read();
      if (done) break;
      tampon += dec.decode(value, { stream: true });
      const lignes = tampon.split("\n"); tampon = lignes.pop();
      for (const l of lignes) {
        const d = l.replace(/^data:\s*/, "").trim();
        if (!d || d === "[DONE]" || !l.startsWith("data:")) continue;
        try { const j = JSON.parse(d); const t = j.response ?? (j.choices && j.choices[0] && j.choices[0].delta && j.choices[0].delta.content) ?? ""; if (t) { rep.content += t; fil(); } } catch {}
      }
    }
    if (!rep.content) rep.content = "Je n'ai pas de réponse, réessaie.";
  } catch { rep.content = "Impossible de joindre l'IA pour l'instant. Réessaie dans un moment."; }
  rep.enCours = false; qEnCours = false; fil();
}

// ---------- Liste de courses ----------
function parseQte(s) { const m = String(s || "").match(/^(\d+(?:[.,]\d+)?)\s*(.*)$/); return m ? { q: parseFloat(m[1].replace(",", ".")), u: m[2] } : null; }
const placard = () => (S.items || []).filter((x) => x.rayon === "p");
// lignes techniques de la table items : placard ("p") et prix corrigés ("€"), jamais affichées dans la liste
const horsListe = (x) => x.rayon === "p" || x.rayon === "€";

// ---------- Prix (relevés Leclerc Drive, corrigeables) ----------
let PRIX = { p: {} };
fetch("data/prix.json?v=" + Date.now().toString().slice(0, 6)).then((r) => (r.ok ? r.json() : null)).then((d) => { if (d) { PRIX = d; rendreCourses(); } }).catch(() => {});
const prixPerso = () => Object.fromEntries((S.items || []).filter((x) => x.rayon === "€").map((x) => { try { return [x.name, { ...JSON.parse(x.qty), id: x.id }]; } catch { return [x.name, null]; } }));
// quantité d'un article de la liste → { g, n } (grammes et/ou nombre de pièces)
function lireQte(nom, qty) {
  const m = String(qty || "").replace(",", ".").match(/^([\d.]+)\s*([a-zA-Zé]*)/);
  if (!m) return { n: 1 };
  const q = parseFloat(m[1]), u = norm(m[2] || "");
  if (u === "kg") return { g: q * 1000 }; if (u === "g") return { g: q };
  if (u === "l") return { g: q * 1000 }; if (u === "cl") return { g: q * 10 }; if (u === "ml") return { g: q };
  if (!u || u === "pc") return { n: q, g: grammes(nom, q, "pc") || null };
  return { g: grammes(nom, q, u) || null, n: 1 };
}
function prixArticle(x) {
  const k = cleIng(x.name), perso = prixPerso()[k], ref = perso || PRIX.p[k];
  if (!ref) return null;
  const q = lireQte(x.name, x.qty);
  let e = null;
  if (ref.kg && q.g) e = ref.kg * q.g / 1000;
  else if (ref.pc && q.n) e = ref.pc * q.n;
  else if (ref.e) e = ref.e * Math.max(1, Math.ceil(q.n || 1));
  if (e == null) return null;
  // on ne paie jamais moins qu'un petit conditionnement pour les produits de placard (épices, sauces…)
  return { e: Math.max(e, 0.05), perso: !!perso, ref };
}
const euros = (v) => v.toLocaleString("fr-FR", { style: "currency", currency: "EUR" });
function corrigerPrix(id) {
  const x = (S.items || []).find((y) => y.id === id); if (!x) return;
  const p = prixArticle(x), k = cleIng(x.name);
  const v = prompt(`Prix payé pour « ${x.name} »${x.qty ? " (" + x.qty + ")" : ""} en euros :`, p ? p.e.toFixed(2).replace(".", ",") : "");
  if (v == null) return;
  const e = parseFloat(String(v).replace(",", ".").replace(/[^\d.]/g, ""));
  if (!(e > 0)) return toast("Prix non compris");
  const q = lireQte(x.name, x.qty);
  const val = q.g && !(q.n && !String(x.qty).match(/[a-z]/i)) ? { kg: +(e / q.g * 1000).toFixed(2) } : { pc: +(e / (q.n || 1)).toFixed(2) };
  const old = prixPerso()[k];
  ops([{ table: "items", action: "upsert", row: { id: old ? old.id : uid(), name: k, qty: JSON.stringify(val), rayon: "€", done: 0, recipe: "", who: moi, ts: Date.now() } }]);
  toast("Prix retenu pour la prochaine fois");
}
function auPlacard(nom) {
  const n = norm(nom);
  return placard().some((p) => { const k = motsCles(p.name); return k.length && k.every((w) => n.includes(w)); });
}
function ajouterCourses(recettes, n) {
  const liste = [];
  const items = S.items.map((x) => ({ ...x }));
  let nb = 0, deja = 0;
  for (const r of recettes) {
    for (const i of ingredientsPour(r, n)) {
      if (!i.brut && auPlacard(i.nom)) { deja++; continue; }
      const entier = i.u && !["g", "ml", "cs", "cc"].includes(i.u);
      const qty = i.brut ? "" : fmtQte(entier || !i.u ? Math.ceil(i.qte) : i.qte, i.u);
      const exist = items.find((x) => !x.done && !horsListe(x) && norm(x.name) === norm(i.nom));
      if (exist && !i.brut) {
        const a = parseQte(exist.qty), b = parseQte(qty);
        exist.qty = a && b && a.u === b.u ? fmtQte(arrondir(a.q + b.q, i.u), i.u) : [exist.qty, qty].filter(Boolean).join(" + ");
        exist.recipe = [exist.recipe, r.t].filter(Boolean).join(", ").slice(0, 200);
      } else {
        items.push({ id: uid(), name: i.nom, qty, rayon: i.rayon || "x", done: 0, recipe: r.t, who: moi, ts: Date.now(), _new: 1 });
      }
      nb++;
    }
  }
  for (const x of items) {
    const avant = S.items.find((y) => y.id === x.id);
    if (x._new || !avant || avant.qty !== x.qty || avant.recipe !== x.recipe) { const row = { ...x }; delete row._new; liste.push({ table: "items", action: "upsert", row }); }
  }
  ops(liste);
  toast(`${nb} ingrédients ajoutés (${recettes.length} recette${recettes.length > 1 ? "s" : ""})${deja ? ` · ${deja} déjà au placard` : ""}`);
}
function rendrePlacard() {
  const l = placard().sort((a, b) => norm(a.name).localeCompare(norm(b.name)));
  $("#nb-placard").textContent = l.length ? `(${l.length})` : "";
  $("#placard-liste").innerHTML = l.map((x) => `<span class="pl">${imgIco(x.name, "e", "ico-mini")}${esc(x.name)}<button data-del="${esc(x.id)}" aria-label="Retirer">×</button></span>`).join("") || `<p class="vide">Rien pour l'instant.</p>`;
}
function rendreCourses() {
  rendrePlacard();
  const items = (S.items || []).filter((x) => !horsListe(x));
  const reste = items.filter((x) => !x.done).length; // placard exclu
  $("#badge-courses").textContent = reste || "";
  const el = $("#courses");
  if (!items.length) { el.innerHTML = `<p class="vide">La liste est vide. Ouvre une recette, ou sélectionnes-en plusieurs, puis ajoute-les aux courses.</p>`; return; }
  let total = 0, chiffres = 0, resteE = 0;
  const html = ORDRE_RAYONS.map((ry) => {
    const l = items.filter((x) => (x.rayon || "x") === ry).sort((a, b) => a.done - b.done || norm(a.name).localeCompare(norm(b.name)));
    if (!l.length) return "";
    const px = Object.fromEntries(l.map((x) => [x.id, prixArticle(x)]));
    const st = l.reduce((s, x) => s + (px[x.id] ? px[x.id].e : 0), 0);
    l.forEach((x) => { if (px[x.id]) { total += px[x.id].e; chiffres++; if (!x.done) resteE += px[x.id].e; } });
    return `<div class="rayon"><h3>${RAYONS[ry]}${st ? `<span class="st">${euros(st)}</span>` : ""}</h3>${l.map((x) => `
      <label class="art ${x.done ? "fait" : ""}">
        <input type="checkbox" data-id="${esc(x.id)}" ${x.done ? "checked" : ""}>
        ${imgIco(x.name, x.rayon, "ico-art")}
        <span class="nom">${esc(x.name)}${x.recipe ? `<br><span class="qui">${esc(x.recipe)}</span>` : ""}</span>
        <span class="qte">${esc(x.qty || "")}</span>
        <button class="prix ${px[x.id] ? (px[x.id].perso ? "perso" : "") : "vide"}" data-prix="${esc(x.id)}">${px[x.id] ? "≈ " + euros(px[x.id].e) : "+ prix"}</button>
        <button class="suppr" data-del="${esc(x.id)}" aria-label="Supprimer">×</button>
      </label>`).join("")}</div>`;
  }).join("");
  el.innerHTML = (chiffres ? `<div class="total-courses"><div><span>Total estimé</span><b>${euros(total)}</b></div><div><span>Reste à acheter</span><b>${euros(resteE)}</b></div>
    <small>${chiffres}/${items.length} articles chiffrés · ${PRIX.magasin ? "prix " + esc(PRIX.magasin) + (PRIX.maj ? " du " + esc(PRIX.maj) : "") : "prix à compléter"} · touche un prix pour le corriger</small></div>` : "") + html;
}
const MOTS_RAYON = [
  [/pomme|poire|banane|citron|orange|tomate|salade|carotte|oignon|ail|courgette|poivron|champignon|poireau|patate|avocat|fruit|legume|herbe|persil|basilic|coriandre|echalote|chou|brocoli|epinard|concombre|fraise|aubergine/, "f"],
  [/poulet|boeuf|porc|veau|dinde|jambon|lardon|saucisse|steak|viande|chorizo|bacon/, "v"],
  [/lait|beurre|creme|yaourt|fromage|oeuf|emmental|mozzarella|parmesan|skyr/, "c"],
  [/pain|baguette|brioche|tortilla/, "b"],
  [/surgel|glace/, "s"],
];
function rayonDe(t) { const n = norm(t); for (const [re, r] of MOTS_RAYON) if (re.test(n)) return r; return "e"; }

// ---------- Sélection multiple ----------
function majSelection() {
  document.body.classList.toggle("mode-select", modeSelect);
  $("#b-select").classList.toggle("on", modeSelect);
  $("#b-select").textContent = modeSelect ? "Terminer" : "Sélectionner";
  $("#barre-select").hidden = !modeSelect;
  $("#sel-nb").textContent = `${choisies.size} recette${choisies.size > 1 ? "s" : ""}`;
  $("#sel-n").textContent = selN;
}
$("#b-select").onclick = () => { modeSelect = !modeSelect; if (!modeSelect) choisies.clear(); majSelection(); rendreGrilles(); };
$("#sel-moins").onclick = () => { selN = Math.max(1, selN - 1); majSelection(); };
$("#sel-plus").onclick = () => { selN = Math.min(20, selN + 1); majSelection(); };
$("#sel-go").onclick = () => {
  if (!choisies.size) return toast("Touche des recettes pour les sélectionner");
  ajouterCourses([...choisies].map(trouver).filter(Boolean), selN);
  choisies.clear(); modeSelect = false; majSelection(); rendreGrilles();
};
function clicGrille(e) {
  const f = e.target.closest("[data-fav]"); if (f) { e.stopPropagation(); return basculerFav(f.dataset.fav); }
  const d = e.target.closest("[data-fait]"); if (d) { e.stopPropagation(); const r = trouver(d.dataset.fait); return r && basculerFait(r); }
  const c = e.target.closest(".carte"); if (!c) return;
  if (modeSelect) {
    const id = c.dataset.id; choisies.has(id) ? choisies.delete(id) : choisies.add(id);
    c.classList.toggle("choisie", choisies.has(id)); c.querySelector(".sel-coche").textContent = choisies.has(id) ? "✓" : "";
    majSelection();
  } else ouvrirFiche(c.dataset.id);
}
["#liste-recettes", "#liste-favoris", "#liste-ia", "#liste-reseaux"].forEach((s) => ($(s).onclick = clicGrille));

// ---------- Frigo (IA) ----------
let frN = LS.get("personnes", 2), frMode = LS.get("appareil", "") || "air", frCat = "sale";
$("#fr-n").textContent = frN;
$$("#frigo-mode button").forEach((b) => b.classList.toggle("on", b.dataset.v === frMode));
$("#fr-moins").onclick = () => { frN = Math.max(1, frN - 1); $("#fr-n").textContent = frN; };
$("#fr-plus").onclick = () => { frN = Math.min(12, frN + 1); $("#fr-n").textContent = frN; };
function chipsSimples(sel, cb) { $$(sel + " button").forEach((b) => (b.onclick = () => { $$(sel + " button").forEach((x) => x.classList.toggle("on", x === b)); cb(b.dataset.v); })); }
chipsSimples("#frigo-mode", (v) => (frMode = v));
chipsSimples("#frigo-cat", (v) => (frCat = v));
async function genererIA() {
  const frigo = $("#frigo-txt").value.trim();
  if (frigo.length < 3) { vue("frigo"); return toast("Écris d'abord ce que tu as"); }
  const b = $("#frigo-go"); b.disabled = true;
  $("#frigo-etat").innerHTML = `<span class="chargement"></span>L'IA cuisine une idée… (10 à 30 secondes)`;
  try {
    const { recette } = await api("/api/frigo", { frigo, mode: frMode, cat: frCat, personnes: frN, envies: $("#frigo-envies").value.trim() });
    iaTemp[recette.id] = recette; nutrition(recette);
    $("#frigo-etat").textContent = "";
    ouvrirFiche(recette.id);
  } catch (e) {
    $("#frigo-etat").textContent = "Ça n'a pas marché : " + e.message + ". Réessaie dans un instant.";
  } finally { b.disabled = false; }
}
$("#frigo-go").onclick = genererIA;

// ---------- Pas d'inspi : menu de N repas ----------
let inP = LS.get("personnes", 2), inR = LS.get("inspiRepas", 5), inOpts = new Set(LS.get("inspiOpts", [])), inspi = LS.get("inspi", null);
$("#in-p").textContent = inP; $("#in-r").textContent = inR;
$$("#in-opts button").forEach((b) => b.classList.toggle("on", inOpts.has(b.dataset.v)));
$("#in-pm").onclick = () => { inP = Math.max(1, inP - 1); $("#in-p").textContent = inP; if (inspi) { inspi.p = inP; inspi.ns = inspi.ids.map(() => inP); LS.set("inspi", inspi); rendreInspi(); } };
$("#in-pp").onclick = () => { inP = Math.min(12, inP + 1); $("#in-p").textContent = inP; if (inspi) { inspi.p = inP; inspi.ns = inspi.ids.map(() => inP); LS.set("inspi", inspi); rendreInspi(); } };
$("#in-rm").onclick = () => { inR = Math.max(1, inR - 1); $("#in-r").textContent = inR; LS.set("inspiRepas", inR); };
$("#in-rp").onclick = () => { inR = Math.min(14, inR + 1); $("#in-r").textContent = inR; LS.set("inspiRepas", inR); };
$$("#in-opts button").forEach((b) => (b.onclick = () => { const v = b.dataset.v; inOpts.has(v) ? inOpts.delete(v) : inOpts.add(v); b.classList.toggle("on", inOpts.has(v)); LS.set("inspiOpts", [...inOpts]); rendreInFiltres(); }));
$$("#idees-seg button").forEach((b) => (b.onclick = () => {
  $$("#idees-seg button").forEach((x) => x.classList.toggle("on", x === b));
  $("#bloc-inspi").hidden = b.dataset.v !== "inspi"; $("#bloc-frigo").hidden = b.dataset.v !== "frigo";
}));
const inSel = Object.assign({ plat: [], viande: [], accomp: [], mode: [], temps: [] }, LS.get("inspiSel", {}));
function rendreInFiltres() {
  const nb = Object.values(inSel).reduce((s, l) => s + l.length, 0);
  $("#in-nbf").textContent = nb ? `(${nb})` : "";
  $("#in-filtres").innerHTML = GROUPES.filter(([g]) => g !== "cat").map(([g, titre, opts]) => `<div class="groupe"><h4>${titre}</h4><div class="chips multi">${opts().filter(([k]) => k !== "dessert").map(([k, l]) => `<button data-g="${g}" data-k="${esc(k)}" class="${inSel[g].includes(k) ? "on" : ""}">${esc(l)}</button>`).join("")}</div></div>`).join("")
    + `<p class="aide">${candidatsInspi().length} recettes possibles avec ces choix.${nb ? ` <button id="in-raz" class="lien-code">Tout effacer</button>` : ""}</p>`;
}
$("#in-filtres").onclick = (e) => {
  if (e.target.id === "in-raz") { for (const g in inSel) inSel[g] = []; }
  else { const b = e.target.closest("[data-g]"); if (!b) return; const l = inSel[b.dataset.g], i = l.indexOf(b.dataset.k); i >= 0 ? l.splice(i, 1) : l.push(b.dataset.k); }
  LS.set("inspiSel", inSel); rendreInFiltres();
};
function candidatsInspi() {
  const H = histo();
  return toutes().filter((r) => {
    if (r.cat !== "sale" || r.importe || evitee(r) || !r.ing) return false;
    const pf = profil(r);
    if (inSel.plat.length && !inSel.plat.some((x) => pf.pl.includes(x))) return false;
    if (inSel.viande.length && !inSel.viande.some((x) => pf.v.includes(x))) return false;
    if (inSel.accomp.length && !inSel.accomp.some((x) => pf.a.includes(x))) return false;
    if (inSel.mode.length && !inSel.mode.some((m) => (r.modes || []).includes(m))) return false;
    if (inSel.temps.length) { const t = r.tps || 0; if (!inSel.temps.some((x) => (x === "999" ? t > 45 : t && t <= +x))) return false; }
    const n = r.n || {};
    if (inOpts.has("rapide") && !(r.tps && r.tps <= 30)) return false;
    if (inOpts.has("leger") && !(n.kcal && n.kcal < 500)) return false;
    if (inOpts.has("air") && !(r.modes || []).includes("air")) return false;
    if (inOpts.has("mc") && !(r.modes || []).includes("mc")) return false;
    if (H[r.id] && joursDepuis(H[r.id].last) < 10) return false;
    return true;
  });
}
function noteInspi(r, graine) {
  const n = r.n || {};
  let s = scoreSaison(r) * 0.8 + hashJour(r.id, graine) * 3;
  if (inOpts.has("prot") && n.prot && n.kcal) s += Math.min(3, (n.prot / n.kcal) * 40);
  if (estFav(r.id)) s += 0.8;
  return s;
}
function choisirInspi(nb, graine, deja) {
  const pool = candidatsInspi().filter((r) => !deja.includes(r.id)).sort((a, b) => noteInspi(b, graine) - noteInspi(a, graine));
  const pris = deja.map(trouver).filter(Boolean), out = [];
  const compte = (k, f) => pris.concat(out).filter((r) => f(r).includes(k)).length;
  const maxV = Math.max(1, Math.ceil((nb + deja.length) / 3));
  for (const r of pool) {
    if (out.length >= nb) break;
    const pf = profil(r);
    if (pf.v.some((v) => compte(v, (x) => profil(x).v) >= maxV)) continue; // varier les viandes
    if (pf.pl.some((p) => compte(p, (x) => profil(x).pl) >= 2)) continue;     // pas 3 gratins dans la semaine
    out.push(r);
  }
  for (const r of pool) { if (out.length >= nb) break; if (!out.includes(r)) out.push(r); }
  return out.map((r) => r.id);
}
function resumeIng(r) {
  return (r.ing || []).filter(([nom]) => !/sel|poivre|huile|eau|epice|bouillon|ail en poudre/.test(norm(nom)))
    .map(([nom, q, u]) => [nom, grammes(nom, q, u)]).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([nom]) => nom).join(", ");
}
function ligneMenu(r, i, n, garde) {
  return `<div class="jm ${garde ? "garde" : ""}" data-id="${esc(r.id)}"><div class="photo jm-ph" data-id="${esc(r.id)}">${esc(r.t[0])}</div>
    <div class="jm-c"><b>${esc(r.t)}</b><small>${esc(resumeIng(r))}</small>
      <div class="jm-b"><button data-lock="${i}" class="${garde ? "on" : ""}">${garde ? "📌 Gardé" : "📌 Garder"}</button><button data-chg="${i}" ${garde ? "disabled" : ""}>↻</button>
        <span class="jm-n"><button data-moins="${i}" aria-label="Moins">−</button>${n} 🍴<button data-plus="${i}" aria-label="Plus">+</button></span>
        <button data-del="${i}" aria-label="Retirer">🗑</button></div></div></div>`;
}
function clicMenu(e, m, sauver, rendre) {
  const g = (k) => e.target.closest("[data-" + k + "]");
  m.ns = m.ns || m.ids.map(() => m.p || LS.get("personnes", 2));
  let b;
  m.lock = m.lock || [];
  if ((b = g("lock"))) { const id = m.ids[+b.dataset.lock], k = m.lock.indexOf(id); k >= 0 ? m.lock.splice(k, 1) : m.lock.push(id); }
  else if ((b = g("melange"))) { melanger(m, +b.dataset.melange); }
  else if ((b = g("chg"))) { const nv = choisirInspi(1, Date.now().toString(36), m.ids)[0]; if (nv) m.ids[+b.dataset.chg] = nv; else toast("Plus d'autre idée avec ces options"); }
  else if ((b = g("moins"))) { const i = +b.dataset.moins; m.ns[i] = Math.max(1, m.ns[i] - 1); }
  else if ((b = g("plus"))) { const i = +b.dataset.plus; m.ns[i] = Math.min(20, m.ns[i] + 1); }
  else if ((b = g("del"))) { const i = +b.dataset.del; m.lock = m.lock.filter((x) => x !== m.ids[i]); m.ids.splice(i, 1); m.ns.splice(i, 1); }
  else { const l = e.target.closest(".jm"); if (l && !e.target.closest("button")) ouvrirFiche(l.dataset.id); return false; }
  sauver(m); rendre(); return true;
}
// 🔀 : remplace tous les plats non gardés, et complète jusqu'au nombre de repas voulu
function melanger(m, cible) {
  m.lock = (m.lock || []).filter((id) => m.ids.includes(id));
  m.vus = [...new Set([...(m.vus || []), ...m.ids])].slice(-200);
  const n0 = m.p || LS.get("personnes", 2);
  const garder = m.ids.map((id, i) => [id, m.ns[i] || n0]).filter(([id]) => m.lock.includes(id));
  const manque = Math.max(0, cible - garder.length);
  let nv = choisirInspi(manque, Date.now().toString(36), garder.map(([id]) => id).concat(m.vus));
  if (nv.length < manque) nv = nv.concat(choisirInspi(manque - nv.length, Date.now().toString(36) + "b", garder.map(([id]) => id).concat(nv)));
  if (!nv.length && manque) toast("Plus d'autre idée avec ces filtres");
  m.ids = garder.map(([id]) => id).concat(nv); m.ns = garder.map(([, n]) => n).concat(nv.map(() => n0));
}
function barreMelange(m, cible) {
  const g = (m.lock || []).filter((id) => m.ids.includes(id)).length;
  return `<div class="melange"><button data-melange="${cible}" class="principal">🔀 Autres idées</button><span>${g ? `${g} gardé${g > 1 ? "s" : ""} sur ${cible}` : "Touche 📌 sur ce qui te plaît, puis 🔀 pour changer le reste"}</span></div>`;
}
function coursesMenu(m) {
  m.ns = m.ns || m.ids.map(() => m.p || LS.get("personnes", 2));
  m.ids.forEach((id, i) => { const r = trouver(id); if (r) ajouterCourses([r], m.ns[i]); });
  toast(`${m.ids.length} recettes ajoutées à la liste de courses`);
}
function rendreInspi() {
  const el = $("#in-res");
  if (!inspi || !inspi.ids.length) { el.innerHTML = ""; return; }
  const l = inspi.ids.map(trouver).filter(Boolean);
  const c = l.map((r) => (nutrition(r) || {}).c100).filter(Boolean);
  const moy = c.length ? Math.round(c.reduce((s, x) => s + x.kcal, 0) / c.length) : 0;
  el.innerHTML = `<h3 class="sous">Ton menu : ${l.length} repas pour ${inspi.p} pers.</h3>
    ${barreMelange(inspi, inR)}
    <div class="jm-liste">${l.map((r, i) => ligneMenu(r, i, (inspi.ns || [])[i] || inspi.p, (inspi.lock || []).includes(r.id))).join("")}</div>
    ${moy ? `<p class="aide">Moyenne : ${moy} kcal pour 100 g.</p>` : ""}
    <button id="in-courses" class="principal large jm-go">Créer la liste de courses</button>
    <div class="boutons deux"><button id="in-semaine" class="secondaire">📅 Mettre dans la semaine</button><button id="in-autre" class="secondaire">Tout recommencer</button></div>`;
  el.querySelectorAll(".photo").forEach((p) => io.observe(p));
}
$("#in-go").onclick = () => {
  const graine = Date.now().toString(36);
  inspi = { p: inP, graine, ids: choisirInspi(inR, graine, []) }; inspi.ns = inspi.ids.map(() => inP);
  LS.set("inspi", inspi); rendreInspi();
  if (!inspi.ids.length) toast("Aucune recette avec ces options : enlève-en une"); else $("#in-res").scrollIntoView({ behavior: "smooth" });
};
$("#in-res").onclick = (e) => {
  if (e.target.id === "in-courses") return coursesMenu(inspi);
  if (e.target.id === "in-semaine") {
    ops(inspi.ids.map(trouver).filter(Boolean).map((r, i) => ({ table: "ideas", action: "upsert", row: { id: uid(), week: cleSemaine(0), who: moi, recipe_id: r.id, title: r.t, note: `${(inspi.ns || [])[i] || inspi.p} pers.`, ts: Date.now() } })));
    return toast("Menu ajouté aux idées de la semaine");
  }
  if (e.target.id === "in-autre") return $("#in-go").onclick();
  clicMenu(e, inspi, (m) => LS.set("inspi", m), rendreInspi);
};

// ---------- Semaine ----------
function lundi(offset) { const d = new Date(); const j = (d.getDay() + 6) % 7; d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - j + offset * 7); return d; }
function cleSemaine(offset) { const d = lundi(offset); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; }
// Menu proposé automatiquement : le dimanche pour la semaine suivante, sinon si la semaine est vide
function rendreMenuAuto() {
  const el = $("#menu-auto");
  const dimanche = new Date().getDay() === 0, cible = dimanche ? 1 : 0;
  const cle = cleSemaine(cible);
  const vide = !(S.ideas || []).some((x) => x.week === cle);
  if (!vide || LS.get("menuRefuse", "") === cle || (semaineOffset !== 0 && semaineOffset !== cible) || !RECETTES.length) { el.innerHTML = ""; return; }
  let m = LS.get("menuAuto", null);
  if (!m || m.cle !== cle) { m = { cle, ids: choisirInspi(5, cle, []) }; LS.set("menuAuto", m); }
  m.ns = m.ns || m.ids.map(() => LS.get("personnes", 2));
  const l = m.ids.map(trouver).filter(Boolean);
  el.innerHTML = `<div class="menu-auto"><h3>🍽️ Menu proposé pour ${cible ? "la semaine prochaine" : "cette semaine"}</h3>
    <p class="aide">5 plats de saison, viandes variées, sans ce que vous n'aimez pas. Change ce qui ne te plaît pas, puis valide.</p>
    ${barreMelange(m, 5)}
    <div class="jm-liste">${l.map((r, i) => ligneMenu(r, i, m.ns[i], (m.lock || []).includes(r.id))).join("")}</div>
    <button id="ma-ok" class="principal large jm-go">Valider et créer la liste de courses</button>
    <div class="boutons deux"><button id="ma-sans" class="secondaire">Valider sans les courses</button><button id="ma-non" class="secondaire">Pas cette fois</button></div></div>`;
  el.querySelectorAll(".photo").forEach((p) => io.observe(p));
  el.onclick = (e) => {
    if (e.target.id === "ma-ok" || e.target.id === "ma-sans") {
      ops(m.ids.map(trouver).filter(Boolean).map((r, i) => ({ table: "ideas", action: "upsert", row: { id: uid(), week: cle, who: moi, recipe_id: r.id, title: r.t, note: `${m.ns[i]} pers.`, ts: Date.now() } })));
      if (e.target.id === "ma-ok") coursesMenu(m); else toast("Menu validé");
      return;
    }
    if (e.target.id === "ma-non") { LS.set("menuRefuse", cle); rendreMenuAuto(); return; }
    clicMenu(e, m, (x) => LS.set("menuAuto", x), rendreMenuAuto);
  };

}
function rendreSemaine() {
  rendreMenuAuto();
  const d = lundi(semaineOffset), f = new Date(d); f.setDate(f.getDate() + 6);
  $("#sem-label").textContent = semaineOffset === 0 ? "Cette semaine" : semaineOffset === 1 ? "Semaine prochaine" : `Du ${d.getDate()} ${MOIS[d.getMonth()]} au ${f.getDate()} ${MOIS[f.getMonth()]}`;
  const cle = cleSemaine(semaineOffset);
  const l = (S.ideas || []).filter((x) => x.week === cle);
  const el = $("#idees");
  if (!l.length) { el.innerHTML = `<p class="vide">Pas encore d'idée pour cette semaine.</p>`; return; }
  const qui = [...new Set(l.map((x) => x.who || "?"))];
  const nb = (x) => parseInt((x.note || "").match(/(\d+)\s*pers/)?.[1] || LS.get("personnes", 2));
  el.innerHTML = `<div class="jm-liste">${l.map((x) => { const r = x.recipe_id && trouver(x.recipe_id); return r ? `
    <div class="jm" data-idee="${esc(x.id)}"><div class="photo jm-ph" data-id="${esc(r.id)}">${esc(r.t[0])}</div>
      <div class="jm-c"><b data-r="${esc(r.id)}">${esc(r.t)}</b><small>${esc(resumeIng(r))}</small><span class="jm-meta">Idée de ${esc(x.who || "?")}</span>
        <div class="jm-b"><button data-rempl="${esc(x.id)}">Remplacer</button>
          <span class="jm-n"><button data-im="${esc(x.id)}" aria-label="Moins">−</button>${nb(x)} 🍴<button data-ip="${esc(x.id)}" aria-label="Plus">+</button></span>
          <button data-del-idee="${esc(x.id)}" aria-label="Supprimer">🗑</button></div></div></div>`
    : `<div class="idee"><span class="titre">${esc(x.title)}${x.note ? ` <span class="qui">· ${esc(x.note)}</span>` : ""} <span class="qui">· ${esc(x.who || "")}</span></span><button class="suppr" data-del-idee="${esc(x.id)}" aria-label="Supprimer">×</button></div>`; }).join("")}</div>
    ${l.some((x) => x.recipe_id && trouver(x.recipe_id)) ? `<button id="sem-courses" class="principal large jm-go">Créer la liste de courses</button>` : ""}`;
  el.querySelectorAll(".photo").forEach((p) => io.observe(p));
  void qui;
}

// ---------- Objectif sèche (aujourd'hui) ----------
function bilanJour() {
  const obj = LS.get("objectif", { kcal: 2200, prot: 160 });
  const l = (S.history || []).filter((h) => h.day === today() && (!h.who || h.who === moi));
  let kcal = 0, prot = 0;
  for (const h of l) { const r = trouver(h.recipe_id); const x = r && nutrition(r); if (x) { kcal += x.kcal || 0; prot += x.prot || 0; } }
  return { obj, l, kcal: Math.round(kcal), prot: Math.round(prot) };
}
function rendreSeche() {
  const { obj, l, kcal, prot } = bilanJour();
  const barre = (v, o) => `<div class="jauge"><i style="width:${Math.min(100, (v / o) * 100)}%" class="${v > o ? "trop" : ""}"></i></div>`;
  $("#seche").innerHTML = `<div class="seche">
    <div class="seche-t"><h3>Objectif sèche · aujourd'hui (${esc(moi || "")})</h3><button id="seche-reg" class="mini">Modifier</button></div>
    <div class="seche-l"><span>Calories</span><b>${kcal} / ${obj.kcal} kcal</b></div>${barre(kcal, obj.kcal)}
    <div class="seche-l"><span>Protéines</span><b>${prot} / ${obj.prot} g</b></div>${barre(prot, obj.prot)}
    <p class="aide">${l.length ? `${l.length} plat${l.length > 1 ? "s" : ""} coché${l.length > 1 ? "s" : ""} aujourd'hui (1 portion chacun). Reste ${Math.max(0, obj.kcal - kcal)} kcal et ${Math.max(0, obj.prot - prot)} g de protéines.` : "Coche ✓ sur les plats que tu manges aujourd'hui pour suivre ton total."}</p>
    <div id="seche-form" hidden class="ajout"><input id="seche-k" type="number" inputmode="numeric" value="${obj.kcal}" placeholder="kcal"><input id="seche-p" type="number" inputmode="numeric" value="${obj.prot}" placeholder="prot. g"><button id="seche-ok">OK</button></div>
  </div>`;
  $("#seche-reg").onclick = () => { $("#seche-form").hidden = !$("#seche-form").hidden; };
  $("#seche-ok").onclick = () => { const k = +$("#seche-k").value, p = +$("#seche-p").value; if (k > 800 && p > 20) { LS.set("objectif", { kcal: k, prot: p }); rendreSeche(); toast("Objectif enregistré"); } };
}

// ---------- Suivi du mois ----------
function rendreMois() {
  rendreSeche();
  const d = new Date(); d.setDate(1); d.setMonth(d.getMonth() + moisOffset);
  const pre = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`;
  $("#mois-label").textContent = MOIS[d.getMonth()][0].toUpperCase() + MOIS[d.getMonth()].slice(1) + " " + d.getFullYear();
  const l = (S.history || []).filter((h) => (h.day || "").startsWith(pre)).sort((a, b) => (b.day || "").localeCompare(a.day || ""));
  const sale = l.filter((h) => h.kind !== "sucre"), sucre = l.filter((h) => h.kind === "sucre");
  const diff = new Set(l.map((h) => h.recipe_id)).size;
  $("#compteurs").innerHTML = `<div><strong>${sale.length}</strong><span>plats salés</span></div><div><strong>${sucre.length}</strong><span>desserts</span></div><div><strong>${diff}</strong><span>recettes différentes</span></div>`;
  const ligne = (h) => `<div class="hist"><span class="titre" data-r="${esc(h.recipe_id)}">${esc(h.title)} <span class="qui">· ${esc(h.who || "")}${h.persons ? `, ${h.persons} pers.` : ""}</span></span><span class="date">${esc((h.day || "").slice(8, 10))}/${esc((h.day || "").slice(5, 7))}</span><button class="suppr" data-del-hist="${esc(h.id)}" aria-label="Supprimer">×</button></div>`;
  $("#mois-sale").innerHTML = sale.length ? sale.map(ligne).join("") : `<p class="vide">Rien de noté. Coche ✓ sur une recette quand tu l'as faite.</p>`;
  $("#mois-sucre").innerHTML = sucre.length ? sucre.map(ligne).join("") : `<p class="vide">Rien de noté pour l'instant.</p>`;
  $("#import-info").innerHTML = `<p>Sur la recette Marmiton (ou un autre site de recettes) : bouton Partager › <b>Copier</b>, puis colle le lien dans l'onglet <b>Réseaux</b> et touche « Créer la recette ». Elle arrive avec sa photo, ses ingrédients et ses étapes.</p>`;
}

// ---------- Rendu global & navigation ----------
function rendreGrilles() { rendreRecettes(); rendreFavoris(); rendreIA(); rendreReseaux(); rendreInspi(); rendreInFiltres(); }
function rendreTout() { cacheToutes = null; aimePasCache = null; rendreFiltres(); rendreGrilles(); rendreCourses(); rendreSemaine(); rendreMois(); if (fiche && !qEnCours) rendreFiche(); }
const TITRES = { recettes: "Recettes", favoris: "Favoris", reseaux: "Réseaux", frigo: "Idées repas", semaine: "Idées de la semaine", courses: "Liste de courses", mois: "Suivi des plats" };
const pileVues = [];
function vue(n, retour) {
  const act = ($(".vue.active") || {}).id;
  if (!retour && act && act !== "v-" + n) { pileVues.push(act.slice(2)); if (pileVues.length > 20) pileVues.shift(); }
  $$(".vue").forEach((v) => v.classList.toggle("active", v.id === "v-" + n));
  $$(".onglets button").forEach((b) => b.classList.toggle("on", b.dataset.vue === n));
  $("#titre").textContent = TITRES[n];
  $("#b-select").style.display = ["recettes", "favoris", "frigo", "reseaux"].includes(n) ? "" : "none";
  window.scrollTo(0, 0);
}
$$(".onglets button").forEach((b) => (b.onclick = () => vue(b.dataset.vue)));

const GROUPES = [
  ["plat", "Type de plat", () => [...PLATS.map(([k, l]) => [k, l]), ["dessert", "Desserts"]]],
  ["viande", "Viande / protéine", () => [["poulet", "Poulet"], ["dinde", "Dinde"], ["boeuf", "Bœuf"], ["porc", "Porc, charcuterie"], ["veau", "Veau"], ["agneau", "Agneau"], ["thon", "Thon"], ["poisson", "Saumon, poisson"], ["oeufs", "Œufs"], ["vege", "Végétarien"]]],
  ["accomp", "Accompagnement", () => [["riz", "Riz"], ["pates", "Pâtes"], ["pdt", "Pommes de terre"], ["semoule", "Semoule, quinoa"], ["legumineuses", "Lentilles, pois chiches"], ["legumes", "Légumes"]]],
  ["mode", "Cuisson", () => Object.entries(MODES)],
  ["temps", "Temps", () => [["20", "20 min max"], ["30", "30 min max"], ["45", "45 min max"], ["999", "Plus long (mijoté)"]]],
  ["cat", "Salé / sucré", () => [["sale", "Salé"], ["sucre", "Sucré"], ["ajout", "Ajoutées (réseaux, IA)"]]],
];
const libelle = (g, k) => (GROUPES.find((x) => x[0] === g)[2]().find((x) => x[0] === k) || [, k])[1];
function rendreFiltres() {
  const nb = Object.values(F.sel).reduce((s, l) => s + l.length, 0);
  $("#nb-filtres").textContent = nb ? ` · ${nb}` : "";
  $("#b-filtres").classList.toggle("on", nb > 0 || !$("#filtres").hidden);
  $("#f-actifs").innerHTML = Object.entries(F.sel).flatMap(([g, l]) => l.map((k) => `<button data-g="${g}" data-k="${esc(k)}" class="on">${esc(libelle(g, k))} ✕</button>`)).join("")
    + (nb > 1 ? `<button data-tout="1">Tout effacer</button>` : "");
  $("#filtres").innerHTML = GROUPES.map(([g, titre, opts]) => `<div class="groupe"><h4>${titre}</h4><div class="chips multi">${opts().map(([k, l]) => `<button data-g="${g}" data-k="${esc(k)}" class="${F.sel[g].includes(k) ? "on" : ""}">${esc(l)}</button>`).join("")}</div></div>`).join("")
    + `<p class="aide">Plusieurs choix possibles. Dans un même groupe, c'est « l'un ou l'autre » (ex. Poulet ou Dinde).</p><button id="f-ok" class="principal large">Voir les ${filtrer().length} recettes</button>`;
}
function basculerFiltre(g, k) {
  const l = F.sel[g], i = l.indexOf(k); i >= 0 ? l.splice(i, 1) : l.push(k);
  LS.set("filtres", F.sel); rendreFiltres(); rendreRecettes();
}
$("#b-filtres").onclick = () => { $("#filtres").hidden = !$("#filtres").hidden; rendreFiltres(); };
$("#filtres").onclick = (e) => {
  if (e.target.id === "f-ok") { $("#filtres").hidden = true; rendreFiltres(); return; }
  const b = e.target.closest("[data-g]"); if (b) basculerFiltre(b.dataset.g, b.dataset.k);
};
$("#f-actifs").onclick = (e) => {
  if (e.target.closest("[data-tout]")) { for (const g in F.sel) F.sel[g] = []; LS.set("filtres", F.sel); rendreFiltres(); rendreRecettes(); return; }
  const b = e.target.closest("[data-g]"); if (b) basculerFiltre(b.dataset.g, b.dataset.k);
};
{ const sv = LS.get("filtres", null); if (sv) for (const g in F.sel) if (Array.isArray(sv[g])) F.sel[g] = sv[g]; }
let tq; $("#q").oninput = (e) => { clearTimeout(tq); tq = setTimeout(() => { F.q = e.target.value; rendreRecettes(); }, 150); };
$("#tri").onchange = (e) => { F.tri = e.target.value; rendreRecettes(); };
$("#cache-faits").onchange = (e) => { F.cache = e.target.checked; rendreRecettes(); };
$("#fermer").onclick = fermerFiche;
$("#fiche").onclick = (e) => { if (e.target.id === "fiche") fermerFiche(); };

$("#courses").onclick = (e) => {
  const pr = e.target.closest("[data-prix]");
  if (pr) { e.preventDefault(); return corrigerPrix(pr.dataset.prix); }
  const del = e.target.closest("[data-del]");
  if (del) { e.preventDefault(); ops([{ table: "items", action: "delete", id: del.dataset.del }]); }
};
function toutCocher(v) {
  const l = (S.items || []).filter((x) => !horsListe(x) && !!x.done !== v);
  if (!l.length) return toast(v ? "Tout est déjà coché" : "Rien n'est coché");
  ops(l.map((x) => ({ table: "items", action: "upsert", row: { ...x, done: v ? 1 : 0 } })));
  toast(v ? `${l.length} articles cochés` : `${l.length} articles décochés`);
}
$("#tout-cocher").onclick = () => toutCocher(true);
$("#tout-decocher").onclick = () => toutCocher(false);
$("#courses").onchange = (e) => {
  const id = e.target.dataset.id; if (!id) return;
  const it = S.items.find((x) => x.id === id);
  if (it) ops([{ table: "items", action: "upsert", row: { ...it, done: e.target.checked ? 1 : 0 } }]);
};
$("#form-article").onsubmit = (e) => {
  e.preventDefault(); const v = $("#art-txt").value.trim(); if (!v) return;
  const m = v.match(/^(\d+(?:[.,]\d+)?\s*(?:g|kg|ml|cl|l)?)\s+(.*)$/i);
  ops([{ table: "items", action: "upsert", row: { id: uid(), name: m ? m[2] : v, qty: m ? m[1] : "", rayon: rayonDe(v), done: 0, recipe: "", who: moi, ts: Date.now() } }]);
  $("#art-txt").value = "";
  $("#art-txt").focus(); // le clavier reste ouvert pour enchaîner
  pastille("#form-article", "✓ " + (m ? m[2] : v) + " ajouté");
};
// Pastille verte « ajouté » à côté du champ, sans fermer le clavier
function pastille(form, txt) {
  const f = $(form); if (!f) return;
  let p = f.querySelector(".pastille");
  if (!p) { p = document.createElement("span"); p.className = "pastille"; f.appendChild(p); }
  p.textContent = txt.length > 34 ? txt.slice(0, 32) + "…" : txt;
  p.classList.remove("on"); void p.offsetWidth; p.classList.add("on");
  clearTimeout(p._t); p._t = setTimeout(() => p.classList.remove("on"), 1600);
}
// Toucher « Ajouter » ne doit pas retirer le focus du champ (sinon l'iPhone ferme le clavier)
for (const sel of ["#form-article button", "#form-placard button"]) {
  const b = $(sel); if (b) { b.addEventListener("pointerdown", (e) => e.preventDefault()); b.addEventListener("mousedown", (e) => e.preventDefault()); b.addEventListener("touchstart", (e) => { e.preventDefault(); b.closest("form").requestSubmit(); }, { passive: false }); }
}
$("#form-placard").onsubmit = (e) => {
  e.preventDefault();
  const v = $("#placard-txt").value.split(/[,;\n]+/).map((x) => x.trim()).filter(Boolean); if (!v.length) return;
  ops(v.map((name) => ({ table: "items", action: "upsert", row: { id: uid(), name, qty: "", rayon: "p", done: 0, recipe: "", who: moi, ts: Date.now() } })));
  $("#placard-txt").value = "";
  $("#placard-txt").focus();
  pastille("#form-placard", "✓ Ajouté au placard");
};
$("#placard-liste").onclick = (e) => { const d = e.target.closest("[data-del]"); if (d) ops([{ table: "items", action: "delete", id: d.dataset.del }]); };
$("#vider").onclick = () => { if ((S.items || []).some((x) => x.done)) ops([{ table: "items", action: "clear_done" }]); };

$("#form-idee").onsubmit = (e) => {
  e.preventDefault(); const v = $("#idee-txt").value.trim(); if (!v) return;
  ops([{ table: "ideas", action: "upsert", row: { id: uid(), week: cleSemaine(semaineOffset), who: moi, recipe_id: "", title: v, note: "", ts: Date.now() } }]);
  $("#idee-txt").value = "";
};
$("#idees").onclick = (e) => {
  const g = (k) => e.target.closest("[data-" + k + "]");
  const idee = (id) => (S.ideas || []).find((x) => x.id === id);
  const n = (x) => parseInt((x.note || "").match(/(\d+)\s*pers/)?.[1] || LS.get("personnes", 2));
  let b;
  if (e.target.id === "sem-courses") {
    (S.ideas || []).filter((x) => x.week === cleSemaine(semaineOffset) && x.recipe_id && trouver(x.recipe_id)).forEach((x) => ajouterCourses([trouver(x.recipe_id)], n(x)));
    return toast("Liste de courses créée");
  }
  if ((b = g("rempl"))) { const x = idee(b.dataset.rempl); const deja = (S.ideas || []).filter((y) => y.week === x.week).map((y) => y.recipe_id); const nv = trouver(choisirInspi(1, Date.now().toString(36), deja)[0]); if (nv) ops([{ table: "ideas", action: "upsert", row: { ...x, recipe_id: nv.id, title: nv.t, ts: Date.now() } }]); return; }
  if ((b = g("im")) || (b = g("ip"))) { const x = idee(b.dataset.im || b.dataset.ip); const v = Math.max(1, Math.min(20, n(x) + (b.dataset.im ? -1 : 1))); ops([{ table: "ideas", action: "upsert", row: { ...x, note: `${v} pers.`, ts: Date.now() } }]); return; }
  const ph = e.target.closest(".jm"); if (ph && !e.target.closest("button")) { const r = ph.querySelector("[data-r]"); if (r) return ouvrirFiche(r.dataset.r); }
  const del = e.target.closest("[data-del-idee]");
  if (del) return ops([{ table: "ideas", action: "delete", id: del.dataset.delIdee }]);
  const t = e.target.closest("[data-r]"); if (t && t.dataset.r) ouvrirFiche(t.dataset.r);
};
$("#sem-prec").onclick = () => { semaineOffset--; rendreSemaine(); };
$("#sem-suiv").onclick = () => { semaineOffset++; rendreSemaine(); };
$("#mois-prec").onclick = () => { moisOffset--; rendreMois(); };
$("#mois-suiv").onclick = () => { if (moisOffset < 0) { moisOffset++; rendreMois(); } };
$("#v-mois").onclick = (e) => {
  const d = e.target.closest("[data-del-hist]"); if (d) return ops([{ table: "history", action: "delete", id: d.dataset.delHist }]);
  const t = e.target.closest("[data-r]"); if (t && trouver(t.dataset.r)) ouvrirFiche(t.dataset.r);
};

// ---------- Mise en route ----------
function ouvrirSetup() { $("#setup").hidden = false; }
let quiChoisi = moi;
$$("#qui button").forEach((b) => {
  if (b.dataset.v === moi) b.classList.add("on");
  b.onclick = () => { quiChoisi = b.dataset.v; $$("#qui button").forEach((x) => x.classList.toggle("on", x === b)); };
});
$("#setup-ok").onclick = async () => {
  const p = $("#pin").value.trim();
  if (!quiChoisi) return ($("#setup-err").textContent = "Choisis ton prénom.");
  if (!/^\d{4}$/.test(p)) return ($("#setup-err").textContent = "Le code doit faire 4 chiffres.");
  try {
    const r = await fetch(API("/api/setup"), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ pin: p }) }).then((x) => x.json());
    if (!r.ok) return ($("#setup-err").textContent = "Code famille incorrect.");
    pin = p; moi = quiChoisi; LS.set("pin", pin); LS.set("moi", moi);
    $("#setup").hidden = true; charger(true);
    proposerFaceID();
  } catch { $("#setup-err").textContent = "Impossible de joindre le relais. Vérifie ta connexion."; }
};

// ---------- Verrou : code à 4 chiffres + Face ID ----------
const b64 = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf)));
const deb64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
const alea = (n) => crypto.getRandomValues(new Uint8Array(n));
let saisie = "", deverrouille = false, cacheDepuis = 0;
async function faceIDDispo() {
  try { return !!(window.PublicKeyCredential && (await PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable())); } catch { return false; }
}
function majPoints() { $$("#v-points i").forEach((p, i) => p.classList.toggle("on", i < saisie.length)); }
function deverrouiller() { deverrouille = true; saisie = ""; majPoints(); $("#verrou").hidden = true; }
function verrouiller() {
  if (!pin || !moi) return;
  if (LS.get("delaiVerrou", -1) < 0) return deverrouiller();
  deverrouille = false; saisie = ""; majPoints();
  const fid = !!LS.get("faceid", null);
  $("#verrou").classList.toggle("mode-faceid", fid);
  $("#v-msg").textContent = fid ? "Touchez l'écran pour Face ID" : "Entre le code famille";
  $("#v-pave").hidden = fid; $("#v-points").hidden = fid; $("#v-activer").hidden = true; $("#v-plustard").hidden = true;
  $("#v-faceid-grand").hidden = !fid; $("#v-code").hidden = !fid;
  $("#v-faceid").classList.toggle("cache", !fid);
  $("#verrou").hidden = false;
  if (fid) setTimeout(essayerFaceID, 150);
}
let fidEnCours = false;
async function essayerFaceID() {
  const id = LS.get("faceid", null); if (!id || deverrouille || fidEnCours) return;
  fidEnCours = true;
  try {
    await navigator.credentials.get({ publicKey: { challenge: alea(32), allowCredentials: [{ id: deb64(id), type: "public-key", transports: ["internal"] }], userVerification: "required", timeout: 60000 } });
    fidEnCours = false; deverrouiller();
  } catch { fidEnCours = false; $("#v-msg").textContent = "Touchez l'écran pour Face ID"; }
}
function afficherCode() {
  $("#verrou").classList.remove("mode-faceid");
  $("#v-pave").hidden = false; $("#v-points").hidden = false; $("#v-faceid-grand").hidden = true; $("#v-code").hidden = true;
  $("#v-msg").textContent = "Entre le code famille";
}
async function activerFaceID() {
  try {
    const c = await navigator.credentials.create({ publicKey: {
      rp: { name: "Recettes" }, user: { id: alea(16), name: moi || "Recettes", displayName: moi || "Recettes" }, challenge: alea(32),
      pubKeyCredParams: [{ type: "public-key", alg: -7 }, { type: "public-key", alg: -257 }],
      authenticatorSelection: { authenticatorAttachment: "platform", userVerification: "required", residentKey: "preferred" }, timeout: 60000,
    } });
    LS.set("faceid", b64(c.rawId)); toast("Face ID activé"); deverrouiller();
  } catch { toast("Face ID n'a pas pu être activé"); }
}
async function proposerFaceID() {
  if (LS.get("faceid", null) || LS.get("faceid-non", false) || !(await faceIDDispo())) return deverrouiller();
  $("#v-msg").textContent = "Activer Face ID pour ouvrir l'appli sans taper le code ?";
  $("#v-pave").hidden = true; $("#v-points").hidden = true; $("#v-activer").hidden = false; $("#v-plustard").hidden = false;
  $("#verrou").hidden = false;
}
$("#v-plustard").onclick = () => { LS.set("faceid-non", true); deverrouiller(); };
$("#v-activer").onclick = activerFaceID;
// En mode Face ID : un simple appui n'importe où sur l'écran lance Face ID (iOS exige un geste).
$("#verrou").addEventListener("click", (e) => {
  if (!$("#verrou").classList.contains("mode-faceid")) return;
  if (e.target.closest("#v-code")) return afficherCode();
  essayerFaceID();
});
$("#verrou").addEventListener("dblclick", (e) => e.preventDefault());
$("#v-pave").onclick = (e) => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.k === "faceid") return essayerFaceID();
  if (b.dataset.k === "eff") { saisie = saisie.slice(0, -1); return majPoints(); }
  if (saisie.length >= 4) return;
  saisie += b.textContent.trim(); majPoints();
  if (saisie.length === 4) {
    if (saisie === pin) setTimeout(() => (LS.get("faceid", null) ? deverrouiller() : proposerFaceID()), 120);
    else { const p = $("#v-points"); p.classList.add("erreur"); $("#v-msg").textContent = "Code incorrect"; setTimeout(() => { p.classList.remove("erreur"); saisie = ""; majPoints(); }, 400); }
  }
};
document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "hidden") cacheDepuis = Date.now();
  else { const d = LS.get("delaiVerrou", 2); if (d > 0 && deverrouille && cacheDepuis && Date.now() - cacheDepuis > d * 60 * 1000) verrouiller(); }
});

// ---------- Panneau (réglages, ajout de recette) ----------
function ouvrirPanneau(html) { $("#panneau-contenu").innerHTML = html; $("#panneau").hidden = false; document.body.style.overflow = "hidden"; $("#panneau .fiche-int").scrollTop = 0; }
function fermerPanneau() { $("#panneau").hidden = true; if (!fiche) document.body.style.overflow = ""; }
$("#fermer-p").onclick = fermerPanneau;
$("#panneau").onclick = (e) => { if (e.target.id === "panneau") fermerPanneau(); };

// Ajouter une recette vue sur Instagram, TikTok…
function reduireImage(fichier, max, qualite) {
  return new Promise((ok, ko) => {
    const img = new Image(), url = URL.createObjectURL(fichier);
    img.onload = () => {
      const k = Math.min(1, max / Math.max(img.width, img.height));
      const c = document.createElement("canvas"); c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
      c.getContext("2d").drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
      ok(c.toDataURL("image/jpeg", qualite));
    };
    img.onerror = ko; img.src = url;
  });
}
let ajoutImage = null, ajoutPhoto = null;
function ouvrirAjout() { vue("reseaux"); fermerFiche(); setTimeout(() => $("#rs-lien").focus(), 100); }
$("#rs-img").onchange = async (e) => {
  const f = e.target.files[0]; if (!f) return;
  try {
    ajoutImage = await reduireImage(f, 1100, 0.75); ajoutPhoto = await reduireImage(f, 640, 0.7);
    $("#rs-apercu").hidden = false; $("#rs-apercu").innerHTML = `<img src="${ajoutPhoto}" alt="">`;
  } catch { toast("Image illisible"); return; }
  e.target.value = "";
  creerReseau(); // la capture suffit : on lance la création tout de suite
};
let rsEnCours = false;
async function creerReseau() {
  if (rsEnCours) return;
  const texte = $("#rs-txt").value.trim(), lien = $("#rs-lien").value.trim();
  if (document.activeElement) document.activeElement.blur();
  if (!texte && !lien && !ajoutImage) { $("#rs-etat").textContent = "Colle d'abord le lien de la vidéo."; return; }
  if (/instagram\.com/.test(lien) && !texte && !ajoutImage) {
    $("#rs-plus").open = true;
    $("#rs-etat").textContent = "Instagram ne laisse pas lire ses vidéos : ajoute une capture d'écran de la recette (ou colle la description) ci-dessous, puis touche « Créer la recette ».";
    return;
  }
  // Lien d'un site de recettes (Marmiton, 750g…) : le relais lit la fiche recette de la page, sans IA
  const siteRecette = lien && !texte && !ajoutImage && /^https?:\/\//.test(lien) && !/tiktok|instagram|youtu|facebook|fb\.watch|pinterest|snapchat|threads\.net/i.test(lien);
  if (siteRecette) return importerLien(lien);
  rsEnCours = true; const b = $("#rs-go"); b.disabled = true;
  $("#rs-etat").innerHTML = `<span class="chargement"></span>${ajoutImage ? "Lecture de la capture" : "Lecture de la vidéo"} et création de la recette… (10 à 40 secondes)`;
  $("#rs-etat").scrollIntoView({ behavior: "smooth", block: "center" });
  try {
    const { recette } = await api("/api/ajout", { texte, lien, image: ajoutImage });
    if (ajoutPhoto) recette.photo = ajoutPhoto;
    ops([{ table: "imports", action: "upsert", row: { id: recette.id, data: { ...recette }, who: moi, ts: Date.now() } }]);
    cacheToutes = null;
    $("#rs-lien").value = ""; $("#rs-txt").value = ""; ajoutImage = ajoutPhoto = null; $("#rs-apercu").hidden = true; $("#rs-plus").open = false;
    $("#rs-etat").textContent = "✓ « " + recette.t + " » est ajoutée ci-dessous.";
    ouvrirFiche(recette.id);
  } catch (e) { $("#rs-etat").textContent = "Ça n'a pas marché : " + e.message; }
  finally { rsEnCours = false; b.disabled = false; }
}
async function importerLien(lien) {
  rsEnCours = true; const b = $("#rs-go"); b.disabled = true;
  $("#rs-etat").innerHTML = `<span class="chargement"></span>Lecture de la recette…`;
  try {
    $("#rs-etat").innerHTML = `<span class="chargement"></span>Lecture de la recette et calcul des quantités… (10 à 30 secondes)`;
    const { recette } = await api("/api/import-lien", { url: lien });
    ops([{ table: "imports", action: "upsert", row: { id: recette.id, data: { ...recette }, who: moi, ts: Date.now() } }]);
    cacheToutes = null;
    $("#rs-lien").value = "";
    $("#rs-etat").textContent = "✓ « " + (recette.t || recette.titre) + " » est ajoutée aux recettes.";
    ouvrirFiche(recette.id);
  } catch (e) { $("#rs-etat").textContent = "Ça n'a pas marché : " + e.message; $("#rs-plus").open = /Copie la recette/.test(e.message); }
  finally { rsEnCours = false; b.disabled = false; }
}
$("#rs-go").onclick = creerReseau;
$("#rs-lien").addEventListener("input", (e) => {
  if (/^https:\/\/\S*(tiktok|youtube|youtu\.be)\S*$/.test(e.target.value.trim())) setTimeout(creerReseau, 300);
});
function rendreReseaux() {
  const l = toutes().filter((r) => r.ajout || r.importe);
  poserGrille($("#liste-reseaux"), l, "Pas encore de recette des réseaux. Colle un lien ci-dessus.");
}

// Réglages
async function ouvrirReglages() {
  const fid = !!LS.get("faceid", null), dispo = await faceIDDispo();
  const pers = LS.get("personnes", 2), app = LS.get("appareil", ""), delai = LS.get("delaiVerrou", -1);
  ouvrirPanneau(`<div class="contenu reglages"><h2>Paramètres</h2>
    <h3>Profil</h3>
    <div class="ligne-r"><span>Je suis</span><div class="chips" id="r-qui">${["Antonin", "Léa"].map((x) => `<button data-v="${x}" class="${x === moi ? "on" : ""}">${x}</button>`).join("")}</div></div>
    <div class="ligne-r"><span>Personnes par défaut</span><div class="portions"><button id="r-moins">−</button><strong id="r-n">${pers}</strong><button id="r-plus">+</button></div></div>
    <div class="ligne-r col"><span>Appareil préféré</span><div class="chips" id="r-app">${[["", "Aucun"], ...Object.entries(MODES)].map(([k, v]) => `<button data-v="${k}" class="${k === app ? "on" : ""}">${v}</button>`).join("")}</div></div>
    <h3>Ce qu'on n'aime pas</h3>
    <p class="aide">Coche ce que vous ne voulez pas voir : les recettes qui en contiennent disparaissent (recettes, idées, frigo). Décoche quand tu veux.</p>
    <div class="coches" id="r-aimepas">${AIME_PAS.map(([k]) => `<label><input type="checkbox" value="${esc(k)}" ${LS.get("aimePas", []).includes(k) ? "checked" : ""}> ${esc(k)}</label>`).join("")}</div>
    <div class="ligne-r col"><span>Autre chose ?</span><input id="r-exclus" class="champ" value="${esc(LS.get("exclus", ""))}" placeholder="ex. fenouil, cornichons"><small class="aide">Séparés par des virgules.</small></div>
    <h3>Sécurité</h3>
    <p class="aide">Les données sont déjà protégées par le code famille. Sur iPhone, une appli web ne peut pas lancer Face ID sans la fenêtre « clé d'accès » d'Apple : c'est pour ça que le verrouillage est désactivé par défaut.</p>
    <div class="ligne-r"><span>Face ID</span>${dispo ? `<button id="r-faceid" class="mini ${fid ? "on" : ""}">${fid ? "Activé" : "Désactivé"}</button>` : `<small class="aide">Indisponible sur cet appareil</small>`}</div>
    <div class="ligne-r col"><span>Verrouiller l'appli</span><div class="chips" id="r-delai">${[[-1, "Jamais (recommandé)"], [0, "À chaque lancement"], [2, "Après 2 min"], [10, "Après 10 min"]].map(([k, v]) => `<button data-v="${k}" class="${k === delai ? "on" : ""}">${v}</button>`).join("")}</div></div>
    <div class="ligne-r col"><span>Changer le code famille</span>
      <div class="ajout"><input id="r-ancien" type="password" inputmode="numeric" maxlength="4" placeholder="Ancien"><input id="r-nouveau" type="password" inputmode="numeric" maxlength="4" placeholder="Nouveau"><button id="r-code">OK</button></div>
      <small class="aide">Le nouveau code sera demandé sur l'autre téléphone.</small></div>
    <h3>Appli</h3>
    <button id="r-photos" class="secondaire large">Vider le cache des photos</button>
    <button id="r-maj" class="secondaire large">Rechercher une mise à jour</button>
    <p class="aide">${toutes().length} recettes · ${attente.length ? attente.length + " modification(s) en attente d'envoi" : "tout est synchronisé"}</p></div>`);
  $$("#r-qui button").forEach((b) => (b.onclick = () => { moi = b.dataset.v; LS.set("moi", moi); $$("#r-qui button").forEach((x) => x.classList.toggle("on", x === b)); }));
  const majN = (d) => { const n = Math.min(12, Math.max(1, LS.get("personnes", 2) + d)); LS.set("personnes", n); selN = n; $("#r-n").textContent = n; };
  $("#r-moins").onclick = () => majN(-1); $("#r-plus").onclick = () => majN(1);
  $$("#r-app button").forEach((b) => (b.onclick = () => { LS.set("appareil", b.dataset.v); $$("#r-app button").forEach((x) => x.classList.toggle("on", x === b)); }));
  $$("#r-delai button").forEach((b) => (b.onclick = () => { LS.set("delaiVerrou", +b.dataset.v); $$("#r-delai button").forEach((x) => x.classList.toggle("on", x === b)); }));
  $("#r-exclus").onchange = (e) => { LS.set("exclus", e.target.value); aimePasCache = null; rendreGrilles(); toast("Préférence enregistrée"); };
  $("#r-aimepas").onchange = () => { LS.set("aimePas", $$("#r-aimepas input:checked").map((x) => x.value)); aimePasCache = null; rendreGrilles(); };
  if ($("#r-faceid")) $("#r-faceid").onclick = async () => {
    if (LS.get("faceid", null)) { LS.set("faceid", null); LS.set("faceid-non", true); toast("Face ID désactivé"); }
    else { LS.set("faceid-non", false); await activerFaceID(); }
    ouvrirReglages();
  };
  $("#r-code").onclick = async () => {
    const a = $("#r-ancien").value, n = $("#r-nouveau").value;
    if (a !== pin) return toast("Ancien code incorrect");
    if (!/^\d{4}$/.test(n)) return toast("Le nouveau code doit faire 4 chiffres");
    try { await api("/api/pin", { nouveau: n }); pin = n; LS.set("pin", n); toast("Code famille changé"); $("#r-ancien").value = $("#r-nouveau").value = ""; }
    catch { toast("Impossible de changer le code sans réseau"); }
  };
  $("#r-photos").onclick = async () => { localStorage.removeItem("photos"); try { await caches.delete("photos"); } catch {} toast("Cache des photos vidé"); };
  $("#r-maj").onclick = async () => {
    const b = $("#r-maj"); b.disabled = true; b.textContent = "Recherche…";
    const res = await verifierMaj(true);
    if (res === "nouvelle") { b.textContent = "Nouvelle version, rechargement…"; return; }
    b.disabled = false; b.textContent = "Rechercher une mise à jour";
    toast(res === "a-jour" ? "L'appli est déjà à jour (version " + MA_VERSION + ")" : "Pas de réseau : réessaie plus tard");
  };
}
$("#b-reglages").onclick = ouvrirReglages;

// ---------- Glisser du bord gauche vers la droite = retour (comme dans les applis) ----------
function couchePremier() {
  if (!$("#pas").hidden) return ["#pas", fermerPas];
  if (!$("#panneau").hidden) return ["#panneau", fermerPanneau];
  if (!$("#fiche").hidden) return ["#fiche", fermerFiche];
  return null;
}
function retour() {
  const c = couchePremier(); if (c) return c[1]();
  if (!$("#filtres").hidden) { $("#filtres").hidden = true; return rendreFiltres(); }
  const p = pileVues.pop(); if (p) vue(p, true);
}
{
  let x0 = null, y0 = 0, dx = 0, el = null, horiz = null;
  document.addEventListener("touchstart", (e) => {
    const t = e.touches[0]; if (t.clientX > 34 || e.touches.length > 1) { x0 = null; return; }
    x0 = t.clientX; y0 = t.clientY; dx = 0; horiz = null;
    const c = couchePremier(); el = c ? $(c[0] + " .fiche-int") : $("main") || document.body;
  }, { passive: true });
  document.addEventListener("touchmove", (e) => {
    if (x0 == null) return;
    const t = e.touches[0]; dx = t.clientX - x0; const dy = t.clientY - y0;
    if (horiz == null && (Math.abs(dx) > 8 || Math.abs(dy) > 8)) horiz = Math.abs(dx) > Math.abs(dy);
    if (!horiz) return;
    if (e.cancelable) e.preventDefault();
    if (el && dx > 0) { el.style.transition = "none"; el.style.transform = `translateX(${dx}px)`; }
  }, { passive: false });
  document.addEventListener("touchend", () => {
    if (x0 == null) return;
    const ok = horiz && dx > 90;
    if (el) { el.style.transition = "transform .2s ease"; el.style.transform = ok && couchePremier() ? "translateX(100%)" : ""; }
    const e2 = el; setTimeout(() => { if (e2) { e2.style.transform = ""; e2.style.transition = ""; } }, ok ? 200 : 220);
    if (ok) setTimeout(retour, couchePremier() ? 180 : 0);
    x0 = null;
  });
}

// ---------- Démarrage ----------
if (!LS.get("verrouV2", false)) { LS.set("delaiVerrou", -1); LS.set("verrouV2", true); }
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
// Mise à jour automatique : sur iPhone, l'appli rouverte depuis l'arrière-plan garde l'ancienne version.
// Au retour au premier plan, on regarde si index.html annonce un nouvel app.js et on recharge.
const MA_VERSION = ((document.querySelector('script[src*="app.js"]') || {}).src || "").match(/v=(\d+)/)?.[1];
let derniereVerifMaj = 0;
// Renvoie "a-jour", "nouvelle" (et recharge) ou "erreur". force = demandé depuis les réglages.
async function verifierMaj(force) {
  if (!MA_VERSION || (!force && Date.now() - derniereVerifMaj < 60000)) return;
  derniereVerifMaj = Date.now();
  try {
    const html = await fetch("./index.html?maj=" + Date.now(), { cache: "no-store" }).then((r) => (r.ok ? r.text() : ""));
    const v = (html.match(/app\.js\?v=(\d+)/) || [])[1];
    if (!v) return "erreur";
    if (v === MA_VERSION) return "a-jour";
    if (!force && (!$("#pas").hidden || !$("#panneau").hidden || rsEnCours)) return "nouvelle";
    try { const r = await navigator.serviceWorker?.getRegistration(); if (r) await r.update(); } catch {}
    location.reload();
    return "nouvelle";
  } catch { return "erreur"; }
}
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") verifierMaj(); });
setTimeout(verifierMaj, 3000);
Promise.all([
  fetch("data/recettes.json?v=" + Date.now()).then((r) => r.json()),
  fetch("data/nutrition.json?v=" + Date.now()).then((r) => r.json()).catch(() => null),
]).then(([d, n]) => { RECETTES = d; NUT = n; rendreTout(); });
majSelection();
rendreTout();
if (!pin || !moi) ouvrirSetup(); else { verrouiller(); charger(true); }
}
