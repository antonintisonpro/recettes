#!/usr/bin/env python3
"""Calcule les valeurs nutritionnelles de chaque recette de data/recettes.json.

Pour chaque ingrédient : quantité -> grammes (selon l'unité), puis valeurs
moyennes pour 100 g (ordres de grandeur des tables de composition françaises,
type Ciqual). Résultat ajouté à chaque recette dans le champ "n", par portion.

Usage : python3 scripts/nutrition.py          (met à jour le fichier)
        python3 scripts/nutrition.py --check  (liste les ingrédients inconnus)

Si un ingrédient est inconnu, ajoute-le dans ALIM ci-dessous.
"""
import json, re, sys, unicodedata, pathlib

F = pathlib.Path(__file__).resolve().parent.parent / "data" / "recettes.json"

# clé: (kcal, protéines, glucides, dont sucres, lipides, dont AG saturés, fibres, sel) pour 100 g
EPICE = (330, 12, 40, 3, 12, 2, 30, 0.1)
ALIM = {
    "saumon_fume": (180, 22, 0, 0, 10, 2, 0, 3),
    "saumon": (200, 20, 0, 0, 13, 2.5, 0, 0.1),
    "comte": (410, 28, 0, 0, 33, 21, 0, 0.8),
    "chevre_buche": (300, 18, 1, 1, 25, 17, 0, 1.2),
    "pate_feuilletee": (400, 6, 38, 2, 25, 12, 2, 1),
    "poulet_blanc": (110, 23.5, 0, 0, 1.8, 0.5, 0, 0.15),
    "poulet_cuisse_os": (140, 14, 0, 0, 9, 2.5, 0, 0.15),   # poids acheté, os compris
    "poulet_haut_sp": (120, 19, 0, 0, 5, 1.4, 0, 0.15),
    "poulet_ailes": (150, 13, 0, 0, 11, 3, 0, 0.15),
    "poulet_entier": (140, 14, 0, 0, 9, 2.6, 0, 0.15),
    "boeuf_hache5": (125, 21, 0, 0, 5, 2.2, 0, 0.17),
    "boeuf_hache15": (215, 18, 0, 0, 15, 6.5, 0, 0.18),
    "boeuf_braiser": (150, 21, 0, 0, 7, 3, 0, 0.15),
    "boeuf_maigre": (120, 22, 0, 0, 3.5, 1.4, 0, 0.15),
    "porc_filet": (115, 22, 0, 0, 3, 1, 0, 0.15),
    "porc_cote": (170, 17, 0, 0, 11, 4, 0, 0.15),
    "chair_saucisse": (280, 14, 1, 0.5, 25, 9, 0, 1.8),
    "saucisse": (270, 15, 1, 0.5, 23, 8.5, 0, 1.8),
    "lardons": (270, 15, 0.5, 0.5, 23, 8.5, 0, 2.2),
    "chorizo": (455, 24, 2, 1, 39, 14, 0, 4),
    "jambon": (110, 20, 1, 1, 3, 1, 0, 1.9),
    "veau": (130, 20, 0, 0, 5.5, 2, 0, 0.2),
    "thon": (115, 26, 0, 0, 1, 0.3, 0, 0.9),
    "oeuf": (140, 12.5, 0.5, 0.5, 9.8, 2.7, 0, 0.35),
    "jaune": (320, 16, 0.5, 0.5, 28, 8, 0, 0.1),
    "lait_demi": (46, 3.3, 4.8, 4.8, 1.6, 1, 0, 0.1),
    "lait_entier": (64, 3.2, 4.7, 4.7, 3.6, 2.3, 0, 0.1),
    "creme": (290, 2.4, 3, 3, 30, 20, 0, 0.08),
    "creme_legere": (160, 2.8, 4, 4, 15, 10, 0, 0.08),
    "beurre": (745, 0.7, 0.6, 0.6, 82, 55, 0, 0.05),
    "emmental": (380, 28, 0, 0, 30, 19, 0, 0.5),
    "parmesan": (400, 33, 0, 0, 29, 19, 0, 1.6),
    "mozzarella": (250, 18, 1, 1, 19, 13, 0, 0.5),
    "mascarpone": (400, 5, 4, 4, 40, 27, 0, 0.1),
    "cheddar": (400, 25, 0.5, 0.5, 33, 21, 0, 1.8),
    "reblochon": (330, 21, 0, 0, 27, 18, 0, 1.3),
    "yaourt": (60, 4, 5, 5, 3, 2, 0, 0.1),
    "fromage_blanc": (75, 7.5, 4, 4, 3, 2, 0, 0.1),
    "fromage_blanc0": (46, 7.5, 4, 4, 0.1, 0, 0, 0.1),
    "skyr": (60, 10, 4, 4, 0.2, 0.1, 0, 0.1),
    "pate_brisee": (420, 6, 45, 3, 24, 11, 2, 1),
    "riz": (350, 7, 77, 0.2, 0.6, 0.2, 1.4, 0),
    "riz_cuit": (130, 2.7, 28, 0, 0.3, 0.1, 0.4, 0),
    "pates": (355, 12.5, 71, 3, 1.5, 0.3, 3, 0),
    "nouilles": (360, 12, 72, 2, 1.5, 0.4, 3, 0.3),
    "semoule": (355, 12, 72, 1.5, 1.5, 0.3, 3.5, 0),
    "farine": (345, 10, 72, 1.5, 1.2, 0.2, 3, 0),
    "maizena": (350, 0.3, 86, 0, 0.1, 0, 0.9, 0),
    "avoine": (370, 13, 59, 1, 7, 1.2, 10, 0),
    "chapelure": (380, 12, 73, 5, 4, 1, 4, 1.3),
    "croutons": (430, 10, 65, 4, 14, 2, 4, 1.5),
    "pain_mie": (270, 8, 48, 6, 4, 1, 3, 1.1),
    "pain": (270, 9, 55, 3, 1.5, 0.3, 3, 1.3),
    "pain_burger": (280, 9, 48, 7, 5, 1, 2.5, 1.1),
    "tortilla": (300, 8, 50, 3, 7, 2, 3, 1.1),
    "galette": (180, 6, 35, 1, 1.5, 0.3, 3, 0.8),
    "biscuit_cuillere": (390, 8, 80, 50, 3.5, 1.2, 1, 0.2),
    "lentilles": (330, 24, 48, 1.5, 1.5, 0.2, 15, 0),
    "lentilles_corail": (340, 24, 51, 2, 1.5, 0.2, 11, 0),
    "haricots_rouges": (105, 8, 13, 0.5, 0.6, 0.1, 7, 0.6),
    "pois_chiches": (125, 7, 15, 0.5, 2.5, 0.3, 6, 0.6),
    "mais": (95, 3, 16, 4, 1.5, 0.2, 3, 0.5),
    "petits_pois": (75, 5.5, 9, 4, 0.4, 0.1, 5, 0),
    "pdt": (80, 2, 17, 0.8, 0.1, 0, 1.8, 0),
    "patate_douce": (86, 1.6, 18, 4, 0.1, 0, 3, 0.1),
    "carotte": (36, 0.8, 7, 5, 0.2, 0, 2.7, 0.1),
    "courgette": (17, 1.2, 2, 1.7, 0.3, 0, 1, 0),
    "poireau": (27, 1.5, 4, 2, 0.3, 0, 3, 0),
    "navet": (24, 0.9, 4, 3.5, 0.2, 0, 2, 0),
    "oignon": (40, 1.2, 7.5, 5, 0.2, 0, 1.5, 0),
    "ail": (130, 6, 22, 1, 0.5, 0, 4.5, 0),
    "poivron": (28, 0.9, 5, 4, 0.3, 0, 1.9, 0),
    "tomate": (18, 0.9, 3, 2.6, 0.2, 0, 1.2, 0),
    "tomates_conc": (25, 1.2, 4, 3.5, 0.2, 0, 1, 0.3),
    "coulis": (35, 1.5, 6, 5, 0.3, 0, 1.3, 0.5),
    "concentre": (85, 4.5, 14, 11, 0.5, 0, 4, 0.8),
    "champignon": (25, 3, 0.5, 0.3, 0.3, 0, 1.5, 0),
    "brocoli": (34, 3, 3, 1.5, 0.4, 0, 2.6, 0),
    "chou_fleur": (25, 2, 2.5, 2, 0.3, 0, 2, 0),
    "endive": (17, 1, 2.5, 1.5, 0.1, 0, 1, 0),
    "haricots_verts": (30, 2, 4, 2, 0.2, 0, 3, 0),
    "potiron": (26, 1, 5, 2.8, 0.1, 0, 1, 0),
    "epinard": (23, 2.9, 1.5, 0.4, 0.4, 0, 2.2, 0.2),
    "salade": (15, 1.3, 1.5, 1, 0.2, 0, 1.3, 0),
    "avocat": (160, 2, 2, 0.7, 15, 2.1, 6.7, 0),
    "citron": (30, 0.5, 3, 2.5, 0.2, 0, 0.3, 0),
    "citron_confit": (30, 0.5, 3, 2, 0.3, 0, 2, 4),
    "olives": (140, 1, 0.5, 0, 15, 2, 3, 3.5),
    "capres": (25, 2, 2, 0.4, 0.9, 0, 3, 7),
    "banane": (90, 1.2, 20, 15, 0.3, 0.1, 2, 0),
    "pomme": (53, 0.3, 12, 10, 0.2, 0, 1.8, 0),
    "fruits_rouges": (45, 1, 7, 5, 0.4, 0, 4, 0),
    "herbes": (30, 3, 2, 0.5, 0.6, 0, 3, 0),
    "epice": EPICE,
    "sel": (0, 0, 0, 0, 0, 0, 0, 100),
    "bouillon": (250, 10, 20, 5, 15, 7, 0, 50),
    "huile": (900, 0, 0, 0, 100, 15, 0, 0),
    "sucre": (400, 0, 100, 100, 0, 0, 0, 0),
    "miel": (320, 0.4, 80, 80, 0, 0, 0, 0),
    "chocolat": (550, 7, 40, 30, 38, 23, 9, 0),
    "cacao": (380, 20, 15, 1, 21, 13, 30, 0.1),
    "cafe": (1, 0.1, 0, 0, 0, 0, 0, 0),
    "vin_cuit": (30, 0.1, 1, 0.5, 0, 0, 0, 0),
    "lait_coco": (190, 1.8, 3, 2, 19, 17, 0, 0.05),
    "moutarde": (150, 7, 4, 2, 11, 0.7, 4, 5.7),
    "soja": (55, 8, 5, 1, 0, 0, 0, 14.5),
    "sauce_huitre": (100, 2, 22, 15, 0.3, 0, 0, 9),
    "sauce_grasse": (450, 2, 5, 3, 47, 7, 0, 2.5),
    "sesame": (600, 18, 12, 0.5, 50, 7, 12, 0),
    "whey": (380, 75, 8, 5, 6, 3, 1, 0.5),
    "levure_chimique": (100, 0, 25, 0, 0, 0, 0, 11),
    "neant": (0, 0, 0, 0, 0, 0, 0, 0),
    "dinde": (105, 24, 0, 0, 1, 0.3, 0, 0.15),
    "poulet_cuit": (165, 31, 0, 0, 3.6, 1, 0, 0.3),
    "porc_roti": (150, 22, 0, 0, 7, 2.5, 0, 0.15),
    "travers": (220, 14, 0, 0, 18, 6.5, 0, 0.15),
    "saucisse_strasbourg": (280, 12, 1, 0.5, 25, 10, 0, 2.1),
    "feta": (265, 14, 1, 1, 22, 15, 0, 2.7),
    "fromage_frais": (230, 7, 3, 3, 21, 14, 0, 0.8),
    "noix": (690, 15, 7, 3, 65, 6, 7, 0),
    "amandes": (600, 25, 7, 4, 53, 4, 12, 0),
    "beurre_cacahuete": (600, 25, 15, 6, 50, 9, 6, 1),
    "compote": (80, 0.3, 19, 17, 0.1, 0, 1.5, 0),
    "ananas_boite": (60, 0.4, 14, 14, 0.1, 0, 1, 0),
    "ketchup": (110, 1.5, 25, 22, 0.2, 0, 0.5, 2.5),
    "vinaigre": (20, 0, 0.5, 0, 0, 0, 0, 0),
    "sauce_bbq": (170, 1, 40, 33, 0.5, 0, 1, 2),
    "choucroute": (20, 1.2, 1.5, 0.5, 0.2, 0, 2.5, 1.5),
    "gelatine": (340, 85, 0, 0, 0, 0, 0, 0.5),
    "gnocchis": (150, 3.5, 32, 1, 0.5, 0.1, 2, 1),
    "quinoa": (360, 14, 60, 3, 6, 0.7, 7, 0),
    "haricots_blancs": (95, 7, 13, 0.5, 0.5, 0.1, 6, 0.6),
    "concombre": (13, 0.6, 2, 1.5, 0.1, 0, 0.6, 0),
    "aubergine": (21, 1, 3, 2.5, 0.2, 0, 2.5, 0),
    "pesto": (450, 5, 5, 2, 45, 7, 2, 2.5),
    "poire": (55, 0.4, 12, 10, 0.1, 0, 3, 0),
    "speculoos": (480, 5, 72, 38, 19, 8, 2, 1),
    "pate_pizza": (270, 8, 50, 3, 4, 0.6, 2.5, 1.2),
    "fajitas": (300, 8, 50, 15, 5, 1, 10, 20),
    "agneau": (190, 19, 0, 0, 12.5, 5.5, 0, 0.18),
    "agneau_hache": (230, 18, 0, 0, 17, 7.5, 0, 0.18),
    "agneau_cotelette": (240, 17, 0, 0, 19, 8.5, 0, 0.18),
    "merguez": (290, 15, 1.5, 0.5, 25, 10, 0, 2.2),
    "boeuf_entrecote": (190, 20, 0, 0, 12, 5, 0, 0.15),
    "veau_jarret": (110, 15, 0, 0, 5.5, 2, 0, 0.15),   # poids acheté, os compris
    "jambon_cru": (250, 26, 0.5, 0.5, 16, 5.5, 0, 5),
    "ricotta": (140, 9, 3.5, 3.5, 10, 6.5, 0, 0.3),
    "cidre": (40, 0.1, 4, 4, 0, 0, 0, 0),
    "biere": (45, 0.4, 3.5, 0.3, 0, 0, 0, 0),
    "corn_flakes": (380, 7, 84, 8, 1, 0.2, 3, 1.3),
    "chips_mais": (490, 7, 62, 1.5, 24, 3, 5, 1.2),
    "pruneaux": (240, 2.2, 57, 38, 0.4, 0, 7, 0),
    "edamame": (125, 11, 7, 2, 5.5, 0.7, 5, 0),
    "pousses_soja": (30, 3, 4, 2, 0.2, 0, 1.8, 0),
    "flageolets": (100, 7, 13, 0.5, 0.6, 0.1, 6, 0.6),
    "boulgour": (350, 12, 70, 0.5, 1.5, 0.3, 9, 0),
    "cacahuetes": (590, 26, 16, 4, 47, 7, 8, 0),
    "cajou": (580, 18, 30, 6, 46, 8, 3, 0),
    "celeri": (16, 0.7, 3, 1.8, 0.2, 0, 1.6, 0.2),
    "cornichons": (15, 1, 2, 1.5, 0.2, 0, 1.2, 2.5),
    "pain_epice": (330, 4, 75, 45, 1.5, 0.3, 2.5, 0.5),
}

# (motif sur le nom normalisé, clé, poids d'une pièce en g)
REGLES = [
    (r"os a moelle|bouquet garni|laurier|^vanille$|gousse de vanille|levure de boulanger|^eau$|origan|estragon|cognac", "neant", 0),
    (r"zeste|anis etoile|sauce worcestershire", "neant", 0),
    (r"jambon cru", "jambon_cru", 15),
    (r"paupiettes? de veau", "veau", 130),
    (r"jarret de veau", "veau_jarret", 0),
    (r"cotelettes? d.agneau", "agneau_cotelette", 70),
    (r"agneau hache", "agneau_hache", 0),
    (r"agneau", "agneau", 0),
    (r"merguez", "merguez", 60),
    (r"entrecote", "boeuf_entrecote", 0),
    (r"ricotta", "ricotta", 0),
    (r"cidre", "cidre", 0),
    (r"biere", "biere", 0),
    (r"corn flakes", "corn_flakes", 0),
    (r"chips de mais", "chips_mais", 0),
    (r"pruneau", "pruneaux", 0),
    (r"edamame", "edamame", 0),
    (r"pousses de soja", "pousses_soja", 0),
    (r"flageolet", "flageolets", 0),
    (r"boulgour", "boulgour", 0),
    (r"cacahuetes", "cacahuetes", 0),
    (r"cajou", "cajou", 0),
    (r"celeri", "celeri", 300),
    (r"cornichon", "cornichons", 10),
    (r"pain d.epice", "pain_epice", 0),
    (r"pains? pita", "pain_burger", 70),
    (r"baguette", "pain", 250),
    (r"cannelloni", "pates", 8),
    (r"vermicelle", "pates", 0),
    (r"mayonnaise", "sauce_grasse", 0),
    (r"fond de (veau|volaille)", "bouillon", 0),
    (r"saumon fume", "saumon_fume", 0),
    (r"saumon", "saumon", 0),
    (r"comte", "comte", 0),
    (r"chevre", "chevre_buche", 0),
    (r"pate feuilletee", "pate_feuilletee", 230),
    (r"tagliatelle", "pates", 0),
    (r"escalopes? de dinde", "dinde", 120),
    (r"dinde", "dinde", 0),
    (r"poulet cuit", "poulet_cuit", 0),
    (r"roti de porc", "porc_roti", 0),
    (r"travers", "travers", 0),
    (r"saucisses? de strasbourg", "saucisse_strasbourg", 50),
    (r"escalopes? de veau", "veau", 120),
    (r"beurre de cacahuete", "beurre_cacahuete", 0),
    (r"compote", "compote", 0),
    (r"ananas", "ananas_boite", 0),
    (r"ketchup", "ketchup", 0),
    (r"vinaigre", "vinaigre", 0),
    (r"sauce barbecue", "sauce_bbq", 0),
    (r"choucroute", "choucroute", 0),
    (r"gelatine", "gelatine", 0),
    (r"gnocchi", "gnocchis", 0),
    (r"quinoa", "quinoa", 0),
    (r"haricots blancs", "haricots_blancs", 0),
    (r"concombre", "concombre", 300),
    (r"aubergine", "aubergine", 300),
    (r"pesto", "pesto", 0),
    (r"poire", "poire", 160),
    (r"speculoos", "speculoos", 0),
    (r"pate a pizza", "pate_pizza", 260),
    (r"feta", "feta", 0),
    (r"fromage frais", "fromage_frais", 0),
    (r"^noix", "noix", 0),
    (r"amandes", "amandes", 0),
    (r"macaroni", "pates", 0),
    (r"vin blanc", "vin_cuit", 0),
    (r"poivre|genievre|tandoori|cajun", "epice", 0),
    (r"jaunes? d.oeuf", "jaune", 18),
    (r"(^|[^b])oeuf", "oeuf", 50),   # pas « boeuf »
    (r"blancs? de poulet|aiguillettes", "poulet_blanc", 150),
    (r"hauts de cuisse", "poulet_haut_sp", 100),
    (r"cuisses de poulet", "poulet_cuisse_os", 250),
    (r"ailes de poulet", "poulet_ailes", 60),
    (r"poulet entier", "poulet_entier", 1500),
    (r"steaks? haches? 5|boeuf hache 5", "boeuf_hache5", 100),
    (r"steaks? haches?|boeuf hache", "boeuf_hache15", 100),
    (r"boeuf a braiser|paleron", "boeuf_braiser", 0),
    (r"boeuf", "boeuf_maigre", 0),
    (r"filet mignon", "porc_filet", 0),
    (r"cotes de porc", "porc_cote", 180),
    (r"chair a saucisse", "chair_saucisse", 0),
    (r"saucisse", "saucisse", 120),
    (r"lardons", "lardons", 0),
    (r"chorizo", "chorizo", 0),
    (r"jambon", "jambon", 40),
    (r"veau", "veau", 0),
    (r"thon", "thon", 0),
    (r"lait de coco", "lait_coco", 0),
    (r"lait entier", "lait_entier", 0),
    (r"^lait", "lait_demi", 0),
    (r"creme fraiche legere", "creme_legere", 0),
    (r"creme", "creme", 0),
    (r"beurre", "beurre", 0),
    (r"emmental", "emmental", 0),
    (r"parmesan", "parmesan", 0),
    (r"mozzarella", "mozzarella", 0),
    (r"mascarpone", "mascarpone", 0),
    (r"cheddar", "cheddar", 20),
    (r"reblochon", "reblochon", 450),
    (r"yaourt", "yaourt", 125),
    (r"fromage blanc 0", "fromage_blanc0", 0),
    (r"fromage blanc", "fromage_blanc", 0),
    (r"skyr", "skyr", 0),
    (r"pate brisee", "pate_brisee", 230),
    (r"riz cuit", "riz_cuit", 0),
    (r"^riz", "riz", 0),
    (r"lasagne", "pates", 18),
    (r"nouilles", "nouilles", 0),
    (r"pates|spaghetti|coquillettes|penne", "pates", 0),
    (r"semoule", "semoule", 0),
    (r"farine", "farine", 0),
    (r"maizena", "maizena", 0),
    (r"avoine", "avoine", 0),
    (r"chapelure", "chapelure", 0),
    (r"crouton", "croutons", 0),
    (r"pain de mie", "pain_mie", 25),
    (r"pains? burger", "pain_burger", 60),
    (r"^pain", "pain", 250),
    (r"tortilla", "tortilla", 40),
    (r"galettes? de sarrasin", "galette", 50),
    (r"biscuits? cuillere", "biscuit_cuillere", 6),
    (r"lentilles corail", "lentilles_corail", 0),
    (r"lentilles", "lentilles", 0),
    (r"haricots rouges", "haricots_rouges", 0),
    (r"pois chiches", "pois_chiches", 0),
    (r"mais", "mais", 0),
    (r"petits pois", "petits_pois", 0),
    (r"patate douce", "patate_douce", 300),
    (r"grosses pommes de terre", "pdt", 250),
    (r"pommes? de terre", "pdt", 150),
    (r"carotte", "carotte", 100),
    (r"courgette", "courgette", 250),
    (r"poireau", "poireau", 150),
    (r"navet", "navet", 150),
    (r"oignons? nouveaux", "oignon", 20),
    (r"echalote", "oignon", 30),
    (r"oignon", "oignon", 100),
    (r"ail en poudre", "epice", 0),
    (r"^ail", "ail", 5),
    (r"poivron", "poivron", 160),
    (r"tomates? cerises", "tomate", 0),
    (r"tomates concassees", "tomates_conc", 0),
    (r"coulis", "coulis", 0),
    (r"concentre de tomate", "concentre", 0),
    (r"^tomate", "tomate", 120),
    (r"champignon", "champignon", 0),
    (r"brocoli", "brocoli", 400),
    (r"chou-fleur", "chou_fleur", 700),
    (r"endive", "endive", 120),
    (r"haricots verts", "haricots_verts", 0),
    (r"potiron", "potiron", 0),
    (r"epinard", "epinard", 0),
    (r"romaine", "salade", 250),
    (r"salade", "salade", 200),
    (r"avocat", "avocat", 150),
    (r"citron confit", "citron_confit", 40),
    (r"citron", "citron", 40),
    (r"olives", "olives", 0),
    (r"capres", "capres", 0),
    (r"banane", "banane", 120),
    (r"pomme", "pomme", 150),
    (r"fruits rouges", "fruits_rouges", 0),
    (r"basilic|coriandre|ciboulette|persil|menthe|aneth|sauge", "herbes", 0),
    (r"thym|romarin|colombo|herbes de provence|paprika|curry|cumin|curcuma|garam|ras el hanout|gingembre|cannelle|piment|muscade|epices chili|clous de girofle", "epice", 0),
    (r"epices fajitas", "fajitas", 0),
    (r"^sel", "sel", 0),
    (r"bouillon", "bouillon", 0),
    (r"huile", "huile", 0),
    (r"sucre|edulcorant", "sucre", 0),
    (r"miel", "miel", 0),
    (r"chocolat noir|pepites de chocolat", "chocolat", 0),
    (r"cacao", "cacao", 0),
    (r"cafe", "cafe", 0),
    (r"vin rouge", "vin_cuit", 0),
    (r"moutarde", "moutarde", 0),
    (r"sauce soja", "soja", 0),
    (r"sauce huitre", "sauce_huitre", 0),
    (r"sauce cesar|sauce burger|vinaigrette", "sauce_grasse", 0),
    (r"sesame", "sesame", 0),
    (r"whey", "whey", 0),
    (r"levure chimique", "levure_chimique", 0),
]

# grammes par unité (par défaut) ; certaines clés ont leur propre valeur
UNITE = {"g": 1, "ml": 1, "cs": 15, "cc": 5, "pincee": 0.5, "gousse": 5, "botte": 10,
         "cube": 10, "feuille": 0, "sachet": 11, "pot": 125, "tranche": 25}
SPECIAL = {
    ("huile", "ml"): 0.92, ("huile", "cs"): 13, ("huile", "pot"): 115,
    ("sucre", "cs"): 12, ("sucre", "pot"): 110, ("farine", "cs"): 10, ("farine", "pot"): 70,
    ("miel", "cs"): 20, ("miel", "cc"): 7, ("cacao", "cs"): 6, ("soja", "cs"): 16,
    ("sauce_huitre", "cs"): 18, ("sesame", "cs"): 9, ("epice", "cc"): 2, ("epice", "cs"): 6,
    ("epice", "botte"): 3, ("fajitas", "sachet"): 30, ("levure_chimique", "cc"): 4,
    ("jambon", "tranche"): 40, ("jambon_cru", "tranche"): 15, ("pain_epice", "tranche"): 30, ("cornichons", "pc"): 10, ("sauce_grasse", "cs"): 15, ("cheddar", "tranche"): 20, ("pain", "tranche"): 30, ("gelatine", "feuille"): 2, ("pesto", "cs"): 15, ("ketchup", "cs"): 17, ("sauce_bbq", "cs"): 18, ("yaourt", "pot"): 125,
}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("œ", "oe")


def cle(nom):
    n = norm(nom).replace("œ", "oe")
    for motif, k, piece in REGLES:
        if re.search(motif, n):
            return k, piece
    return None, 0


def grammes(k, piece, q, u):
    if u == "pc":
        return q * piece
    f = SPECIAL.get((k, u), UNITE.get(norm(u)))
    if f is None:
        return None
    return q * f


def calcule(r):
    tot = [0.0] * 8
    inconnus = []
    for nom, q, u, _ in r["ing"]:
        k, piece = cle(nom)
        g = grammes(k, piece, q, u) if k else None
        if k is None or g is None:
            inconnus.append(f"{nom} ({u})")
            continue
        v = ALIM[k]
        for i in range(8):
            tot[i] += v[i] * g / 100
    p = r["p"] or 1
    par = [x / p for x in tot]
    n = {
        "kcal": round(par[0]), "prot": round(par[1], 1), "gluc": round(par[2], 1),
        "sucres": round(par[3], 1), "lip": round(par[4], 1), "ags": round(par[5], 1),
        "fib": round(par[6], 1), "sel": round(par[7], 2),
    }
    return n, inconnus


def main():
    data = json.loads(F.read_text(encoding="utf-8"))
    manque = {}
    for r in data:
        n, inc = calcule(r)
        for x in inc:
            manque.setdefault(x, []).append(r["id"])
        r["n"] = n
        r["kcal"] = n["kcal"]
        r["prot"] = round(n["prot"])
    if manque:
        print("Ingrédients inconnus (à ajouter dans scripts/nutrition.py) :")
        for x, ids in manque.items():
            print(" -", x, "->", ", ".join(ids))
    if "--check" in sys.argv:
        sys.exit(1 if manque else 0)
    export = {"alim": ALIM, "regles": [[m, k, pc] for m, k, pc in REGLES], "unite": UNITE,
              "special": [[k, u, v] for (k, u), v in SPECIAL.items()]}
    (F.parent / "nutrition.json").write_text(json.dumps(export, ensure_ascii=False), encoding="utf-8")
    F.write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in data) + "\n]\n", encoding="utf-8")
    print(f"{len(data)} recettes mises à jour.")


if __name__ == "__main__":
    main()
