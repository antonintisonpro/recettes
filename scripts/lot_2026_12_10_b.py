"""Lot de 40 recettes salées (10 décembre 2026, b) : bœuf, veau, agneau, gratins, soupes et tartes.
Usage : python3 scripts/lot_2026_12_10_b.py  puis  python3 scripts/nutrition.py"""
import json, pathlib

def I(s):
    nom, q, u, r = s.split("|")
    return [nom, float(q) if "." in q else int(q), u, r]

L = []
def R(id, t, modes, p, tps, tags, ing, prep, c, type="plat"):
    L.append({"id": id, "t": t, "cat": "sale", "type": type, "modes": modes, "p": p, "tps": tps, "img": t,
              "tags": tags, "ing": [I(x) for x in ing], "prep": prep, "c": c})

# ---------- Bœuf, plats français ----------
R("tomates-farcies", "Tomates farcies au bœuf et riz", ["four", "air"], 4, 60, ["bœuf", "farci", "familial"],
  ["Tomates|8|pc|f", "Bœuf haché 5%|500|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Persil|0.5|botte|f", "Œuf|1|pc|c", "Chapelure|2|cs|e", "Herbes de Provence|1|cc|e", "Riz|200|g|e", "Huile d'olive|1|cs|e"],
  ["Couper un chapeau aux tomates, les évider (garder la pulpe), saler l'intérieur et retourner 10 min.", "Mélanger bœuf, oignon et ail hachés, persil, œuf, chapelure, herbes, sel et poivre. Farcir les tomates."],
  {"four": ["Verser le riz cru et la pulpe hachée au fond d'un plat avec 250 ml d'eau salée et l'huile.", "Poser les tomates farcies et leur chapeau dessus.", "Cuire 45 min à 190 °C, en ajoutant un peu d'eau si le riz sèche."],
   "air": ["Cuire le riz à part. Poser les tomates farcies dans le panier (en deux fois si besoin).", "Cuire 20 min à 180 °C, remettre les chapeaux les 5 dernières minutes. Servir avec le riz mélangé à la pulpe chauffée."]})
R("chou-farci-boeuf", "Chou farci au bœuf", ["four", "mc"], 6, 100, ["bœuf", "farci", "hiver", "mijoté"],
  ["Chou vert|1|pc|f", "Bœuf haché 15%|600|g|v", "Lardons|100|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Œuf|1|pc|c", "Persil|0.5|botte|f", "Carottes|3|pc|f", "Bouillon de bœuf|1|cube|e", "Pommes de terre|700|g|f"],
  ["Détacher 12 grandes feuilles de chou, les blanchir 5 min à l'eau bouillante et retirer la grosse côte.", "Farce : bœuf, lardons, oignon et ail hachés, œuf, persil, sel, poivre."],
  {"four": ["Déposer une boule de farce sur chaque feuille et rouler en paquets.", "Les ranger dans une cocotte avec les carottes en rondelles et les pommes de terre en quartiers.", "Verser le cube dilué dans 400 ml d'eau, couvrir et cuire 1 h 15 à 170 °C."],
   "mc": ["Former les paquets de chou farci et les poser dans le Varoma avec les carottes en rondelles.", "Mettre 1 l d'eau et le cube dans le bol, les pommes de terre dans le panier.", "Cuire 45 min / Varoma / vitesse 1. Arroser d'un peu de bouillon au service."]})
R("boeuf-wellington", "Filet de bœuf en croûte (façon Wellington)", ["four"], 6, 90, ["bœuf", "fête", "feuilleté"],
  ["Filet de bœuf|900|g|v", "Champignons de Paris|400|g|f", "Échalote|2|pc|f", "Jambon cru|6|tranche|v", "Moutarde|1|cs|e", "Pâte feuilletée|1|pc|e", "Jaune d'œuf|1|pc|c", "Beurre|15|g|c", "Thym|1|cc|e", "Haricots verts|600|g|f"],
  ["Hacher finement champignons et échalotes, les cuire au beurre avec le thym 15 min jusqu'à ce qu'ils soient secs (duxelles).", "Saisir le filet salé et poivré 2 min sur chaque face, le badigeonner de moutarde et laisser refroidir."],
  {"four": ["Étaler le jambon cru en chevauchant sur un film, couvrir de duxelles, poser le filet et rouler serré. Réfrigérer 20 min.", "Retirer le film, envelopper dans la pâte feuilletée, souder et dorer au jaune d'œuf.", "Cuire 35 min à 200 °C pour une viande rosée, reposer 10 min avant de trancher.", "Servir avec les haricots verts cuits à l'eau."]})
R("pave-boeuf-roquefort", "Pavé de bœuf sauce roquefort et pommes sautées", ["poele", "air"], 4, 35, ["bœuf", "bistrot", "fromage"],
  ["Pavé de bœuf|4|pc|v", "Roquefort|60|g|c", "Crème fraîche légère|150|ml|c", "Pommes de terre|800|g|f", "Huile d'olive|2|cs|e", "Ail|2|gousse|f", "Persil|0.5|botte|f"],
  ["Éplucher les pommes de terre et les couper en dés de 2 cm.", "Sauce : faire fondre le roquefort dans la crème à feu doux en remuant, poivrer."],
  {"poele": ["Faire sauter les pommes de terre 20 min dans l'huile à feu moyen, ajouter ail et persil hachés à la fin.", "Saisir les pavés à feu vif 2 à 3 min par face, laisser reposer 3 min.", "Napper de sauce roquefort, servir avec les pommes sautées."],
   "air": ["Cuire les pommes de terre huilées 22 min à 200 °C en secouant, ajouter ail et persil.", "Cuire les pavés 8 à 10 min à 200 °C en les retournant à mi-cuisson.", "Servir avec la sauce."]})
R("cote-boeuf-air", "Côte de bœuf au air fryer et frites maison", ["air", "four"], 4, 50, ["bœuf", "air fryer", "grillade"],
  ["Côte de bœuf|1200|g|v", "Fleur de sel|1|cc|e", "Pommes de terre|1000|g|f", "Huile de tournesol|1|cs|e", "Beurre|20|g|c", "Thym|1|cc|e", "Salade verte|1|pc|f"],
  ["Sortir la viande 1 h à l'avance. Couper les pommes de terre en frites, les rincer et bien les sécher, les mélanger avec l'huile."],
  {"air": ["Cuire les frites 22 min à 200 °C en secouant, réserver au chaud.", "Poivrer la côte, la cuire 18 à 20 min à 200 °C en la retournant à mi-cuisson (saignant).", "Laisser reposer 10 min sous aluminium avec le beurre et le thym, trancher, saler à la fleur de sel."],
   "four": ["Saisir la côte 3 min par face dans une poêle très chaude, puis 15 min au four à 220 °C.", "Cuire les frites 35 min à 220 °C sur une plaque.", "Reposer 10 min, trancher, fleur de sel et salade."]})
R("boeuf-miroton", "Bœuf miroton aux oignons", ["poele", "four"], 4, 50, ["bœuf", "bistrot", "restes"],
  ["Bœuf cuit (restes de pot-au-feu)|600|g|v", "Oignon|3|pc|f", "Farine|1|cs|e", "Vinaigre de vin|1|cs|e", "Concentré de tomate|1|cs|e", "Bouillon de bœuf|1|cube|e", "Beurre|20|g|c", "Chapelure|2|cs|e", "Pommes de terre|700|g|f"],
  ["Trancher le bœuf finement. Émincer les oignons. Cuire les pommes de terre à l'eau."],
  {"poele": ["Faire fondre les oignons au beurre 15 min jusqu'à ce qu'ils blondissent, saupoudrer de farine.", "Ajouter vinaigre, concentré et le cube dans 300 ml d'eau, mijoter 10 min.", "Ajouter les tranches de bœuf et laisser frémir 10 min. Servir avec les pommes de terre."],
   "four": ["Préparer la sauce aux oignons à la poêle.", "Alterner bœuf et sauce dans un plat, parsemer de chapelure.", "Cuire 25 min à 180 °C. Servir avec les pommes de terre."]})

# ---------- Bœuf haché du monde ----------
R("keema-matar", "Keema matar (curry de bœuf haché et petits pois)", ["poele", "mc"], 4, 35, ["bœuf", "indien", "curry", "rapide"],
  ["Bœuf haché 5%|600|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Gingembre|10|g|f", "Garam masala|2|cc|e", "Cumin|1|cc|e", "Tomates concassées|400|g|e", "Petits pois surgelés|200|g|s", "Yaourt grec|100|g|c", "Riz basmati|280|g|e"],
  ["Hacher oignon, ail et gingembre. Cuire le riz."],
  {"poele": ["Faire revenir oignon, ail et gingembre 4 min, ajouter le bœuf et l'égrener 6 min.", "Ajouter épices et tomates, mijoter 15 min.", "Ajouter les petits pois 5 min. Servir avec le riz et une cuillerée de yaourt."],
   "mc": ["Mixer oignon, ail et gingembre 5 s / vitesse 5, rissoler avec un filet d'huile 3 min / 120 °C / vitesse 1.", "Ajouter bœuf, épices et tomates : 15 min / 100 °C / sens inverse / vitesse 1.", "Ajouter les petits pois : 5 min / 100 °C / sens inverse / vitesse 1."]})
R("pastitsio", "Pastitsio (gratin grec de pâtes au bœuf)", ["four"], 6, 75, ["bœuf", "gratin", "grec", "pâtes"],
  ["Pâtes (macaroni)|400|g|e", "Bœuf haché 5%|600|g|v", "Oignon|1|pc|f", "Coulis de tomate|300|ml|e", "Cannelle|0.5|cc|e", "Lait demi-écrémé|700|ml|c", "Farine|50|g|e", "Beurre|40|g|c", "Œuf|1|pc|c", "Parmesan râpé|50|g|c"],
  ["Cuire les pâtes 2 min de moins qu'indiqué. Dorer le bœuf et l'oignon 8 min, ajouter coulis et cannelle, mijoter 10 min."],
  {"four": ["Béchamel : beurre, farine puis lait en fouettant jusqu'à épaississement, hors du feu ajouter l'œuf et la moitié du parmesan.", "Plat : moitié des pâtes, sauce au bœuf, reste des pâtes, béchamel, reste de parmesan.", "Cuire 40 min à 180 °C, laisser reposer 10 min avant de couper."]})
R("picadillo-boeuf", "Picadillo de bœuf et riz", ["poele"], 4, 35, ["bœuf", "cubain", "rapide"],
  ["Bœuf haché 5%|600|g|v", "Oignon|1|pc|f", "Poivron vert|1|pc|f", "Ail|2|gousse|f", "Tomates concassées|400|g|e", "Olives vertes|60|g|e", "Raisins secs|30|g|e", "Cumin|1|cc|e", "Riz|240|g|e"],
  ["Hacher oignon, poivron et ail. Cuire le riz."],
  {"poele": ["Faire revenir oignon, poivron et ail 5 min, ajouter le bœuf et le cumin, égrener 6 min.", "Ajouter tomates, olives coupées et raisins secs.", "Mijoter 15 min à découvert. Servir avec le riz."]})
R("tajine-kefta-oeufs", "Tajine de kefta aux œufs", ["poele"], 4, 45, ["bœuf", "marocain", "œufs"],
  ["Bœuf haché 15%|500|g|v", "Oignon|1|pc|f", "Persil|0.5|botte|f", "Coriandre|0.5|botte|f", "Cumin|2|cc|e", "Paprika|1|cc|e", "Tomates concassées|400|g|e", "Ail|2|gousse|f", "Œufs|4|pc|c", "Pain|4|tranche|b"],
  ["Mélanger le bœuf avec la moitié de l'oignon râpé, la moitié des herbes, 1 cc de cumin, le paprika, sel et poivre. Former des petites boulettes."],
  {"poele": ["Faire revenir le reste d'oignon et l'ail dans un tajine ou une sauteuse, ajouter tomates, reste de cumin et 100 ml d'eau, cuire 10 min.", "Ajouter les boulettes, couvrir et cuire 15 min.", "Casser les œufs entre les boulettes, couvrir et cuire 5 min.", "Parsemer du reste d'herbes, servir avec du pain."]})
R("gratin-aubergines-boeuf", "Gratin d'aubergines au bœuf haché", ["four", "air"], 4, 60, ["bœuf", "gratin", "méditerranéen"],
  ["Aubergine|2|pc|f", "Bœuf haché 5%|500|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Coulis de tomate|400|ml|e", "Herbes de Provence|1|cc|e", "Mozzarella|125|g|c", "Parmesan râpé|30|g|c", "Huile d'olive|2|cs|e"],
  ["Couper les aubergines en tranches de 1 cm, les badigeonner d'huile."],
  {"four": ["Rôtir les tranches d'aubergine 20 min à 200 °C sur une plaque.", "Pendant ce temps, dorer bœuf, oignon et ail, ajouter coulis et herbes, mijoter 10 min.", "Alterner aubergines et sauce dans un plat, couvrir de mozzarella et parmesan.", "Gratiner 20 min à 200 °C."],
   "air": ["Cuire les tranches d'aubergine 12 min à 200 °C en deux fois.", "Préparer la sauce au bœuf à la poêle.", "Monter le gratin dans un plat adapté au panier et cuire 12 min à 180 °C."]})
R("mijote-boeuf-olives", "Mijoté de bœuf aux olives et poivrons", ["poele", "mc"], 4, 130, ["bœuf", "mijoté", "méditerranéen"],
  ["Bœuf à braiser (paleron)|800|g|v", "Oignon|1|pc|f", "Ail|3|gousse|f", "Poivron rouge|2|pc|f", "Tomates concassées|400|g|e", "Olives vertes|80|g|e", "Vin blanc|150|ml|e", "Thym|1|cc|e", "Huile d'olive|1|cs|e", "Pâtes (penne)|280|g|e"],
  ["Couper le bœuf en gros cubes, les poivrons en lanières, émincer l'oignon."],
  {"poele": ["Dorer le bœuf en cocotte dans l'huile en deux fois, ajouter oignon et ail 3 min.", "Déglacer au vin, ajouter tomates, poivrons et thym, couvrir.", "Mijoter 1 h 45 à feu doux, ajouter les olives 15 min avant la fin. Servir avec les pâtes."],
   "mc": ["Rissoler oignon, ail et huile 3 min / 120 °C / vitesse 1.", "Ajouter bœuf, vin, tomates, poivrons et thym : 75 min / 98 °C / sens inverse / vitesse 1.", "Ajouter les olives : 10 min / 98 °C / sens inverse / vitesse 1."]})
R("curry-boeuf-patate-douce", "Curry coco de bœuf haché et patate douce", ["poele", "mc"], 4, 35, ["bœuf", "curry", "coco", "rapide"],
  ["Bœuf haché 5%|500|g|v", "Patate douce|2|pc|f", "Oignon|1|pc|f", "Curry en poudre|2|cc|e", "Gingembre|10|g|f", "Lait de coco|400|ml|e", "Pousses d'épinard|100|g|f", "Riz basmati|240|g|e"],
  ["Éplucher les patates douces et les couper en petits dés, hacher l'oignon et le gingembre. Cuire le riz."],
  {"poele": ["Faire revenir l'oignon 3 min, ajouter le bœuf, le curry et le gingembre, égrener 5 min.", "Ajouter patate douce et lait de coco, couvrir et mijoter 15 min.", "Ajouter les épinards 2 min. Servir avec le riz."],
   "mc": ["Rissoler oignon et gingembre avec un filet d'huile 3 min / 120 °C / vitesse 1.", "Ajouter bœuf, curry, patate douce et lait de coco : 18 min / 100 °C / sens inverse / vitesse 1.", "Ajouter les épinards : 2 min / 100 °C / sens inverse / vitesse 1."]})
R("frites-chili-cheese", "Frites chili cheese au bœuf", ["air", "four"], 4, 45, ["bœuf", "fast food", "fromage"],
  ["Pommes de terre|900|g|f", "Huile de tournesol|1|cs|e", "Bœuf haché 5%|400|g|v", "Oignon|1|pc|f", "Haricots rouges en boîte|200|g|e", "Tomates concassées|200|g|e", "Épices chili|2|cc|e", "Cheddar râpé|100|g|c", "Oignon nouveau|2|pc|f"],
  ["Couper les pommes de terre en frites, rincer, sécher et huiler.", "Chili : dorer bœuf et oignon 6 min, ajouter haricots, tomates et épices, mijoter 15 min."],
  {"air": ["Cuire les frites 22 min à 200 °C en secouant.", "Les mettre dans un plat adapté, couvrir de chili et de cheddar, 4 min à 190 °C.", "Parsemer d'oignon nouveau."],
   "four": ["Cuire les frites 35 min à 220 °C sur une plaque.", "Couvrir de chili et de cheddar, gratiner 5 min en position grill. Parsemer d'oignon nouveau."]})
R("quesadillas-cheeseburger", "Quesadillas façon cheeseburger", ["poele", "air"], 4, 25, ["bœuf", "fast food", "fromage", "rapide"],
  ["Bœuf haché 5%|400|g|v", "Oignon|1|pc|f", "Tortillas de blé|8|pc|b", "Cheddar râpé|120|g|c", "Cornichons|6|pc|e", "Ketchup|2|cs|e", "Moutarde|1|cs|e", "Salade verte|1|pc|f"],
  ["Dorer le bœuf avec l'oignon haché 6 min, saler, poivrer, ajouter ketchup et moutarde. Couper les cornichons en rondelles."],
  {"poele": ["Sur 4 tortillas : cheddar, bœuf, cornichons, cheddar, refermer avec une tortilla.", "Dorer 2 à 3 min par face dans une poêle sèche en appuyant.", "Couper en parts, servir avec la salade."],
   "air": ["Garnir les quesadillas, les cuire une par une 5 min à 190 °C en retournant à mi-cuisson (maintenir avec un pique).", "Couper en parts, servir avec la salade."]})
R("galettes-boeuf-raclette", "Galettes de sarrasin bœuf haché, oignons et raclette", ["poele"], 4, 30, ["galette", "sarrasin", "bœuf", "fromage"],
  ["Galettes de sarrasin|4|pc|c", "Bœuf haché 5%|400|g|v", "Oignon|2|pc|f", "Fromage à raclette|8|tranche|c", "Beurre|15|g|c", "Salade verte|1|pc|f"],
  ["Émincer les oignons et les faire fondre 10 min avec un peu de beurre. Dorer le bœuf 5 min, saler, poivrer."],
  {"poele": ["Poser une galette dans une poêle beurrée chaude, ajouter 2 tranches de raclette.", "Quand le fromage fond, garnir de bœuf et d'oignons, rabattre les bords en carré.", "Cuire 2 min et servir avec la salade."]})
R("ficelles-picardes", "Ficelles picardes (crêpes jambon-champignons gratinées)", ["four"], 4, 50, ["crêpes", "gratin", "jambon", "picard"],
  ["Farine|125|g|e", "Œufs|2|pc|c", "Lait demi-écrémé|500|ml|c", "Jambon blanc|8|tranche|v", "Champignons de Paris|300|g|f", "Échalote|2|pc|f", "Crème fraîche légère|200|ml|c", "Emmental râpé|80|g|c", "Beurre|15|g|c"],
  ["Pâte : farine, œufs, 250 ml de lait, une pincée de sel ; cuire 8 crêpes fines.", "Faire revenir échalotes et champignons émincés au beurre 8 min, ajouter la moitié de la crème."],
  {"four": ["Poser une tranche de jambon et 1 cs de champignons sur chaque crêpe, rouler.", "Ranger dans un plat beurré, napper du reste de crème et parsemer d'emmental.", "Gratiner 20 min à 200 °C."]})
R("burger-boeuf-effiloche", "Burger au bœuf effiloché barbecue", ["four", "mc"], 6, 200, ["bœuf", "burger", "barbecue"],
  ["Bœuf à braiser (paleron)|1000|g|v", "Sauce barbecue|150|ml|e", "Oignon|1|pc|f", "Paprika fumé|2|cc|e", "Bouillon de bœuf|1|cube|e", "Pains à burger|6|pc|b", "Chou blanc|200|g|f", "Carottes|1|pc|f", "Fromage blanc|100|g|c", "Moutarde|1|cc|e"],
  ["Frotter le bœuf de paprika fumé, sel et poivre.", "Coleslaw : chou émincé, carotte râpée, fromage blanc, moutarde, sel."],
  {"four": ["Mettre le bœuf dans une cocotte avec l'oignon émincé, le cube et 300 ml d'eau.", "Couvrir et cuire 3 h à 150 °C jusqu'à ce que la viande s'effiloche.", "Effilocher à la fourchette, mélanger avec la sauce barbecue et un peu de jus.", "Garnir les pains toastés de bœuf et de coleslaw."],
   "mc": ["Rissoler l'oignon 3 min / 120 °C avec un filet d'huile.", "Ajouter le bœuf en gros cubes, le cube et 300 ml d'eau : 90 min / 98 °C / sens inverse / vitesse 1.", "Égoutter, effilocher, mélanger avec la sauce barbecue et garnir les pains avec le coleslaw."]})
R("rougail-saucisses", "Rougail saucisses et riz", ["poele", "mc"], 4, 50, ["saucisse", "réunionnais", "épicé"],
  ["Saucisses de Toulouse|6|pc|v", "Oignon|2|pc|f", "Ail|3|gousse|f", "Gingembre|15|g|f", "Tomate|5|pc|f", "Curcuma|1|cc|e", "Piment|1|pc|f", "Thym|1|cc|e", "Riz|280|g|e"],
  ["Piquer les saucisses et les blanchir 5 min à l'eau bouillante pour retirer le gras, les couper en rondelles.", "Émincer les oignons, piler ail, gingembre et piment, couper les tomates en dés. Cuire le riz."],
  {"poele": ["Dorer les saucisses 5 min dans une cocotte, ajouter les oignons 5 min.", "Ajouter ail, gingembre, piment, curcuma et thym 1 min.", "Ajouter les tomates, couvrir et mijoter 25 min. Servir avec le riz."],
   "mc": ["Rissoler oignons, ail, gingembre et piment avec un filet d'huile 4 min / 120 °C / vitesse 1.", "Ajouter saucisses, tomates, curcuma et thym : 25 min / 100 °C / sens inverse / vitesse 1.", "Servir avec le riz."]})

R("boeuf-gingembre-oignons-nouveaux", "Bœuf sauté au gingembre et oignons nouveaux", ["poele"], 4, 25, ["bœuf", "chinois", "wok", "rapide"],
  ["Rumsteck|500|g|v", "Maïzena|1|cs|e", "Sauce soja|3|cs|e", "Sauce huître|1|cs|e", "Gingembre|30|g|f", "Oignon nouveau|6|pc|f", "Ail|2|gousse|f", "Brocoli|0.5|pc|f", "Riz basmati|280|g|e"],
  ["Trancher le bœuf finement contre le grain, l'enrober de maïzena et 1 cs de soja. Couper le gingembre en julienne, les oignons nouveaux en tronçons de 4 cm, le brocoli en petites fleurettes. Cuire le riz."],
  {"poele": ["Saisir le bœuf 2 min dans un wok huilé très chaud, en deux fois, réserver.", "Sauter gingembre, ail et brocoli 4 min avec 2 cs d'eau.", "Ajouter les oignons nouveaux, le bœuf, le reste de soja et la sauce huître, sauter 1 min. Servir avec le riz."]})

# ---------- Veau ----------
R("cotes-veau-champignons", "Côtes de veau aux champignons et grenailles", ["poele", "four"], 4, 40, ["veau", "bistrot", "crème"],
  ["Côtes de veau|4|pc|v", "Champignons de Paris|300|g|f", "Échalote|1|pc|f", "Vin blanc|80|ml|e", "Crème fraîche légère|100|ml|c", "Beurre|20|g|c", "Pommes de terre grenaille|700|g|f", "Thym|1|cc|e"],
  ["Couper les grenailles en deux, les cuire 25 min à 200 °C au four avec un filet d'huile et le thym. Émincer champignons et échalote."],
  {"poele": ["Dorer les côtes au beurre 5 à 6 min par face à feu moyen, réserver au chaud.", "Faire sauter champignons et échalote 6 min dans la même poêle.", "Déglacer au vin blanc, ajouter la crème et réduire 2 min.", "Servir les côtes nappées de sauce avec les grenailles."],
   "four": ["Saisir les côtes 2 min par face à la poêle, puis les finir 10 min à 180 °C avec les grenailles.", "Préparer la sauce aux champignons à la poêle et napper au service."]})
R("saute-veau-olives", "Sauté de veau aux olives et tomates", ["poele", "mc"], 4, 90, ["veau", "méditerranéen", "mijoté"],
  ["Sauté de veau|800|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Tomates concassées|400|g|e", "Vin blanc|100|ml|e", "Olives vertes|60|g|e", "Olives noires|40|g|e", "Herbes de Provence|1|cc|e", "Huile d'olive|1|cs|e", "Riz|240|g|e"],
  ["Couper le veau en cubes si besoin, émincer l'oignon."],
  {"poele": ["Dorer le veau dans l'huile 8 min, ajouter oignon et ail 3 min.", "Déglacer au vin blanc, ajouter tomates et herbes, couvrir.", "Mijoter 1 h à feu doux, ajouter les olives 15 min avant la fin. Servir avec le riz."],
   "mc": ["Rissoler oignon, ail et huile 3 min / 120 °C / vitesse 1.", "Ajouter veau, vin, tomates et herbes : 50 min / 98 °C / sens inverse / vitesse 1.", "Ajouter les olives : 10 min / 98 °C / sens inverse / vitesse 1."]})
R("vitello-tonnato", "Vitello tonnato (veau froid sauce au thon)", ["four", "mc"], 6, 80, ["veau", "italien", "froid", "thon"],
  ["Rôti de veau|900|g|v", "Thon au naturel en boîte|140|g|e", "Mayonnaise|4|cs|e", "Yaourt grec|100|g|c", "Câpres|2|cs|e", "Citron|1|pc|f", "Roquette|100|g|f", "Pommes de terre grenaille|700|g|f"],
  ["Sauce : mixer thon égoutté, mayonnaise, yaourt, 1 cs de câpres et le jus du citron jusqu'à obtenir une crème lisse."],
  {"four": ["Saler et poivrer le rôti, le cuire 50 min à 180 °C avec un fond d'eau. Laisser refroidir complètement.", "Trancher très finement, disposer sur un plat et napper de sauce.", "Parsemer du reste de câpres, servir avec la roquette et les grenailles cuites à l'eau."],
   "mc": ["Mettre 1 l d'eau salée dans le bol, le rôti dans le Varoma : 50 min / Varoma / vitesse 1. Laisser refroidir.", "Rincer le bol, mixer les ingrédients de la sauce 30 s / vitesse 6.", "Trancher le veau finement, napper, servir avec roquette et grenailles."]})
R("tajine-veau-petits-pois", "Tajine de veau aux petits pois et artichauts", ["poele", "mc"], 4, 90, ["veau", "marocain", "mijoté"],
  ["Sauté de veau|800|g|v", "Oignon|2|pc|f", "Ail|2|gousse|f", "Gingembre en poudre|1|cc|e", "Curcuma|1|cc|e", "Petits pois surgelés|300|g|s", "Cœurs d'artichaut en boîte|240|g|e", "Citron confit|1|pc|e", "Coriandre|0.5|botte|f", "Semoule|240|g|e"],
  ["Émincer les oignons, couper le citron confit en lamelles."],
  {"poele": ["Dorer le veau avec les oignons et l'ail 8 min, ajouter gingembre et curcuma.", "Couvrir d'eau à hauteur et mijoter 50 min à couvert.", "Ajouter petits pois, artichauts et citron confit, cuire 15 min.", "Parsemer de coriandre, servir avec la semoule."],
   "mc": ["Rissoler oignons et ail avec un filet d'huile 4 min / 120 °C / vitesse 1.", "Ajouter veau, épices et 300 ml d'eau : 45 min / 98 °C / sens inverse / vitesse 1.", "Ajouter petits pois, artichauts et citron confit : 15 min / 98 °C / sens inverse / vitesse 1."]})
R("boulettes-veau-citron", "Boulettes de veau au citron et tagliatelles", ["poele", "air"], 4, 40, ["veau", "boulettes", "italien"],
  ["Veau haché|500|g|v", "Parmesan râpé|40|g|c", "Œuf|1|pc|c", "Chapelure|30|g|e", "Citron|1|pc|f", "Ail|1|gousse|f", "Persil|0.5|botte|f", "Bouillon de volaille|1|cube|e", "Crème fraîche légère|100|ml|c", "Pâtes (tagliatelles)|280|g|e"],
  ["Mélanger veau, parmesan, œuf, chapelure, zeste du citron, ail et persil hachés, sel et poivre. Former 20 boulettes. Cuire les pâtes."],
  {"poele": ["Dorer les boulettes 8 min dans une poêle huilée.", "Ajouter le cube dans 150 ml d'eau, le jus du citron et la crème, laisser frémir 5 min.", "Mélanger avec les tagliatelles."],
   "air": ["Cuire les boulettes 10 min à 200 °C.", "Faire frémir bouillon, jus de citron et crème 3 min dans une casserole, y rouler les boulettes et mélanger aux pâtes."]})

# ---------- Agneau ----------
R("souris-agneau-romarin", "Souris d'agneau confites au romarin", ["four", "mc"], 4, 180, ["agneau", "fête", "mijoté"],
  ["Souris d'agneau|1300|g|v", "Ail|6|gousse|f", "Oignon|2|pc|f", "Carottes|3|pc|f", "Romarin|2|cc|e", "Vin blanc|200|ml|e", "Bouillon de bœuf|1|cube|e", "Huile d'olive|1|cs|e", "Semoule|240|g|e"],
  ["Couper oignons et carottes en morceaux. Saler et poivrer les souris."],
  {"four": ["Dorer les souris dans une cocotte huilée sur toutes les faces, 10 min.", "Ajouter légumes, ail en chemise, romarin, vin et le cube dans 300 ml d'eau.", "Couvrir et cuire 2 h 30 à 160 °C en arrosant de temps en temps.", "Servir avec la semoule et le jus réduit."],
   "mc": ["Dorer les souris à la poêle. Mettre oignons, ail, vin, cube et 200 ml d'eau dans le bol.", "Poser les souris dans le Varoma avec les carottes, couvrir : 70 min / Varoma / vitesse 1.", "Finir 15 min au four à 200 °C pour caraméliser, servir avec la semoule et le jus."]})
R("epaule-agneau-7h", "Épaule d'agneau de 7 heures", ["four"], 6, 450, ["agneau", "fête", "dimanche"],
  ["Épaule d'agneau|1800|g|v", "Ail|1|pc|f", "Oignon|3|pc|f", "Carottes|4|pc|f", "Thym|1|cc|e", "Romarin|1|cc|e", "Vin blanc|300|ml|e", "Bouillon de bœuf|1|cube|e", "Haricots blancs en boîte|800|g|e"],
  ["Couper la tête d'ail en deux, les oignons en quartiers, les carottes en tronçons."],
  {"four": ["Dorer l'épaule dans une grande cocotte, ajouter légumes, herbes, vin et le cube dans 300 ml d'eau.", "Couvrir (fermer avec une bande de pâte ou du papier aluminium) et cuire 7 h à 120 °C.", "Ajouter les haricots rincés 30 min avant la fin.", "Servir la viande à la cuillère avec les légumes et le jus."]})
R("brochettes-agneau-cumin", "Brochettes d'agneau au cumin et taboulé", ["air", "poele"], 4, 40, ["agneau", "brochettes", "oriental"],
  ["Gigot d'agneau désossé|600|g|v", "Cumin|2|cc|e", "Paprika|1|cc|e", "Ail|2|gousse|f", "Huile d'olive|3|cs|e", "Oignon rouge|1|pc|f", "Semoule|200|g|e", "Tomate|2|pc|f", "Concombre|1|pc|f", "Menthe|0.5|botte|f", "Citron|1|pc|f"],
  ["Couper l'agneau en cubes, mariner 30 min avec cumin, paprika, ail et 1 cs d'huile. Enfiler sur des piques en alternant avec l'oignon en pétales.", "Taboulé : semoule réhydratée avec 200 ml d'eau bouillante, tomate et concombre en dés, menthe, jus de citron et reste d'huile."],
  {"air": ["Cuire les brochettes 10 min à 200 °C en les retournant à mi-cuisson.", "Servir avec le taboulé."],
   "poele": ["Cuire les brochettes 8 à 10 min dans une poêle-gril bien chaude en les tournant.", "Servir avec le taboulé."]})
R("harira", "Harira (soupe marocaine à l'agneau)", ["poele", "mc"], 6, 90, ["agneau", "soupe", "marocain"],
  ["Épaule d'agneau désossée|400|g|v", "Lentilles vertes|100|g|e", "Pois chiches en boîte|400|g|e", "Oignon|1|pc|f", "Céleri|2|pc|f", "Tomates concassées|400|g|e", "Concentré de tomate|1|cs|e", "Gingembre en poudre|1|cc|e", "Curcuma|1|cc|e", "Cannelle|0.5|cc|e", "Coriandre|1|botte|f", "Vermicelles|50|g|e", "Citron|1|pc|f"],
  ["Couper l'agneau en petits dés, hacher oignon, céleri et la moitié de la coriandre."],
  {"poele": ["Faire revenir agneau, oignon et céleri 6 min dans une marmite huilée, ajouter les épices.", "Ajouter tomates, concentré, lentilles rincées et 1,5 l d'eau, cuire 50 min à couvert.", "Ajouter pois chiches, vermicelles et coriandre, cuire 10 min.", "Servir avec un filet de citron et le reste de coriandre."],
   "mc": ["Mixer oignon, céleri et coriandre 5 s / vitesse 5, rissoler avec un filet d'huile 3 min / 120 °C / vitesse 1.", "Ajouter agneau, épices, tomates, concentré, lentilles et 1,2 l d'eau : 45 min / 100 °C / sens inverse / vitesse 1.", "Ajouter pois chiches et vermicelles : 10 min / 100 °C / sens inverse / vitesse 1."]}, type="soupe")
R("burger-agneau-feta", "Burger d'agneau, feta et menthe", ["poele", "air"], 4, 30, ["agneau", "burger", "grec"],
  ["Agneau haché|500|g|v", "Cumin|1|cc|e", "Menthe|0.5|botte|f", "Pains à burger|4|pc|b", "Feta|100|g|c", "Yaourt grec|100|g|c", "Concombre|0.5|pc|f", "Oignon rouge|0.5|pc|f", "Salade verte|1|pc|f"],
  ["Mélanger l'agneau avec cumin, la moitié de la menthe hachée, sel et poivre, former 4 steaks.", "Sauce : yaourt, concombre râpé pressé, reste de menthe, sel."],
  {"poele": ["Cuire les steaks 4 min par face dans une poêle chaude.", "Toaster les pains, monter avec sauce, salade, steak, feta émiettée et oignon rouge."],
   "air": ["Cuire les steaks 10 min à 200 °C en les retournant à mi-cuisson.", "Toaster les pains 2 min, monter les burgers."]})
R("agneau-cumin-wok", "Agneau sauté au cumin à la chinoise", ["poele"], 4, 25, ["agneau", "chinois", "wok", "rapide"],
  ["Gigot d'agneau désossé|500|g|v", "Cumin|2|cc|e", "Piment en poudre|0.5|cc|e", "Sauce soja|2|cs|e", "Maïzena|1|cs|e", "Oignon|2|pc|f", "Ail|3|gousse|f", "Coriandre|0.5|botte|f", "Riz|280|g|e"],
  ["Couper l'agneau en fines lamelles, mélanger avec la maïzena et 1 cs de soja. Émincer les oignons et l'ail. Cuire le riz."],
  {"poele": ["Saisir l'agneau 3 min dans un wok huilé très chaud, réserver.", "Sauter oignons et ail 3 min, ajouter cumin et piment 30 s.", "Remettre l'agneau avec le reste de soja, sauter 1 min. Parsemer de coriandre, servir avec le riz."]})
R("agneau-haricots-blancs", "Mijoté d'agneau aux haricots blancs", ["poele", "mc"], 4, 100, ["agneau", "mijoté", "hiver"],
  ["Épaule d'agneau désossée|700|g|v", "Haricots blancs en boîte|800|g|e", "Oignon|1|pc|f", "Ail|3|gousse|f", "Carottes|2|pc|f", "Tomates concassées|400|g|e", "Thym|1|cc|e", "Bouillon de bœuf|1|cube|e", "Huile d'olive|1|cs|e"],
  ["Couper l'agneau en cubes, émincer oignon et carottes."],
  {"poele": ["Dorer l'agneau dans l'huile en cocotte, ajouter oignon, ail et carottes 4 min.", "Ajouter tomates, thym, cube et 300 ml d'eau, couvrir et mijoter 1 h.", "Ajouter les haricots rincés et cuire 15 min à découvert."],
   "mc": ["Rissoler oignon, ail et huile 3 min / 120 °C / vitesse 1.", "Ajouter agneau, carottes, tomates, thym, cube et 200 ml d'eau : 50 min / 98 °C / sens inverse / vitesse 1.", "Ajouter les haricots : 10 min / 98 °C / sens inverse / vitesse 1."]})

# ---------- Soupes, gratins, salades ----------
R("garbure", "Garbure (soupe paysanne au jambon)", ["poele", "mc"], 6, 90, ["soupe", "béarnais", "hiver", "jambon"],
  ["Jambon blanc|300|g|v", "Lardons|100|g|v", "Chou vert|0.5|pc|f", "Pommes de terre|400|g|f", "Carottes|2|pc|f", "Navets|2|pc|f", "Poireaux|1|pc|f", "Haricots blancs en boîte|400|g|e", "Ail|2|gousse|f", "Bouquet garni|1|pc|f", "Pain de campagne|6|tranche|b"],
  ["Émincer le chou, couper les autres légumes en morceaux, le jambon en dés."],
  {"poele": ["Faire revenir les lardons dans une marmite, ajouter poireau et ail 3 min.", "Ajouter carottes, navets, pommes de terre, chou, bouquet garni et 2 l d'eau, cuire 50 min.", "Ajouter jambon et haricots 15 min. Servir avec le pain grillé."],
   "mc": ["Rissoler lardons, poireau et ail 4 min / 120 °C / vitesse 1.", "Ajouter légumes, bouquet garni et 1,5 l d'eau : 35 min / 100 °C / sens inverse / vitesse 1.", "Ajouter jambon et haricots : 10 min / 100 °C / sens inverse / vitesse 1."]}, type="soupe")
R("soupe-pois-casses-jambon", "Soupe de pois cassés au jambon", ["poele", "mc"], 6, 70, ["soupe", "hiver", "jambon", "protéiné"],
  ["Pois cassés|400|g|e", "Jambon blanc|250|g|v", "Oignon|1|pc|f", "Carottes|2|pc|f", "Céleri|1|pc|f", "Bouillon de volaille|1|cube|e", "Crème fraîche légère|50|ml|c"],
  ["Rincer les pois cassés. Émincer oignon, carottes et céleri, couper le jambon en dés."],
  {"poele": ["Faire revenir oignon, carottes et céleri 5 min dans une marmite huilée.", "Ajouter pois cassés, cube et 1,5 l d'eau, cuire 50 min à feu doux.", "Mixer, ajouter la crème et les dés de jambon, réchauffer 3 min."],
   "mc": ["Rissoler oignon, carottes et céleri avec un filet d'huile 3 min / 120 °C / vitesse 1.", "Ajouter pois cassés, cube et 1,2 l d'eau : 45 min / 100 °C / vitesse 1.", "Mixer 1 min / vitesse progressive 5 à 10, ajouter crème et jambon : 3 min / 90 °C / sens inverse / vitesse 1."]}, type="soupe")
R("salade-lentilles-boeuf", "Salade tiède de lentilles, bœuf grillé et moutarde", ["poele", "air"], 4, 35, ["bœuf", "salade", "protéiné"],
  ["Lentilles vertes|250|g|e", "Rumsteck|500|g|v", "Échalote|1|pc|f", "Moutarde à l'ancienne|1|cs|e", "Vinaigre de vin|2|cs|e", "Huile d'olive|3|cs|e", "Persil|0.5|botte|f", "Carottes|2|pc|f", "Mâche|100|g|f"],
  ["Cuire les lentilles 25 min à l'eau avec les carottes en petits dés, égoutter.", "Vinaigrette : moutarde, vinaigre, huile, échalote ciselée, sel et poivre. Mélanger aux lentilles tièdes avec le persil."],
  {"poele": ["Saisir le rumsteck 3 min par face, reposer 5 min et trancher finement.", "Servir sur les lentilles avec la mâche."],
   "air": ["Cuire le rumsteck 10 min à 200 °C en le retournant à mi-cuisson, reposer et trancher.", "Servir sur les lentilles avec la mâche."]})
R("gratin-chou-fleur-jambon", "Gratin de chou-fleur au jambon", ["four", "mc"], 4, 45, ["gratin", "jambon", "familial"],
  ["Chou-fleur|1|pc|f", "Jambon blanc|4|tranche|v", "Lait demi-écrémé|500|ml|c", "Farine|30|g|e", "Beurre|25|g|c", "Muscade|0.25|cc|e", "Emmental râpé|80|g|c"],
  ["Détailler le chou-fleur en bouquets, les cuire 8 min à l'eau salée et bien égoutter. Couper le jambon en lanières."],
  {"four": ["Béchamel : fondre le beurre, ajouter la farine puis le lait en fouettant jusqu'à épaississement, assaisonner.", "Mettre chou-fleur et jambon dans un plat, napper, parsemer d'emmental.", "Gratiner 25 min à 200 °C."],
   "mc": ["Cuire les bouquets de chou-fleur dans le Varoma au-dessus de 500 ml d'eau : 20 min / Varoma / vitesse 1. Vider le bol.", "Béchamel : lait, farine, beurre, sel, muscade 7 min / 90 °C / vitesse 4.", "Monter le gratin avec le jambon et l'emmental, 20 min à 200 °C au four."]})
R("croziflette", "Croziflette (crozets, lardons et reblochon)", ["four"], 4, 45, ["gratin", "savoyard", "fromage", "hiver"],
  ["Crozets|300|g|e", "Lardons|200|g|v", "Oignon|1|pc|f", "Crème fraîche légère|200|ml|c", "Vin blanc|50|ml|e", "Reblochon|1|pc|c", "Salade verte|1|pc|f"],
  ["Cuire les crozets 15 min à l'eau salée, égoutter. Dorer lardons et oignon émincé 6 min, déglacer au vin blanc."],
  {"four": ["Mélanger crozets, lardons, oignon et crème dans un plat.", "Couper le reblochon en deux dans l'épaisseur et le poser croûte vers le haut.", "Cuire 20 min à 200 °C. Servir avec la salade."]})
R("tarte-boeuf-poivrons", "Tarte au bœuf haché, poivrons et cumin (façon empanada)", ["four"], 6, 55, ["tarte salée", "bœuf", "espagnol"],
  ["Pâte brisée|2|pc|e", "Bœuf haché 5%|400|g|v", "Oignon|1|pc|f", "Poivron rouge|1|pc|f", "Cumin|1|cc|e", "Paprika|1|cc|e", "Olives vertes|40|g|e", "Œufs|2|pc|c", "Jaune d'œuf|1|pc|c"],
  ["Cuire 2 œufs durs 10 min et les hacher. Faire revenir oignon et poivron hachés 5 min, ajouter le bœuf et les épices, cuire 6 min. Ajouter olives et œufs, laisser tiédir."],
  {"four": ["Foncer un moule avec une pâte, garnir de farce, couvrir de la seconde pâte et souder les bords.", "Faire une cheminée au centre, dorer au jaune d'œuf.", "Cuire 35 min à 190 °C."]})
R("tarte-tomate-mozza-jambon-cru", "Tarte feuilletée tomate, mozzarella et jambon cru", ["four", "air"], 4, 35, ["tarte salée", "italien", "rapide"],
  ["Pâte feuilletée|1|pc|e", "Pesto|2|cs|e", "Tomate|3|pc|f", "Mozzarella|125|g|c", "Jambon cru|4|tranche|v", "Roquette|50|g|f", "Huile d'olive|1|cs|e"],
  ["Trancher les tomates et la mozzarella, les laisser égoutter sur du papier absorbant."],
  {"four": ["Étaler la pâte sur une plaque, tartiner de pesto en laissant 2 cm de bord.", "Alterner tomates et mozzarella, arroser d'huile, poivrer.", "Cuire 25 min à 200 °C. Garnir de jambon cru et de roquette à la sortie."],
   "air": ["Découper la pâte au diamètre du panier, garnir de la même façon.", "Cuire 15 min à 180 °C. Ajouter jambon cru et roquette au service."]})
R("clafoutis-sale-jambon", "Clafoutis salé tomates cerises, jambon et emmental", ["four", "air"], 4, 45, ["œufs", "jambon", "familial"],
  ["Œufs|4|pc|c", "Farine|60|g|e", "Lait demi-écrémé|300|ml|c", "Crème fraîche légère|100|ml|c", "Jambon blanc|4|tranche|v", "Tomates cerises|250|g|f", "Emmental râpé|60|g|c", "Basilic|0.5|botte|f"],
  ["Battre œufs et farine, ajouter progressivement lait et crème, saler, poivrer, ajouter le basilic ciselé. Couper le jambon en morceaux."],
  {"four": ["Répartir jambon et tomates cerises dans un plat beurré, verser l'appareil, parsemer d'emmental.", "Cuire 35 min à 180 °C."],
   "air": ["Garnir un moule adapté au panier, verser l'appareil.", "Cuire 25 min à 160 °C."]})

if __name__ == "__main__":
    f = pathlib.Path(__file__).parent.parent / "data" / "recettes.json"
    base = json.loads(f.read_text())
    ids = {r["id"] for r in base}
    nouv = [r for r in L if r["id"] not in ids]
    base.extend(nouv)
    f.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(nouv)} recettes ajoutées, total {len(base)}")
