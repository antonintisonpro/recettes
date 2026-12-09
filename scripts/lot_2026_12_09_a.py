"""Lot de 40 recettes salées (9 décembre 2026, a) : poulet, dinde, œufs, tartes et cakes.
Usage : python3 scripts/lot_2026_12_09_a.py  puis  python3 scripts/nutrition.py"""
import json, pathlib

def I(s):
    nom, q, u, r = s.split("|")
    return [nom, float(q) if "." in q else int(q), u, r]

L = []
def R(id, t, modes, p, tps, tags, ing, prep, c, type="plat"):
    L.append({"id": id, "t": t, "cat": "sale", "type": type, "modes": modes, "p": p, "tps": tps, "img": t,
              "tags": tags, "ing": [I(x) for x in ing], "prep": prep, "c": c})

# ---------- Poulet mijoté, bistrot ----------
R("poulet-vallee-auge", "Poulet vallée d'Auge (cidre, crème et champignons)", ["poele", "mc"], 4, 45, ["poulet", "normand", "crème", "mijoté"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Champignons de Paris|300|g|f", "Échalote|2|pc|f", "Cidre brut|250|ml|e", "Crème fraîche légère|150|ml|c", "Beurre|15|g|c", "Riz basmati|240|g|e"],
  ["Couper le poulet en gros morceaux, émincer les échalotes et les champignons. Lancer la cuisson du riz."],
  {"poele": ["Dorer le poulet au beurre 6 à 8 min dans une sauteuse, réserver.", "Faire suer les échalotes 2 min puis les champignons 5 min.", "Remettre le poulet, verser le cidre et laisser frémir 20 min à couvert.", "Ajouter la crème, saler, poivrer et laisser réduire 5 min à découvert. Servir avec le riz."],
   "mc": ["Mixer les échalotes 5 s / vitesse 5, ajouter le beurre et rissoler 3 min / 120 °C.", "Ajouter poulet, champignons et cidre : 20 min / 100 °C / sens inverse / vitesse 1.", "Ajouter la crème : 5 min / 100 °C / sens inverse / vitesse 1, sans le gobelet pour réduire."]})
R("poulet-chasseur", "Poulet chasseur", ["poele", "mc"], 4, 50, ["poulet", "bistrot", "mijoté"],
  ["Cuisses de poulet|4|pc|v", "Champignons de Paris|250|g|f", "Échalote|2|pc|f", "Tomates concassées|200|g|e", "Vin blanc|150|ml|e", "Bouillon de volaille|1|cube|e", "Huile d'olive|1|cs|e", "Persil|0.5|botte|f", "Pommes de terre|600|g|f"],
  ["Émincer échalotes et champignons, éplucher les pommes de terre et les couper en quartiers."],
  {"poele": ["Dorer les cuisses côté peau 8 min dans une cocotte huilée, retourner 3 min, réserver.", "Faire revenir échalotes et champignons 5 min, déglacer au vin blanc.", "Ajouter tomates, cube émietté, 150 ml d'eau, les cuisses et les pommes de terre.", "Couvrir et mijoter 35 min à feu doux. Parsemer de persil."],
   "mc": ["Rissoler échalotes et huile 3 min / 120 °C / vitesse 1.", "Ajouter champignons, vin, tomates, cube et 100 ml d'eau ; poser les cuisses (désossées et coupées) dans le bol, les pommes de terre dans le Varoma.", "Cuire 35 min / Varoma / sens inverse / vitesse 1. Parsemer de persil."]})
R("supremes-poulet-estragon", "Suprêmes de poulet à l'estragon", ["poele"], 4, 30, ["poulet", "bistrot", "crème", "protéiné"],
  ["Blanc de poulet|4|pc|v", "Échalote|1|pc|f", "Vin blanc|100|ml|e", "Crème fraîche légère|150|ml|c", "Estragon|1|botte|f", "Moutarde|1|cc|e", "Beurre|10|g|c", "Haricots verts|500|g|f"],
  ["Cuire les haricots verts 10 min à l'eau bouillante salée. Ciseler l'échalote et l'estragon."],
  {"poele": ["Dorer les blancs au beurre 5 min par face à feu moyen, réserver au chaud.", "Faire fondre l'échalote 2 min, déglacer au vin blanc et réduire de moitié.", "Ajouter crème, moutarde et estragon, laisser épaissir 2 min.", "Remettre les blancs 3 min dans la sauce pour finir la cuisson. Servir avec les haricots."]})
R("poulet-gratine-tomate-mozza", "Blancs de poulet gratinés tomate-mozzarella", ["air", "four"], 4, 30, ["poulet", "fromage", "protéiné", "italien"],
  ["Blanc de poulet|4|pc|v", "Coulis de tomate|200|ml|e", "Mozzarella|125|g|c", "Herbes de Provence|1|cc|e", "Huile d'olive|1|cs|e", "Basilic|0.5|botte|f", "Pâtes (penne)|280|g|e"],
  ["Ouvrir les blancs en deux dans l'épaisseur pour obtenir des escalopes fines. Les huiler, saler, poivrer, parsemer d'herbes. Cuire les pâtes."],
  {"air": ["Cuire les escalopes 8 min à 190 °C.", "Napper de coulis, poser la mozzarella en tranches.", "Remettre 4 min à 190 °C jusqu'à ce que le fromage fonde. Ajouter le basilic, servir avec les pâtes."],
   "four": ["Poser les escalopes dans un plat, cuire 12 min à 210 °C.", "Napper de coulis, ajouter la mozzarella.", "Gratiner 8 min en position grill. Basilic, puis servir avec les pâtes."]})
R("butter-chicken", "Butter chicken (poulet au beurre indien)", ["poele", "mc"], 4, 40, ["poulet", "curry", "indien"],
  ["Blanc de poulet|600|g|v", "Yaourt grec|150|g|c", "Garam masala|2|cc|e", "Oignon|1|pc|f", "Ail|2|gousse|f", "Gingembre|10|g|f", "Coulis de tomate|300|ml|e", "Crème fraîche légère|100|ml|c", "Beurre|20|g|c", "Riz basmati|280|g|e"],
  ["Couper le poulet en cubes, le mélanger avec le yaourt et 1 cc de garam masala. Laisser mariner 20 min (ou la veille). Lancer le riz."],
  {"poele": ["Dorer le poulet égoutté 6 min à feu vif, réserver.", "Faire fondre beurre, oignon, ail et gingembre hachés 5 min, ajouter le reste de garam masala.", "Verser le coulis, mijoter 10 min puis ajouter la crème et le poulet.", "Laisser frémir 5 min. Servir avec le riz."],
   "mc": ["Mixer oignon, ail et gingembre 5 s / vitesse 5, ajouter le beurre : 3 min / 120 °C / vitesse 1.", "Ajouter garam masala, coulis et poulet mariné : 15 min / 100 °C / sens inverse / vitesse 1.", "Ajouter la crème : 3 min / 90 °C / sens inverse / vitesse 1."]})
R("poulet-korma-cajou", "Poulet korma aux noix de cajou", ["poele"], 4, 40, ["poulet", "curry", "indien", "doux"],
  ["Blanc de poulet|600|g|v", "Noix de cajou|40|g|e", "Oignon|1|pc|f", "Ail|2|gousse|f", "Curry en poudre|2|cc|e", "Curcuma|1|cc|e", "Yaourt grec|150|g|c", "Lait de coco|200|ml|e", "Coriandre|0.5|botte|f", "Riz basmati|280|g|e"],
  ["Couper le poulet en cubes, hacher l'oignon et l'ail. Concasser grossièrement les noix de cajou. Lancer le riz."],
  {"poele": ["Faire revenir l'oignon et l'ail 5 min avec un filet d'huile.", "Ajouter les épices 1 min puis le poulet, dorer 5 min.", "Verser le lait de coco, mijoter 12 min.", "Hors du feu, incorporer le yaourt et les cajous. Parsemer de coriandre, servir avec le riz."]})
R("poulet-basilic-thai", "Poulet sauté au basilic thaï et œuf au plat", ["poele"], 4, 25, ["poulet", "asiatique", "wok", "rapide"],
  ["Blanc de poulet|500|g|v", "Ail|4|gousse|f", "Piment|1|pc|f", "Haricots verts|200|g|f", "Sauce soja|3|cs|e", "Sauce huître|2|cs|e", "Sucre|1|cc|e", "Basilic thaï|1|botte|f", "Œufs|4|pc|c", "Riz thaï|280|g|e"],
  ["Hacher finement le poulet au couteau, émincer ail et piment, couper les haricots en tronçons. Cuire le riz."],
  {"poele": ["Saisir l'ail et le piment 30 s dans un wok huilé très chaud.", "Ajouter le poulet et les haricots, sauter 6 min.", "Verser soja, sauce huître et sucre, mélanger 1 min puis ajouter le basilic hors du feu.", "Cuire les œufs au plat bien croustillants et les poser sur le riz avec le poulet."]})
R("poulet-satay-cacahuete", "Brochettes de poulet satay, sauce cacahuète", ["air", "poele"], 4, 35, ["poulet", "asiatique", "brochettes"],
  ["Blanc de poulet|600|g|v", "Sauce soja|3|cs|e", "Curry en poudre|1|cc|e", "Miel|1|cs|e", "Beurre de cacahuète|60|g|e", "Lait de coco|150|ml|e", "Citron vert|1|pc|f", "Concombre|1|pc|f", "Riz thaï|280|g|e"],
  ["Couper le poulet en lanières, mariner 15 min avec 2 cs de soja, curry et miel, puis piquer sur des brochettes. Cuire le riz.", "Sauce : chauffer doucement beurre de cacahuète, lait de coco, 1 cs de soja et le jus du citron vert en fouettant."],
  {"air": ["Cuire les brochettes 10 min à 200 °C en les retournant à mi-cuisson.", "Servir avec la sauce cacahuète, le riz et le concombre en bâtonnets."],
   "poele": ["Cuire les brochettes 8 à 10 min dans une poêle-gril huilée en les tournant.", "Servir avec la sauce, le riz et le concombre."]})
R("poulet-general-tao", "Poulet général Tao", ["poele", "air"], 4, 35, ["poulet", "asiatique", "croustillant"],
  ["Blanc de poulet|600|g|v", "Maïzena|4|cs|e", "Œuf|1|pc|c", "Sauce soja|4|cs|e", "Vinaigre de riz|2|cs|e", "Miel|2|cs|e", "Concentré de tomate|1|cs|e", "Ail|2|gousse|f", "Gingembre|10|g|f", "Sésame|1|cs|e", "Riz basmati|280|g|e", "Huile de tournesol|3|cs|e"],
  ["Couper le poulet en bouchées, les enrober d'œuf battu puis de 3 cs de maïzena. Cuire le riz.", "Sauce : mélanger soja, vinaigre, miel, concentré, ail et gingembre râpés, 1 cs de maïzena et 100 ml d'eau."],
  {"poele": ["Dorer le poulet en deux fois dans l'huile chaude, 6 min, égoutter.", "Verser la sauce dans la poêle, faire épaissir 1 min.", "Remettre le poulet, enrober, parsemer de sésame. Servir avec le riz."],
   "air": ["Huiler légèrement le poulet enrobé, cuire 14 min à 200 °C en secouant à mi-cuisson.", "Faire épaissir la sauce 2 min dans une casserole.", "Mélanger avec le poulet, parsemer de sésame, servir avec le riz."]})
R("tenders-poulet-air", "Tenders de poulet croustillants", ["air", "four"], 4, 30, ["poulet", "croustillant", "protéiné"],
  ["Aiguillettes de poulet|600|g|v", "Corn flakes|80|g|e", "Chapelure|40|g|e", "Paprika|1|cc|e", "Ail en poudre|1|cc|e", "Œufs|2|pc|c", "Farine|40|g|e", "Fromage blanc|150|g|c", "Ciboulette|0.5|botte|f", "Salade verte|1|pc|f"],
  ["Écraser les corn flakes avec la chapelure, le paprika, l'ail, sel et poivre.", "Passer les aiguillettes dans la farine, l'œuf battu puis la panure.", "Sauce : fromage blanc, ciboulette ciselée, sel, poivre."],
  {"air": ["Vaporiser un peu d'huile, cuire 12 min à 200 °C en retournant à mi-cuisson.", "Servir avec la sauce et la salade."],
   "four": ["Poser les tenders sur une plaque avec papier cuisson, un filet d'huile.", "Cuire 20 min à 210 °C en retournant à mi-cuisson. Servir avec la sauce et la salade."]})
R("hauts-cuisse-miel-moutarde", "Hauts de cuisse miel-moutarde et grenailles", ["air", "four"], 4, 40, ["poulet", "air fryer", "moutarde"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Moutarde à l'ancienne|2|cs|e", "Miel|1|cs|e", "Sauce soja|1|cs|e", "Thym|1|cc|e", "Pommes de terre grenaille|700|g|f", "Huile d'olive|1|cs|e"],
  ["Mélanger moutarde, miel, soja et thym, en badigeonner le poulet.", "Couper les grenailles en deux, les mélanger avec l'huile, sel, poivre."],
  {"air": ["Cuire les grenailles 10 min à 200 °C.", "Ajouter le poulet par-dessus et cuire encore 18 min à 190 °C en retournant à mi-cuisson."],
   "four": ["Étaler grenailles et poulet sur une plaque.", "Cuire 35 min à 200 °C en retournant le poulet à mi-cuisson."]})
R("colombo-poulet", "Colombo de poulet", ["poele", "mc"], 4, 50, ["poulet", "curry", "antillais"],
  ["Hauts de cuisse de poulet désossés|700|g|v", "Poudre à colombo|2|cs|e", "Oignon|1|pc|f", "Ail|2|gousse|f", "Pommes de terre|400|g|f", "Carottes|2|pc|f", "Citron vert|1|pc|f", "Lait de coco|200|ml|e", "Riz|240|g|e"],
  ["Couper le poulet en morceaux, le mariner 15 min avec le jus du citron vert, l'ail et 1 cs de colombo.", "Couper pommes de terre et carottes en dés, émincer l'oignon. Cuire le riz."],
  {"poele": ["Dorer le poulet dans une cocotte huilée 6 min, ajouter l'oignon 3 min.", "Ajouter le reste de colombo, les légumes, le lait de coco et 200 ml d'eau.", "Couvrir et mijoter 30 min, jusqu'à ce que les pommes de terre soient fondantes."],
   "mc": ["Rissoler oignon et huile 3 min / 120 °C / vitesse 1.", "Ajouter poulet mariné, colombo, légumes, lait de coco et 150 ml d'eau.", "Cuire 30 min / 100 °C / sens inverse / vitesse 1."]})
R("cuisses-poulet-chorizo-pdt", "Cuisses de poulet au chorizo et pommes de terre", ["four", "air"], 4, 55, ["poulet", "chorizo", "espagnol"],
  ["Cuisses de poulet|4|pc|v", "Chorizo|80|g|v", "Pommes de terre|800|g|f", "Poivron rouge|1|pc|f", "Oignon rouge|1|pc|f", "Paprika fumé|2|cc|e", "Huile d'olive|2|cs|e"],
  ["Couper pommes de terre et poivron en morceaux, l'oignon en quartiers, le chorizo en rondelles.", "Frotter les cuisses avec paprika, sel et 1 cs d'huile."],
  {"four": ["Mélanger les légumes et le chorizo avec le reste d'huile dans un grand plat.", "Poser les cuisses dessus, peau vers le haut.", "Cuire 45 min à 200 °C en arrosant une fois avec le jus."],
   "air": ["Cuire les cuisses 12 min à 190 °C peau dessous.", "Retourner, ajouter légumes et chorizo autour, cuire encore 18 min à 190 °C en remuant à mi-cuisson."]})
R("one-pot-orzo-poulet-epinards", "One pot orzo au poulet, épinards et parmesan", ["poele", "mc"], 4, 30, ["poulet", "pâtes", "one pot", "rapide"],
  ["Blanc de poulet|500|g|v", "Pâtes orzo|300|g|e", "Pousses d'épinard|150|g|f", "Oignon|1|pc|f", "Ail|2|gousse|f", "Bouillon de volaille|1|cube|e", "Parmesan râpé|40|g|c", "Crème fraîche légère|50|ml|c"],
  ["Couper le poulet en dés, hacher oignon et ail."],
  {"poele": ["Dorer le poulet 5 min dans une sauteuse huilée, ajouter oignon et ail 2 min.", "Ajouter l'orzo, le cube et 750 ml d'eau chaude, cuire 12 min en remuant souvent.", "Hors du feu, ajouter épinards, crème et parmesan, mélanger jusqu'à ce que les épinards tombent."],
   "mc": ["Mixer oignon et ail 5 s / vitesse 5, rissoler avec un filet d'huile 3 min / 120 °C.", "Ajouter poulet, orzo, cube et 700 ml d'eau : 13 min / 100 °C / sens inverse / vitesse 1.", "Ajouter épinards, crème et parmesan : 2 min / sens inverse / vitesse 1."]})
R("bowl-burrito-poulet", "Bowl burrito au poulet, riz et haricots rouges", ["poele"], 4, 30, ["poulet", "bowl", "mexicain"],
  ["Blanc de poulet|600|g|v", "Épices fajitas|1|sachet|e", "Riz|240|g|e", "Haricots rouges en boîte|250|g|e", "Maïs en boîte|150|g|e", "Tomates cerises|200|g|f", "Avocat|1|pc|f", "Cheddar râpé|60|g|c", "Citron vert|1|pc|f", "Coriandre|0.5|botte|f"],
  ["Cuire le riz et l'arroser du jus de citron vert avec la coriandre ciselée. Rincer haricots et maïs, couper tomates et avocat."],
  {"poele": ["Couper le poulet en lanières et le cuire 8 min avec les épices et un filet d'huile.", "Réchauffer les haricots rouges 2 min dans la même poêle.", "Dresser dans des bols : riz, poulet, haricots, maïs, tomates, avocat et cheddar."]})
R("salade-poulet-quinoa-feta", "Salade complète poulet, quinoa et feta", ["poele"], 4, 30, ["poulet", "salade", "protéiné", "quinoa"],
  ["Blanc de poulet|500|g|v", "Quinoa|200|g|e", "Concombre|1|pc|f", "Tomates cerises|250|g|f", "Feta|100|g|c", "Oignon rouge|0.5|pc|f", "Huile d'olive|3|cs|e", "Citron|1|pc|f", "Menthe|0.5|botte|f"],
  ["Cuire le quinoa 12 min à l'eau salée, égoutter et laisser refroidir.", "Couper concombre et tomates, émincer finement l'oignon, émietter la feta.", "Vinaigrette : huile, jus de citron, sel, poivre, menthe ciselée."],
  {"poele": ["Cuire les blancs 5 min par face dans une poêle à peine huilée, laisser reposer puis trancher.", "Mélanger quinoa, légumes, feta et vinaigrette, poser le poulet dessus."]})
R("soupe-poulet-nouilles", "Soupe de poulet aux nouilles", ["poele", "mc"], 4, 35, ["poulet", "soupe", "réconfort"],
  ["Blanc de poulet|400|g|v", "Carottes|2|pc|f", "Poireau|1|pc|f", "Céleri branche|1|pc|f", "Bouillon de volaille|2|cube|e", "Nouilles|150|g|e", "Thym|1|cc|e", "Persil|0.5|botte|f"],
  ["Couper carottes, poireau et céleri en petits morceaux."],
  {"poele": ["Porter 1,5 l d'eau à ébullition avec les cubes et le thym, y pocher les blancs entiers 12 min.", "Sortir le poulet, ajouter les légumes et cuire 10 min.", "Ajouter les nouilles 4 min, puis le poulet effiloché et le persil."],
   "mc": ["Mettre légumes, cubes, thym, poulet en dés et 1,2 l d'eau dans le bol.", "Cuire 20 min / 100 °C / sens inverse / vitesse 1.", "Ajouter les nouilles : 5 min / 100 °C / sens inverse / vitesse 1. Parsemer de persil."]}, type="soupe")
R("soupe-thai-poulet-coco", "Soupe thaï poulet-coco (façon tom kha)", ["poele"], 4, 30, ["poulet", "soupe", "asiatique", "coco"],
  ["Blanc de poulet|400|g|v", "Lait de coco|400|ml|e", "Bouillon de volaille|1|cube|e", "Champignons de Paris|200|g|f", "Gingembre|20|g|f", "Citron vert|2|pc|f", "Pâte de curry rouge|1|cs|e", "Sauce soja|2|cs|e", "Coriandre|0.5|botte|f"],
  ["Émincer le poulet en fines lamelles, les champignons en tranches, le gingembre en rondelles."],
  {"poele": ["Chauffer la pâte de curry 1 min dans une casserole, ajouter le lait de coco, le cube, 500 ml d'eau et le gingembre.", "À frémissement, ajouter poulet et champignons, cuire 8 min sans bouillir fort.", "Ajouter soja et jus des citrons verts, goûter. Servir avec la coriandre."]}, type="soupe")

# ---------- Burgers, wraps, tacos ----------
R("burger-poulet-croustillant", "Burger de poulet croustillant", ["air", "poele"], 4, 30, ["poulet", "burger", "croustillant"],
  ["Blanc de poulet|4|pc|v", "Chapelure|80|g|e", "Paprika|1|cc|e", "Œuf|1|pc|c", "Pains burger|4|pc|b", "Cheddar|4|tranche|c", "Salade verte|0.5|pc|f", "Tomate|1|pc|f", "Fromage blanc|100|g|c", "Moutarde|1|cc|e"],
  ["Aplatir les blancs au rouleau, les passer dans l'œuf battu puis dans la chapelure au paprika.", "Sauce : fromage blanc, moutarde, sel, poivre."],
  {"air": ["Vaporiser d'huile, cuire 12 min à 200 °C en retournant à mi-cuisson.", "Poser le cheddar sur le poulet la dernière minute, toaster les pains 2 min.", "Monter : pain, sauce, salade, poulet, tomate."],
   "poele": ["Dorer le poulet pané 5 min par face dans 2 cs d'huile.", "Poser le cheddar, couvrir 1 min. Toaster les pains.", "Monter : pain, sauce, salade, poulet, tomate."]})
R("tacos-francais-poulet", "Tacos français au poulet et sauce fromagère", ["poele"], 4, 30, ["poulet", "tacos", "fromage"],
  ["Blanc de poulet|500|g|v", "Épices fajitas|1|sachet|e", "Tortillas|4|pc|b", "Pommes de terre|500|g|f", "Crème fraîche légère|100|ml|c", "Cheddar râpé|80|g|c", "Emmental râpé|60|g|c", "Huile de tournesol|2|cs|e"],
  ["Couper les pommes de terre en frites fines et les cuire au air fryer ou au four (20 min à 200 °C).", "Sauce fromagère : chauffer la crème avec le cheddar en remuant jusqu'à ce qu'elle soit lisse."],
  {"poele": ["Cuire le poulet en lanières 8 min avec les épices.", "Garnir chaque tortilla : poulet, frites, sauce fromagère, emmental. Replier en carré.", "Dorer les tacos 2 min par face dans une poêle à sec en appuyant."]})
R("quesadillas-poulet-cheddar", "Quesadillas poulet, poivron et cheddar", ["poele", "air"], 4, 25, ["poulet", "mexicain", "fromage", "rapide"],
  ["Blanc de poulet|400|g|v", "Poivron rouge|1|pc|f", "Oignon|1|pc|f", "Cumin|1|cc|e", "Paprika|1|cc|e", "Tortillas|8|pc|b", "Cheddar râpé|120|g|c", "Yaourt grec|150|g|c"],
  ["Émincer poivron et oignon, couper le poulet en petits dés."],
  {"poele": ["Cuire poulet, poivron, oignon et épices 8 min.", "Garnir 4 tortillas de cheddar et de garniture, couvrir des 4 autres.", "Dorer 2 min par face dans une poêle à sec, couper en parts. Servir avec le yaourt."],
   "air": ["Cuire poulet, légumes et épices 10 min à 190 °C.", "Garnir les quesadillas, les cuire une par une 5 min à 180 °C (poser une grille dessus pour qu'elles ne s'envolent pas)."]})
R("kebab-poulet-maison", "Kebab de poulet maison, sauce blanche", ["poele", "air"], 4, 35, ["poulet", "kebab", "sandwich"],
  ["Hauts de cuisse de poulet désossés|600|g|v", "Yaourt grec|250|g|c", "Cumin|1|cc|e", "Paprika|2|cc|e", "Ail|2|gousse|f", "Citron|1|pc|f", "Pains pita|4|pc|b", "Tomate|2|pc|f", "Oignon rouge|1|pc|f", "Salade verte|0.5|pc|f"],
  ["Mariner le poulet en lanières 30 min avec 100 g de yaourt, épices, 1 gousse d'ail et le jus du citron.", "Sauce blanche : le reste du yaourt, l'autre gousse d'ail râpée, sel, poivre, un peu de persil si on en a."],
  {"poele": ["Cuire le poulet égoutté 10 min à feu vif pour bien le colorer.", "Réchauffer les pitas, garnir de poulet, crudités et sauce blanche."],
   "air": ["Cuire le poulet 14 min à 200 °C en remuant à mi-cuisson.", "Réchauffer les pitas 1 min, garnir de poulet, crudités et sauce."]})

# ---------- Dinde ----------
R("roules-dinde-jambon-fromage", "Roulés de dinde jambon-emmental", ["four", "air"], 4, 35, ["dinde", "jambon", "fromage", "protéiné"],
  ["Escalopes de dinde|4|pc|v", "Jambon blanc|4|tranche|v", "Emmental|4|tranche|c", "Crème fraîche légère|100|ml|c", "Moutarde|1|cc|e", "Riz|240|g|e", "Haricots verts|400|g|f"],
  ["Aplatir les escalopes, poser une tranche de jambon et d'emmental sur chacune, rouler serré et fermer avec un pique. Cuire le riz et les haricots."],
  {"four": ["Poser les roulés dans un plat, napper de crème mélangée à la moutarde.", "Cuire 25 min à 190 °C. Servir avec riz et haricots verts."],
   "air": ["Cuire les roulés huilés 15 min à 180 °C en les tournant à mi-cuisson.", "Chauffer la crème moutardée et napper au moment de servir."]})
R("saltimbocca-dinde", "Saltimbocca de dinde (jambon cru et sauge)", ["poele"], 4, 20, ["dinde", "italien", "rapide", "protéiné"],
  ["Escalopes de dinde|4|pc|v", "Jambon cru|4|tranche|v", "Sauge|1|botte|f", "Vin blanc|80|ml|e", "Beurre|15|g|c", "Pâtes (tagliatelles)|280|g|e"],
  ["Aplatir les escalopes, poser une feuille de sauge et une tranche de jambon cru, fixer avec un pique. Cuire les pâtes."],
  {"poele": ["Dorer les escalopes au beurre 3 min côté jambon puis 3 min de l'autre côté.", "Réserver, déglacer au vin blanc et laisser réduire 1 min.", "Napper les escalopes de ce jus, servir avec les pâtes."]})
R("roti-dinde-pruneaux", "Rôti de dinde aux pruneaux et oignons", ["four", "mc"], 6, 70, ["dinde", "rôti", "dimanche"],
  ["Rôti de dinde|1000|g|v", "Pruneaux|150|g|e", "Oignons|3|pc|f", "Bouillon de volaille|1|cube|e", "Huile d'olive|1|cs|e", "Thym|1|cc|e", "Pommes de terre|900|g|f"],
  ["Émincer les oignons, couper les pommes de terre en quartiers. Dissoudre le cube dans 250 ml d'eau chaude."],
  {"four": ["Huiler le rôti, saler, poivrer, le poser dans un plat entouré des oignons, pommes de terre et pruneaux.", "Verser le bouillon et le thym.", "Cuire 1 h à 180 °C en arrosant deux fois. Laisser reposer 10 min avant de trancher."],
   "mc": ["Rissoler les oignons 3 min / 120 °C avec l'huile.", "Ajouter bouillon, pruneaux, thym et le rôti coupé en gros cubes ; pommes de terre dans le Varoma.", "Cuire 35 min / Varoma / sens inverse / vitesse 1."]})
R("chili-dinde-haricots", "Chili à la dinde et haricots rouges", ["poele", "mc"], 4, 40, ["dinde", "chili", "protéiné", "mijoté"],
  ["Dinde hachée|500|g|v", "Haricots rouges en boîte|400|g|e", "Tomates concassées|400|g|e", "Oignon|1|pc|f", "Poivron rouge|1|pc|f", "Épices chili|2|cc|e", "Cumin|1|cc|e", "Riz|240|g|e"],
  ["Hacher l'oignon, couper le poivron en dés, rincer les haricots. Cuire le riz."],
  {"poele": ["Faire revenir oignon et poivron 5 min, ajouter la dinde et les épices 6 min.", "Ajouter tomates et haricots, mijoter 20 min à couvert. Servir avec le riz."],
   "mc": ["Mixer l'oignon 5 s / vitesse 5, rissoler 3 min / 120 °C avec un filet d'huile.", "Ajouter dinde, poivron, épices : 5 min / 120 °C / sens inverse / vitesse 1.", "Ajouter tomates et haricots : 20 min / 100 °C / sens inverse / vitesse 1."]})
R("burger-dinde-cheddar", "Burgers de dinde, cheddar et oignons", ["poele", "air"], 4, 25, ["dinde", "burger", "protéiné"],
  ["Dinde hachée|500|g|v", "Oignon rouge|1|pc|f", "Paprika|1|cc|e", "Pains burger|4|pc|b", "Cheddar|4|tranche|c", "Salade verte|0.5|pc|f", "Tomate|1|pc|f", "Ketchup|2|cs|e"],
  ["Mélanger la dinde avec le paprika, sel, poivre et former 4 steaks. Émincer l'oignon en rondelles."],
  {"poele": ["Cuire les steaks 5 min par face à feu moyen, poser le cheddar et couvrir 1 min.", "Faire revenir l'oignon dans la même poêle 3 min, toaster les pains.", "Monter : pain, ketchup, salade, steak, oignons, tomate."],
   "air": ["Cuire les steaks 10 min à 190 °C, ajouter le cheddar et 1 min de plus.", "Toaster les pains 2 min et monter les burgers."]})
R("bowl-teriyaki-dinde", "Bowl teriyaki à la dinde", ["poele"], 4, 25, ["dinde", "bowl", "asiatique", "protéiné"],
  ["Escalopes de dinde|600|g|v", "Sauce soja|4|cs|e", "Miel|2|cs|e", "Gingembre|10|g|f", "Maïzena|1|cc|e", "Riz|240|g|e", "Carottes|2|pc|f", "Concombre|1|pc|f", "Edamame surgelés|200|g|s", "Sésame|1|cs|e"],
  ["Cuire le riz. Râper les carottes, couper le concombre. Cuire les edamame 4 min à l'eau bouillante.", "Sauce : soja, miel, gingembre râpé, maïzena et 3 cs d'eau."],
  {"poele": ["Couper la dinde en lamelles, la saisir 5 min à feu vif.", "Verser la sauce, laisser napper 1 min.", "Dresser les bols : riz, dinde, carottes, concombre, edamame et sésame."]})
R("galettes-dinde-epinards-chevre", "Galettes de sarrasin dinde, épinards et chèvre", ["poele"], 4, 25, ["sarrasin", "dinde", "crêpes"],
  ["Galettes de sarrasin|4|pc|b", "Escalopes de dinde|2|pc|v", "Pousses d'épinard|150|g|f", "Bûche de chèvre|100|g|c", "Œufs|4|pc|c", "Crème fraîche légère|50|ml|c"],
  ["Couper la dinde en petits dés, trancher le chèvre."],
  {"poele": ["Dorer la dinde 5 min, ajouter les épinards 2 min puis la crème.", "Réchauffer une galette, casser un œuf au centre et l'étaler.", "Ajouter dinde-épinards et chèvre, replier les bords quand le blanc est pris."]})

# ---------- Œufs, salades, soupes ----------
R("oeufs-brouilles-saumon-fume", "Œufs brouillés au saumon fumé et pain grillé", ["poele"], 2, 15, ["œufs", "saumon", "protéiné", "rapide"],
  ["Œufs|5|pc|c", "Saumon fumé|100|g|v", "Ciboulette|0.5|botte|f", "Beurre|10|g|c", "Pain de campagne|2|tranche|b"],
  ["Battre les œufs avec sel et poivre, couper le saumon en lanières."],
  {"poele": ["Faire fondre le beurre à feu doux, verser les œufs et remuer sans arrêt à la spatule 4 à 5 min.", "Retirer du feu quand ils sont encore crémeux, ajouter le saumon et la ciboulette.", "Servir sur le pain grillé."]}, type="ptitdej")
R("omelette-poulet-epinards-feta", "Omelette au poulet, épinards et feta", ["poele"], 2, 15, ["œufs", "poulet", "protéiné", "rapide"],
  ["Œufs|5|pc|c", "Poulet cuit (restes)|150|g|v", "Pousses d'épinard|80|g|f", "Feta|50|g|c", "Huile d'olive|1|cc|e"],
  ["Battre les œufs, effilocher le poulet, émietter la feta."],
  {"poele": ["Faire tomber les épinards 1 min dans la poêle huilée, ajouter le poulet.", "Verser les œufs, cuire à feu moyen en ramenant les bords vers le centre.", "Parsemer de feta, plier l'omelette en deux et servir."]})
R("oeufs-mimosa-thon", "Œufs mimosa au thon", ["poele"], 4, 25, ["œufs", "thon", "entrée"],
  ["Œufs|8|pc|c", "Thon au naturel en boîte|140|g|e", "Mayonnaise|2|cs|e", "Fromage blanc|50|g|c", "Moutarde|1|cc|e", "Ciboulette|0.5|botte|f", "Salade verte|0.5|pc|f"],
  ["Mélanger le thon égoutté avec la mayonnaise, le fromage blanc et la moutarde."],
  {"poele": ["Cuire les œufs 10 min dans l'eau bouillante, refroidir et écaler.", "Couper en deux, écraser les jaunes et les mélanger au thon.", "Garnir les blancs, parsemer de ciboulette, servir sur la salade."]}, type="entree")
R("salade-lyonnaise", "Salade lyonnaise (lardons, œuf poché, croûtons)", ["poele"], 4, 25, ["salade", "œufs", "bistrot"],
  ["Salade frisée|1|pc|f", "Lardons|200|g|v", "Œufs|4|pc|c", "Croûtons|60|g|b", "Vinaigre de vin|3|cs|e", "Huile de colza|3|cs|e", "Moutarde|1|cc|e"],
  ["Laver la salade. Préparer la vinaigrette : moutarde, 1 cs de vinaigre, huile, sel, poivre."],
  {"poele": ["Dorer les lardons à sec 6 min, ajouter les croûtons 1 min.", "Pocher les œufs 3 min dans une eau frémissante avec 2 cs de vinaigre.", "Mélanger salade et vinaigrette, ajouter lardons et croûtons chauds, poser un œuf poché par assiette."]})
R("soupe-oignon-gratinee", "Soupe à l'oignon gratinée", ["four", "mc"], 4, 60, ["soupe", "bistrot", "fromage", "hiver"],
  ["Oignons|800|g|f", "Beurre|30|g|c", "Farine|1|cs|e", "Vin blanc|100|ml|e", "Bouillon de bœuf|2|cube|e", "Baguette|0.5|pc|b", "Comté râpé|100|g|c"],
  ["Émincer finement les oignons."],
  {"four": ["Faire fondre les oignons au beurre 25 min à feu doux dans une cocotte jusqu'à ce qu'ils soient bien dorés.", "Saupoudrer de farine, déglacer au vin, ajouter les cubes et 1 l d'eau, cuire 15 min.", "Verser dans des bols allant au four, poser des tranches de pain grillé et le comté.", "Gratiner 5 min sous le grill du four."],
   "mc": ["Émincer les oignons 4 s / vitesse 4, ajouter le beurre : 20 min / 120 °C / sens inverse / vitesse 1, sans le gobelet.", "Ajouter farine, vin, cubes et 1 l d'eau : 15 min / 100 °C / sens inverse / vitesse 1.", "Verser dans des bols, ajouter pain et comté, gratiner 5 min sous le grill du four."]}, type="soupe")

# ---------- Quiches, tartes, cakes ----------
R("quiche-poulet-poireaux", "Quiche au poulet et aux poireaux", ["four", "air"], 6, 55, ["poulet", "poireau", "quiche", "tarte"],
  ["Pâte brisée|1|pc|c", "Blanc de poulet|300|g|v", "Poireaux|2|pc|f", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Lait|100|ml|c", "Emmental râpé|80|g|c"],
  ["Émincer les poireaux et les faire fondre 10 min à la poêle. Couper le poulet en dés et le dorer 5 min.", "Battre œufs, crème et lait, saler, poivrer."],
  {"four": ["Foncer le moule avec la pâte, piquer le fond.", "Répartir poireaux et poulet, verser l'appareil, parsemer d'emmental.", "Cuire 35 min à 190 °C."],
   "air": ["Foncer un moule de 20 cm qui rentre dans le panier, garnir et verser l'appareil.", "Cuire 25 min à 160 °C, couvert d'alu les 10 premières minutes."]})
R("tarte-oignons-lardons", "Tarte aux oignons et lardons", ["four"], 6, 60, ["tarte", "lardons", "alsacien"],
  ["Pâte brisée|1|pc|c", "Oignons|600|g|f", "Lardons|150|g|v", "Œufs|3|pc|c", "Crème fraîche légère|200|ml|c", "Beurre|15|g|c", "Muscade|0.25|cc|e"],
  ["Émincer les oignons et les faire fondre au beurre 20 min à feu doux sans les colorer. Dorer les lardons à part 5 min.", "Battre œufs et crème avec muscade, sel, poivre."],
  {"four": ["Foncer le moule, piquer le fond.", "Étaler oignons et lardons, verser l'appareil.", "Cuire 35 min à 190 °C jusqu'à ce que le dessus soit doré."]})
R("cake-jambon-emmental", "Cake salé jambon-emmental", ["four", "air"], 8, 55, ["cake", "jambon", "pique-nique"],
  ["Farine|200|g|e", "Levure chimique|1|sachet|e", "Œufs|3|pc|c", "Lait|100|ml|c", "Huile d'olive|80|ml|e", "Jambon blanc|4|tranche|v", "Emmental râpé|120|g|c", "Olives vertes|60|g|e"],
  ["Couper le jambon en dés, les olives en rondelles.", "Fouetter œufs, lait et huile, ajouter farine et levure, puis jambon, emmental et olives. Saler peu, poivrer."],
  {"four": ["Verser dans un moule à cake beurré.", "Cuire 45 min à 180 °C (la lame doit ressortir sèche)."],
   "air": ["Verser dans un petit moule à cake qui rentre dans le panier.", "Cuire 35 min à 160 °C en couvrant d'alu après 15 min."]})
R("cake-poulet-poivrons", "Cake salé poulet, poivrons et emmental", ["four", "air"], 8, 55, ["cake", "poulet", "pique-nique"],
  ["Farine|200|g|e", "Levure chimique|1|sachet|e", "Œufs|3|pc|c", "Lait|100|ml|c", "Huile d'olive|80|ml|e", "Blanc de poulet|250|g|v", "Poivron rouge|1|pc|f", "Emmental râpé|100|g|c", "Paprika|1|cc|e"],
  ["Couper poulet et poivron en petits dés, les faire revenir 6 min avec le paprika.", "Fouetter œufs, lait et huile, ajouter farine et levure, puis la garniture et l'emmental."],
  {"four": ["Verser dans un moule à cake beurré, cuire 45 min à 180 °C."],
   "air": ["Verser dans un petit moule à cake, cuire 35 min à 160 °C en couvrant d'alu après 15 min."]})
R("gratin-pates-poulet-epinards", "Gratin de pâtes au poulet et épinards", ["four"], 6, 45, ["poulet", "gratin", "pâtes"],
  ["Pâtes (penne)|400|g|e", "Blanc de poulet|500|g|v", "Pousses d'épinard|200|g|f", "Crème fraîche légère|200|ml|c", "Lait|200|ml|c", "Ail|1|gousse|f", "Mozzarella|125|g|c", "Parmesan râpé|40|g|c"],
  ["Cuire les pâtes 2 min de moins qu'indiqué. Couper le poulet en dés."],
  {"four": ["Dorer le poulet 5 min avec l'ail, ajouter les épinards jusqu'à ce qu'ils tombent.", "Mélanger pâtes, poulet, crème et lait dans un plat, saler, poivrer.", "Couvrir de mozzarella et parmesan, gratiner 20 min à 200 °C."]})
R("wraps-thon-avocat", "Wraps thon, avocat et crudités", ["sans"], 4, 15, ["thon", "wrap", "sans cuisson", "rapide"],
  ["Thon au naturel en boîte|280|g|e", "Avocat|2|pc|f", "Fromage frais|100|g|c", "Citron|1|pc|f", "Carottes|2|pc|f", "Salade verte|0.5|pc|f", "Maïs en boîte|100|g|e", "Tortillas|4|pc|b"],
  ["Écraser les avocats avec le jus du citron, sel et poivre. Râper les carottes, égoutter thon et maïs."],
  {"sans": ["Tartiner chaque tortilla de fromage frais puis d'avocat.", "Ajouter thon, carottes, maïs et salade.", "Rouler serré et couper en deux en biais."]})

if __name__ == "__main__":
    f = pathlib.Path(__file__).parent.parent / "data" / "recettes.json"
    base = json.loads(f.read_text())
    ids = {r["id"] for r in base}
    nouv = [r for r in L if r["id"] not in ids]
    base.extend(nouv)
    f.write_text(json.dumps(base, ensure_ascii=False, separators=(",", ":")))
    print(f"{len(nouv)} recettes ajoutées, total {len(base)}")
