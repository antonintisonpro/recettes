{
// ---------- Outils ----------
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const norm = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
const LS = {
  get(k, d) { try { const v = localStorage.getItem(k); return v ? JSON.parse(v) : d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
};
const today = () => { const d = new Date(); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; };
function toast(msg) { const t = $("#toast"); t.textContent = msg; t.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => (t.hidden = true), 2200); }

const MODES = { mc: "Monsieur Cuisine", air: "Air fryer", four: "Four", poele: "Poêle / cocotte", sans: "Sans cuisson" };
const RAYONS = { f: "Fruits et légumes", v: "Viandes et charcuterie", c: "Crèmerie et œufs", b: "Boulangerie", e: "Épicerie", s: "Surgelés", x: "Divers" };
const ORDRE_RAYONS = ["f", "v", "c", "b", "e", "s", "x"];
const MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];

// ---------- État ----------
let RECETTES = [];
let S = LS.get("etat", { rev: -1, items: [], ideas: [], history: [], imports: [] });
let moi = LS.get("moi", null);
let pin = LS.get("pin", null);
const F = { q: "", mode: "", cat: "", tri: "pert", cache: false };
let semaineOffset = 0, moisOffset = 0;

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
    const { rev } = await api("/api/rev");
    if (force || rev !== S.rev) {
      S = await api("/api/state");
      LS.set("etat", S);
      rendreTout();
    }
    setSync("ok");
  } catch (e) {
    setSync("err");
    if (e.status === 401 || e.status === 428) { pin = null; LS.set("pin", null); ouvrirSetup(); }
  }
}
let file = Promise.resolve();
function ops(liste) {
  // applique en local tout de suite, puis envoie au relais
  for (const o of liste) appliquerLocal(o);
  LS.set("etat", S);
  rendreTout();
  file = file.then(() => api("/api/ops", { ops: liste }).then((r) => { S.rev = r.rev; LS.set("etat", S); setSync("ok"); }).catch(() => { setSync("err"); toast("Pas de connexion, réessaie dans un instant"); }));
}
function appliquerLocal(o) {
  const t = S[o.table];
  if (!t) return;
  if (o.action === "delete") S[o.table] = t.filter((r) => r.id !== o.id);
  else if (o.action === "upsert") { const i = t.findIndex((r) => r.id === o.row.id); if (i >= 0) t[i] = { ...t[i], ...o.row }; else t.push(o.row); }
  else if (o.action === "clear_done") S.items = t.filter((r) => !r.done);
}
setInterval(() => { if (document.visibilityState === "visible") charger(); }, 4000);
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") charger(); });

// ---------- Photos (Wikimedia Commons, libres de droits) ----------
const photos = LS.get("photos", {});
const enCours = {};
function photoPour(r) {
  if (r.photo) return Promise.resolve({ url: r.photo, page: r.source });
  const cle = r.img || r.t;
  if (photos[cle] !== undefined) return Promise.resolve(photos[cle]);
  if (enCours[cle]) return enCours[cle];
  const u = "https://commons.wikimedia.org/w/api.php?action=query&format=json&origin=*&generator=search&gsrnamespace=6&gsrlimit=3&prop=imageinfo&iiprop=url&iiurlwidth=640&gsrsearch=" + encodeURIComponent(cle + " filetype:bitmap");
  enCours[cle] = fetch(u).then((x) => x.json()).then((j) => {
    const pages = Object.values((j.query && j.query.pages) || {}).sort((a, b) => a.index - b.index);
    const p = pages.find((p) => p.imageinfo && /\.(jpe?g|png|webp)$/i.test(p.title));
    const res = p ? { url: p.imageinfo[0].thumburl || p.imageinfo[0].url, page: p.imageinfo[0].descriptionurl, commons: true } : null;
    photos[cle] = res; LS.set("photos", photos); return res;
  }).catch(() => null);
  return enCours[cle];
}
const io = new IntersectionObserver((ents) => {
  for (const e of ents) if (e.isIntersecting) { io.unobserve(e.target); poserPhoto(e.target); }
}, { rootMargin: "300px" });
function poserPhoto(el) {
  const r = trouver(el.dataset.id); if (!r) return;
  photoPour(r).then((p) => {
    if (p && /^https:\/\//.test(p.url)) { el.style.backgroundImage = `url("${p.url.replace(/"/g, "%22")}")`; el.classList.add("chargee"); }
  });
}

// ---------- Recettes ----------
function toutes() {
  const imp = (S.imports || []).map((x) => x.data).filter(Boolean).map((d) => ({
    id: d.id, t: d.titre, cat: d.categorie || "sale", type: "importée", modes: ["source"], p: d.portions || 4,
    tps: null, kcal: d.kcal_recette && d.portions ? Math.round(d.kcal_recette / d.portions) : null,
    prot: d.proteines_recette && d.portions ? Math.round(d.proteines_recette / d.portions) : null,
    tags: ["importée"], photo: d.photo, source: d.source, bruts: d.ingredients_bruts || [], etapes: d.etapes || [], importe: true,
  }));
  return imp.concat(RECETTES);
}
function trouver(id) { return toutes().find((r) => r.id === id); }
function texteRecherche(r) {
  return norm([r.t, (r.tags || []).join(" "), (r.ing || []).map((i) => i[0]).join(" "), (r.bruts || []).join(" ")].join(" "));
}
function faitsCeMois() {
  const d = new Date(), pre = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`;
  const m = {};
  for (const h of S.history || []) if ((h.day || "").startsWith(pre)) m[h.recipe_id] = h.day;
  return m;
}
function joursDepuis(day) { return Math.round((new Date(today()) - new Date(day)) / 86400000); }

function rendreRecettes() {
  const mots = norm(F.q).split(/\s+/).filter(Boolean);
  const faits = faitsCeMois();
  let l = toutes().filter((r) => {
    if (F.cat && r.cat !== F.cat) return false;
    if (F.mode && !(r.modes || []).includes(F.mode)) return false;
    if (F.cache && faits[r.id]) return false;
    if (mots.length) { const t = texteRecherche(r); return mots.every((m) => t.includes(m.replace(/s$/, ""))); }
    return true;
  });
  const v = (x, d) => (x == null ? d : x);
  if (F.tri === "kcal") l.sort((a, b) => v(a.kcal, 1e9) - v(b.kcal, 1e9));
  if (F.tri === "prot") l.sort((a, b) => v(b.prot, -1) - v(a.prot, -1));
  if (F.tri === "ratio") l.sort((a, b) => (v(b.prot, 0) / v(b.kcal, 1e9)) - (v(a.prot, 0) / v(a.kcal, 1e9)));
  if (F.tri === "tps") l.sort((a, b) => v(a.tps, 1e9) - v(b.tps, 1e9));
  $("#nb").textContent = l.length + (l.length > 1 ? " recettes" : " recette");
  const el = $("#liste-recettes");
  if (!l.length) { el.innerHTML = `<p class="vide">Aucune recette ne correspond. Essaie moins de mots ou un autre mode de cuisson.</p>`; return; }
  el.innerHTML = l.map((r) => {
    const fait = faits[r.id];
    return `<button class="carte" data-id="${esc(r.id)}">
      <div class="photo" data-id="${esc(r.id)}">${esc((r.t || "?")[0])}${fait ? `<span class="badge-fait">Fait il y a ${joursDepuis(fait)} j</span>` : ""}</div>
      <div class="corps"><h3>${esc(r.t)}</h3>
        <div class="meta">${r.kcal ? `<span><b>${r.kcal}</b> kcal</span>` : ""}${r.prot ? `<span><b>${r.prot} g</b> prot.</span>` : ""}${r.tps ? `<span>${r.tps} min</span>` : ""}<span>${r.cat === "sucre" ? "Sucré" : "Salé"}</span></div>
        <div class="modes">${(r.modes || []).map((m) => `<span class="mode">${esc(MODES[m] || (m === "source" ? "Importée" : m))}</span>`).join("")}</div>
      </div></button>`;
  }).join("");
  el.querySelectorAll(".photo").forEach((p) => io.observe(p));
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
function ouvrirFiche(id) {
  const r = trouver(id); if (!r) return;
  fiche = { r, n: LS.get("personnes", 2), mode: (r.modes || [])[0] };
  rendreFiche();
  $("#fiche").hidden = false;
  document.body.style.overflow = "hidden";
}
function fermerFiche() { $("#fiche").hidden = true; document.body.style.overflow = ""; fiche = null; }
function rendreFiche() {
  const { r, n, mode } = fiche;
  const ings = ingredientsPour(r, n);
  const etapes = r.importe ? r.etapes : [...(r.prep || []), ...((r.c && r.c[mode]) || [])];
  const k = r.p ? n : 1;
  $("#fiche-contenu").innerHTML = `
    <div class="photo" id="f-photo" data-id="${esc(r.id)}">${esc((r.t || "?")[0])}</div>
    <div class="contenu">
      <h2>${esc(r.t)}</h2>
      <p class="credit" id="f-credit"></p>
      <div class="macro">
        ${r.kcal ? `<div><b>${r.kcal}</b> kcal / pers.</div>` : ""}
        ${r.prot ? `<div><b>${r.prot} g</b> protéines / pers.</div>` : ""}
        ${r.tps ? `<div><b>${r.tps}</b> min</div>` : ""}
        ${r.kcal ? `<div>Total : <b>${r.kcal * k}</b> kcal</div>` : ""}
      </div>
      ${r.importe ? "" : `<p class="note">Valeurs nutritionnelles estimées par portion.</p>`}
      <div class="bloc"><h3>Combien de personnes vont manger ?</h3>
        <div class="portions"><button id="moins" aria-label="Moins">−</button><strong>${n}</strong><button id="plus" aria-label="Plus">+</button><span>${n > 1 ? "personnes" : "personne"}</span></div>
      </div>
      ${(r.modes || []).length > 1 && !r.importe ? `<div class="bloc"><h3>Je le cuisine…</h3><div class="tabs-mode">${r.modes.map((m) => `<button data-m="${m}" class="${m === mode ? "on" : ""}">${esc(MODES[m])}</button>`).join("")}</div></div>` : ""}
      <div class="bloc"><h3>Ingrédients</h3><ul class="ing">${ings.map((i) => `<li><span>${esc(i.nom)}</span><span>${i.brut ? "" : esc(fmtQte(i.qte, i.u))}</span></li>`).join("")}</ul></div>
      <div class="bloc"><h3>Préparation${mode && !r.importe ? " — " + esc(MODES[mode]) : ""}</h3><ol class="etapes">${etapes.map((e) => `<li>${esc(e)}</li>`).join("")}</ol></div>
      ${r.source && /^https:\/\//.test(r.source) ? `<p class="credit">Source : <a href="${esc(r.source)}" target="_blank" rel="noopener">voir la recette d'origine</a></p>` : ""}
      <div class="boutons">
        <button class="principal" id="b-courses">Ajouter à la liste de courses</button>
        <button class="secondaire" id="b-semaine">Proposer pour la semaine</button>
        <button class="secondaire" id="b-fait">On l'a cuisiné aujourd'hui</button>
      </div>
    </div>`;
  const ph = $("#f-photo");
  photoPour(r).then((p) => {
    if (!p || !/^https:\/\//.test(p.url) || !fiche) return;
    ph.style.backgroundImage = `url("${p.url.replace(/"/g, "%22")}")`; ph.classList.add("chargee");
    if (p.commons && p.page) $("#f-credit").innerHTML = `Photo d'illustration : <a href="${esc(p.page)}" target="_blank" rel="noopener">Wikimedia Commons</a>`;
  });
  $("#moins").onclick = () => { fiche.n = Math.max(1, fiche.n - 1); LS.set("personnes", fiche.n); rendreFiche(); };
  $("#plus").onclick = () => { fiche.n = Math.min(20, fiche.n + 1); LS.set("personnes", fiche.n); rendreFiche(); };
  document.querySelectorAll(".tabs-mode button").forEach((b) => (b.onclick = () => { fiche.mode = b.dataset.m; rendreFiche(); }));
  $("#b-courses").onclick = () => ajouterCourses(r, n);
  $("#b-semaine").onclick = () => { ops([{ table: "ideas", action: "upsert", row: { id: uid(), week: cleSemaine(0), who: moi, recipe_id: r.id, title: r.t, note: `${n} pers.`, ts: Date.now() } }]); toast("Ajouté aux idées de la semaine"); };
  $("#b-fait").onclick = () => { ops([{ table: "history", action: "upsert", row: { id: uid(), recipe_id: r.id, title: r.t, kind: r.cat, persons: n, who: moi, day: today(), ts: Date.now() } }]); toast("Noté dans les plats du mois"); };
}

// ---------- Liste de courses ----------
function parseQte(s) { const m = String(s || "").match(/^(\d+(?:[.,]\d+)?)\s*(.*)$/); return m ? { q: parseFloat(m[1].replace(",", ".")), u: m[2] } : null; }
function ajouterCourses(r, n) {
  const ings = ingredientsPour(r, n);
  const liste = [];
  for (const i of ings) {
    const nom = i.nom;
    const exist = S.items.find((x) => !x.done && norm(x.name) === norm(nom));
    const entier = i.u && !["g", "ml", "cs", "cc"].includes(i.u);
    let qty = i.brut ? "" : fmtQte(entier || !i.u ? Math.ceil(i.qte) : i.qte, i.u);
    if (exist && !i.brut) {
      const a = parseQte(exist.qty), b = parseQte(qty);
      if (a && b && a.u === b.u) qty = fmtQte(arrondir(a.q + b.q, i.u), i.u);
      else if (exist.qty) qty = exist.qty + " + " + qty;
      liste.push({ table: "items", action: "upsert", row: { ...exist, qty, recipe: [exist.recipe, r.t].filter(Boolean).join(", ").slice(0, 200), ts: exist.ts } });
    } else {
      liste.push({ table: "items", action: "upsert", row: { id: uid(), name: nom, qty, rayon: i.rayon || "x", done: 0, recipe: r.t, who: moi, ts: Date.now() } });
    }
  }
  ops(liste);
  toast(`${liste.length} ingrédients ajoutés à la liste`);
}
function rendreCourses() {
  const items = S.items || [];
  const reste = items.filter((x) => !x.done).length;
  $("#badge-courses").textContent = reste || "";
  const el = $("#courses");
  if (!items.length) { el.innerHTML = `<p class="vide">La liste est vide. Ouvre une recette et appuie sur « Ajouter à la liste de courses ».</p>`; return; }
  el.innerHTML = ORDRE_RAYONS.map((ry) => {
    const l = items.filter((x) => (x.rayon || "x") === ry).sort((a, b) => a.done - b.done || norm(a.name).localeCompare(norm(b.name)));
    if (!l.length) return "";
    return `<div class="rayon"><h3>${RAYONS[ry]}</h3>${l.map((x) => `
      <label class="art ${x.done ? "fait" : ""}">
        <input type="checkbox" data-id="${esc(x.id)}" ${x.done ? "checked" : ""}>
        <span class="nom">${esc(x.name)}${x.recipe ? `<br><span class="qui">${esc(x.recipe)}</span>` : ""}</span>
        <span class="qte">${esc(x.qty || "")}</span>
        <button class="suppr" data-del="${esc(x.id)}" aria-label="Supprimer">×</button>
      </label>`).join("")}</div>`;
  }).join("");
}
const MOTS_RAYON = [
  [/pomme|poire|banane|citron|orange|tomate|salade|carotte|oignon|ail|courgette|poivron|champignon|poireau|pomme de terre|patate|avocat|fruit|légume|legume|herbe|persil|basilic|coriandre|échalote|echalote|chou|brocoli|épinard|epinard|concombre|fraise/, "f"],
  [/poulet|boeuf|bœuf|porc|veau|dinde|jambon|lardon|saucisse|steak|viande|chorizo|bacon/, "v"],
  [/lait|beurre|crème|creme|yaourt|fromage|oeuf|œuf|emmental|mozzarella|parmesan|skyr/, "c"],
  [/pain|baguette|brioche|tortilla/, "b"],
  [/surgel|glace/, "s"],
];
function rayonDe(t) { const n = norm(t); for (const [re, r] of MOTS_RAYON) if (re.test(n)) return r; return "e"; }

// ---------- Semaine ----------
function lundi(offset) { const d = new Date(); const j = (d.getDay() + 6) % 7; d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - j + offset * 7); return d; }
function cleSemaine(offset) { const d = lundi(offset); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`; }
function rendreSemaine() {
  const d = lundi(semaineOffset), f = new Date(d); f.setDate(f.getDate() + 6);
  $("#sem-label").textContent = semaineOffset === 0 ? "Cette semaine" : semaineOffset === 1 ? "Semaine prochaine" : `Du ${d.getDate()} ${MOIS[d.getMonth()]} au ${f.getDate()} ${MOIS[f.getMonth()]}`;
  const cle = cleSemaine(semaineOffset);
  const l = (S.ideas || []).filter((x) => x.week === cle);
  const el = $("#idees");
  if (!l.length) { el.innerHTML = `<p class="vide">Pas encore d'idée pour cette semaine.</p>`; return; }
  const qui = [...new Set(l.map((x) => x.who || "?"))];
  el.innerHTML = qui.map((w) => `<div class="qui-bloc"><h3>Idées de ${esc(w)}</h3>${l.filter((x) => (x.who || "?") === w).map((x) => `
    <div class="idee ${x.recipe_id ? "lien" : ""}"><span class="titre" data-r="${esc(x.recipe_id || "")}">${esc(x.title)}${x.note ? ` <span class="qui">· ${esc(x.note)}</span>` : ""}</span>
    <button class="suppr" data-del-idee="${esc(x.id)}" aria-label="Supprimer">×</button></div>`).join("")}</div>`).join("");
}

// ---------- Mois ----------
function rendreMois() {
  const d = new Date(); d.setDate(1); d.setMonth(d.getMonth() + moisOffset);
  const pre = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}`;
  $("#mois-label").textContent = MOIS[d.getMonth()][0].toUpperCase() + MOIS[d.getMonth()].slice(1) + " " + d.getFullYear();
  const l = (S.history || []).filter((h) => (h.day || "").startsWith(pre)).sort((a, b) => (b.day || "").localeCompare(a.day || ""));
  const sale = l.filter((h) => h.kind !== "sucre"), sucre = l.filter((h) => h.kind === "sucre");
  const diff = new Set(l.map((h) => h.recipe_id)).size;
  $("#compteurs").innerHTML = `<div><strong>${sale.length}</strong><span>plats salés</span></div><div><strong>${sucre.length}</strong><span>desserts</span></div><div><strong>${diff}</strong><span>recettes différentes</span></div>`;
  const ligne = (h) => `<div class="hist"><span class="titre">${esc(h.title)} <span class="qui">· ${esc(h.who || "")}${h.persons ? `, ${h.persons} pers.` : ""}</span></span><span class="date">${esc((h.day || "").slice(8, 10))}/${esc((h.day || "").slice(5, 7))}</span><button class="suppr" data-del-hist="${esc(h.id)}" aria-label="Supprimer">×</button></div>`;
  $("#mois-sale").innerHTML = sale.length ? sale.map(ligne).join("") : `<p class="vide">Rien de noté pour l'instant.</p>`;
  $("#mois-sucre").innerHTML = sucre.length ? sucre.map(ligne).join("") : `<p class="vide">Rien de noté pour l'instant.</p>`;
  $("#import-info").innerHTML = `<p>Sur une recette Marmiton (ou tout autre site de recettes) dans Safari : bouton Partager, puis le raccourci « Ajouter à Recettes ». La recette apparaît ici, avec sa photo et ses ingrédients.</p><p>Adresse du relais à mettre dans le raccourci :<br><code>${esc(API("/api/import"))}</code></p>`;
}

// ---------- Rendu global & navigation ----------
function rendreTout() { rendreRecettes(); rendreCourses(); rendreSemaine(); rendreMois(); }
function vue(n) {
  document.querySelectorAll(".vue").forEach((v) => v.classList.toggle("active", v.id === "v-" + n));
  document.querySelectorAll(".onglets button").forEach((b) => b.classList.toggle("on", b.dataset.vue === n));
  $("#titre").textContent = { recettes: "Recettes", semaine: "Idées de la semaine", courses: "Liste de courses", mois: "Plats du mois" }[n];
  window.scrollTo(0, 0);
}
document.querySelectorAll(".onglets button").forEach((b) => (b.onclick = () => vue(b.dataset.vue)));

function chips(sel, cle) {
  document.querySelectorAll(sel + " button").forEach((b) => (b.onclick = () => {
    document.querySelectorAll(sel + " button").forEach((x) => x.classList.toggle("on", x === b));
    F[cle] = b.dataset.v; rendreRecettes();
  }));
}
chips("#f-mode", "mode"); chips("#f-cat", "cat");
let tq; $("#q").oninput = (e) => { clearTimeout(tq); tq = setTimeout(() => { F.q = e.target.value; rendreRecettes(); }, 150); };
$("#tri").onchange = (e) => { F.tri = e.target.value; rendreRecettes(); };
$("#cache-faits").onchange = (e) => { F.cache = e.target.checked; rendreRecettes(); };
$("#liste-recettes").onclick = (e) => { const c = e.target.closest(".carte"); if (c) ouvrirFiche(c.dataset.id); };
$("#fermer").onclick = fermerFiche;
$("#fiche").onclick = (e) => { if (e.target.id === "fiche") fermerFiche(); };

$("#courses").onclick = (e) => {
  const del = e.target.closest("[data-del]");
  if (del) { e.preventDefault(); ops([{ table: "items", action: "delete", id: del.dataset.del }]); }
};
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
};
$("#vider").onclick = () => { if ((S.items || []).some((x) => x.done)) ops([{ table: "items", action: "clear_done" }]); };

$("#form-idee").onsubmit = (e) => {
  e.preventDefault(); const v = $("#idee-txt").value.trim(); if (!v) return;
  ops([{ table: "ideas", action: "upsert", row: { id: uid(), week: cleSemaine(semaineOffset), who: moi, recipe_id: "", title: v, note: "", ts: Date.now() } }]);
  $("#idee-txt").value = "";
};
$("#idees").onclick = (e) => {
  const del = e.target.closest("[data-del-idee]");
  if (del) return ops([{ table: "ideas", action: "delete", id: del.dataset.delIdee }]);
  const t = e.target.closest("[data-r]"); if (t && t.dataset.r) ouvrirFiche(t.dataset.r);
};
$("#sem-prec").onclick = () => { semaineOffset--; rendreSemaine(); };
$("#sem-suiv").onclick = () => { semaineOffset++; rendreSemaine(); };
$("#mois-prec").onclick = () => { moisOffset--; rendreMois(); };
$("#mois-suiv").onclick = () => { if (moisOffset < 0) { moisOffset++; rendreMois(); } };
$("#v-mois").onclick = (e) => { const d = e.target.closest("[data-del-hist]"); if (d) ops([{ table: "history", action: "delete", id: d.dataset.delHist }]); };

// ---------- Mise en route ----------
function ouvrirSetup() { $("#setup").hidden = false; }
let quiChoisi = moi;
document.querySelectorAll("#qui button").forEach((b) => {
  if (b.dataset.v === moi) b.classList.add("on");
  b.onclick = () => { quiChoisi = b.dataset.v; document.querySelectorAll("#qui button").forEach((x) => x.classList.toggle("on", x === b)); };
});
$("#setup-ok").onclick = async () => {
  const p = $("#pin").value.trim();
  if (!quiChoisi) return ($("#setup-err").textContent = "Choisis ton prénom.");
  if (p.length < 4) return ($("#setup-err").textContent = "Le code doit faire au moins 4 caractères.");
  try {
    const r = await fetch(API("/api/setup"), { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ pin: p }) }).then((x) => x.json());
    if (!r.ok) return ($("#setup-err").textContent = "Code famille incorrect.");
    pin = p; moi = quiChoisi; LS.set("pin", pin); LS.set("moi", moi);
    $("#setup").hidden = true; charger(true);
  } catch { $("#setup-err").textContent = "Impossible de joindre le relais. Vérifie ta connexion."; }
};

// ---------- Démarrage ----------
fetch("data/recettes.json?v=" + Date.now()).then((r) => r.json()).then((d) => { RECETTES = d; rendreTout(); });
rendreTout();
if (!pin || !moi) ouvrirSetup(); else charger(true);
}
