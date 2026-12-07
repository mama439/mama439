# Netflix vs Blockbuster (true story, widely documented: Hastings' late-fee anecdote, the 2000 Blockbuster meeting)
THEME = {"accent": (229, 9, 20), "accent2": (40, 90, 200), "bg": (8, 4, 5), "glow": (60, 10, 12),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "reed · fondateur")
SECOND = None
SCRIPT = [
    ("Un jour, il rend un film en retard au vidéoclub.", "Un jour, il rend un film en retard, au vidéoclub.",
     "Le retard", ("none",), ["retard"]),
    ("Amende : 40 dollars. Il est furieux.", "Amende : quarante dollars. Il est furieux.",
     "40 $", ("count", "L'AMENDE DE RETARD", 0, 40, " $"), ["40", "furieux."]),
    ("Alors il se dit : et si on louait des films sans aucune amende ?", "Alors il se dit : et si on louait des films, sans aucune amende ?",
     "L'idée", ("card", "L'IDÉE", ["Louer des films", "sans amende."], "par la poste"), ["amende"]),
    ("Il lance Netflix : des DVD envoyés par la poste.", "Il lance Netflix : des DVD envoyés par la poste.",
     "Netflix", ("none",), ["Netflix", "poste."]),
    ("En 2000, il propose à Blockbuster de racheter Netflix pour 50 millions de dollars.",
     "En deux mille, il propose au géant Blockbuster, de racheter Netflix pour cinquante millions de dollars.",
     "50 millions $", ("count", "PRIX PROPOSÉ À BLOCKBUSTER", 0, 50000000, " $"), ["Blockbuster", "50", "millions"]),
    ("Blockbuster refuse. Ils trouvent l'idée ridicule.", "Blockbuster refuse. Ils trouvent l'idée ridicule.",
     "Refusé", ("card", "LA RÉPONSE", ["« Non merci. »", ""], "Blockbuster"), ["refuse.", "ridicule."]),
    ("Dix ans plus tard, Blockbuster fait faillite.", "Dix ans plus tard, Blockbuster fait faillite.",
     "Faillite", ("none",), ["faillite."]),
    ("Et Netflix vaut aujourd'hui des centaines de milliards.", "Et Netflix vaut aujourd'hui, des centaines de milliards.",
     "Netflix", ("card", "AUJOURD'HUI", ["Des centaines", "de milliards $"], "et des millions d'abonnés"), ["centaines", "milliards."]),
    ("La leçon : un problème qui t'énerve, c'est peut-être ton idée à un milliard.", "La leçon : un problème qui t'énerve, c'est peut-être ton idée à un milliard.",
     "La leçon", ("none",), ["leçon", "milliard."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [1, 4, 7]
