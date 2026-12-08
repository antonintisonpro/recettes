"""Lot de recettes salées (décembre 2026) : poulet, dinde, bœuf, quiches, tartes, idées d'Antonin.
Usage : python3 scripts/lot_decembre.py  puis  python3 scripts/nutrition.py"""
import json, pathlib

def I(s):
    nom, q, u, r = s.split("|")
    return [nom, float(q) if "." in q else int(q), u, r]

L = []
def R(id, t, modes, p, tps, tags, ing, prep, c, type="plat"):
    L.append({"id": id, "t": t, "cat": "sale", "type": type, "modes": modes, "p": p, "tps": tps, "img": t,
              "tags": tags, "ing": [I(x) for x in ing], "prep": prep, "c": c})

# ---------- Idées d'Antonin ----------
R("oeufs-coque-poulet-roti", "Œufs à la coque et tranches de poulet rôti", ["poele"], 2, 10, ["œufs", "poulet", "rapide", "protéiné"],
  ["Œufs|4|pc|c", "Blanc de poulet rôti en tranches|200|g|v", "Pain de campagne|4|tranche|b", "Beurre|15|g|c"],
  ["Sortir les œufs du frigo 10 min avant pour qu'ils ne se fendent pas."],
  {"poele": ["Porter une casserole d'eau à ébullition, y plonger les œufs avec une cuillère.", "Cuire exactement 3 min (blanc pris, jaune coulant).", "Griller le pain, le beurrer et le couper en mouillettes.", "Servir les œufs dans des coquetiers avec les tranches de poulet à côté."]})
R("wrap-boeuf-poivrons-cheddar", "Wraps bœuf, poivrons et cheddar", ["poele", "air"], 4, 25, ["bœuf", "wrap", "fromage"],
  ["Bœuf haché 5 %|400|g|v", "Poivron rouge|1|pc|f", "Poivron vert|1|pc|f", "Oignon|1|pc|f", "Cheddar|4|tranche|c", "Tortillas|4|pc|b", "Épices fajitas|1|sachet|e", "Huile d'olive|1|cs|e"],
  ["Émincer les poivrons et l'oignon en lanières."],
  {"poele": ["Faire revenir oignon et poivrons 6 min dans l'huile.", "Ajouter le bœuf et les épices, cuire 6 min en émiettant.", "Garnir les tortillas, poser le cheddar, rouler.", "Dorer les wraps 1 min de chaque côté dans la poêle chaude."],
   "air": ["Cuire bœuf, oignon, poivrons et épices 10 min à 190 °C en remuant à mi-cuisson.", "Garnir les tortillas, ajouter le cheddar et rouler.", "Remettre les wraps 4 min à 180 °C pour faire fondre et croustiller."]})
R("galettes-sarrasin-maison", "Crêpes de sarrasin (galettes) maison", ["poele"], 4, 30, ["sarrasin", "crêpes", "bretagne"],
  ["Farine de sarrasin|250|g|e", "Œuf|1|pc|c", "Eau|500|ml|x", "Sel|1|cc|e", "Beurre|20|g|c"],
  ["Mélanger farine, sel et œuf, verser l'eau petit à petit en fouettant.", "Laisser reposer la pâte 1 h si possible (elle épaissit)."],
  {"poele": ["Chauffer une grande poêle, la graisser au beurre avec un papier.", "Verser une louche, étaler vite, cuire 2 min puis retourner 1 min.", "Garnir au choix : jambon-œuf-fromage, poulet-champignons, saumon fumé-crème."]})
R("galettes-poulet-champignons", "Galettes de sarrasin poulet, champignons et crème", ["poele"], 4, 30, ["sarrasin", "poulet", "crêpes"],
  ["Galettes de sarrasin|4|pc|b", "Blanc de poulet|300|g|v", "Champignons de Paris|250|g|f", "Crème fraîche légère|100|ml|c", "Emmental râpé|80|g|c", "Échalote|1|pc|f"],
  ["Couper le poulet en dés, émincer champignons et échalote."],
  {"poele": ["Dorer le poulet 6 min, ajouter échalote et champignons 6 min.", "Ajouter la crème, saler, poivrer, laisser réduire 2 min.", "Réchauffer une galette, parsemer d'emmental, garnir au centre et replier les bords en carré."]})
R("galettes-saumon-fume", "Galettes de sarrasin saumon fumé, crème et ciboulette", ["poele"], 4, 15, ["sarrasin", "saumon", "rapide"],
  ["Galettes de sarrasin|4|pc|b", "Saumon fumé|200|g|v", "Fromage frais|120|g|c", "Ciboulette|1|botte|f", "Citron|0.5|pc|f", "Œufs|4|pc|c"],
  ["Mélanger le fromage frais, la ciboulette ciselée et un filet de citron."],
  {"poele": ["Réchauffer une galette, casser un œuf au centre et l'étaler sans crever le jaune.", "Quand le blanc est pris, ajouter le saumon et le fromage frais.", "Replier les bords et servir aussitôt."]})

# ---------- Quiches ----------
def quiche(id, t, garn, tags, prep_g):
    R(id, t, ["four", "air"], 6, 50, tags + ["quiche", "tarte"],
      ["Pâte brisée|1|pc|c", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Lait|100|ml|c", "Emmental râpé|80|g|c"] + garn,
      prep_g + ["Battre œufs, crème et lait, saler, poivrer."],
      {"four": ["Foncer le moule avec la pâte et piquer le fond.", "Répartir la garniture, verser l'appareil, parsemer d'emmental.", "Cuire 35 min à 190 °C, jusqu'à ce que le centre soit pris."],
       "air": ["Foncer un moule de 20 cm qui rentre dans le panier, piquer la pâte.", "Garnir, verser l'appareil, parsemer d'emmental.", "Cuire 25 min à 160 °C (couvrir d'alu les 10 premières minutes)."]})
quiche("quiche-thon", "Quiche au thon et à la tomate", ["Thon au naturel en boîte|280|g|e", "Tomates|2|pc|f", "Moutarde|1|cs|e"], ["thon"], ["Égoutter le thon, couper les tomates en rondelles, étaler la moutarde sur la pâte."])
quiche("quiche-saumon-epinards", "Quiche saumon et épinards", ["Saumon fumé|150|g|v", "Pousses d'épinard|150|g|f"], ["saumon"], ["Faire tomber les épinards 2 min à la poêle, les presser. Couper le saumon en lanières."])
quiche("quiche-saumon-poireaux", "Quiche saumon et poireaux", ["Pavé de saumon|250|g|v", "Poireaux|2|pc|f"], ["saumon", "poireau"], ["Émincer les poireaux et les faire fondre 10 min à la poêle. Couper le saumon cru en dés."])
quiche("quiche-poulet-curry", "Quiche poulet-curry", ["Blanc de poulet|300|g|v", "Oignon|1|pc|f", "Curry en poudre|2|cc|e"], ["poulet", "curry"], ["Faire dorer le poulet en dés avec l'oignon et le curry 6 min."])
quiche("quiche-poulet-champignons", "Quiche poulet et champignons", ["Blanc de poulet|300|g|v", "Champignons de Paris|250|g|f"], ["poulet"], ["Dorer le poulet en dés puis les champignons émincés jusqu'à évaporation de l'eau."])
quiche("quiche-jambon-fromage", "Quiche jambon-fromage", ["Jambon blanc|4|tranche|v", "Comté râpé|60|g|c"], ["jambon"], ["Couper le jambon en lanières."])
quiche("quiche-brocoli-lardons", "Quiche brocoli et lardons", ["Brocoli|300|g|f", "Lardons|150|g|v"], ["lardons", "brocoli"], ["Cuire le brocoli en petits bouquets 5 min à l'eau bouillante, dorer les lardons."])
quiche("quiche-courgette-chevre", "Quiche courgette et chèvre", ["Courgettes|2|pc|f", "Bûche de chèvre|150|g|c"], ["chèvre", "végétarien"], ["Râper les courgettes, les faire revenir 8 min et bien les égoutter. Couper le chèvre en rondelles."])
quiche("quiche-dinde-poivrons", "Quiche dinde et poivrons", ["Escalopes de dinde|300|g|v", "Poivron rouge|1|pc|f", "Paprika|1|cc|e"], ["dinde"], ["Dorer la dinde en dés avec le poivron en lanières et le paprika."])

# ---------- Tartes salées ----------
R("tarte-tomate-moutarde", "Tarte à la tomate et à la moutarde", ["four"], 6, 45, ["tarte", "tomate", "végétarien"],
  ["Pâte brisée|1|pc|c", "Tomates|5|pc|f", "Moutarde à l'ancienne|3|cs|e", "Emmental râpé|80|g|c", "Herbes de Provence|1|cc|e", "Huile d'olive|1|cs|e"],
  ["Couper les tomates en rondelles et les laisser dégorger 10 min sur du papier."],
  {"four": ["Foncer le moule, étaler la moutarde puis l'emmental.", "Disposer les tomates en rosace, arroser d'huile, saler, ajouter les herbes.", "Cuire 35 min à 200 °C."]})
R("tarte-thon-tomate", "Tarte thon, tomate et oignon", ["four"], 6, 45, ["tarte", "thon"],
  ["Pâte feuilletée|1|pc|c", "Thon au naturel en boîte|280|g|e", "Concentré de tomate|2|cs|e", "Tomates|3|pc|f", "Oignon rouge|1|pc|f", "Mozzarella|125|g|c"],
  ["Égoutter le thon, émincer l'oignon, trancher tomates et mozzarella."],
  {"four": ["Étaler le concentré sur la pâte, émietter le thon.", "Ajouter oignon, tomates et mozzarella, poivrer.", "Cuire 30 min à 200 °C."]})
R("tarte-saumon-poireaux", "Tarte fine saumon et poireaux", ["four"], 4, 45, ["tarte", "saumon", "poireau"],
  ["Pâte feuilletée|1|pc|c", "Poireaux|3|pc|f", "Pavé de saumon|300|g|v", "Crème fraîche légère|100|ml|c", "Citron|0.5|pc|f"],
  ["Émincer les poireaux et les faire fondre 12 min avec 2 cs d'eau.", "Ajouter la crème, saler, poivrer."],
  {"four": ["Étaler la fondue de poireaux sur la pâte.", "Disposer le saumon en fines tranches, zeste de citron.", "Cuire 25 min à 200 °C."]})
R("tarte-poulet-poivrons", "Tarte poulet, poivrons et mozzarella", ["four"], 6, 45, ["tarte", "poulet"],
  ["Pâte brisée|1|pc|c", "Blanc de poulet|300|g|v", "Poivron rouge|1|pc|f", "Poivron jaune|1|pc|f", "Coulis de tomate|150|ml|e", "Mozzarella|125|g|c", "Origan|1|cc|e"],
  ["Couper le poulet en lamelles, les poivrons en lanières."],
  {"four": ["Saisir poulet et poivrons 6 min à la poêle.", "Étaler le coulis sur la pâte, garnir, ajouter la mozzarella et l'origan.", "Cuire 30 min à 200 °C."]})
R("tarte-fine-courgette-chevre", "Tarte fine courgettes, chèvre et miel", ["four"], 4, 35, ["tarte", "chèvre", "végétarien"],
  ["Pâte feuilletée|1|pc|c", "Courgettes|2|pc|f", "Bûche de chèvre|150|g|c", "Miel|1|cs|e", "Thym|1|cc|e"],
  ["Couper les courgettes en fines rondelles."],
  {"four": ["Disposer les courgettes sur la pâte en les chevauchant.", "Ajouter le chèvre, le thym et un filet de miel.", "Cuire 25 min à 200 °C."]})

# ---------- Poulet ----------
R("poulet-basquaise", "Poulet basquaise", ["poele", "mc"], 4, 50, ["poulet", "mijoté", "poivron"],
  ["Hauts de cuisse de poulet sans peau|600|g|v", "Poivron rouge|2|pc|f", "Poivron vert|1|pc|f", "Oignon|1|pc|f", "Ail|2|gousse|f", "Tomates concassées|400|g|e", "Piment d'Espelette|1|cc|e", "Huile d'olive|1|cs|e"],
  ["Émincer oignon, ail et poivrons."],
  {"poele": ["Dorer le poulet 8 min dans l'huile, réserver.", "Faire fondre oignon, ail et poivrons 10 min.", "Remettre le poulet, ajouter tomates et piment, couvrir et mijoter 30 min."],
   "mc": ["Hacher oignon et ail 5 s / vitesse 5, rissoler avec l'huile 3 min / 120 °C.", "Ajouter poivrons, poulet en morceaux, tomates et piment.", "Cuire 30 min / 100 °C / sens inverse / vitesse 1."]})
R("poulet-moutarde", "Poulet à la moutarde", ["poele", "mc"], 4, 30, ["poulet", "moutarde", "rapide"],
  ["Blanc de poulet|600|g|v", "Moutarde à l'ancienne|2|cs|e", "Moutarde|1|cs|e", "Crème fraîche légère|200|ml|c", "Échalote|2|pc|f", "Vin blanc|100|ml|e"],
  ["Couper le poulet en gros morceaux, émincer les échalotes."],
  {"poele": ["Dorer le poulet 6 min, ajouter les échalotes 2 min.", "Déglacer au vin blanc, laisser réduire de moitié.", "Ajouter la crème et les moutardes, mijoter 10 min."],
   "mc": ["Hacher les échalotes 5 s / vitesse 5, rissoler 3 min / 120 °C.", "Ajouter poulet et vin, cuire 10 min / 100 °C / sens inverse / vitesse 1.", "Ajouter crème et moutardes, cuire 8 min / 90 °C / sens inverse / vitesse 1."]})
R("poulet-citron-thym-air", "Blancs de poulet citron-thym au air fryer", ["air", "four"], 2, 25, ["poulet", "protéiné", "léger"],
  ["Blanc de poulet|2|pc|v", "Citron|1|pc|f", "Thym|1|cc|e", "Ail en poudre|1|cc|e", "Huile d'olive|1|cs|e", "Haricots verts surgelés|300|g|s"],
  ["Mariner le poulet avec huile, jus et zeste de citron, ail et thym 15 min."],
  {"air": ["Cuire le poulet 14 min à 190 °C en le retournant à mi-cuisson.", "Pendant ce temps, cuire les haricots verts 8 min à l'eau bouillante salée."],
   "four": ["Cuire le poulet 22 min à 200 °C.", "Cuire les haricots verts 8 min à l'eau bouillante salée."]})
R("poulet-teriyaki", "Poulet teriyaki et riz", ["poele"], 4, 30, ["poulet", "asiatique", "riz"],
  ["Hauts de cuisse de poulet sans peau|600|g|v", "Sauce soja|4|cs|e", "Miel|2|cs|e", "Gingembre|10|g|f", "Ail|1|gousse|f", "Maïzena|1|cc|e", "Riz basmati|280|g|e", "Sésame|1|cs|e"],
  ["Mélanger soja, miel, gingembre et ail râpés, maïzena et 4 cs d'eau.", "Cuire le riz."],
  {"poele": ["Dorer le poulet en morceaux 8 min.", "Verser la sauce, laisser caraméliser 3 min en remuant.", "Servir sur le riz, parsemer de sésame."]})
R("poulet-yassa", "Poulet yassa", ["poele"], 4, 60, ["poulet", "citron", "mijoté"],
  ["Cuisses de poulet|4|pc|v", "Oignons|4|pc|f", "Citron|3|pc|f", "Moutarde|2|cs|e", "Ail|2|gousse|f", "Bouillon de volaille|1|cube|e", "Riz|280|g|e", "Huile|2|cs|e"],
  ["Mariner le poulet avec le jus des citrons, l'ail, la moutarde et les oignons émincés (2 h idéalement)."],
  {"poele": ["Égoutter et dorer le poulet 10 min, réserver.", "Faire fondre les oignons 15 min.", "Remettre le poulet, la marinade et le cube dans 200 ml d'eau, mijoter 30 min.", "Servir avec le riz."]})
R("poulet-patate-douce-air", "Poulet paprika et patate douce au air fryer", ["air", "four"], 2, 30, ["poulet", "protéiné", "patate douce"],
  ["Blanc de poulet|300|g|v", "Patate douce|1|pc|f", "Paprika fumé|2|cc|e", "Huile d'olive|1|cs|e", "Yaourt nature|1|pot|c", "Ail en poudre|0.5|cc|e"],
  ["Couper la patate douce en cubes et le poulet en dés, enrober d'huile et de paprika.", "Mélanger le yaourt avec l'ail pour la sauce."],
  {"air": ["Cuire la patate douce 10 min à 200 °C.", "Ajouter le poulet et cuire encore 12 min en secouant à mi-cuisson."],
   "four": ["Enfourner patate douce et poulet ensemble 25 min à 210 °C."]})
R("brochettes-poulet-yaourt", "Brochettes de poulet au yaourt et paprika", ["air", "four", "poele"], 4, 30, ["poulet", "brochettes", "protéiné"],
  ["Blanc de poulet|600|g|v", "Yaourt nature|1|pot|c", "Paprika|2|cc|e", "Cumin|1|cc|e", "Citron|1|pc|f", "Oignon rouge|1|pc|f", "Courgette|1|pc|f"],
  ["Mariner le poulet en cubes avec yaourt, épices et jus de citron 20 min.", "Monter les brochettes en alternant avec oignon et courgette."],
  {"air": ["Cuire 14 min à 200 °C en retournant à mi-cuisson."], "four": ["Cuire 20 min à 220 °C, position grill les 3 dernières minutes."], "poele": ["Cuire 12 min à la poêle-gril en tournant régulièrement."]})
R("poulet-champignons-creme-mc", "Poulet sauce champignons", ["mc", "poele"], 4, 30, ["poulet", "champignons", "crème"],
  ["Blanc de poulet|600|g|v", "Champignons de Paris|300|g|f", "Oignon|1|pc|f", "Crème fraîche légère|200|ml|c", "Bouillon de volaille|1|cube|e", "Riz|280|g|e"],
  ["Couper le poulet en dés, émincer les champignons. Cuire le riz."],
  {"mc": ["Hacher l'oignon 5 s / vitesse 5, rissoler 3 min / 120 °C avec 1 cs d'huile.", "Ajouter poulet, champignons, cube et 100 ml d'eau, cuire 15 min / 100 °C / sens inverse / vitesse 1.", "Ajouter la crème, 3 min / 90 °C / sens inverse / vitesse 1."],
   "poele": ["Dorer le poulet 6 min, réserver. Faire revenir oignon et champignons 8 min.", "Remettre le poulet, ajouter le cube émietté, 100 ml d'eau et la crème, mijoter 8 min."]})
R("poulet-roti-entier-air", "Poulet rôti entier au air fryer", ["air", "four"], 4, 70, ["poulet", "dimanche"],
  ["Poulet entier|1|pc|v", "Beurre|20|g|c", "Thym|1|cc|e", "Ail|3|gousse|f", "Pommes de terre grenaille|800|g|f", "Huile d'olive|1|cs|e"],
  ["Badigeonner le poulet de beurre mou, saler, poivrer, mettre l'ail et le thym à l'intérieur."],
  {"air": ["Cuire le poulet poitrine en dessous 30 min à 180 °C.", "Le retourner et cuire 25 min de plus (le jus doit être clair).", "Cuire ensuite les grenailles huilées 20 min à 200 °C pendant que le poulet repose."],
   "four": ["Cuire le poulet entouré des grenailles huilées 1 h 15 à 200 °C, en arrosant 2 fois."]})

# ---------- Dinde ----------
R("dinde-moutarde-estragon", "Escalopes de dinde moutarde-estragon", ["poele"], 4, 20, ["dinde", "rapide", "protéiné"],
  ["Escalopes de dinde|4|pc|v", "Moutarde|1|cs|e", "Crème fraîche légère|150|ml|c", "Estragon|1|cc|e", "Échalote|1|pc|f", "Tagliatelles|300|g|e"],
  ["Cuire les tagliatelles."],
  {"poele": ["Dorer les escalopes 3 min de chaque côté, réserver.", "Faire revenir l'échalote, ajouter crème, moutarde et estragon.", "Remettre la dinde 3 min dans la sauce. Servir avec les pâtes."]})
R("emince-dinde-paprika", "Émincé de dinde au paprika et poivrons", ["poele", "mc"], 4, 25, ["dinde", "poivron", "protéiné"],
  ["Filet de dinde|600|g|v", "Poivron rouge|2|pc|f", "Oignon|1|pc|f", "Paprika|2|cc|e", "Coulis de tomate|200|ml|e", "Riz|280|g|e"],
  ["Émincer dinde, poivrons et oignon. Cuire le riz."],
  {"poele": ["Saisir la dinde 5 min, réserver.", "Faire revenir oignon et poivrons 8 min, ajouter paprika et coulis.", "Remettre la dinde 5 min."],
   "mc": ["Rissoler l'oignon 3 min / 120 °C.", "Ajouter dinde, poivrons, paprika et coulis, cuire 15 min / 100 °C / sens inverse / vitesse 1."]})
R("boulettes-dinde-tomate", "Boulettes de dinde à la sauce tomate", ["poele", "air"], 4, 35, ["dinde", "boulettes", "protéiné"],
  ["Dinde hachée|500|g|v", "Œuf|1|pc|c", "Chapelure|40|g|e", "Parmesan râpé|30|g|c", "Ail|1|gousse|f", "Tomates concassées|400|g|e", "Basilic|1|botte|f", "Spaghetti|300|g|e"],
  ["Mélanger dinde, œuf, chapelure, parmesan, ail haché, sel et poivre. Former 20 boulettes."],
  {"poele": ["Dorer les boulettes 6 min.", "Ajouter les tomates et mijoter 15 min. Servir avec les spaghetti et le basilic."],
   "air": ["Cuire les boulettes 12 min à 190 °C.", "Les ajouter aux tomates chaudes 5 min. Servir avec les spaghetti."]})
R("dinde-panee-air", "Escalopes de dinde panées au air fryer", ["air", "poele"], 4, 25, ["dinde", "pané", "air fryer"],
  ["Escalopes de dinde|4|pc|v", "Œuf|1|pc|c", "Chapelure panko|80|g|e", "Parmesan râpé|30|g|c", "Farine|2|cs|e", "Citron|1|pc|f", "Salade verte|1|pc|f"],
  ["Passer les escalopes dans la farine, l'œuf battu puis le mélange panko-parmesan."],
  {"air": ["Vaporiser un peu d'huile, cuire 10 min à 200 °C en retournant à mi-cuisson.", "Servir avec la salade et un quartier de citron."],
   "poele": ["Cuire 4 min de chaque côté dans un fond d'huile chaude."]})
R("wok-dinde-nouilles", "Wok de dinde aux nouilles et légumes", ["poele"], 4, 25, ["dinde", "wok", "asiatique"],
  ["Filet de dinde|500|g|v", "Nouilles chinoises|250|g|e", "Carottes|2|pc|f", "Poivron rouge|1|pc|f", "Oignons nouveaux|3|pc|f", "Sauce soja|4|cs|e", "Sauce huître|1|cs|e", "Gingembre|10|g|f"],
  ["Cuire les nouilles. Couper dinde et légumes en fines lanières."],
  {"poele": ["Saisir la dinde à feu vif 4 min, réserver.", "Sauter les légumes et le gingembre 5 min.", "Ajouter nouilles, dinde et sauces, mélanger 2 min."]})
R("brochettes-dinde-marinees", "Brochettes de dinde marinées citron-herbes", ["air", "four", "poele"], 4, 25, ["dinde", "brochettes", "léger"],
  ["Filet de dinde|600|g|v", "Citron|1|pc|f", "Herbes de Provence|1|cc|e", "Huile d'olive|2|cs|e", "Poivron vert|1|pc|f", "Tomates cerises|200|g|f", "Semoule|250|g|e"],
  ["Mariner la dinde en cubes avec huile, citron et herbes 20 min, monter les brochettes avec poivron et tomates."],
  {"air": ["Cuire 12 min à 200 °C. Préparer la semoule avec l'eau bouillante."], "four": ["Cuire 18 min à 220 °C."], "poele": ["Cuire 10 min en tournant."]})

# ---------- Bœuf ----------
R("boeuf-oignons-chinois", "Bœuf aux oignons à la chinoise", ["poele"], 4, 25, ["bœuf", "asiatique", "riz"],
  ["Bœuf (rumsteck)|500|g|v", "Oignons|3|pc|f", "Sauce soja|4|cs|e", "Sauce huître|2|cs|e", "Maïzena|1|cs|e", "Gingembre|10|g|f", "Riz basmati|280|g|e"],
  ["Couper le bœuf en fines lamelles, les enrober de maïzena et 1 cs de soja. Cuire le riz."],
  {"poele": ["Saisir le bœuf à feu très vif 2 min, réserver.", "Faire sauter les oignons émincés et le gingembre 5 min.", "Remettre le bœuf avec les sauces 1 min. Servir avec le riz."]})
R("boeuf-stroganoff", "Bœuf stroganoff", ["poele", "mc"], 4, 30, ["bœuf", "champignons", "crème"],
  ["Bœuf (rumsteck)|500|g|v", "Champignons de Paris|250|g|f", "Oignon|1|pc|f", "Crème fraîche légère|200|ml|c", "Paprika|1|cc|e", "Moutarde|1|cc|e", "Tagliatelles|300|g|e"],
  ["Couper le bœuf en lanières, émincer oignon et champignons. Cuire les pâtes."],
  {"poele": ["Saisir le bœuf 2 min, réserver.", "Faire revenir oignon et champignons 8 min.", "Ajouter paprika, crème et moutarde, remettre le bœuf 2 min."],
   "mc": ["Rissoler l'oignon 3 min / 120 °C.", "Ajouter champignons, paprika, crème, moutarde : 8 min / 100 °C / sens inverse / vitesse 1.", "Saisir le bœuf à part 2 min à la poêle et l'ajouter."]})
R("tacos-boeuf", "Tacos de bœuf épicé", ["poele"], 4, 25, ["bœuf", "mexicain", "tacos"],
  ["Bœuf haché 5 %|400|g|v", "Tortillas|8|pc|b", "Haricots rouges en boîte|250|g|e", "Tomates|2|pc|f", "Salade romaine|1|pc|f", "Cheddar râpé|80|g|c", "Épices chili|2|cc|e", "Citron vert|1|pc|f"],
  ["Couper tomates et salade."],
  {"poele": ["Cuire le bœuf avec les épices 6 min, ajouter les haricots 3 min.", "Chauffer les tortillas à sec.", "Garnir : bœuf, salade, tomates, cheddar, un filet de citron vert."]})
R("boeuf-carottes", "Bœuf carottes", ["poele", "mc"], 6, 150, ["bœuf", "mijoté", "hiver"],
  ["Bœuf à braiser|1000|g|v", "Carottes|1000|g|f", "Oignons|2|pc|f", "Vin blanc|200|ml|e", "Bouillon de bœuf|1|cube|e", "Bouquet garni|1|pc|e", "Farine|1|cs|e"],
  ["Couper le bœuf en gros cubes, les carottes en rondelles."],
  {"poele": ["Dorer le bœuf en cocotte, ajouter les oignons, saupoudrer de farine.", "Mouiller avec le vin, le cube et 500 ml d'eau, ajouter le bouquet garni.", "Couvrir et mijoter 1 h 30, ajouter les carottes et cuire encore 45 min."],
   "mc": ["Rissoler les oignons 3 min / 120 °C, ajouter le bœuf et la farine 5 min / 120 °C / sens inverse.", "Ajouter vin, cube, 400 ml d'eau, carottes, bouquet garni.", "Cuire 90 min / 98 °C / sens inverse / vitesse 1."]})
R("steak-poivre-haricots", "Steak au poivre et haricots verts", ["poele"], 2, 20, ["bœuf", "protéiné", "rapide"],
  ["Bœuf (rumsteck)|300|g|v", "Poivre concassé|1|cs|e", "Crème fraîche légère|100|ml|c", "Cognac ou bouillon|2|cs|e", "Haricots verts|300|g|f", "Beurre|10|g|c"],
  ["Cuire les haricots verts 8 min à l'eau salée. Presser le poivre sur les steaks."],
  {"poele": ["Saisir les steaks au beurre 2 à 3 min par face, réserver.", "Déglacer, ajouter la crème, laisser réduire 2 min.", "Napper les steaks, servir avec les haricots."]})
R("boeuf-brocoli-soja", "Émincé de bœuf, brocoli et sauce soja", ["poele"], 4, 25, ["bœuf", "brocoli", "protéiné"],
  ["Bœuf (rumsteck)|500|g|v", "Brocoli|400|g|f", "Sauce soja|4|cs|e", "Miel|1|cs|e", "Ail|2|gousse|f", "Maïzena|1|cc|e", "Riz|280|g|e", "Sésame|1|cs|e"],
  ["Couper le bœuf en lamelles, le brocoli en bouquets. Cuire le riz."],
  {"poele": ["Blanchir le brocoli 3 min.", "Saisir le bœuf 2 min, ajouter ail et brocoli.", "Verser soja, miel et maïzena délayée, mélanger 1 min. Parsemer de sésame."]})
R("gratin-pates-boeuf", "Gratin de pâtes au bœuf", ["four"], 6, 45, ["bœuf", "gratin", "pâtes"],
  ["Bœuf haché|500|g|v", "Pâtes (penne)|400|g|e", "Coulis de tomate|500|ml|e", "Oignon|1|pc|f", "Mozzarella|125|g|c", "Emmental râpé|100|g|c", "Herbes de Provence|1|cc|e"],
  ["Cuire les pâtes 2 min de moins qu'indiqué."],
  {"four": ["Faire revenir l'oignon et le bœuf 6 min, ajouter coulis et herbes 5 min.", "Mélanger avec les pâtes dans un plat, ajouter mozzarella et emmental.", "Gratiner 20 min à 200 °C."]})
R("poivrons-farcis-boeuf", "Poivrons farcis au bœuf", ["four", "air"], 4, 50, ["bœuf", "farcis", "poivron"],
  ["Poivrons|4|pc|f", "Bœuf haché 5 %|400|g|v", "Riz cuit (de la veille)|200|g|e", "Oignon|1|pc|f", "Tomates concassées|200|g|e", "Emmental râpé|60|g|c", "Cumin|1|cc|e"],
  ["Couper le chapeau des poivrons et les vider."],
  {"four": ["Cuire bœuf et oignon 6 min, ajouter riz, tomates et cumin.", "Farcir les poivrons, parsemer d'emmental, remettre les chapeaux.", "Cuire 35 min à 190 °C."],
   "air": ["Préparer la farce à la poêle et farcir les poivrons.", "Cuire 20 min à 180 °C."]})
R("courgettes-farcies-boeuf", "Courgettes farcies au bœuf", ["four"], 4, 50, ["bœuf", "farcis", "courgette"],
  ["Courgettes|4|pc|f", "Bœuf haché|400|g|v", "Oignon|1|pc|f", "Ail|1|gousse|f", "Concentré de tomate|2|cs|e", "Parmesan râpé|40|g|c"],
  ["Couper les courgettes en deux, les creuser, hacher la chair."],
  {"four": ["Cuire bœuf, oignon, ail et chair de courgette 8 min avec le concentré.", "Garnir les courgettes, parsemer de parmesan.", "Cuire 30 min à 190 °C."]})
R("bowl-coreen-boeuf", "Bowl coréen au bœuf (façon bibimbap)", ["poele"], 4, 30, ["bœuf", "bowl", "asiatique"],
  ["Bœuf haché 5 %|400|g|v", "Riz|280|g|e", "Carottes|2|pc|f", "Concombre|1|pc|f", "Pousses d'épinard|150|g|f", "Œufs|4|pc|c", "Sauce soja|3|cs|e", "Miel|1|cs|e", "Sésame|1|cs|e"],
  ["Cuire le riz. Râper les carottes, couper le concombre en bâtonnets."],
  {"poele": ["Cuire le bœuf avec soja et miel 6 min.", "Faire tomber les épinards 1 min, cuire les œufs au plat.", "Dresser : riz, bœuf, légumes, œuf au plat, sésame."]})
R("boeuf-hache-riz-express", "Bœuf haché, riz et haricots verts express", ["poele", "mc"], 2, 20, ["bœuf", "protéiné", "rapide", "sèche"],
  ["Bœuf haché 5 %|300|g|v", "Riz basmati|120|g|e", "Haricots verts surgelés|300|g|s", "Sauce soja|2|cs|e", "Ail en poudre|0.5|cc|e"],
  ["Cuire le riz et les haricots verts."],
  {"poele": ["Cuire le bœuf 5 min avec l'ail, ajouter le soja.", "Servir avec le riz et les haricots verts."],
   "mc": ["Cuire le riz dans le panier cuisson avec les haricots verts dans le Varoma, 20 min / Varoma / vitesse 1.", "Cuire le bœuf à la poêle 5 min avec ail et soja."]})

if __name__ == "__main__":
    f = pathlib.Path(__file__).parent.parent / "data" / "recettes.json"
    base = json.loads(f.read_text())
    ids = {r["id"] for r in base}
    nouv = [r for r in L if r["id"] not in ids]
    base.extend(nouv)
    f.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(nouv)} recettes ajoutées, total {len(base)}")
