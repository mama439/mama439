# Ingvar Kamprad, founder of IKEA (true story, widely documented)
THEME = {"accent": (255, 205, 0), "accent2": (110, 160, 255), "bg": (4, 8, 18), "glow": (15, 35, 80),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "ingvar · 5 ans")
SECOND = None
SCRIPT = [
    ("À 5 ans, un petit garçon suédois vend des allumettes à ses voisins.", "À cinq ans, un petit garçon suédois vend des allumettes à ses voisins.",
     "Les allumettes", ("none",), ["5", "allumettes"]),
    ("Il les achète en gros… et les revend un peu plus cher.", "Il les achète en gros... et les revend un peu plus cher.",
     "Le business", ("card", "SUÈDE · ANNÉES 1930", ["Acheter en gros,", "revendre au détail."], "son premier business"), ["gros…", "cher."]),
    ("Puis il vend des graines, des stylos, des cartes de Noël.", "Puis il vend des graines, des stylos, des cartes de Noël.",
     "Tout se vend", ("none",), ["graines,", "stylos,", "Noël."]),
    ("À 17 ans, il crée sa propre entreprise.", "À dix-sept ans, il crée sa propre entreprise.",
     "17 ans", ("card", "1943 · 17 ANS", ["Sa propre", "entreprise."], "Småland, Suède"), ["17", "entreprise."]),
    ("Il s'appelle Ingvar Kamprad. Son entreprise : IKEA.", "Il s'appelle Ingvar Kamprad. Son entreprise : IKEA.",
     "IKEA", ("card", "I · K · E · A", ["Ingvar Kamprad,", "sa ferme, son village."], "les initiales qui disent tout"), ["Ingvar", "IKEA."]),
    ("Un jour, un employé démonte les pieds d'une table pour la mettre dans une voiture.", "Un jour, un employé démonte les pieds d'une table, pour la mettre dans une voiture.",
     "L'idée", ("none",), ["démonte", "voiture."]),
    ("Les meubles en kit sont nés.", "Les meubles en kit, sont nés.",
     "Le kit", ("card", "LE KIT", ["Des meubles à plat,", "moins chers à livrer."], "l'idée qui change tout"), ["kit", "nés."]),
    ("Aujourd'hui, IKEA a des centaines de magasins dans le monde.", "Aujourd'hui, IKEA a des centaines de magasins dans le monde.",
     "IKEA aujourd'hui", ("count", "MAGASINS IKEA", 0, 400, " +"), ["centaines", "monde."]),
    ("La leçon : chaque petite vente t'apprend le business.", "La leçon : chaque petite vente, t'apprend le business.",
     "La leçon", ("none",), ["leçon", "petite", "business."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [1], "burst": [7], "center_main": True}
DINGS = [0, 4, 7]
