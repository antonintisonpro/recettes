"""Lot de 40 recettes salées (10 décembre 2026, a) : poulet, dinde, œufs, quiches et cakes.
Usage : python3 scripts/lot_2026_12_10_a.py  puis  python3 scripts/nutrition.py"""
import json, pathlib

def I(s):
    nom, q, u, r = s.split("|")
    return [nom, float(q) if "." in q else int(q), u, r]

L = []
def R(id, t, modes, p, tps, tags, ing, prep, c, type="plat"):
    L.append({"id": id, "t": t, "cat": "sale", "type": type, "modes": modes, "p": p, "tps": tps, "img": t,
              "tags": tags, "ing": [I(x) for x in ing], "prep": prep, "c": c})

# ---------- Poulet mijoté, bistrot ----------
R("poulet-fricassee-poireaux", "Fricassée de poulet aux poireaux", ["poele", "mc"], 4, 40, ["poulet", "bistrot", "crème", "mijoté"],
  ["Blanc de poulet|600|g|v", "Poireaux|3|pc|f", "Échalote|1|pc|f", "Vin blanc|100|ml|e", "Bouillon de volaille|1|cube|e", "Crème fraîche légère|150|ml|c", "Beurre|10|g|c", "Riz|240|g|e"],
  ["Couper le poulet en gros dés. Laver les poireaux et les émincer en rondelles, ciseler l'échalote. Lancer la cuisson du riz."],
  {"poele": ["Dorer le poulet au beurre 5 min dans une sauteuse, réserver.", "Faire fondre échalote et poireaux 8 min à feu moyen en remuant.", "Déglacer au vin blanc, ajouter le cube émietté et 100 ml d'eau, remettre le poulet et couvrir 12 min.", "Ajouter la crème, laisser réduire 3 min, poivrer. Servir avec le riz."],
   "mc": ["Mixer l'échalote 5 s / vitesse 5, ajouter le beurre : 2 min / 120 °C / vitesse 1.", "Ajouter poireaux, vin blanc, cube et 100 ml d'eau : 8 min / 100 °C / sens inverse / vitesse 1.", "Ajouter le poulet : 15 min / 100 °C / sens inverse / vitesse 1.", "Ajouter la crème : 3 min / 90 °C / sens inverse / vitesse 1."]})
R("coq-au-vin-poulet", "Coq au vin (version poulet)", ["poele", "mc"], 4, 90, ["poulet", "bistrot", "vin rouge", "mijoté"],
  ["Cuisses de poulet|4|pc|v", "Lardons|100|g|v", "Champignons de Paris|250|g|f", "Oignon|1|pc|f", "Carottes|2|pc|f", "Ail|2|gousse|f", "Vin rouge|500|ml|e", "Farine|1|cs|e", "Bouquet garni|1|pc|f", "Pommes de terre|700|g|f"],
  ["Couper les cuisses en deux à l'articulation. Émincer l'oignon, couper les carottes en rondelles, les champignons en quartiers."],
  {"poele": ["Dorer les lardons dans une cocotte, réserver. Dorer les morceaux de poulet 8 min dans la graisse rendue.", "Ajouter oignon, carottes et ail 3 min, saupoudrer de farine et mélanger 1 min.", "Verser le vin, ajouter le bouquet garni et les lardons, couvrir et mijoter 50 min.", "Ajouter les champignons 15 min avant la fin. Cuire les pommes de terre à l'eau et servir avec la sauce."],
   "mc": ["Rissoler oignon, ail et lardons 4 min / 120 °C / vitesse 1.", "Ajouter le poulet désossé en morceaux, carottes, vin, farine et bouquet garni : 40 min / 100 °C / sens inverse / vitesse 1.", "Ajouter les champignons et poser les pommes de terre en dés dans le Varoma : 20 min / Varoma / sens inverse / vitesse 1."]})
R("poulet-marengo", "Poulet Marengo", ["poele", "mc"], 4, 50, ["poulet", "bistrot", "tomate", "mijoté"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Tomates concassées|400|g|e", "Champignons de Paris|200|g|f", "Vin blanc|100|ml|e", "Huile d'olive|1|cs|e", "Persil|0.5|botte|f", "Pâtes (tagliatelles)|280|g|e"],
  ["Couper le poulet en morceaux, émincer l'oignon et les champignons, hacher l'ail."],
  {"poele": ["Dorer le poulet dans l'huile 6 min, ajouter l'oignon et l'ail 3 min.", "Déglacer au vin blanc, ajouter les tomates, saler et poivrer.", "Couvrir et mijoter 25 min, ajouter les champignons et cuire 10 min de plus.", "Cuire les pâtes, servir avec la sauce et le persil."],
   "mc": ["Mixer oignon et ail 5 s / vitesse 5, ajouter l'huile : 3 min / 120 °C / vitesse 1.", "Ajouter poulet, vin, tomates et champignons : 30 min / 100 °C / sens inverse / vitesse 1.", "Parsemer de persil, servir avec les pâtes."]})
R("poulet-au-vinaigre", "Poulet au vinaigre à la lyonnaise", ["poele"], 4, 55, ["poulet", "bistrot", "lyonnais"],
  ["Cuisses de poulet|4|pc|v", "Échalote|3|pc|f", "Ail|3|gousse|f", "Vinaigre de vin|100|ml|e", "Vin blanc|100|ml|e", "Concentré de tomate|1|cs|e", "Crème fraîche légère|100|ml|c", "Beurre|15|g|c", "Pommes de terre|700|g|f"],
  ["Ciseler les échalotes, écraser l'ail. Éplucher les pommes de terre et les cuire 20 min à l'eau salée."],
  {"poele": ["Dorer les cuisses au beurre dans une cocotte 10 min sur toutes les faces.", "Ajouter échalotes et ail 3 min, verser le vinaigre et laisser réduire de moitié.", "Ajouter vin blanc et concentré, couvrir et cuire 30 min à feu doux.", "Sortir le poulet, ajouter la crème à la sauce et faire bouillir 2 min. Napper et servir avec les pommes de terre."]})
R("poulet-cacciatore", "Poulet cacciatore (tomate, poivrons et olives)", ["poele", "four"], 4, 50, ["poulet", "italien", "tomate", "mijoté"],
  ["Cuisses de poulet|4|pc|v", "Poivron rouge|1|pc|f", "Poivron jaune|1|pc|f", "Oignon|1|pc|f", "Ail|2|gousse|f", "Tomates concassées|400|g|e", "Olives noires|50|g|e", "Romarin|1|cc|e", "Huile d'olive|1|cs|e", "Polenta|200|g|e"],
  ["Émincer poivrons et oignon, hacher l'ail. Saler et poivrer les cuisses."],
  {"poele": ["Dorer les cuisses côté peau 8 min dans une sauteuse huilée, retourner 2 min, réserver.", "Faire revenir oignon, poivrons et ail 6 min.", "Ajouter tomates, olives et romarin, remettre le poulet, couvrir et mijoter 30 min.", "Préparer la polenta selon le paquet et servir avec le poulet."],
   "four": ["Dorer les cuisses 8 min à la poêle.", "Mettre légumes, tomates, olives et romarin dans un plat, poser les cuisses dessus.", "Cuire 40 min à 190 °C. Servir avec la polenta."]})
R("poulet-paprikash", "Poulet paprikash", ["poele", "mc"], 4, 45, ["poulet", "hongrois", "paprika", "mijoté"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Oignon|2|pc|f", "Poivron rouge|1|pc|f", "Paprika|2|cs|e", "Concentré de tomate|1|cs|e", "Bouillon de volaille|1|cube|e", "Crème fraîche légère|150|ml|c", "Pâtes (tagliatelles)|280|g|e"],
  ["Couper le poulet en morceaux, émincer oignons et poivron."],
  {"poele": ["Faire fondre les oignons 6 min dans une cocotte huilée, ajouter le poulet 5 min.", "Hors du feu, ajouter le paprika et le concentré, mélanger.", "Ajouter poivron, cube et 250 ml d'eau, couvrir et mijoter 25 min.", "Incorporer la crème, chauffer sans bouillir. Servir avec les tagliatelles."],
   "mc": ["Mixer les oignons 5 s / vitesse 5, rissoler avec un filet d'huile 4 min / 120 °C / vitesse 1.", "Ajouter poulet, poivron, paprika, concentré, cube et 200 ml d'eau : 25 min / 100 °C / sens inverse / vitesse 1.", "Ajouter la crème : 2 min / 90 °C / sens inverse / vitesse 1."]})

# ---------- Poulet du monde ----------
R("assiette-shawarma-poulet", "Assiette de poulet shawarma, houmous et taboulé", ["poele", "air"], 4, 40, ["poulet", "libanais", "protéiné"],
  ["Hauts de cuisse de poulet désossés|600|g|v", "Cumin|1|cc|e", "Paprika|1|cc|e", "Curcuma|0.5|cc|e", "Ail|2|gousse|f", "Citron|2|pc|f", "Huile d'olive|2|cs|e", "Houmous|200|g|c", "Semoule|200|g|e", "Tomate|2|pc|f", "Concombre|1|pc|f", "Persil|1|botte|f", "Menthe|0.5|botte|f"],
  ["Couper le poulet en lanières, mariner 20 min avec épices, ail écrasé, jus d'un citron et 1 cs d'huile.", "Taboulé : verser 200 ml d'eau bouillante salée sur la semoule, couvrir 5 min, égrener. Ajouter tomate et concombre en dés, persil et menthe hachés, le jus du second citron et 1 cs d'huile."],
  {"poele": ["Saisir le poulet à feu vif 8 min jusqu'à ce qu'il soit bien doré.", "Servir avec le taboulé et le houmous."],
   "air": ["Cuire le poulet 12 min à 200 °C en secouant à mi-cuisson.", "Servir avec le taboulé et le houmous."]})
R("poulet-jerk", "Poulet jerk et riz aux haricots rouges", ["four", "air"], 4, 50, ["poulet", "antillais", "épicé"],
  ["Cuisses de poulet|4|pc|v", "Oignon nouveau|3|pc|f", "Ail|2|gousse|f", "Piment|1|pc|f", "Thym|1|cc|e", "Cannelle|0.5|cc|e", "Sauce soja|2|cs|e", "Citron vert|1|pc|f", "Sucre roux|1|cs|e", "Riz|240|g|e", "Haricots rouges en boîte|400|g|e", "Lait de coco|100|ml|e"],
  ["Mixer oignons nouveaux, ail, piment, thym, cannelle, soja, jus de citron vert et sucre. Entailler les cuisses et les enrober de marinade (30 min ou la veille).", "Cuire le riz avec les haricots rincés, le lait de coco et 400 ml d'eau salée, 15 min à couvert."],
  {"four": ["Cuire les cuisses 40 min à 200 °C sur une plaque, en les retournant une fois.", "Servir avec le riz aux haricots."],
   "air": ["Cuire les cuisses 25 min à 190 °C en les retournant à mi-cuisson.", "Servir avec le riz aux haricots."]})
R("poulet-katsu-curry", "Poulet katsu curry", ["air", "poele"], 4, 45, ["poulet", "japonais", "curry", "croustillant"],
  ["Blanc de poulet|4|pc|v", "Farine|40|g|e", "Œufs|2|pc|c", "Chapelure panko|80|g|e", "Oignon|1|pc|f", "Carottes|2|pc|f", "Curry en poudre|2|cs|e", "Bouillon de volaille|1|cube|e", "Sauce soja|1|cs|e", "Miel|1|cs|e", "Riz rond|280|g|e"],
  ["Aplatir les blancs, les passer dans la farine, l'œuf battu puis le panko. Cuire le riz.", "Sauce : faire revenir oignon et carottes en dés 5 min, ajouter le curry et 1 cs de farine, puis 500 ml d'eau, le cube, le soja et le miel. Cuire 15 min et mixer."],
  {"air": ["Vaporiser un peu d'huile sur les blancs panés, cuire 14 min à 200 °C en retournant à mi-cuisson.", "Trancher le poulet, servir sur le riz nappé de sauce curry."],
   "poele": ["Dorer les blancs panés 5 min par face dans 3 cs d'huile à feu moyen.", "Égoutter, trancher et servir sur le riz avec la sauce."]})
R("poulet-kung-pao", "Poulet kung pao (cacahuètes et poivrons)", ["poele"], 4, 25, ["poulet", "chinois", "wok", "rapide"],
  ["Blanc de poulet|600|g|v", "Maïzena|1|cs|e", "Poivron rouge|1|pc|f", "Oignon nouveau|3|pc|f", "Ail|2|gousse|f", "Gingembre|10|g|f", "Cacahuètes|50|g|e", "Sauce soja|3|cs|e", "Vinaigre de riz|1|cs|e", "Sucre|1|cc|e", "Piment|1|pc|f", "Riz basmati|280|g|e"],
  ["Couper le poulet en dés et l'enrober de maïzena et 1 cs de soja. Couper le poivron en carrés, émincer oignons, ail, gingembre et piment. Cuire le riz.", "Sauce : mélanger 2 cs de soja, vinaigre, sucre et 3 cs d'eau."],
  {"poele": ["Saisir le poulet 5 min dans un wok huilé très chaud, réserver.", "Sauter poivron, ail, gingembre et piment 2 min.", "Remettre le poulet, verser la sauce, ajouter cacahuètes et oignons nouveaux, sauter 1 min. Servir avec le riz."]})
R("poulet-caramel-vietnamien", "Poulet au caramel à la vietnamienne", ["poele"], 4, 40, ["poulet", "vietnamien", "caramel"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Sucre|3|cs|e", "Sauce nuoc-mâm|2|cs|e", "Sauce soja|1|cs|e", "Échalote|2|pc|f", "Ail|2|gousse|f", "Gingembre|15|g|f", "Oignon nouveau|2|pc|f", "Riz thaï|280|g|e"],
  ["Couper le poulet en morceaux. Émincer échalotes, ail et gingembre. Cuire le riz."],
  {"poele": ["Faire un caramel blond avec le sucre et 2 cs d'eau dans une sauteuse, puis ajouter 100 ml d'eau chaude hors du feu (attention aux projections).", "Ajouter échalotes, ail, gingembre et poulet, mélanger.", "Verser nuoc-mâm et soja, cuire 20 min à feu moyen en remuant, jusqu'à ce que la sauce soit sirupeuse.", "Parsemer d'oignon nouveau, servir avec le riz."]})
R("curry-vert-poulet", "Curry vert thaï au poulet", ["poele", "mc"], 4, 30, ["poulet", "thaï", "curry", "coco"],
  ["Blanc de poulet|600|g|v", "Pâte de curry vert|2|cs|e", "Lait de coco|400|ml|e", "Courgette|1|pc|f", "Haricots verts|150|g|f", "Sauce nuoc-mâm|1|cs|e", "Sucre roux|1|cc|e", "Basilic thaï|0.5|botte|f", "Riz thaï|280|g|e"],
  ["Émincer le poulet, couper la courgette en demi-rondelles et les haricots en tronçons. Cuire le riz."],
  {"poele": ["Faire chauffer la pâte de curry 1 min dans une sauteuse avec 100 ml de lait de coco.", "Ajouter le poulet 4 min, puis le reste du lait de coco, les légumes, le nuoc-mâm et le sucre.", "Laisser frémir 12 min. Ajouter le basilic, servir avec le riz."],
   "mc": ["Chauffer pâte de curry et 100 ml de lait de coco 2 min / 100 °C / vitesse 1.", "Ajouter poulet, reste du lait de coco, légumes, nuoc-mâm et sucre : 15 min / 98 °C / sens inverse / vitesse 1.", "Ajouter le basilic, servir avec le riz."]})
R("mafe-poulet", "Mafé de poulet (sauce arachide)", ["poele", "mc"], 4, 60, ["poulet", "africain", "arachide", "mijoté"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Beurre de cacahuète|100|g|e", "Oignon|1|pc|f", "Ail|2|gousse|f", "Concentré de tomate|2|cs|e", "Carottes|2|pc|f", "Patate douce|1|pc|f", "Bouillon de volaille|1|cube|e", "Piment|1|pc|f", "Riz|240|g|e"],
  ["Couper le poulet en morceaux, carottes et patate douce en gros dés, émincer l'oignon."],
  {"poele": ["Dorer le poulet 6 min dans une cocotte huilée, ajouter oignon et ail 3 min.", "Ajouter concentré, cube, piment entier et 600 ml d'eau, cuire 15 min.", "Délayer le beurre de cacahuète dans un peu de bouillon, verser dans la cocotte avec les légumes.", "Mijoter 30 min à feu doux en remuant souvent. Servir avec le riz."],
   "mc": ["Rissoler oignon et ail 3 min / 120 °C / vitesse 1 avec un filet d'huile.", "Ajouter poulet, légumes, concentré, cube, beurre de cacahuète et 500 ml d'eau.", "Cuire 35 min / 100 °C / sens inverse / vitesse 1. Servir avec le riz."]})
R("poulet-piri-piri", "Poulet piri-piri et épis de maïs", ["air", "four"], 4, 45, ["poulet", "portugais", "épicé", "air fryer"],
  ["Cuisses de poulet|4|pc|v", "Piment|2|pc|f", "Ail|3|gousse|f", "Paprika|2|cc|e", "Citron|1|pc|f", "Vinaigre de vin|1|cs|e", "Huile d'olive|2|cs|e", "Maïs en épi|4|pc|f", "Salade verte|1|pc|f"],
  ["Mixer piments, ail, paprika, jus de citron, vinaigre, huile et sel. Entailler les cuisses et les enrober (30 min de marinade)."],
  {"air": ["Cuire les cuisses 25 min à 190 °C en les retournant à mi-cuisson.", "Cuire les épis de maïs 12 min à 200 °C avec un filet d'huile. Servir avec la salade."],
   "four": ["Cuire les cuisses et les épis sur une plaque 40 min à 200 °C, en retournant à mi-cuisson.", "Servir avec la salade."]})
R("poulet-croute-parmesan", "Blancs de poulet en croûte de parmesan", ["air", "four"], 4, 30, ["poulet", "croustillant", "protéiné"],
  ["Blanc de poulet|4|pc|v", "Parmesan râpé|50|g|c", "Chapelure|40|g|e", "Moutarde|1|cs|e", "Herbes de Provence|1|cc|e", "Courgette|2|pc|f", "Tomates cerises|250|g|f", "Huile d'olive|1|cs|e"],
  ["Mélanger parmesan, chapelure et herbes. Badigeonner le dessus des blancs de moutarde et presser la croûte dessus.", "Couper les courgettes en rondelles, les mélanger avec les tomates cerises, l'huile, sel et poivre."],
  {"air": ["Cuire les légumes 8 min à 200 °C, les réserver.", "Cuire les blancs 16 min à 185 °C sans les retourner. Servir avec les légumes."],
   "four": ["Disposer blancs et légumes sur une plaque.", "Cuire 25 min à 200 °C. Servir aussitôt."]})
R("poulet-farci-epinards-ricotta", "Blancs de poulet farcis épinards-ricotta", ["four", "air"], 4, 40, ["poulet", "farci", "protéiné"],
  ["Blanc de poulet|4|pc|v", "Pousses d'épinard|100|g|f", "Ricotta|125|g|c", "Ail|1|gousse|f", "Parmesan râpé|20|g|c", "Paprika|1|cc|e", "Huile d'olive|1|cs|e", "Pommes de terre grenaille|600|g|f"],
  ["Faire tomber les épinards 2 min à la poêle avec l'ail, les presser et les hacher. Mélanger avec ricotta et parmesan.", "Ouvrir chaque blanc en portefeuille dans l'épaisseur, farcir et fermer avec un pique. Frotter d'huile, paprika, sel et poivre.", "Couper les grenailles en deux, les mélanger avec un filet d'huile."],
  {"four": ["Cuire grenailles 15 min à 200 °C, ajouter les blancs et cuire encore 25 min.", "Laisser reposer 3 min avant de trancher."],
   "air": ["Cuire les grenailles 12 min à 200 °C, réserver au chaud.", "Cuire les blancs farcis 18 min à 185 °C. Servir ensemble."]})
R("pad-thai-poulet", "Pad thaï au poulet", ["poele"], 4, 30, ["poulet", "thaï", "nouilles", "wok"],
  ["Nouilles de riz|250|g|e", "Blanc de poulet|500|g|v", "Œufs|2|pc|c", "Pousses de soja|150|g|f", "Oignon nouveau|3|pc|f", "Ail|2|gousse|f", "Sauce nuoc-mâm|2|cs|e", "Sauce soja|1|cs|e", "Sucre roux|1|cs|e", "Citron vert|1|pc|f", "Cacahuètes|40|g|e", "Coriandre|0.5|botte|f"],
  ["Faire tremper les nouilles 10 min dans l'eau chaude, égoutter. Émincer le poulet et l'ail.", "Sauce : nuoc-mâm, soja, sucre et jus de citron vert."],
  {"poele": ["Saisir ail et poulet 5 min dans un wok huilé.", "Pousser sur le côté, brouiller les œufs 1 min.", "Ajouter nouilles et sauce, sauter 3 min, puis pousses de soja et oignons nouveaux 1 min.", "Servir avec cacahuètes concassées et coriandre."]})
R("poke-bowl-poulet", "Poke bowl au poulet mariné", ["poele", "air"], 4, 35, ["poulet", "bowl", "frais", "protéiné"],
  ["Blanc de poulet|500|g|v", "Sauce soja|3|cs|e", "Miel|1|cs|e", "Gingembre|10|g|f", "Riz rond|240|g|e", "Vinaigre de riz|2|cs|e", "Edamame|150|g|s", "Avocat|1|pc|f", "Concombre|1|pc|f", "Carottes|2|pc|f", "Sésame|1|cs|e"],
  ["Mariner le poulet en lanières avec 2 cs de soja, miel et gingembre râpé 15 min.", "Cuire le riz, l'assaisonner du vinaigre de riz. Cuire les edamame 4 min à l'eau. Couper avocat et concombre en dés, râper les carottes."],
  {"poele": ["Saisir le poulet 6 min à feu vif jusqu'à ce qu'il caramélise.", "Dresser le riz, les légumes et le poulet dans des bols, arroser du reste de soja et parsemer de sésame."],
   "air": ["Cuire le poulet 10 min à 200 °C en secouant à mi-cuisson.", "Dresser les bols et parsemer de sésame."]})

# ---------- Salades, sandwichs, soupe, gratins au poulet ----------
R("salade-mexicaine-poulet", "Salade mexicaine poulet, maïs et haricots noirs", ["poele", "sans"], 4, 25, ["poulet", "salade", "mexicain", "protéiné"],
  ["Blanc de poulet|500|g|v", "Épices fajitas|1|sachet|e", "Haricots noirs en boîte|400|g|e", "Maïs en boîte|280|g|e", "Tomates cerises|250|g|f", "Avocat|1|pc|f", "Oignon rouge|0.5|pc|f", "Salade romaine|1|pc|f", "Citron vert|2|pc|f", "Huile d'olive|2|cs|e", "Coriandre|0.5|botte|f"],
  ["Rincer haricots et maïs. Couper tomates, avocat et oignon, émincer la romaine.", "Vinaigrette : jus des citrons verts, huile, sel."],
  {"poele": ["Enrober le poulet en lanières d'épices fajitas et le saisir 7 min dans une poêle huilée.", "Mélanger tous les légumes avec la vinaigrette, ajouter le poulet tiède et la coriandre."],
   "sans": ["Utiliser 400 g de poulet rôti froid effiloché, assaisonné d'un peu d'épices fajitas.", "Mélanger avec les légumes, la vinaigrette et la coriandre."]})
R("club-sandwich-poulet", "Club sandwich poulet-bacon", ["poele", "air"], 4, 25, ["poulet", "sandwich", "brasserie"],
  ["Blanc de poulet|400|g|v", "Bacon|8|tranche|v", "Pain de mie|12|tranche|b", "Tomate|2|pc|f", "Salade verte|1|pc|f", "Œufs|2|pc|c", "Mayonnaise|3|cs|e", "Moutarde|1|cc|e"],
  ["Cuire les œufs 10 min à l'eau (durs), les trancher. Mélanger mayonnaise et moutarde. Trancher les tomates."],
  {"poele": ["Cuire les blancs 6 min par face, les trancher finement. Griller le bacon 3 min.", "Toaster le pain. Monter sur 3 étages : pain, mayo, salade, poulet, bacon, pain, tomate, œuf, pain.", "Couper en triangles et maintenir avec des piques."],
   "air": ["Cuire les blancs 14 min à 190 °C, le bacon 5 min à 190 °C.", "Toaster le pain 3 min à 200 °C, puis monter les sandwichs sur trois étages."]})
R("salade-grecque-poulet", "Salade grecque au poulet grillé", ["poele", "air"], 4, 25, ["poulet", "salade", "grec", "protéiné"],
  ["Blanc de poulet|500|g|v", "Origan|1|cc|e", "Citron|1|pc|f", "Huile d'olive|3|cs|e", "Tomate|3|pc|f", "Concombre|1|pc|f", "Poivron vert|1|pc|f", "Oignon rouge|0.5|pc|f", "Olives noires|50|g|e", "Feta|150|g|c"],
  ["Mariner le poulet en morceaux avec origan, la moitié du jus de citron et 1 cs d'huile.", "Couper tomates, concombre, poivron et oignon. Assaisonner avec le reste du citron et de l'huile, ajouter olives et feta en cubes."],
  {"poele": ["Saisir le poulet 7 min dans une poêle-gril chaude.", "Poser sur la salade et servir."],
   "air": ["Cuire le poulet 12 min à 200 °C en secouant à mi-cuisson.", "Poser sur la salade et servir."]})
R("salade-pates-poulet-pesto", "Salade de pâtes poulet, pesto et tomates cerises", ["poele", "sans"], 4, 25, ["poulet", "salade", "pâtes", "lunchbox"],
  ["Pâtes (fusilli)|300|g|e", "Blanc de poulet|400|g|v", "Pesto|80|g|e", "Tomates cerises|250|g|f", "Mozzarella|125|g|c", "Roquette|50|g|f", "Pignons de pin|20|g|e"],
  ["Cuire les pâtes, les refroidir sous l'eau froide et égoutter. Couper tomates et mozzarella."],
  {"poele": ["Cuire le poulet en dés 7 min dans une poêle huilée, laisser tiédir.", "Mélanger pâtes, pesto, poulet, tomates, mozzarella et roquette, parsemer de pignons."],
   "sans": ["Utiliser 350 g de poulet rôti froid en dés.", "Mélanger avec les pâtes, le pesto, les tomates, la mozzarella et la roquette, parsemer de pignons."]})
R("soupe-poulet-mexicaine", "Soupe de poulet à la mexicaine", ["poele", "mc"], 4, 40, ["poulet", "soupe", "mexicain"],
  ["Blanc de poulet|500|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Poivron rouge|1|pc|f", "Tomates concassées|400|g|e", "Haricots noirs en boîte|400|g|e", "Maïs en boîte|140|g|e", "Cumin|1|cc|e", "Bouillon de volaille|2|cube|e", "Citron vert|1|pc|f", "Avocat|1|pc|f", "Chips de maïs|60|g|e"],
  ["Émincer oignon et poivron, hacher l'ail, rincer haricots et maïs."],
  {"poele": ["Faire revenir oignon, ail et poivron 5 min dans une marmite huilée, ajouter le cumin.", "Ajouter tomates, cubes, 1 l d'eau et les blancs entiers, cuire 20 min.", "Effilocher le poulet, le remettre avec haricots et maïs 5 min.", "Servir avec jus de citron vert, avocat en dés et chips de maïs."],
   "mc": ["Mixer oignon et ail 5 s / vitesse 5, rissoler avec un filet d'huile 3 min / 120 °C / vitesse 1.", "Ajouter poivron, tomates, cumin, cubes, 900 ml d'eau et le poulet en dés : 20 min / 100 °C / sens inverse / vitesse 1.", "Ajouter haricots et maïs : 5 min / 100 °C / sens inverse / vitesse 1. Garnir au service."]}, type="soupe")
R("gratin-brocolis-poulet", "Gratin de brocolis au poulet", ["four", "mc"], 4, 45, ["poulet", "gratin", "protéiné"],
  ["Brocoli|1|pc|f", "Blanc de poulet|500|g|v", "Lait demi-écrémé|500|ml|c", "Farine|30|g|e", "Beurre|25|g|c", "Muscade|0.25|cc|e", "Emmental râpé|80|g|c"],
  ["Détailler le brocoli en fleurettes et les cuire 5 min à l'eau salée. Couper le poulet en dés et le saisir 5 min à la poêle."],
  {"four": ["Béchamel : fondre le beurre, ajouter la farine 1 min puis le lait en fouettant jusqu'à épaississement. Saler, poivrer, muscade.", "Mettre brocoli et poulet dans un plat, napper de béchamel, parsemer d'emmental.", "Gratiner 25 min à 200 °C."],
   "mc": ["Béchamel : lait, farine, beurre, sel, muscade 7 min / 90 °C / vitesse 4.", "Verser sur brocoli et poulet dans un plat, parsemer d'emmental.", "Gratiner 25 min à 200 °C au four."]})
R("gratin-gnocchis-poulet-pesto", "Gratin de gnocchis au poulet et pesto", ["four", "air"], 4, 35, ["poulet", "gratin", "italien"],
  ["Gnocchis|800|g|c", "Blanc de poulet|400|g|v", "Pesto|80|g|e", "Crème fraîche légère|150|ml|c", "Tomates cerises|200|g|f", "Mozzarella|125|g|c"],
  ["Couper le poulet en dés et le dorer 5 min à la poêle. Couper tomates cerises en deux.", "Mélanger gnocchis crus, poulet, pesto, crème et tomates dans un plat."],
  {"four": ["Couvrir de mozzarella en morceaux.", "Cuire 25 min à 200 °C jusqu'à ce que ce soit gratiné."],
   "air": ["Utiliser un plat qui rentre dans le panier, couvrir de mozzarella.", "Cuire 18 min à 180 °C."]})

# ---------- Dinde ----------
R("cuisse-dinde-rotie", "Cuisse de dinde rôtie et légumes d'hiver", ["four"], 4, 100, ["dinde", "rôti", "dimanche"],
  ["Cuisse de dinde|1200|g|v", "Carottes|4|pc|f", "Panais|2|pc|f", "Oignon rouge|2|pc|f", "Pommes de terre|600|g|f", "Ail|4|gousse|f", "Thym|1|cc|e", "Huile d'olive|2|cs|e", "Bouillon de volaille|1|cube|e"],
  ["Couper les légumes en gros morceaux. Frotter la cuisse d'huile, thym, sel et poivre."],
  {"four": ["Mettre les légumes et l'ail en chemise dans un grand plat, poser la cuisse dessus.", "Verser le cube dilué dans 200 ml d'eau chaude.", "Cuire 1 h 30 à 180 °C en arrosant toutes les 20 min, couvrir d'aluminium si la peau colore trop.", "Laisser reposer 10 min, découper et servir avec les légumes."]})
R("dinde-normande", "Escalopes de dinde à la normande (pommes et cidre)", ["poele"], 4, 30, ["dinde", "normand", "crème", "protéiné"],
  ["Escalopes de dinde|4|pc|v", "Pommes|2|pc|f", "Échalote|1|pc|f", "Cidre brut|150|ml|e", "Crème fraîche légère|100|ml|c", "Beurre|15|g|c", "Riz|240|g|e"],
  ["Couper les pommes en quartiers, ciseler l'échalote. Cuire le riz."],
  {"poele": ["Dorer les pommes au beurre 5 min, réserver.", "Dorer les escalopes 3 min par face, réserver.", "Faire suer l'échalote, verser le cidre et réduire de moitié, ajouter la crème.", "Remettre escalopes et pommes 3 min dans la sauce. Servir avec le riz."]})
R("saute-dinde-provencale", "Sauté de dinde à la provençale", ["poele", "mc"], 4, 45, ["dinde", "provençal", "mijoté"],
  ["Sauté de dinde|700|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Poivron rouge|1|pc|f", "Courgette|1|pc|f", "Tomates concassées|400|g|e", "Olives noires|40|g|e", "Herbes de Provence|1|cc|e", "Huile d'olive|1|cs|e", "Semoule|240|g|e"],
  ["Couper la dinde en cubes, les légumes en dés."],
  {"poele": ["Dorer la dinde dans l'huile 6 min, ajouter oignon et ail 3 min.", "Ajouter poivron, courgette, tomates, olives et herbes.", "Couvrir et mijoter 25 min. Servir avec la semoule."],
   "mc": ["Rissoler oignon et ail 3 min / 120 °C / vitesse 1 avec l'huile.", "Ajouter dinde, légumes, tomates, olives et herbes.", "Cuire 25 min / 100 °C / sens inverse / vitesse 1. Servir avec la semoule."]})
R("dinde-citron-capres", "Escalopes de dinde citron-câpres", ["poele"], 4, 25, ["dinde", "rapide", "protéiné"],
  ["Escalopes de dinde|4|pc|v", "Farine|2|cs|e", "Citron|1|pc|f", "Câpres|2|cs|e", "Bouillon de volaille|1|cube|e", "Beurre|20|g|c", "Persil|0.5|botte|f", "Pâtes (linguine)|280|g|e"],
  ["Fariner légèrement les escalopes. Cuire les pâtes."],
  {"poele": ["Dorer les escalopes au beurre 3 min par face, réserver.", "Verser 150 ml d'eau avec le cube, le jus du citron et les câpres, gratter les sucs.", "Réduire 3 min, remettre les escalopes 1 min.", "Parsemer de persil, servir avec les pâtes."]})
R("lasagnes-dinde-epinards", "Lasagnes à la dinde et aux épinards", ["four"], 6, 75, ["dinde", "gratin", "italien"],
  ["Dinde hachée|600|g|v", "Oignon|1|pc|f", "Ail|2|gousse|f", "Coulis de tomate|500|ml|e", "Épinards surgelés|400|g|s", "Ricotta|250|g|c", "Feuilles de lasagne|12|pc|e", "Mozzarella|125|g|c", "Parmesan râpé|30|g|c"],
  ["Décongeler et presser les épinards, les mélanger avec la ricotta, sel et poivre."],
  {"four": ["Dorer la dinde avec oignon et ail 8 min, ajouter le coulis et mijoter 10 min.", "Monter dans un plat : sauce, lasagnes, épinards-ricotta, sauce… en finissant par la sauce.", "Couvrir de mozzarella et parmesan.", "Cuire 35 min à 190 °C, laisser reposer 10 min."]})
R("wraps-dinde-houmous", "Wraps de dinde, houmous et crudités", ["poele", "sans"], 4, 20, ["dinde", "wrap", "rapide", "lunchbox"],
  ["Escalopes de dinde|400|g|v", "Paprika|1|cc|e", "Tortillas de blé|4|pc|b", "Houmous|150|g|c", "Carottes|2|pc|f", "Concombre|0.5|pc|f", "Salade verte|1|pc|f", "Tomate|2|pc|f"],
  ["Râper les carottes, couper concombre et tomates en bâtonnets."],
  {"poele": ["Assaisonner la dinde en lanières de paprika, sel et poivre, la saisir 6 min.", "Tartiner les tortillas de houmous, garnir de crudités et de dinde, rouler serré."],
   "sans": ["Utiliser 300 g de blanc de dinde cuit en tranches.", "Tartiner de houmous, garnir et rouler."]})

# ---------- Œufs ----------
R("oeufs-meurette", "Œufs en meurette", ["poele"], 4, 45, ["œufs", "bourguignon", "bistrot"],
  ["Œufs|8|pc|c", "Lardons|150|g|v", "Champignons de Paris|200|g|f", "Échalote|3|pc|f", "Vin rouge|500|ml|e", "Bouillon de bœuf|1|cube|e", "Beurre|20|g|c", "Farine|1|cs|e", "Pain de campagne|4|tranche|b", "Ail|1|gousse|f"],
  ["Émincer échalotes et champignons. Griller le pain et le frotter à l'ail."],
  {"poele": ["Dorer lardons, échalotes et champignons 6 min, saupoudrer de farine.", "Verser le vin et le cube, réduire 20 min à feu moyen jusqu'à une sauce nappante, monter avec le beurre.", "Pocher les œufs 3 min dans de l'eau frémissante vinaigrée.", "Poser 2 œufs sur chaque tranche de pain, napper de sauce."]})
R("oeufs-benedicte", "Œufs Bénédicte au jambon", ["poele"], 4, 30, ["œufs", "brunch", "protéiné"],
  ["Œufs|8|pc|c", "Muffins anglais|4|pc|b", "Jambon blanc|4|tranche|v", "Jaunes d'œufs|3|pc|c", "Beurre|100|g|c", "Citron|0.5|pc|f", "Vinaigre|2|cs|e", "Ciboulette|0.5|botte|f"],
  ["Sauce hollandaise : fouetter les jaunes avec 2 cs d'eau au bain-marie jusqu'à ce qu'ils moussent, incorporer le beurre fondu petit à petit puis le jus de citron, saler."],
  {"poele": ["Toaster les muffins coupés en deux, réchauffer le jambon 1 min à la poêle.", "Pocher les œufs 3 min dans l'eau frémissante vinaigrée.", "Monter : muffin, jambon, œuf poché, hollandaise et ciboulette."]})
R("huevos-rancheros", "Huevos rancheros", ["poele"], 4, 30, ["œufs", "mexicain", "brunch"],
  ["Œufs|8|pc|c", "Tortillas de blé|4|pc|b", "Haricots rouges en boîte|400|g|e", "Tomates concassées|400|g|e", "Oignon|1|pc|f", "Ail|1|gousse|f", "Piment|1|pc|f", "Cumin|1|cc|e", "Avocat|1|pc|f", "Feta|80|g|c", "Coriandre|0.5|botte|f"],
  ["Hacher oignon, ail et piment. Rincer les haricots."],
  {"poele": ["Faire revenir oignon, ail, piment et cumin 4 min, ajouter les tomates et mijoter 10 min.", "Écraser à moitié les haricots avec un peu de sauce et les réchauffer.", "Creuser 8 puits dans la sauce, casser les œufs, couvrir et cuire 6 min.", "Servir sur les tortillas chaudes tartinées de haricots, avec avocat, feta émiettée et coriandre."]})

# ---------- Quiches et cakes ----------
R("quiche-chorizo-poivrons", "Quiche chorizo et poivrons", ["four"], 6, 50, ["quiche", "chorizo", "espagnol"],
  ["Pâte brisée|1|pc|e", "Chorizo|100|g|v", "Poivron rouge|1|pc|f", "Poivron jaune|1|pc|f", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Lait demi-écrémé|100|ml|c", "Emmental râpé|60|g|c"],
  ["Couper les poivrons en lanières et les faire revenir 6 min à la poêle. Couper le chorizo en rondelles fines."],
  {"four": ["Foncer un moule avec la pâte, piquer le fond.", "Répartir poivrons et chorizo.", "Battre œufs, crème, lait, poivre (peu de sel), verser et parsemer d'emmental.", "Cuire 35 min à 190 °C."]})
R("quiche-sans-pate-poulet-brocoli", "Quiche sans pâte poulet-brocoli", ["four", "air"], 4, 45, ["quiche", "poulet", "protéiné", "léger"],
  ["Blanc de poulet|300|g|v", "Brocoli|0.5|pc|f", "Œufs|5|pc|c", "Lait demi-écrémé|250|ml|c", "Fromage blanc|100|g|c", "Maïzena|2|cs|e", "Emmental râpé|60|g|c"],
  ["Cuire les fleurettes de brocoli 5 min à l'eau. Couper le poulet en dés et le saisir 5 min à la poêle.", "Battre œufs, lait, fromage blanc et maïzena, saler, poivrer."],
  {"four": ["Répartir poulet et brocoli dans un moule huilé, verser l'appareil, parsemer d'emmental.", "Cuire 30 min à 180 °C."],
   "air": ["Utiliser un moule qui rentre dans le panier, garnir et verser l'appareil.", "Cuire 22 min à 160 °C, puis 3 min à 190 °C pour dorer."]})
R("quiche-epinards-feta", "Quiche épinards et feta", ["four"], 6, 50, ["quiche", "végétarien", "feta"],
  ["Pâte brisée|1|pc|e", "Pousses d'épinard|250|g|f", "Feta|150|g|c", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Lait demi-écrémé|100|ml|c", "Ail|1|gousse|f", "Muscade|0.25|cc|e"],
  ["Faire tomber les épinards 3 min avec l'ail, bien les presser."],
  {"four": ["Foncer un moule avec la pâte, piquer le fond.", "Répartir épinards et feta émiettée.", "Battre œufs, crème, lait, muscade et poivre, verser.", "Cuire 35 min à 190 °C."]})
R("quiche-saumon-fume-aneth", "Quiche au saumon fumé et à l'aneth", ["four"], 6, 50, ["quiche", "saumon fumé"],
  ["Pâte brisée|1|pc|e", "Saumon fumé|150|g|f", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Lait demi-écrémé|100|ml|c", "Aneth|0.5|botte|f", "Citron|0.5|pc|f", "Emmental râpé|40|g|c"],
  ["Couper le saumon fumé en lanières, ciseler l'aneth, râper le zeste du demi-citron."],
  {"four": ["Foncer un moule avec la pâte, piquer le fond et précuire 10 min à 190 °C.", "Répartir le saumon, battre œufs, crème, lait, aneth, zeste et poivre (sans sel).", "Verser, parsemer d'emmental et cuire 25 min à 180 °C."]})
R("cake-chorizo-feta", "Cake salé chorizo, feta et tomates séchées", ["four"], 8, 60, ["cake salé", "chorizo", "apéro"],
  ["Farine|200|g|e", "Levure chimique|1|sachet|e", "Œufs|3|pc|c", "Lait demi-écrémé|100|ml|c", "Huile d'olive|80|ml|e", "Chorizo|100|g|v", "Feta|100|g|c", "Tomates séchées|60|g|e", "Basilic|0.5|botte|f"],
  ["Couper chorizo, feta et tomates séchées en dés."],
  {"four": ["Mélanger farine et levure, ajouter les œufs un à un puis le lait et l'huile.", "Incorporer chorizo, feta, tomates et basilic, poivrer.", "Verser dans un moule à cake chemisé.", "Cuire 45 min à 180 °C, vérifier avec la pointe d'un couteau."]}, type="entree")
R("cake-lardons-olives", "Cake salé lardons et olives vertes", ["four", "mc"], 8, 60, ["cake salé", "lardons", "apéro"],
  ["Farine|200|g|e", "Levure chimique|1|sachet|e", "Œufs|3|pc|c", "Lait demi-écrémé|120|ml|c", "Huile de tournesol|80|ml|e", "Lardons|150|g|v", "Olives vertes|100|g|e", "Emmental râpé|80|g|c"],
  ["Faire revenir les lardons 5 min à sec, égoutter. Couper les olives en rondelles."],
  {"four": ["Mélanger farine et levure, ajouter les œufs, le lait et l'huile.", "Incorporer lardons, olives et emmental, poivrer.", "Cuire 45 min à 180 °C dans un moule à cake chemisé."],
   "mc": ["Mettre œufs, lait, huile, farine et levure dans le bol : 20 s / vitesse 4.", "Ajouter lardons, olives et emmental : 15 s / sens inverse / vitesse 3.", "Verser dans un moule et cuire 45 min à 180 °C au four."]}, type="entree")

if __name__ == "__main__":
    f = pathlib.Path(__file__).parent.parent / "data" / "recettes.json"
    base = json.loads(f.read_text())
    ids = {r["id"] for r in base}
    nouv = [r for r in L if r["id"] not in ids]
    base.extend(nouv)
    f.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(nouv)} recettes ajoutées, total {len(base)}")
