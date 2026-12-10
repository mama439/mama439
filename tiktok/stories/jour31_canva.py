# Melanie Perkins / Canva: taught design software at uni, 100+ investor rejections, launched 2013, valued ~40B$ (2021) (widely documented)
THEME = {"accent": (0, 196, 204), "accent2": (125, 42, 232), "bg": (6, 8, 12), "glow": (8, 40, 48),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("woman", "melanie · étudiante")
SECOND = None
SCRIPT = [
    ("À 19 ans, elle donne des cours de logiciels de design.", "À dix-neuf ans, elle donne des cours de logiciels de design.",
     "19 ans", ("none",), ["19", "design."]),
    ("Elle voit ses élèves galérer pendant des semaines.", "Elle voit ses élèves galérer, pendant des semaines.",
     "Le problème", ("none",), ["galérer"]),
    ("Son idée : un outil de design simple, pour tout le monde.", "Son idée : un outil de design simple, pour tout le monde.",
     "L'idée", ("card", "L'IDÉE", ["Le design", "pour tout le monde."], "en ligne"), ["simple,"]),
    ("Elle cherche des investisseurs. Plus de 100 lui disent non.", "Elle cherche des investisseurs. Plus de cent, lui disent non.",
     "100 refus", ("count", "REFUS D'INVESTISSEURS", 0, 100, "+"), ["100", "non."]),
    ("Elle retravaille son pitch, encore et encore.", "Elle retravaille son pitch, encore, et encore.",
     "Le pitch", ("none",), ["encore"]),
    ("En 2013, elle lance enfin Canva.", "En deux mille treize, elle lance enfin Canva.",
     "Canva", ("card", "LANCEMENT", ["Canva", ""], "2013"), ["Canva."]),
    ("Aujourd'hui, des millions de personnes l'utilisent chaque mois.", "Aujourd'hui, des millions de personnes l'utilisent chaque mois.",
     "Des millions", ("none",), ["millions"]),
    ("Et Canva a été valorisée à 40 milliards de dollars.", "Et Canva a été valorisée à quarante milliards de dollars.",
     "40 milliards $", ("count", "VALORISATION", 0, 40000000000, " $"), ["40", "milliards"]),
    ("La leçon : un non, c'est juste un pitch à améliorer.", "La leçon : un non, c'est juste un pitch à améliorer.",
     "La leçon", ("none",), ["leçon", "améliorer."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [3, 5, 7]
