// API de l'appli « Ma santé » (dossier sante/ du site).
// Base D1 séparée (binding SANTE) et fichiers dans KV (binding SANTE_FICHIERS) : rien n'est mélangé avec les recettes.
// Chaque personne a son compte et son code ; les données « shared » sont visibles par toute la famille inscrite.
// Inscription : le premier compte librement, les suivants seulement avec un code d'invitation.

const ORIGINS = ["https://antonintisonpro.github.io"];
const SESSION_JOURS = 180;

function cors(req) {
  const o = req.headers.get("Origin") || "";
  const allow = ORIGINS.includes(o) || o.startsWith("http://localhost") ? o : ORIGINS[0];
  return {
    "Access-Control-Allow-Origin": allow,
    "Access-Control-Allow-Methods": "GET,POST,PUT,DELETE,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type,Authorization,X-Nom",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
}
const json = (req, data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", ...cors(req) } });

const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
const alea = (n) => hex(crypto.getRandomValues(new Uint8Array(n)));
async function sha(txt) { return hex(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(txt))); }
async function derive(code, salt) {
  const k = await crypto.subtle.importKey("raw", new TextEncoder().encode(code), "PBKDF2", false, ["deriveBits"]);
  return hex(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt: new TextEncoder().encode(salt), iterations: 100000 }, k, 256));
}
function egal(a, b) { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; }

// Anti-essais : 5 codes faux par nom (et 20 par adresse IP) bloquent 15 minutes.
async function bloque(env, k) { const r = await env.SANTE.prepare("SELECT n,until FROM fails WHERE k=?").bind(k).first(); return r && r.until > Date.now(); }
async function echec(env, k, max) {
  const r = await env.SANTE.prepare("INSERT INTO fails (k,n,until) VALUES (?,1,0) ON CONFLICT(k) DO UPDATE SET n=n+1 RETURNING n").bind(k).first();
  if (r && r.n >= max) await env.SANTE.prepare("UPDATE fails SET n=0, until=? WHERE k=?").bind(Date.now() + 15 * 60000, k).run();
}
const reussite = (env, k) => env.SANTE.prepare("DELETE FROM fails WHERE k=?").bind(k).run();

async function session(env, uid) {
  const tok = alea(32);
  await env.SANTE.prepare("INSERT INTO sessions (th,uid,created) VALUES (?,?,?)").bind(await sha(tok), uid, Date.now()).run();
  return tok;
}
async function qui(req, env) {
  const h = req.headers.get("Authorization") || "";
  const url = new URL(req.url);
  const tok = h.startsWith("Bearer ") ? h.slice(7) : url.searchParams.get("t") || "";
  if (!/^[a-f0-9]{64}$/.test(tok)) return null;
  const r = await env.SANTE.prepare("SELECT s.uid, s.created, u.name FROM sessions s JOIN users u ON u.id=s.uid WHERE s.th=?").bind(await sha(tok)).first();
  if (!r || r.created < Date.now() - SESSION_JOURS * 864e5) return null;
  return { id: r.uid, name: r.name };
}

// ---------- Face ID (WebAuthn, clé d'accès liée à l'iPhone) ----------
const RP_ID = "antonintisonpro.github.io";
const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const deB64u = (s) => Uint8Array.from(atob(String(s).replace(/-/g, "+").replace(/_/g, "/") + "===".slice((String(s).length + 3) % 4)), (c) => c.charCodeAt(0));
async function defi(env, uid) {
  const c = b64u(crypto.getRandomValues(new Uint8Array(32)));
  await env.SANTE.prepare("DELETE FROM challenges WHERE expires<?").bind(Date.now()).run();
  await env.SANTE.prepare("INSERT INTO challenges (c,uid,expires) VALUES (?,?,?)").bind(c, uid || "", Date.now() + 5 * 60000).run();
  return c;
}
async function prendreDefi(env, c, uid) {
  const r = await env.SANTE.prepare("SELECT uid,expires FROM challenges WHERE c=?").bind(c).first();
  if (!r) return false;
  await env.SANTE.prepare("DELETE FROM challenges WHERE c=?").bind(c).run();
  return r.expires > Date.now() && (uid == null || r.uid === uid);
}
function lireClient(env, b64, type) {
  const cd = JSON.parse(new TextDecoder().decode(deB64u(b64)));
  if (cd.type !== type) throw new Error("type");
  if (!ORIGINS.includes(cd.origin) && cd.origin !== env.TEST_ORIGIN) throw new Error("origine");
  return cd;
}
// Signature ECDSA au format DER -> format brut r||s attendu par WebCrypto
function derVersBrut(der) {
  let i = 2; if (der[1] & 0x80) i += der[1] & 0x7f;
  const lire = () => { i++; const n = der[i++]; let v = der.slice(i, i + n); i += n; while (v.length > 32 && v[0] === 0) v = v.slice(1); const o = new Uint8Array(32); o.set(v, 32 - v.length); return o; };
  const r = lire(), s = lire(); const out = new Uint8Array(64); out.set(r); out.set(s, 32); return out;
}
const SECU = { "X-Content-Type-Options": "nosniff", "Content-Security-Policy": "default-src 'none'; sandbox", "Referrer-Policy": "no-referrer", "X-Frame-Options": "DENY" };
// N'accepte qu'un vrai calendrier : champs connus, pas de lien web ni de balise, taille limitée
function icsValide(txt) {
  if (typeof txt !== "string" || txt.length > 20000 || !txt.startsWith("BEGIN:VCALENDAR")) return false;
  if (/[<>]|https?:|javascript:|data:|file:/i.test(txt) || /[\u0000-\u0008\u000b\u000c\u000e-\u001f]/.test(txt)) return false;
  const lignes = txt.split(/\r?\n/).filter(Boolean);
  let ev = 0;
  for (const l of lignes) {
    if (l.length > 600) return false;
    if (/^BEGIN:VEVENT$/.test(l)) ev++;
    if (!/^(BEGIN|END):(VCALENDAR|VEVENT|VALARM)$/.test(l) && !/^(VERSION|PRODID|CALSCALE|METHOD|UID|DTSTAMP|DTSTART|DTEND|DURATION|RRULE|SUMMARY|DESCRIPTION|LOCATION|TRIGGER|ACTION)[;:]/.test(l)) return false;
  }
  return ev >= 1 && ev <= 20 && lignes[lignes.length - 1] === "END:VCALENDAR";
}
const bumpRev = (env) => env.SANTE.prepare("UPDATE rev SET v=v+1 WHERE k='rev'").run();

const nomOk = (n) => typeof n === "string" && n.trim().length >= 2 && n.trim().length <= 30;
const codeOk = (c) => typeof c === "string" && /^[0-9]{6,12}$/.test(c);
const idOk = (s) => typeof s === "string" && /^[A-Za-z0-9_.-]{1,80}$/.test(s);

// ---------- IA : Claude si une clé ANTHROPIC_API_KEY est configurée, sinon l'IA gratuite de Cloudflare ----------
async function ia(env, prompt, images) {
  images = (images || []).filter((x) => /^data:image\/(jpeg|png|webp);base64,/.test(x)).slice(0, 8);
  if (env.ANTHROPIC_API_KEY) {
    const content = images.map((d) => ({ type: "image", source: { type: "base64", media_type: d.slice(5, d.indexOf(";")), data: d.split(",")[1] } }));
    content.push({ type: "text", text: prompt });
    const r = await fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
      body: JSON.stringify({ model: env.ANTHROPIC_MODEL || "claude-sonnet-5-5", max_tokens: 4000, messages: [{ role: "user", content }] }),
    });
    const j = await r.json();
    if (!r.ok) throw new Error("IA Claude : " + (j.error && j.error.message || r.status));
    return { text: (j.content || []).map((c) => c.text || "").join(""), moteur: "claude" };
  }
  const essais = [
    ["@cf/meta/llama-4-scout-17b-16e-instruct", "oai"],
    ["@cf/mistralai/mistral-small-3.1-24b-instruct", "oai"],
    ["@cf/meta/llama-3.2-11b-vision-instruct", "octets"],
  ];
  let derniere = null;
  for (const [m, style] of essais) {
    try {
      let demande;
      if (!images.length) demande = { messages: [{ role: "user", content: prompt }], max_tokens: 3000, temperature: 0.2 };
      else if (style === "oai") demande = { messages: [{ role: "user", content: [...images.map((u) => ({ type: "image_url", image_url: { url: u } })), { type: "text", text: prompt }] }], max_tokens: 3000, temperature: 0.2 };
      else demande = { messages: [{ role: "user", content: prompt }], image: [...Uint8Array.from(atob(images[0].split(",")[1]), (c) => c.charCodeAt(0))], max_tokens: 3000 };
      let r;
      try { r = await env.AI.run(m, demande); }
      catch (e) { if (/agree/i.test(String(e && e.message))) { await env.AI.run(m, { prompt: "agree" }).catch(() => {}); r = await env.AI.run(m, demande); } else throw e; }
      const t = typeof r.response === "string" ? r.response : r.response ? JSON.stringify(r.response) : (r.choices && r.choices[0] && r.choices[0].message && r.choices[0].message.content) || "";
      if (t.trim()) return { text: t, moteur: m };
    } catch (e) { derniere = e; if (/\b4006\b/.test(String(e && e.message))) throw e; }
  }
  throw derniere || new Error("L'IA n'a pas répondu.");
}

export async function sante(req, env) {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  const url = new URL(req.url);
  const p = url.pathname.replace(/^\/sante/, "") || "/";
  const ip = req.headers.get("CF-Connecting-IP") || "?";
  try {
    if (!env.SANTE || !env.SANTE_FICHIERS) return json(req, { error: "Relais santé pas encore configuré." }, 503);

    if (p === "/etat") {
      const n = await env.SANTE.prepare("SELECT COUNT(*) n FROM users").first();
      return json(req, { ok: true, comptes: n ? n.n : 0 });
    }

    if (p === "/inscription" && req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      const name = String(b.name || "").trim(), code = String(b.code || "");
      if (!nomOk(name)) return json(req, { error: "Prénom entre 2 et 30 caractères." }, 400);
      if (!codeOk(code)) return json(req, { error: "Le code doit contenir 6 à 12 chiffres, sans lettres." }, 400);
      if (await bloque(env, "ip:" + ip)) return json(req, { error: "Trop d'essais. Réessaie dans 15 minutes." }, 429);
      const n = (await env.SANTE.prepare("SELECT COUNT(*) n FROM users").first()).n;
      let inv = null;
      if (n > 0) {
        inv = await env.SANTE.prepare("SELECT code,expires FROM invites WHERE code=?").bind(String(b.invite || "").trim().toUpperCase()).first();
        if (!inv || inv.expires < Date.now()) { await echec(env, "ip:" + ip, 20); return json(req, { error: "Code d'invitation invalide ou expiré." }, 403); }
      }
      if (await env.SANTE.prepare("SELECT 1 FROM users WHERE name=?").bind(name).first()) return json(req, { error: "Ce prénom a déjà un compte." }, 409);
      const id = alea(8), salt = alea(16);
      await env.SANTE.prepare("INSERT INTO users (id,name,salt,hash,created) VALUES (?,?,?,?,?)").bind(id, name, salt, await derive(code, salt), Date.now()).run();
      if (inv) await env.SANTE.prepare("DELETE FROM invites WHERE code=?").bind(inv.code).run();
      return json(req, { ok: true, token: await session(env, id), me: { id, name } });
    }

    if (p === "/connexion" && req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      const name = String(b.name || "").trim(), code = String(b.code || "");
      const kn = "nom:" + name.toLowerCase(), ki = "ip:" + ip;
      if (await bloque(env, kn) || await bloque(env, ki)) return json(req, { error: "Trop d'essais. Réessaie dans 15 minutes." }, 429);
      const u = await env.SANTE.prepare("SELECT id,name,salt,hash FROM users WHERE name=?").bind(name).first();
      if (!u || !egal(await derive(code, u.salt), u.hash)) { await echec(env, kn, 5); await echec(env, ki, 20); return json(req, { error: "Prénom ou code incorrect." }, 401); }
      await reussite(env, kn);
      return json(req, { ok: true, token: await session(env, u.id), me: { id: u.id, name: u.name } });
    }

    // Fichier calendrier (.ics) : lien à usage court créé par un compte connecté (voir POST /ics plus bas)
    const mIcs = p.match(/^\/ics\/([a-f0-9]{32})$/);
    if (mIcs && req.method === "GET") {
      const o = await env.SANTE_FICHIERS.getWithMetadata("ics_" + mIcs[1]);
      if (!o.value) return new Response("Lien expiré : retourne dans l'appli et touche de nouveau « + Calendrier ».", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8", ...SECU } });
      return new Response(o.value, { headers: { "Content-Type": "text/calendar; charset=utf-8", "Content-Disposition": `inline; filename="${(o.metadata && o.metadata.nom) || "rappel"}.ics"`, "Cache-Control": "no-store", ...SECU } });
    }

    if (p === "/faceid/defi" && req.method === "POST") return json(req, { challenge: await defi(env, ""), rpId: env.RP_ID || RP_ID });

    if (p === "/faceid/verifier" && req.method === "POST") {
      if (await bloque(env, "ip:" + ip)) return json(req, { error: "Trop d'essais. Réessaie dans 15 minutes." }, 429);
      const b = await req.json().catch(() => ({}));
      const raté = async () => { await echec(env, "ip:" + ip, 20); return json(req, { error: "Face ID non reconnu. Utilise ton code." }, 401); };
      try {
        const cred = await env.SANTE.prepare("SELECT c.uid,c.spki,c.alg,u.name FROM creds c JOIN users u ON u.id=c.uid WHERE c.id=?").bind(String(b.id || "")).first();
        if (!cred) return raté();
        const cd = lireClient(env, b.clientDataJSON, "webauthn.get");
        if (!(await prendreDefi(env, cd.challenge, null))) return raté();
        const auth = deB64u(b.authenticatorData);
        const rpHash = new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(env.RP_ID || RP_ID)));
        if (!egal(b64u(auth.slice(0, 32)), b64u(rpHash))) return raté();
        if ((auth[32] & 0x05) !== 0x05) return raté(); // présence + vérification (Face ID) obligatoires
        const cdHash = new Uint8Array(await crypto.subtle.digest("SHA-256", deB64u(b.clientDataJSON)));
        const msg = new Uint8Array(auth.length + 32); msg.set(auth); msg.set(cdHash, auth.length);
        const cle = await crypto.subtle.importKey("spki", deB64u(cred.spki), { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
        const ok = await crypto.subtle.verify({ name: "ECDSA", hash: "SHA-256" }, cle, derVersBrut(deB64u(b.signature)), msg);
        if (!ok) return raté();
        return json(req, { ok: true, token: await session(env, cred.uid), me: { id: cred.uid, name: cred.name } });
      } catch (e) { return raté(); }
    }

    const me = await qui(req, env);
    if (!me) return json(req, { error: "Connexion nécessaire" }, 401);

    if (p === "/rev") {
      const r = await env.SANTE.prepare("SELECT v FROM rev WHERE k='rev'").first();
      return json(req, { rev: r ? r.v : 0 });
    }

    if (p === "/ics" && req.method === "POST") {
      const txt = await req.text();
      if (!icsValide(txt)) return json(req, { error: "Rappel de calendrier refusé (contenu non conforme)." }, 400);
      const id = alea(16), nom = String(url.searchParams.get("n") || "rappel").replace(/[^a-z0-9-]/gi, "").slice(0, 40) || "rappel";
      await env.SANTE_FICHIERS.put("ics_" + id, txt, { expirationTtl: 600, metadata: { owner: me.id, nom } });
      return json(req, { ok: true, id });
    }

    if (p === "/faceid/options" && req.method === "POST") return json(req, { challenge: await defi(env, me.id), rpId: env.RP_ID || RP_ID, uid: b64u(new TextEncoder().encode(me.id)), name: me.name });

    if (p === "/faceid/enregistrer" && req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      try {
        const cd = lireClient(env, b.clientDataJSON, "webauthn.create");
        if (!(await prendreDefi(env, cd.challenge, me.id))) return json(req, { error: "Délai dépassé, réessaie." }, 400);
        if (Number(b.alg) !== -7 || !b.spki || !/^[A-Za-z0-9_-]{10,400}$/.test(String(b.id || ""))) return json(req, { error: "Appareil non compatible." }, 400);
        await crypto.subtle.importKey("spki", deB64u(b.spki), { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"]);
        await env.SANTE.prepare("INSERT OR REPLACE INTO creds (id,uid,spki,alg,created) VALUES (?,?,?,?,?)").bind(String(b.id), me.id, String(b.spki), -7, Date.now()).run();
        return json(req, { ok: true });
      } catch (e) { return json(req, { error: "Activation de Face ID impossible." }, 400); }
    }

    if (p === "/faceid" && req.method === "DELETE") {
      const b = await req.json().catch(() => ({}));
      await env.SANTE.prepare("DELETE FROM creds WHERE uid=? AND id=?").bind(me.id, String(b.id || "")).run();
      return json(req, { ok: true });
    }

    if (p === "/moi") {
      const fam = (await env.SANTE.prepare("SELECT name, created FROM users ORDER BY created").all()).results;
      return json(req, { me, premier: fam[0] && fam[0].name === me.name, famille: fam.map((f) => f.name) });
    }

    if (p === "/deconnexion" && req.method === "POST") {
      const h = req.headers.get("Authorization") || "";
      await env.SANTE.prepare("DELETE FROM sessions WHERE th=?").bind(await sha(h.slice(7))).run();
      return json(req, { ok: true });
    }

    if (p === "/code" && req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      const u = await env.SANTE.prepare("SELECT salt,hash FROM users WHERE id=?").bind(me.id).first();
      if (!egal(await derive(String(b.ancien || ""), u.salt), u.hash)) return json(req, { error: "Code actuel incorrect." }, 401);
      if (!codeOk(String(b.nouveau || ""))) return json(req, { error: "Le nouveau code doit contenir 6 à 12 chiffres, sans lettres." }, 400);
      const salt = alea(16);
      await env.SANTE.prepare("UPDATE users SET salt=?, hash=? WHERE id=?").bind(salt, await derive(String(b.nouveau), salt), me.id).run();
      return json(req, { ok: true });
    }

    if (p === "/invitation" && req.method === "POST") {
      const lettres = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
      const code = [...crypto.getRandomValues(new Uint8Array(8))].map((x) => lettres[x % lettres.length]).join("");
      await env.SANTE.prepare("DELETE FROM invites WHERE expires<?").bind(Date.now()).run();
      await env.SANTE.prepare("INSERT INTO invites (code,by,expires) VALUES (?,?,?)").bind(code, me.id, Date.now() + 7 * 864e5).run();
      return json(req, { ok: true, code, expire: Date.now() + 7 * 864e5 });
    }

    // ---------- Données : mes éléments + ceux partagés avec la famille ----------
    if (p === "/items" && req.method === "GET") {
      const rows = (await env.SANTE.prepare("SELECT owner,id,data,updated FROM items WHERE owner=? OR owner='shared'").bind(me.id).all()).results;
      return json(req, { items: rows.map((r) => { let d = {}; try { d = JSON.parse(r.data); } catch {} return { ...d, id: r.id, _loc: r.owner === "shared" ? "shared" : "me", _u: r.updated }; }) });
    }
    const mItem = p.match(/^\/items\/(me|shared)\/([^/]+)$/);
    if (mItem) {
      const owner = mItem[1] === "shared" ? "shared" : me.id, id = decodeURIComponent(mItem[2]);
      if (!idOk(id)) return json(req, { error: "Identifiant invalide" }, 400);
      if (req.method === "PUT") {
        const txt = await req.text();
        if (txt.length > 900000) return json(req, { error: "Élément trop volumineux" }, 413);
        let d; try { d = JSON.parse(txt); } catch { return json(req, { error: "JSON invalide" }, 400); }
        await env.SANTE.prepare("INSERT INTO items (owner,id,data,updated) VALUES (?,?,?,?) ON CONFLICT(owner,id) DO UPDATE SET data=excluded.data, updated=excluded.updated").bind(owner, id, txt, Date.now()).run();
        await bumpRev(env);
        // Les fichiers d'un élément partagé deviennent lisibles par la famille
        if (owner === "shared") for (const f of Array.isArray(d.files) ? d.files : []) {
          if (!f || !idOk(f.id)) continue;
          const o = await env.SANTE_FICHIERS.getWithMetadata(f.id, "arrayBuffer");
          if (o.value && o.metadata && o.metadata.owner === me.id && !o.metadata.shared) await env.SANTE_FICHIERS.put(f.id, o.value, { metadata: { ...o.metadata, shared: true } });
        }
        return json(req, { ok: true });
      }
      if (req.method === "DELETE") {
        await env.SANTE.prepare("DELETE FROM items WHERE owner=? AND id=?").bind(owner, id).run();
        await bumpRev(env);
        return json(req, { ok: true });
      }
    }

    // ---------- Fichiers (photos, PDF) ----------
    if (p === "/fichiers" && req.method === "POST") {
      const type = (req.headers.get("Content-Type") || "").split(";")[0];
      if (!/^(image\/(jpeg|png|webp|heic|heif|gif)|application\/pdf)$/.test(type)) return json(req, { error: "Format non pris en charge (photo ou PDF)." }, 415);
      const buf = await req.arrayBuffer();
      if (buf.byteLength > 20 * 1024 * 1024) return json(req, { error: "Fichier trop lourd (20 Mo max)." }, 413);
      const id = "f" + alea(12);
      await env.SANTE_FICHIERS.put(id, buf, { metadata: { owner: me.id, type, name: decodeURIComponent(req.headers.get("X-Nom") || "fichier").slice(0, 120), shared: false } });
      return json(req, { ok: true, id, type });
    }
    const mF = p.match(/^\/fichiers\/([A-Za-z0-9]{1,40})$/);
    if (mF && req.method === "GET") {
      const o = await env.SANTE_FICHIERS.getWithMetadata(mF[1], "arrayBuffer");
      if (!o.value) return json(req, { error: "Introuvable" }, 404);
      if (!o.metadata || (o.metadata.owner !== me.id && !o.metadata.shared)) return json(req, { error: "Accès refusé" }, 403);
      return new Response(o.value, { headers: { "Content-Type": o.metadata.type || "application/octet-stream", "Cache-Control": "private, max-age=86400", ...cors(req) } });
    }
    if (mF && req.method === "DELETE") {
      const o = await env.SANTE_FICHIERS.getWithMetadata(mF[1]);
      if (o.metadata && o.metadata.owner === me.id) await env.SANTE_FICHIERS.delete(mF[1]);
      return json(req, { ok: true });
    }

    // ---------- Annuaire des professionnels de santé (Annuaire santé Ameli, data.gouv.fr) ----------
    if (p === "/annuaire") {
      const brut = String(url.searchParams.get("q") || "").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/^(dr\.?|docteur|pr\.?)\s+/i, "").trim().toUpperCase();
      const q = brut.split(/\s+/).sort((a, b) => b.length - a.length)[0] || "";
      if (q.length < 3) return json(req, { resultats: [] });
      const dep = String(url.searchParams.get("dep") || "").replace(/\D/g, "").slice(0, 3);
      const spec = String(url.searchParams.get("spec") || "").toLowerCase();
      const cle = new Request("https://cache.sante/annuaire?" + new URLSearchParams({ q: brut, dep }));
      const cache = caches.default;
      let lignes = null;
      const enCache = await cache.match(cle);
      if (enCache) lignes = await enCache.json();
      else {
        const base = "https://tabular-api.data.gouv.fr/api/resources/432983b9-2e6f-473a-b35a-20403c300a5f/data/?";
        const u1 = base + new URLSearchParams({ ps_activite_nom__contains: q, page_size: "50" });
        const d2 = dep.length === 2 ? dep : "", u2 = d2 ? base + new URLSearchParams({ ps_activite_nom__contains: q, coordonnees_code_postal__greater: String(+d2 * 1000 - 1).padStart(5, "0"), coordonnees_code_postal__less: String(+d2 * 1000 + 1000).padStart(5, "0"), page_size: "50" }) : null;
        const rep = await Promise.all([u2, u1].filter(Boolean).map((u) => fetch(u, { headers: { Accept: "application/json" } }).then((r) => (r.ok ? r.json() : { data: [] })).catch(() => ({ data: [] }))));
        const vus = new Set(); lignes = [];
        for (const r of rep) for (const x of r.data || []) { if (vus.has(x.__id)) continue; vus.add(x.__id); lignes.push(x); }
        await cache.put(cle, new Response(JSON.stringify(lignes), { headers: { "Cache-Control": "max-age=86400", "Content-Type": "application/json" } }));
      }
      const autres = brut.split(/\s+/).filter((m) => m !== q);
      const titre = (s) => String(s || "").toLowerCase().replace(/(^|[\s'-])\S/g, (c) => c.toUpperCase());
      const score = (x) => {
        let s = 0; const cp = String(x.coordonnees_code_postal || "");
        if (dep && cp.startsWith(dep)) s += 100;
        const lib = String(x.specialite_libelle || "").toLowerCase();
        if (spec) { const mot = spec.slice(0, 5); if (lib.includes(mot) || (spec.includes("dentiste") && lib.includes("dentaire")) || (spec.includes("généraliste") && lib.includes("généraliste"))) s += 40; }
        if (String(x.ps_activite_nom || "").toUpperCase() === q) s += 20;
        for (const m of autres) if (String(x.ps_activite_prenom || "").toUpperCase().normalize("NFD").replace(/[̀-ͯ]/g, "").startsWith(m)) s += 30;
        return s;
      };
      const res = lignes.sort((a, b) => score(b) - score(a)).slice(0, 15).map((x) => ({
        nom: titre(x.ps_activite_nom), prenom: titre(x.ps_activite_prenom), civ: x.ps_activite_civilite || "",
        spec: x.specialite_libelle || x.type_ps_libelle || "", tel: String(x.coordonnees_num_tel || "").replace(/(\d{2})(?=\d)/g, "$1 ").trim(),
        adresse: [x.coordonnees_voie, x.coordonnees_complement, x.coordonnees_lieu_dit].filter(Boolean).map(titre).join(", "),
        cp: x.coordonnees_code_postal || "", ville: titre(x.coordonnees_ville), secteur: x.secteur_conventionnel_libelle || "",
      }));
      return json(req, { resultats: res, source: "Annuaire santé Ameli (data.gouv.fr)" });
    }

    // ---------- Lecture et explication de documents par l'IA ----------
    if (p === "/ia" && req.method === "POST") {
      const b = await req.json().catch(() => ({}));
      if (!b.prompt || String(b.prompt).length > 20000) return json(req, { error: "Demande invalide" }, 400);
      const r = await ia(env, String(b.prompt), b.images);
      return json(req, { ok: true, ...r });
    }

    return json(req, { error: "Introuvable" }, 404);
  } catch (e) {
    console.log("ERREUR SANTE", p, String(e && e.stack || e));
    if (/\b4006\b/.test(String(e && e.message))) return json(req, { error: "L'IA gratuite a atteint sa limite du jour, réessaie demain." }, 429);
    if (/\b3040\b/.test(String(e && e.message))) return json(req, { error: "L'IA est saturée, réessaie dans un instant." }, 503);
    return json(req, { error: "Erreur du relais santé." }, 500);
  }
}
