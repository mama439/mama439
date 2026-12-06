# Michael Dell (true story, widely documented)
THEME = {"accent": (0, 135, 215), "accent2": (150, 205, 245), "bg": (3, 8, 14), "glow": (8, 35, 65),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "michael · 19 ans")
SECOND = None
SCRIPT = [
    ("En 1984, un étudiant de 19 ans transforme sa chambre en atelier.", "En mille neuf cent quatre-vingt-quatre, un étudiant de dix-neuf ans transforme sa chambre en atelier.",
     "La chambre", ("none",), ["19", "atelier."]),
    ("Il achète des ordinateurs, les améliore, et les revend moins cher.", "Il achète des ordinateurs, les améliore, et les revend moins cher.",
     "L'atelier", ("card", "1984 · TEXAS", ["Une chambre", "d'étudiant."], "son premier atelier"), ["améliore,", "cher."]),
    ("Il démarre avec seulement 1 000 dollars.", "Il démarre avec seulement mille dollars.",
     "1 000 $", ("count", "POUR DÉMARRER", 0, 1000, " $"), ["1 000", "dollars."]),
    ("Ses parents veulent qu'il devienne médecin. Lui quitte la fac.", "Ses parents veulent qu'il devienne médecin. Lui, quitte la fac.",
     "La fac", ("none",), ["médecin.", "quitte"]),
    ("Son idée : vendre directement aux clients, sans magasin.", "Son idée : vendre directement aux clients, sans magasin.",
     "Son idée", ("card", "SON IDÉE", ["Pas de magasin.", "Direct au client."], "moins cher, plus rapide"), ["directement", "magasin."]),
    ("Il s'appelle Michael Dell.", "Il s'appelle Michael Dell.",
     "Michael Dell", ("none",), ["Michael", "Dell."]),
    ("À 27 ans, il devient le plus jeune patron d'une entreprise du Fortune 500.", "À vingt-sept ans, il devient le plus jeune patron d'une entreprise du Fortune cinq cents.",
     "27 ans", ("card", "1992 · 27 ANS", ["Plus jeune patron", "du Fortune 500."], "Dell Computer"), ["27", "jeune", "patron"]),
    ("La leçon : commence là où tu es, avec ce que tu as.", "La leçon : commence là où tu es, avec ce que tu as.",
     "La leçon", ("none",), ["leçon", "commence", "as."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [2], "burst": [6], "center_main": True}
DINGS = [0, 2, 6]
