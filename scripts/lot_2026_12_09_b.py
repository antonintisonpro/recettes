"""Lot de 40 recettes salées (9 décembre 2026, b) : bœuf, veau, agneau.
Usage : python3 scripts/lot_2026_12_09_b.py  puis  python3 scripts/nutrition.py"""
import json, pathlib

def I(s):
    nom, q, u, r = s.split("|")
    return [nom, float(q) if "." in q else int(q), u, r]

L = []
def R(id, t, modes, p, tps, tags, ing, prep, c, type="plat"):
    L.append({"id": id, "t": t, "cat": "sale", "type": type, "modes": modes, "p": p, "tps": tps, "img": t,
              "tags": tags, "ing": [I(x) for x in ing], "prep": prep, "c": c})

# ---------- Bœuf mijoté ----------
R("daube-provencale", "Daube provençale", ["poele", "mc"], 6, 180, ["bœuf", "mijoté", "provençal", "hiver"],
  ["Bœuf à braiser|1200|g|v", "Vin rouge|500|ml|e", "Carottes|3|pc|f", "Oignons|2|pc|f", "Ail|3|gousse|f", "Tomates concassées|200|g|e", "Olives noires|80|g|e", "Zeste d'orange|1|pc|f", "Bouquet garni|1|pc|e", "Pâtes (tagliatelles)|400|g|e"],
  ["La veille si possible : mariner le bœuf en gros cubes avec le vin, l'ail, les oignons émincés et le bouquet garni.", "Couper les carottes en rondelles."],
  {"poele": ["Égoutter la viande et la dorer en plusieurs fois dans une cocotte huilée.", "Ajouter carottes, tomates, zeste, la marinade et 200 ml d'eau.", "Couvrir et mijoter 2 h 30 à feu très doux, ajouter les olives 15 min avant la fin. Servir avec les pâtes."],
   "mc": ["Rissoler oignons et ail 3 min / 120 °C avec un filet d'huile.", "Ajouter le bœuf, la marinade, carottes, tomates, zeste et bouquet garni.", "Cuire 100 min / 98 °C / sens inverse / vitesse 1, ajouter les olives 10 min avant la fin."]})
R("carbonade-flamande", "Carbonade flamande", ["poele", "mc"], 6, 165, ["bœuf", "mijoté", "bière", "nord"],
  ["Bœuf à braiser|1200|g|v", "Oignons|4|pc|f", "Bière brune|500|ml|e", "Pain d'épices|2|tranche|b", "Moutarde|1|cs|e", "Sucre|1|cs|e", "Vinaigre de vin|1|cs|e", "Thym|1|cc|e", "Laurier|2|pc|e", "Pommes de terre|1000|g|f"],
  ["Couper le bœuf en gros cubes, émincer les oignons. Tartiner le pain d'épices de moutarde."],
  {"poele": ["Dorer la viande en plusieurs fois dans une cocotte, réserver.", "Faire fondre les oignons 10 min avec le sucre, remettre la viande.", "Verser la bière, le vinaigre, thym et laurier, poser le pain d'épices moutardé dessus.", "Couvrir et mijoter 2 h 30 à feu doux. Servir avec des pommes de terre vapeur ou des frites."],
   "mc": ["Rissoler les oignons et le sucre 5 min / 120 °C / vitesse 1.", "Ajouter bœuf, bière, vinaigre, thym, laurier et le pain d'épices émietté.", "Cuire 100 min / 98 °C / sens inverse / vitesse 1, avec les pommes de terre dans le Varoma les 30 dernières minutes (température Varoma)."]})
R("goulash-boeuf", "Goulash de bœuf au paprika", ["poele", "mc"], 6, 150, ["bœuf", "mijoté", "hongrois", "paprika"],
  ["Bœuf à braiser|1200|g|v", "Oignons|3|pc|f", "Poivron rouge|2|pc|f", "Paprika|3|cs|e", "Cumin|1|cc|e", "Concentré de tomate|2|cs|e", "Bouillon de bœuf|1|cube|e", "Pommes de terre|800|g|f", "Crème fraîche légère|100|ml|c"],
  ["Couper le bœuf en cubes, émincer oignons et poivrons, couper les pommes de terre en gros dés."],
  {"poele": ["Dorer le bœuf en cocotte, ajouter les oignons 5 min.", "Hors du feu, ajouter paprika, cumin et concentré, mélanger.", "Ajouter poivrons, cube et 700 ml d'eau, mijoter 1 h 30 à couvert.", "Ajouter les pommes de terre et cuire encore 30 min. Servir avec une cuillère de crème."],
   "mc": ["Rissoler les oignons 3 min / 120 °C avec un filet d'huile.", "Ajouter bœuf, épices, concentré, poivrons, cube et 500 ml d'eau : 70 min / 98 °C / sens inverse / vitesse 1.", "Ajouter les pommes de terre : 30 min / 100 °C / sens inverse / vitesse 1."]})
R("ragu-boeuf-pappardelle", "Ragù de bœuf effiloché et pappardelle", ["poele", "mc"], 6, 180, ["bœuf", "pâtes", "italien", "mijoté"],
  ["Bœuf à braiser|1000|g|v", "Carottes|2|pc|f", "Céleri branche|1|pc|f", "Oignon|1|pc|f", "Vin rouge|200|ml|e", "Tomates concassées|800|g|e", "Pâtes (pappardelle)|500|g|e", "Parmesan râpé|50|g|c"],
  ["Hacher finement carottes, céleri et oignon. Laisser le bœuf en gros morceaux."],
  {"poele": ["Dorer le bœuf en cocotte, réserver ; faire suer les légumes hachés 8 min.", "Remettre la viande, verser le vin puis les tomates et 200 ml d'eau.", "Couvrir et mijoter 2 h 30, puis effilocher la viande à la fourchette dans la sauce.", "Cuire les pâtes, mélanger au ragù et servir avec le parmesan."],
   "mc": ["Hacher carottes, céleri, oignon 5 s / vitesse 5, rissoler 5 min / 120 °C avec un filet d'huile.", "Ajouter bœuf, vin, tomates : 100 min / 98 °C / sens inverse / vitesse 1.", "Effilocher la viande à la fourchette, mélanger aux pâtes cuites, parsemer de parmesan."]})
R("boeuf-massaman", "Curry massaman au bœuf", ["poele", "mc"], 4, 120, ["bœuf", "curry", "thaï", "mijoté"],
  ["Bœuf à braiser|800|g|v", "Pâte de curry massaman|2|cs|e", "Lait de coco|400|ml|e", "Pommes de terre|500|g|f", "Oignon|1|pc|f", "Cacahuètes|40|g|e", "Sauce soja|2|cs|e", "Sucre|1|cc|e", "Riz thaï|240|g|e"],
  ["Couper le bœuf en cubes, les pommes de terre en gros dés, l'oignon en quartiers."],
  {"poele": ["Faire chauffer la pâte de curry 1 min avec 3 cs de lait de coco.", "Ajouter le bœuf et le dorer 5 min, puis le reste du lait de coco et 300 ml d'eau.", "Mijoter 1 h à couvert, ajouter pommes de terre, oignon, soja et sucre, cuire encore 40 min.", "Parsemer de cacahuètes concassées, servir avec le riz."],
   "mc": ["Chauffer pâte de curry et 3 cs de lait de coco 2 min / 100 °C / vitesse 1.", "Ajouter bœuf, reste du lait de coco, 200 ml d'eau, soja et sucre : 60 min / 98 °C / sens inverse / vitesse 1.", "Ajouter pommes de terre et oignon : 30 min / 100 °C / sens inverse / vitesse 1. Cacahuètes au moment de servir."]})

# ---------- Bœuf poêlé, grillé ----------
R("bavette-echalotes-frites", "Bavette à l'échalote et frites", ["poele", "air"], 4, 40, ["bœuf", "bistrot", "protéiné", "frites"],
  ["Bavette de bœuf|600|g|v", "Échalote|4|pc|f", "Vinaigre de vin|2|cs|e", "Beurre|20|g|c", "Pommes de terre|800|g|f", "Huile d'olive|1|cs|e", "Salade verte|0.5|pc|f"],
  ["Couper les pommes de terre en frites, les rincer et bien les sécher. Ciseler les échalotes."],
  {"poele": ["Cuire les frites au four 30 min à 220 °C avec l'huile (ou au air fryer).", "Saisir la bavette 2 min par face dans une poêle très chaude, laisser reposer sous alu.", "Dans la même poêle, faire fondre les échalotes au beurre 3 min, déglacer au vinaigre.", "Trancher la bavette, napper d'échalotes, servir avec les frites et la salade."],
   "air": ["Mélanger les frites avec l'huile, cuire 22 min à 200 °C en secouant 2 fois.", "Pendant ce temps, saisir la bavette à la poêle 2 min par face et préparer les échalotes au beurre.", "Servir la bavette tranchée avec les frites."]})
R("entrecote-beurre-herbes", "Entrecôte grillée, beurre aux herbes et grenailles", ["poele", "air"], 2, 35, ["bœuf", "grillé", "protéiné"],
  ["Entrecôte de bœuf|400|g|v", "Beurre|30|g|c", "Persil|0.5|botte|f", "Ail|1|gousse|f", "Citron|0.5|pc|f", "Pommes de terre grenaille|500|g|f", "Huile d'olive|1|cs|e"],
  ["Sortir la viande 30 min avant. Mélanger beurre mou, persil haché, ail râpé et quelques gouttes de citron, rouler en boudin et mettre au froid."],
  {"poele": ["Cuire les grenailles coupées en deux 20 min à la poêle couverte avec l'huile, en remuant.", "Saisir l'entrecôte 2 à 3 min par face dans une poêle fumante, laisser reposer 5 min.", "Servir avec une rondelle de beurre aux herbes."],
   "air": ["Cuire les grenailles huilées 20 min à 200 °C.", "Cuire l'entrecôte 8 à 10 min à 200 °C en la retournant à mi-cuisson, laisser reposer 5 min.", "Servir avec le beurre aux herbes."]})
R("boeuf-lok-lak", "Bœuf lok lak", ["poele"], 4, 30, ["bœuf", "asiatique", "cambodgien", "protéiné"],
  ["Bœuf (rumsteck)|600|g|v", "Sauce soja|3|cs|e", "Sauce huître|2|cs|e", "Sucre|1|cc|e", "Ail|2|gousse|f", "Poivre|1|cc|e", "Citron vert|2|pc|f", "Tomate|2|pc|f", "Oignon rouge|1|pc|f", "Salade verte|0.5|pc|f", "Riz thaï|240|g|e"],
  ["Couper le bœuf en cubes, le mariner 20 min avec soja, sauce huître, sucre et ail. Cuire le riz.", "Sauce : jus des citrons verts, sel et beaucoup de poivre."],
  {"poele": ["Saisir le bœuf à feu très vif 3 min, en deux fois pour qu'il colore.", "Dresser sur la salade avec tomates et oignon rouge en rondelles.", "Servir avec le riz et la sauce citron-poivre pour tremper."]})
R("salade-thai-boeuf", "Salade thaï au bœuf grillé", ["poele"], 4, 25, ["bœuf", "salade", "asiatique", "protéiné"],
  ["Bœuf (rumsteck)|500|g|v", "Concombre|1|pc|f", "Tomates cerises|200|g|f", "Oignon rouge|1|pc|f", "Menthe|1|botte|f", "Coriandre|1|botte|f", "Citron vert|2|pc|f", "Sauce soja|3|cs|e", "Sucre|1|cc|e", "Piment|1|pc|f", "Nouilles de riz|150|g|e"],
  ["Réhydrater les nouilles selon le paquet. Couper concombre, tomates et oignon, effeuiller les herbes.", "Sauce : jus des citrons verts, soja, sucre et piment émincé."],
  {"poele": ["Saisir le bœuf entier 3 min par face, laisser reposer 5 min puis trancher finement.", "Mélanger nouilles, légumes, herbes et sauce, poser le bœuf tiède dessus."]})
R("boeuf-bulgogi", "Bœuf bulgogi et riz", ["poele"], 4, 30, ["bœuf", "coréen", "asiatique"],
  ["Bœuf (rumsteck)|600|g|v", "Sauce soja|4|cs|e", "Miel|1|cs|e", "Poire|0.5|pc|f", "Ail|3|gousse|f", "Gingembre|10|g|f", "Huile de sésame|1|cs|e", "Oignons nouveaux|3|pc|f", "Sésame|1|cs|e", "Riz|240|g|e"],
  ["Trancher le bœuf très finement (plus facile s'il a passé 30 min au congélateur).", "Mixer poire, ail, gingembre, soja, miel et huile de sésame, mariner le bœuf 30 min. Cuire le riz."],
  {"poele": ["Saisir le bœuf égoutté par petites quantités à feu très vif, 2 min.", "Ajouter les oignons nouveaux émincés et le reste de marinade, 1 min.", "Servir sur le riz, parsemer de sésame."]})
R("wok-boeuf-nouilles-sate", "Wok de bœuf, nouilles et poivrons au saté", ["poele"], 4, 25, ["bœuf", "wok", "nouilles", "rapide"],
  ["Bœuf (rumsteck)|500|g|v", "Nouilles chinoises|250|g|e", "Poivron rouge|1|pc|f", "Poivron vert|1|pc|f", "Oignon|1|pc|f", "Beurre de cacahuète|2|cs|e", "Sauce soja|4|cs|e", "Miel|1|cs|e", "Curry en poudre|1|cc|e"],
  ["Couper le bœuf en lamelles, émincer poivrons et oignon. Cuire les nouilles.", "Sauce saté : beurre de cacahuète, soja, miel, curry et 4 cs d'eau chaude."],
  {"poele": ["Saisir le bœuf 2 min dans un wok très chaud, réserver.", "Sauter poivrons et oignon 4 min.", "Ajouter nouilles, bœuf et sauce, mélanger 2 min sur feu vif."]})
R("pho-boeuf", "Soupe phở au bœuf", ["poele"], 4, 45, ["bœuf", "soupe", "vietnamien"],
  ["Bœuf (rumsteck)|400|g|v", "Bouillon de bœuf|2|cube|e", "Oignon|1|pc|f", "Gingembre|30|g|f", "Cannelle|1|pc|e", "Anis étoilé|2|pc|e", "Sauce soja|2|cs|e", "Nouilles de riz|200|g|e", "Pousses de soja|150|g|f", "Coriandre|1|botte|f", "Citron vert|1|pc|f"],
  ["Couper l'oignon et le gingembre en deux, les noircir 5 min dans une poêle à sec.", "Trancher le bœuf cru en lamelles très fines."],
  {"poele": ["Porter 1,5 l d'eau à ébullition avec cubes, oignon, gingembre, cannelle, anis et soja, frémir 25 min puis filtrer.", "Cuire les nouilles de riz et les répartir dans des grands bols avec les pousses de soja.", "Poser le bœuf cru dessus et verser le bouillon bouillant : il cuit instantanément.", "Ajouter coriandre et citron vert."]}, type="soupe")
R("soupe-boeuf-vermicelles", "Soupe de bœuf aux légumes et vermicelles", ["poele", "mc"], 4, 50, ["bœuf", "soupe", "hiver"],
  ["Bœuf (rumsteck)|400|g|v", "Carottes|2|pc|f", "Navets|2|pc|f", "Poireau|1|pc|f", "Pommes de terre|2|pc|f", "Bouillon de bœuf|2|cube|e", "Vermicelles|80|g|e", "Thym|1|cc|e"],
  ["Couper le bœuf en petits dés et tous les légumes en petits morceaux."],
  {"poele": ["Dorer le bœuf 3 min dans une cocotte, ajouter les légumes, les cubes, le thym et 1,5 l d'eau.", "Mijoter 30 min à couvert.", "Ajouter les vermicelles 5 min avant de servir."],
   "mc": ["Mettre bœuf, légumes, cubes, thym et 1,2 l d'eau dans le bol.", "Cuire 30 min / 100 °C / sens inverse / vitesse 1.", "Ajouter les vermicelles : 5 min / 100 °C / sens inverse / vitesse 1."]}, type="soupe")
R("brochettes-boeuf-marinees", "Brochettes de bœuf marinées et pommes de terre", ["air", "four"], 4, 40, ["bœuf", "brochettes", "grillé", "protéiné"],
  ["Bœuf (rumsteck)|600|g|v", "Poivron rouge|1|pc|f", "Oignon rouge|1|pc|f", "Huile d'olive|3|cs|e", "Ail|2|gousse|f", "Herbes de Provence|1|cc|e", "Paprika|1|cc|e", "Pommes de terre grenaille|600|g|f"],
  ["Couper bœuf, poivron et oignon en gros cubes. Mariner le bœuf 20 min avec 2 cs d'huile, ail, herbes et paprika.", "Monter les brochettes en alternant viande et légumes."],
  {"air": ["Cuire les grenailles coupées en deux avec 1 cs d'huile 12 min à 200 °C.", "Ajouter les brochettes, cuire encore 10 min à 200 °C en les retournant à mi-cuisson."],
   "four": ["Cuire les grenailles 20 min à 220 °C.", "Ajouter les brochettes sur la plaque et cuire 12 min en position grill, en les retournant une fois."]})
R("roti-boeuf-pdt-four", "Rôti de bœuf et pommes de terre au four", ["four", "air"], 6, 60, ["bœuf", "rôti", "dimanche"],
  ["Rôti de bœuf|1000|g|v", "Pommes de terre|1000|g|f", "Oignons|2|pc|f", "Ail|4|gousse|f", "Thym|1|cc|e", "Huile d'olive|2|cs|e", "Moutarde|1|cs|e"],
  ["Sortir le rôti 1 h avant. Couper pommes de terre et oignons en quartiers, les mélanger avec l'huile, l'ail en chemise et le thym.", "Badigeonner le rôti de moutarde, saler, poivrer."],
  {"four": ["Enfourner les légumes 20 min à 210 °C.", "Poser le rôti au milieu et cuire 30 min (saignant) à 40 min (à point).", "Laisser reposer 10 min sous alu avant de trancher."],
   "air": ["Cuire le rôti 35 min à 180 °C en le retournant à mi-cuisson (rôti de 1 kg maximum).", "Le laisser reposer sous alu et cuire les pommes de terre 25 min à 200 °C pendant ce temps."]})
R("steak-a-cheval-puree", "Steak à cheval et purée maison", ["poele"], 4, 35, ["bœuf", "œufs", "bistrot", "protéiné"],
  ["Steaks hachés 5 %|4|pc|v", "Œufs|4|pc|c", "Pommes de terre|1000|g|f", "Lait|200|ml|c", "Beurre|30|g|c", "Muscade|0.25|cc|e"],
  ["Éplucher les pommes de terre, les cuire 20 min à l'eau salée. Les écraser avec le lait chaud, le beurre, la muscade, sel et poivre."],
  {"poele": ["Cuire les steaks 3 min par face dans une poêle chaude, réserver au chaud.", "Cuire les œufs au plat dans la même poêle.", "Poser un œuf sur chaque steak, servir avec la purée."]})
R("tartare-boeuf-frites", "Tartare de bœuf et frites", ["air", "four"], 4, 35, ["bœuf", "bistrot", "protéiné"],
  ["Bœuf (rumsteck) très frais|600|g|v", "Jaunes d'œufs|4|pc|c", "Échalote|2|pc|f", "Câpres|2|cs|e", "Cornichons|6|pc|e", "Persil|0.5|botte|f", "Moutarde|2|cc|e", "Ketchup|1|cs|e", "Sauce Worcestershire|1|cc|e", "Pommes de terre|800|g|f", "Huile d'olive|1|cs|e"],
  ["Hacher le bœuf au couteau (ou demander au boucher un haché minute). Ciseler échalotes, câpres, cornichons et persil.", "Mélanger la viande avec moutarde, ketchup, Worcestershire et les condiments, saler, poivrer. Garder au frais.", "Couper les pommes de terre en frites, rincer et sécher."],
  {"air": ["Cuire les frites avec l'huile 22 min à 200 °C en secouant deux fois.", "Dresser le tartare en dôme avec un jaune d'œuf dessus, servir avec les frites."],
   "four": ["Cuire les frites avec l'huile 30 min à 220 °C en les retournant à mi-cuisson.", "Dresser le tartare avec un jaune d'œuf dessus et servir aussitôt."]})

# ---------- Bœuf haché : burgers, mexicain, gratins ----------
R("smash-burgers", "Smash burgers au cheddar", ["poele"], 4, 20, ["bœuf", "burger", "rapide"],
  ["Bœuf haché 15 %|500|g|v", "Pains burger|4|pc|b", "Cheddar|8|tranche|c", "Oignon|1|pc|f", "Cornichons|4|pc|e", "Moutarde|1|cs|e", "Ketchup|2|cs|e"],
  ["Former 8 boules de bœuf de 60 g sans les tasser. Émincer l'oignon très finement, trancher les cornichons."],
  {"poele": ["Chauffer une poêle en fonte à feu très vif. Poser 2 boules et les écraser aussitôt à la spatule pour faire des galettes fines.", "Saler, cuire 2 min sans toucher, retourner, poser le cheddar, 1 min.", "Toaster les pains, monter avec 2 galettes, oignon, cornichons, moutarde et ketchup."]})
R("burger-bowl-boeuf", "Burger bowl (bœuf, salade, cheddar et cornichons)", ["poele", "air"], 4, 25, ["bœuf", "bowl", "sèche", "protéiné"],
  ["Bœuf haché 5 %|500|g|v", "Salade romaine|1|pc|f", "Tomates cerises|200|g|f", "Cornichons|8|pc|e", "Oignon rouge|0.5|pc|f", "Cheddar râpé|60|g|c", "Pommes de terre|600|g|f", "Fromage blanc|100|g|c", "Ketchup|1|cs|e", "Moutarde|1|cc|e"],
  ["Couper les pommes de terre en cubes. Sauce burger légère : fromage blanc, ketchup, moutarde et 1 cornichon haché.", "Couper salade, tomates, oignon et cornichons."],
  {"poele": ["Cuire les pommes de terre 15 min à la poêle couverte avec un filet d'huile, puis 5 min à découvert.", "Cuire le bœuf 6 min en émiettant, saler, poivrer.", "Dresser : salade, pommes de terre, bœuf, crudités, cheddar et sauce."],
   "air": ["Cuire les cubes de pommes de terre huilés 18 min à 200 °C.", "Cuire le bœuf à la poêle 6 min.", "Dresser les bols avec la sauce burger."]})
R("enchiladas-boeuf", "Enchiladas au bœuf", ["four", "air"], 4, 45, ["bœuf", "mexicain", "gratin"],
  ["Bœuf haché 5 %|500|g|v", "Haricots rouges en boîte|250|g|e", "Oignon|1|pc|f", "Épices fajitas|1|sachet|e", "Coulis de tomate|400|ml|e", "Tortillas|8|pc|b", "Cheddar râpé|120|g|c", "Yaourt grec|150|g|c"],
  ["Faire revenir l'oignon et le bœuf 6 min avec les épices, ajouter les haricots et 100 ml de coulis."],
  {"four": ["Garnir et rouler les tortillas, les serrer dans un plat.", "Napper du reste de coulis, couvrir de cheddar.", "Cuire 20 min à 200 °C. Servir avec le yaourt."],
   "air": ["Garnir 4 tortillas, les rouler et les poser dans un plat qui rentre dans le panier (en deux fois).", "Napper de coulis et de cheddar, cuire 10 min à 180 °C."]})
R("burritos-boeuf-riz", "Burritos bœuf, riz et haricots", ["poele"], 4, 35, ["bœuf", "mexicain", "wrap"],
  ["Bœuf haché 5 %|500|g|v", "Riz|160|g|e", "Haricots rouges en boîte|250|g|e", "Maïs en boîte|150|g|e", "Épices chili|2|cc|e", "Tortillas|4|pc|b", "Cheddar râpé|80|g|c", "Salade verte|0.5|pc|f", "Citron vert|1|pc|f"],
  ["Cuire le riz, l'arroser du jus de citron vert. Rincer haricots et maïs."],
  {"poele": ["Cuire le bœuf 6 min avec les épices, ajouter haricots et maïs 3 min.", "Garnir chaque tortilla de riz, bœuf, cheddar et salade, replier les côtés et rouler serré.", "Dorer les burritos 1 min par face dans une poêle chaude, côté fermeture d'abord."]})
R("nachos-gratines-boeuf", "Nachos gratinés au bœuf", ["four", "air"], 4, 25, ["bœuf", "mexicain", "apéro", "fromage"],
  ["Chips de maïs nature|200|g|e", "Bœuf haché 5 %|400|g|v", "Épices chili|2|cc|e", "Haricots rouges en boîte|200|g|e", "Cheddar râpé|150|g|c", "Tomate|2|pc|f", "Avocat|1|pc|f", "Yaourt grec|100|g|c", "Citron vert|1|pc|f"],
  ["Cuire le bœuf avec les épices 6 min, ajouter les haricots.", "Couper tomates et avocat en dés, arroser de citron vert."],
  {"four": ["Étaler les chips dans un grand plat, couvrir de bœuf et de cheddar.", "Gratiner 8 min à 200 °C.", "Ajouter tomates, avocat et yaourt au moment de servir."],
   "air": ["Disposer chips, bœuf et cheddar en couches dans un plat qui rentre dans le panier.", "Cuire 5 min à 180 °C. Ajouter les crudités et le yaourt."]})
R("boulettes-suedoises", "Boulettes de bœuf suédoises sauce crème", ["poele", "air"], 4, 35, ["bœuf", "boulettes", "crème"],
  ["Bœuf haché 5 %|500|g|v", "Oignon|1|pc|f", "Chapelure|40|g|e", "Œuf|1|pc|c", "Muscade|0.25|cc|e", "Bouillon de bœuf|1|cube|e", "Crème fraîche légère|150|ml|c", "Sauce soja|1|cs|e", "Pommes de terre|800|g|f"],
  ["Mélanger bœuf, oignon râpé, chapelure, œuf, muscade, sel et poivre. Former 24 boulettes.", "Cuire les pommes de terre à l'eau 20 min."],
  {"poele": ["Dorer les boulettes 8 min en les roulant, réserver.", "Verser le cube délayé dans 200 ml d'eau, la crème et le soja, laisser épaissir 3 min.", "Remettre les boulettes 3 min. Servir avec les pommes de terre."],
   "air": ["Cuire les boulettes 10 min à 190 °C en secouant à mi-cuisson.", "Préparer la sauce à la poêle (bouillon, crème, soja), y rouler les boulettes."]})
R("parmentier-patate-douce", "Parmentier de patate douce au bœuf", ["four"], 6, 60, ["bœuf", "gratin", "patate douce"],
  ["Bœuf haché 5 %|600|g|v", "Patate douce|1000|g|f", "Oignon|1|pc|f", "Carottes|2|pc|f", "Concentré de tomate|1|cs|e", "Lait|100|ml|c", "Beurre|20|g|c", "Emmental râpé|60|g|c", "Thym|1|cc|e"],
  ["Cuire les patates douces en morceaux 15 min à l'eau, les écraser avec lait, beurre, sel et poivre.", "Râper les carottes, hacher l'oignon."],
  {"four": ["Faire revenir l'oignon, les carottes et le bœuf 8 min avec le concentré et le thym.", "Étaler la viande dans un plat, couvrir de purée, parsemer d'emmental.", "Gratiner 25 min à 200 °C."]})
R("cannellonis-boeuf-epinards", "Cannellonis au bœuf et aux épinards", ["four"], 6, 60, ["bœuf", "pâtes", "gratin", "italien"],
  ["Pâtes à cannelloni|18|pc|e", "Bœuf haché 5 %|500|g|v", "Pousses d'épinard|200|g|f", "Ricotta|250|g|c", "Coulis de tomate|500|ml|e", "Ail|1|gousse|f", "Mozzarella|125|g|c", "Parmesan râpé|30|g|c"],
  ["Cuire le bœuf avec l'ail 6 min, ajouter les épinards jusqu'à ce qu'ils tombent, laisser tiédir et mélanger avec la ricotta."],
  {"four": ["Verser la moitié du coulis dans un plat.", "Farcir les cannellonis crus à la petite cuillère et les ranger dans le plat.", "Couvrir du reste de coulis (allongé de 100 ml d'eau), de mozzarella et parmesan.", "Cuire 35 min à 190 °C."]})
R("gratin-pdt-boeuf-reblochon", "Gratin de pommes de terre au bœuf haché et reblochon", ["four"], 6, 60, ["bœuf", "gratin", "fromage", "hiver"],
  ["Pommes de terre|1200|g|f", "Bœuf haché 5 %|500|g|v", "Oignons|2|pc|f", "Reblochon|0.5|pc|c", "Crème fraîche légère|200|ml|c", "Ail|1|gousse|f"],
  ["Cuire les pommes de terre en rondelles 10 min à l'eau. Émincer les oignons."],
  {"four": ["Dorer oignons et bœuf 8 min, saler, poivrer.", "Frotter un plat à l'ail, alterner pommes de terre et bœuf, verser la crème.", "Poser le reblochon coupé en deux dans l'épaisseur, croûte vers le haut.", "Cuire 30 min à 200 °C."]})

# ---------- Veau ----------
R("osso-buco", "Osso buco à la milanaise", ["poele", "mc"], 4, 120, ["veau", "mijoté", "italien"],
  ["Jarret de veau en tranches|1200|g|v", "Farine|2|cs|e", "Oignon|1|pc|f", "Carottes|2|pc|f", "Céleri branche|1|pc|f", "Vin blanc|200|ml|e", "Tomates concassées|400|g|e", "Citron|1|pc|f", "Persil|0.5|botte|f", "Riz|240|g|e"],
  ["Fariner les tranches de jarret. Hacher oignon, carottes et céleri."],
  {"poele": ["Dorer le veau 3 min par face dans une cocotte huilée, réserver.", "Faire suer les légumes 5 min, déglacer au vin, ajouter les tomates.", "Remettre le veau, couvrir et mijoter 1 h 30 à feu doux.", "Parsemer de persil et zeste de citron (gremolata). Servir avec le riz."],
   "mc": ["Hacher les légumes 5 s / vitesse 5, rissoler 3 min / 120 °C avec un filet d'huile.", "Ajouter vin, tomates et le veau (dorer avant à la poêle) : 75 min / 98 °C / sens inverse / vitesse 1.", "Finir avec persil et zeste de citron."]})
R("piccata-veau-citron", "Piccata de veau au citron", ["poele"], 4, 20, ["veau", "italien", "rapide", "protéiné"],
  ["Escalopes de veau|4|pc|v", "Farine|2|cs|e", "Citron|1|pc|f", "Câpres|1|cs|e", "Bouillon de volaille|0.5|cube|e", "Beurre|20|g|c", "Persil|0.5|botte|f", "Pâtes (tagliatelles)|280|g|e"],
  ["Couper les escalopes en deux, les aplatir et les fariner légèrement. Cuire les pâtes."],
  {"poele": ["Dorer le veau au beurre 1 min 30 par face, réserver.", "Verser le jus du citron, les câpres et le demi-cube dissous dans 100 ml d'eau, laisser réduire 2 min.", "Remettre le veau 1 min, parsemer de persil. Servir avec les pâtes."]})
R("paupiettes-veau-tomate", "Paupiettes de veau à la tomate et champignons", ["poele", "mc"], 4, 60, ["veau", "mijoté"],
  ["Paupiettes de veau|4|pc|v", "Champignons de Paris|250|g|f", "Oignon|1|pc|f", "Tomates concassées|400|g|e", "Vin blanc|100|ml|e", "Herbes de Provence|1|cc|e", "Riz|240|g|e"],
  ["Émincer oignon et champignons. Cuire le riz."],
  {"poele": ["Dorer les paupiettes sur toutes les faces dans une cocotte huilée, 8 min.", "Ajouter oignon et champignons 5 min, déglacer au vin.", "Ajouter tomates et herbes, couvrir et mijoter 40 min en retournant à mi-cuisson."],
   "mc": ["Rissoler l'oignon 3 min / 120 °C avec un filet d'huile.", "Ajouter champignons, vin, tomates, herbes et les paupiettes dorées à la poêle.", "Cuire 35 min / 100 °C / sens inverse / vitesse 1."]})
R("roti-veau-carottes", "Rôti de veau aux carottes", ["four", "poele"], 6, 90, ["veau", "rôti", "dimanche"],
  ["Rôti de veau|1000|g|v", "Carottes|800|g|f", "Oignons|2|pc|f", "Vin blanc|150|ml|e", "Bouillon de volaille|1|cube|e", "Thym|1|cc|e", "Beurre|20|g|c"],
  ["Couper les carottes en rondelles, les oignons en quartiers."],
  {"four": ["Dorer le rôti sur toutes les faces au beurre dans une cocotte allant au four.", "Ajouter carottes, oignons, vin, cube dissous dans 200 ml d'eau et thym.", "Couvrir et cuire 1 h à 180 °C en arrosant deux fois."],
   "poele": ["Dorer le rôti au beurre dans une cocotte, ajouter les légumes, le vin, le bouillon et le thym.", "Couvrir et cuire 1 h 15 à feu doux en retournant le rôti de temps en temps."]})
R("emince-veau-zurichoise", "Émincé de veau à la zurichoise", ["poele"], 4, 30, ["veau", "suisse", "crème", "champignons"],
  ["Veau (noix ou escalopes)|600|g|v", "Champignons de Paris|300|g|f", "Échalote|2|pc|f", "Vin blanc|100|ml|e", "Crème fraîche légère|200|ml|c", "Farine|1|cs|e", "Beurre|15|g|c", "Pommes de terre|800|g|f"],
  ["Couper le veau en fines lanières et le fariner. Émincer échalotes et champignons.", "Râper les pommes de terre cuites la veille et les dorer en galette à la poêle (rösti) ou simplement les cuire à l'eau."],
  {"poele": ["Saisir le veau au beurre 2 min à feu vif, réserver.", "Faire revenir échalotes et champignons 6 min, déglacer au vin.", "Ajouter la crème, laisser épaissir 2 min, remettre le veau 1 min. Servir avec les pommes de terre."]})

# ---------- Agneau ----------
R("navarin-agneau", "Navarin d'agneau aux légumes", ["poele", "mc"], 6, 120, ["agneau", "mijoté", "printemps"],
  ["Épaule d'agneau désossée|1200|g|v", "Navets|4|pc|f", "Carottes|4|pc|f", "Petits pois surgelés|200|g|s", "Oignon|1|pc|f", "Ail|2|gousse|f", "Concentré de tomate|1|cs|e", "Farine|1|cs|e", "Bouillon de bœuf|1|cube|e", "Bouquet garni|1|pc|e"],
  ["Couper l'agneau en cubes en retirant le gras visible. Couper navets et carottes en morceaux."],
  {"poele": ["Dorer l'agneau en cocotte, ajouter oignon et ail, saupoudrer de farine.", "Ajouter concentré, cube, bouquet garni et 600 ml d'eau, mijoter 1 h.", "Ajouter carottes et navets 30 min, puis les petits pois 10 min."],
   "mc": ["Rissoler oignon et ail 3 min / 120 °C avec un filet d'huile.", "Ajouter agneau, farine, concentré, cube, bouquet garni et 400 ml d'eau : 50 min / 98 °C / sens inverse / vitesse 1.", "Ajouter carottes et navets : 25 min / 100 °C / sens inverse / vitesse 1 ; petits pois les 8 dernières minutes."]})
R("gigot-agneau-flageolets", "Gigot d'agneau rôti à l'ail et flageolets", ["four"], 6, 90, ["agneau", "rôti", "dimanche"],
  ["Gigot d'agneau|1500|g|v", "Ail|6|gousse|f", "Romarin|1|cc|e", "Huile d'olive|2|cs|e", "Flageolets en boîte|800|g|e", "Oignon|1|pc|f", "Beurre|15|g|c"],
  ["Sortir le gigot 1 h avant. Le piquer de 4 gousses d'ail en lamelles, l'huiler, saler, poivrer, parsemer de romarin."],
  {"four": ["Cuire 15 min à 240 °C, puis baisser à 180 °C et compter 40 à 50 min (rosé).", "Pendant ce temps, faire fondre l'oignon émincé au beurre, ajouter les flageolets égouttés et 2 gousses d'ail, réchauffer 10 min.", "Laisser reposer le gigot 15 min sous alu, déglacer le plat avec un peu d'eau pour le jus."]})
R("tajine-agneau-pruneaux", "Tajine d'agneau aux pruneaux", ["poele", "mc"], 6, 120, ["agneau", "tajine", "marocain", "mijoté"],
  ["Épaule d'agneau désossée|1200|g|v", "Pruneaux|200|g|e", "Oignons|2|pc|f", "Ras el hanout|2|cc|e", "Cannelle|1|cc|e", "Gingembre|1|cc|e", "Miel|1|cs|e", "Amandes|40|g|e", "Semoule|300|g|e"],
  ["Couper l'agneau en morceaux, émincer les oignons."],
  {"poele": ["Dorer l'agneau en cocotte, ajouter les oignons et les épices 3 min.", "Couvrir d'eau à hauteur (environ 500 ml), mijoter 1 h 15 à couvert.", "Ajouter pruneaux et miel, cuire encore 20 min à découvert. Parsemer d'amandes grillées.", "Servir avec la semoule gonflée à l'eau bouillante salée."],
   "mc": ["Rissoler les oignons 3 min / 120 °C avec un filet d'huile.", "Ajouter agneau, épices et 400 ml d'eau : 60 min / 98 °C / sens inverse / vitesse 1.", "Ajouter pruneaux et miel : 15 min / 100 °C / sens inverse / vitesse 1. Amandes au moment de servir."]})
R("curry-agneau-rogan-josh", "Curry d'agneau (façon rogan josh)", ["poele"], 4, 100, ["agneau", "curry", "indien"],
  ["Épaule d'agneau désossée|800|g|v", "Oignons|2|pc|f", "Ail|3|gousse|f", "Gingembre|20|g|f", "Garam masala|2|cc|e", "Paprika|2|cc|e", "Cumin|1|cc|e", "Tomates concassées|400|g|e", "Yaourt grec|150|g|c", "Riz basmati|280|g|e"],
  ["Couper l'agneau en cubes, hacher oignons, ail et gingembre."],
  {"poele": ["Dorer l'agneau en cocotte, réserver ; faire fondre oignons, ail et gingembre 8 min.", "Ajouter les épices 1 min puis les tomates et l'agneau.", "Couvrir et mijoter 1 h 15 à feu doux, en ajoutant un peu d'eau si besoin.", "Hors du feu, incorporer le yaourt. Servir avec le riz."]})
R("cotelettes-agneau-semoule", "Côtelettes d'agneau grillées et semoule aux herbes", ["poele", "air"], 4, 25, ["agneau", "grillé", "rapide"],
  ["Côtelettes d'agneau|8|pc|v", "Huile d'olive|2|cs|e", "Thym|1|cc|e", "Ail|1|gousse|f", "Semoule|240|g|e", "Menthe|0.5|botte|f", "Persil|0.5|botte|f", "Citron|1|pc|f", "Tomates cerises|200|g|f"],
  ["Mariner les côtelettes avec 1 cs d'huile, thym et ail.", "Gonfler la semoule avec autant d'eau bouillante salée, l'égrainer avec 1 cs d'huile, le jus du citron, les herbes ciselées et les tomates coupées."],
  {"poele": ["Saisir les côtelettes 2 à 3 min par face dans une poêle très chaude.", "Servir avec la semoule aux herbes."],
   "air": ["Cuire les côtelettes 8 min à 200 °C en les retournant à mi-cuisson.", "Servir avec la semoule aux herbes."]})
R("boulettes-agneau-menthe-boulgour", "Boulettes d'agneau à la menthe et boulgour", ["poele", "air"], 4, 35, ["agneau", "boulettes", "oriental"],
  ["Agneau haché|500|g|v", "Oignon|1|pc|f", "Menthe|1|botte|f", "Cumin|1|cc|e", "Boulgour|240|g|e", "Yaourt grec|200|g|c", "Concombre|1|pc|f", "Citron|1|pc|f"],
  ["Mélanger l'agneau, l'oignon râpé, la moitié de la menthe, le cumin, sel et poivre ; former 20 boulettes.", "Cuire le boulgour 12 min à l'eau salée.", "Sauce : yaourt, concombre râpé et pressé, reste de menthe, jus de citron."],
  {"poele": ["Dorer les boulettes 10 min dans une poêle à peine huilée en les roulant.", "Servir sur le boulgour avec la sauce au yaourt."],
   "air": ["Cuire les boulettes 10 min à 200 °C en secouant à mi-cuisson.", "Servir sur le boulgour avec la sauce au yaourt."]})
R("couscous-agneau-merguez", "Couscous agneau et merguez", ["poele", "mc"], 6, 120, ["agneau", "merguez", "couscous", "oriental"],
  ["Épaule d'agneau désossée|800|g|v", "Merguez|6|pc|v", "Carottes|3|pc|f", "Navets|3|pc|f", "Pois chiches en boîte|400|g|e", "Oignon|1|pc|f", "Concentré de tomate|2|cs|e", "Ras el hanout|2|cs|e", "Bouillon de bœuf|1|cube|e", "Semoule|400|g|e"],
  ["Couper l'agneau en morceaux, carottes et navets en tronçons."],
  {"poele": ["Dorer l'agneau en cocotte avec l'oignon, ajouter concentré et ras el hanout.", "Couvrir de 1,2 l d'eau avec le cube, mijoter 1 h.", "Ajouter carottes et navets 30 min, puis les pois chiches 10 min.", "Griller les merguez à la poêle, préparer la semoule à l'eau bouillante. Servir le tout avec le bouillon à part."],
   "mc": ["Rissoler l'oignon 3 min / 120 °C avec un filet d'huile.", "Ajouter agneau, concentré, ras el hanout, cube et 900 ml d'eau : 50 min / 98 °C / sens inverse / vitesse 1.", "Ajouter carottes, navets et pois chiches : 25 min / 100 °C / sens inverse / vitesse 1. Griller les merguez à la poêle à part."]})
R("hachis-agneau-shepherd", "Shepherd's pie (hachis d'agneau)", ["four"], 6, 70, ["agneau", "gratin", "anglais"],
  ["Agneau haché|600|g|v", "Oignon|1|pc|f", "Carottes|2|pc|f", "Petits pois surgelés|150|g|s", "Concentré de tomate|1|cs|e", "Sauce Worcestershire|1|cs|e", "Bouillon de bœuf|1|cube|e", "Pommes de terre|1000|g|f", "Lait|150|ml|c", "Beurre|20|g|c", "Cheddar râpé|60|g|c"],
  ["Cuire les pommes de terre 20 min à l'eau, les écraser avec lait et beurre.", "Couper oignon et carottes en petits dés."],
  {"four": ["Dorer l'agneau avec oignon et carottes 8 min.", "Ajouter concentré, Worcestershire, cube et 150 ml d'eau, mijoter 10 min puis les petits pois.", "Verser dans un plat, couvrir de purée, rayer à la fourchette et parsemer de cheddar.", "Gratiner 25 min à 200 °C."]})
R("pitas-agneau-gyros", "Pitas d'agneau façon gyros", ["poele", "air"], 4, 35, ["agneau", "sandwich", "grec"],
  ["Gigot d'agneau désossé|500|g|v", "Origan|1|cc|e", "Paprika|1|cc|e", "Ail|2|gousse|f", "Citron|1|pc|f", "Huile d'olive|1|cs|e", "Pains pita|4|pc|b", "Yaourt grec|200|g|c", "Concombre|0.5|pc|f", "Tomate|2|pc|f", "Oignon rouge|1|pc|f"],
  ["Couper l'agneau en fines lanières, mariner 20 min avec origan, paprika, 1 gousse d'ail, le jus de citron et l'huile.", "Tzatziki : yaourt, concombre râpé et pressé, l'autre gousse d'ail, sel."],
  {"poele": ["Saisir l'agneau à feu vif 5 min en deux fois.", "Réchauffer les pitas, garnir d'agneau, tomates, oignon et tzatziki."],
   "air": ["Cuire l'agneau 8 min à 200 °C en remuant à mi-cuisson.", "Réchauffer les pitas 1 min, garnir et servir."]})

if __name__ == "__main__":
    f = pathlib.Path(__file__).parent.parent / "data" / "recettes.json"
    base = json.loads(f.read_text())
    ids = {r["id"] for r in base}
    nouv = [r for r in L if r["id"] not in ids]
    base.extend(nouv)
    f.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(nouv)} recettes ajoutées, total {len(base)}")
