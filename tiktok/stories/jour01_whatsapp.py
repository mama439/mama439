# Jan Koum, co-founder of WhatsApp (true story, widely reported, e.g. Forbes 2014)
THEME = {"accent": (37, 211, 102), "accent2": (150, 240, 185), "bg": (4, 12, 8), "glow": (10, 55, 30),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "jan · 16 ans")
SECOND = None
SCRIPT = [
    ("En 1992, un ado ukrainien arrive aux États-Unis avec sa mère.", "En mille neuf cent quatre-vingt-douze, un ado ukrainien arrive aux États-Unis, avec sa mère.",
     "Parti de zéro", ("none",), ["1992,", "ukrainien"]),
    ("Ils vivent grâce aux bons alimentaires.", "Ils vivent grâce aux bons alimentaires.",
     "Parti de zéro", ("card", "AIDE SOCIALE", ["Bons alimentaires", "pour manger."], "Mountain View, Californie"), ["bons", "alimentaires."]),
    ("Il s'appelle Jan. Il balaie le sol d'une épicerie pour aider.", "Il s'appelle Jan. Il balaie le sol d'une épicerie, pour aider.",
     "Jan", ("none",), ["Jan.", "balaie"]),
    ("Il apprend l'informatique tout seul, avec des livres d'occasion.", "Il apprend l'informatique tout seul, avec des livres d'occasion.",
     "Autodidacte", ("card", "APPRENDRE SEUL", ["Livres d'occasion", "+ des nuits entières."], "aucun professeur"), ["seul,", "occasion."]),
    ("En 2009, il crée une petite appli : WhatsApp.", "En deux mille neuf, il crée une petite appli : WhatsApp.",
     "WhatsApp", ("card", "2009 · NOUVELLE APPLI", ["WhatsApp"], "créée avec son ami Brian Acton"), ["2009,", "WhatsApp."]),
    ("En 2014, Facebook la rachète pour 19 milliards de dollars.", "En deux mille quatorze, Facebook la rachète, pour dix-neuf milliards de dollars.",
     "19 milliards $", ("count", "PRIX DE RACHAT", 0, 19000000000, " $"), ["19", "milliards"]),
    ("Il signe le contrat devant l'ancien bureau d'aide sociale où il faisait la queue.",
     "Et il signe le contrat, devant l'ancien bureau d'aide sociale, où il faisait la queue.",
     "La signature", ("card", "FÉVRIER 2014", ["Contrat signé devant", "l'ancien bureau d'aide."], "là où tout a commencé"), ["contrat", "queue."]),
    ("La leçon : ton point de départ ne décide pas de ton arrivée.", "La leçon : ton point de départ, ne décide pas de ton arrivée.",
     "La leçon", ("none",), ["leçon", "départ", "arrivée."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [5], "center_main": True}
DINGS = [0, 4, 5]
