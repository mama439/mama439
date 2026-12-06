# Henry Ford (true story, widely documented)
THEME = {"accent": (70, 130, 235), "accent2": (220, 222, 232), "bg": (4, 6, 14), "glow": (15, 28, 70),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "henry · ingénieur")
SECOND = None
SCRIPT = [
    ("Fils de fermier, il bricole des moteurs la nuit.", "Fils de fermier, il bricole des moteurs, la nuit.",
     "Le fermier", ("none",), ["fermier,", "moteurs"]),
    ("En 1896, il construit sa première voiture dans un petit atelier.", "En mille huit cent quatre-vingt-seize, il construit sa première voiture, dans un petit atelier.",
     "L'atelier", ("card", "1896 · DETROIT", ["Sa première voiture,", "faite à la main."], "le Quadricycle"), ["1896,", "voiture"]),
    ("Sa première entreprise automobile fait faillite.", "Sa première entreprise automobile fait faillite.",
     "Échec n°1", ("none",), ["première", "faillite."]),
    ("La deuxième ne marche pas non plus. Il la quitte.", "La deuxième ne marche pas non plus. Il la quitte.",
     "Échec n°2", ("none",), ["deuxième", "quitte."]),
    ("En 1903, il essaie une troisième fois.", "En mille neuf cent trois, il essaie une troisième fois.",
     "3e essai", ("card", "1903 · TROISIÈME ESSAI", ["Une nouvelle", "entreprise."], "il ne lâche rien"), ["1903,", "troisième"]),
    ("Il s'appelle Henry Ford. Son idée : une voiture que tout le monde peut acheter.", "Il s'appelle Henry Ford. Son idée : une voiture, que tout le monde peut acheter.",
     "Henry Ford", ("none",), ["Henry", "Ford.", "acheter."]),
    ("Avec la chaîne de montage, fabriquer une voiture passe de 12 heures à environ 1 h 30.",
     "Avec la chaîne de montage, fabriquer une voiture passe de douze heures, à environ une heure et demie.",
     "La chaîne", ("card", "1913 · LA CHAÎNE", ["12 h → 1 h 30", "par voiture."], "la production de masse"), ["chaîne", "12", "1"]),
    ("Plus de 15 millions de Ford T sont vendues.", "Plus de quinze millions de Ford T, sont vendues.",
     "La Ford T", ("count", "FORD T VENDUES", 0, 15000000, " +"), ["15", "millions"]),
    ("La leçon : un échec, c'est juste un brouillon.", "La leçon : un échec, c'est juste un brouillon.",
     "La leçon", ("none",), ["leçon", "échec,", "brouillon."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3, 4], [5, 6], [7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 4, 7]
