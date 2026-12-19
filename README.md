# Recettes

Appli de recettes et de liste de courses partagée (Antonin et Léa).

- `index.html`, `app.js`, `style.css` : l'appli (GitHub Pages).
- `data/recettes.json` : la base de recettes (complétée chaque semaine).
- `relais/` : le relais Cloudflare (données partagées, import de recettes). Redéployé automatiquement à chaque modification.

## Ma santé (dossier `sante/`)

Appli de santé familiale : https://antonintisonpro.github.io/recettes/sante/

- `sante/index.html` : l'appli (PWA, à ajouter à l'écran d'accueil).
- `relais/src/sante.js` : son API dans le même relais, routes `/sante/*`, avec une base D1 séparée (`sante-db`) et les fichiers dans KV (`sante-fichiers`). Chaque personne a son compte, son code et peut activer Face ID (clé d'accès WebAuthn vérifiée par le relais). Les données sont communes à la famille par défaut (un profil peut rester privé) ; synchro toutes les 8 s. Inscription des proches par code d'invitation.
- Lecture des documents : IA gratuite de Cloudflare par défaut, ou Claude si le secret `ANTHROPIC_API_KEY` est ajouté au worker.

## Les journées de Marceau (dossier `marceau/`)

Appli d'éveil et de diversification pour Marceau : https://antonintisonpro.github.io/recettes/marceau/

- `marceau/index.html` : l'appli (PWA, à ajouter à l'écran d'accueil). Âge calculé depuis la date de naissance, activité et repas du jour, favoris, aliments goûtés, repères.
- `marceau/data.js` : les contenus (activités par âge, recettes par étape, aliments, astuces, repères).
- Synchro Léa / Antonin par le relais (code famille, même que Recettes) : tout l'état de l'appli est rangé dans une ligne `ideas` d'id `marceau-sync` (semaine `marceau`, invisible dans Recettes), fusionnée clé par clé selon la date de modification. Ligne réécrite au moins tous les 20 jours (le relais ne renvoie que les idées de moins de 90 jours).
- Photos des « premières fois » : table `photos` du relais (`/api/photo`, id `marceau-…` aléatoire).
- Menu de la semaine : « Ajouter aux courses » écrit dans la table `items` de Recettes.
