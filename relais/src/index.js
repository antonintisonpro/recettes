// Relais de l'appli « Recettes » d'Antonin et Léa.
// Stocke les données partagées (liste de courses, idées de la semaine,
// historique des plats, recettes importées) dans une base D1.

const ORIGINS = ["https://antonintisonpro.github.io"];

const TABLES = {
  items: ["id", "name", "qty", "rayon", "done", "recipe", "who", "ts"],
  ideas: ["id", "week", "who", "recipe_id", "title", "note", "ts"],
  history: ["id", "recipe_id", "title", "kind", "persons", "who", "day", "ts"],
  imports: ["id", "data", "who", "ts"],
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

async function state(env) {
  const since = Date.now() - 1000 * 60 * 60 * 24 * 90;
  const [items, ideas, history, imports] = await Promise.all([
    env.DB.prepare("SELECT * FROM items ORDER BY ts").all(),
    env.DB.prepare("SELECT * FROM ideas WHERE ts > ? ORDER BY ts").bind(since).all(),
    env.DB.prepare("SELECT * FROM history WHERE ts > ? ORDER BY ts DESC").bind(since).all(),
    env.DB.prepare("SELECT * FROM imports ORDER BY ts DESC").all(),
  ]);
  return {
    rev: await rev(env),
    items: items.results,
    ideas: ideas.results,
    history: history.results,
    imports: imports.results.map((r) => ({ ...r, data: safeParse(r.data) })),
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

export default {
  async fetch(req, env) {
    if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
    const url = new URL(req.url);
    const p = url.pathname;

    try {
      if (p === "/" || p === "/api/health") {
        return json(req, { ok: true, service: "recettes-relais", rev: await rev(env) });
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

      return json(req, { error: "Introuvable" }, 404);
    } catch (e) {
      return json(req, { error: "Erreur du relais", detail: String(e && e.message) }, 500);
    }
  },
};
