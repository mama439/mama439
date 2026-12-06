# Part 4: Kristoffer Koch, Oslo (true story, widely reported in 2013)
THEME = {"accent": (40, 210, 140), "accent2": (140, 240, 190), "bg": (4, 14, 10), "glow": (10, 60, 40)}
MAIN = ("laszlo", "kristoffer · étudiant")
SECOND = None
SCRIPT = [
    ("En 2009, un étudiant norvégien achète des bitcoins…", "En deux mille neuf, un étudiant norvégien achète des bitcoins.",
     "27 $ de bitcoins", ("count", "ACHETÉS POUR ENVIRON 27 $", 0, 5000, " ₿"), ["2009,", "norvégien"]),
    ("pour environ 27 dollars. Juste pour son mémoire.", "Pour environ vingt-sept dollars. Juste pour son mémoire.",
     "27 $ de bitcoins", ("card", "MÉMOIRE DE FIN D'ÉTUDES · 2009", ["Le chiffrement et", "la monnaie numérique."], "— Kristoffer, Oslo"), ["27", "mémoire."]),
    ("Il s'appelle Kristoffer. Et il les oublie complètement.", "Il s'appelle Kristoffer. Et il les oublie, complètement.",
     "L'oubli", ("none",), ["Kristoffer.", "oublie"]),
    ("Quatre ans plus tard, il entend parler du Bitcoin aux infos.", "Quatre ans plus tard, il entend parler du Bitcoin aux infos.",
     "2013", ("card", "INFOS · 2013", ["Le Bitcoin explose !"], "flash spécial"), ["Quatre", "infos."]),
    ("Il retrouve son mot de passe. Il ouvre son portefeuille…", "Il retrouve son mot de passe. Il ouvre son portefeuille.",
     "Le portefeuille", ("key", "MOT DE PASSE RETROUVÉ"), ["mot", "passe.", "portefeuille…"]),
    ("Ses 27 dollars valent maintenant environ 886 000 dollars.", "Ses vingt-sept dollars valent maintenant, environ huit cent quatre-vingt-six mille dollars.",
     "27 $ → 886 000 $", ("count", "VALEUR EN 2013", 27, 886000, " $"), ["886 000", "dollars."]),
    ("Avec une partie, il s'achète un appartement à Oslo.", "Avec une partie, il s'achète un appartement à Oslo.",
     "L'appartement", ("card", "OSLO · 2013", ["Appartement acheté", "avec des bitcoins."], "histoire vraie"), ["appartement", "Oslo."]),
    ("La leçon : un petit pas aujourd'hui peut tout changer demain.", "La leçon : un petit pas aujourd'hui, peut tout changer demain.",
     "La leçon", ("none",), ["leçon", "petit", "demain."]),
    ("Abonne-toi pour la partie 5.", "Abonne-toi, pour la partie cinq.", "Partie 5 ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [0, 1], "burst": [5], "center_main": True}
DINGS = [0, 5, 6]
