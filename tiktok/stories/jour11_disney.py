# Walt Disney: Laugh-O-Gram bankruptcy (1923), Oswald lost (1928), Mickey born (true story, widely documented)
THEME = {"accent": (90, 165, 255), "accent2": (255, 215, 90), "bg": (4, 6, 16), "glow": (18, 30, 80),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "walt · dessinateur")
SECOND = None
SCRIPT = [
    ("En 1923, le premier studio d'un jeune dessinateur fait faillite.", "En mille neuf cent vingt-trois, le premier studio d'un jeune dessinateur fait faillite.",
     "La faillite", ("none",), ["1923,", "faillite."]),
    ("Il part pour Hollywood avec presque rien en poche.", "Il part pour Hollywood, avec presque rien en poche.",
     "Hollywood", ("card", "1923 · HOLLYWOOD", ["Une valise", "et presque rien."], "un nouveau départ"), ["Hollywood", "rien"]),
    ("Il crée un personnage à succès : Oswald, le lapin chanceux.", "Il crée un personnage à succès : Oswald, le lapin chanceux.",
     "Oswald", ("none",), ["succès", "Oswald,"]),
    ("Mais en 1928, son distributeur lui prend Oswald… et presque toute son équipe.", "Mais en mille neuf cent vingt-huit, son distributeur lui prend Oswald... et presque toute son équipe.",
     "La trahison", ("card", "1928 · LA TRAHISON", ["Oswald perdu.", "L'équipe partie."], "tout est à refaire"), ["1928,", "équipe."]),
    ("Dans le train du retour, il dessine une souris.", "Dans le train du retour, il dessine une souris.",
     "Le train", ("none",), ["train", "souris."]),
    ("Il s'appelle Walt Disney. La souris : Mickey.", "Il s'appelle Walt Disney. La souris : Mickey.",
     "Mickey", ("card", "1928 · MICKEY", ["Une souris", "qui va tout changer."], "le début d'un empire"), ["Walt", "Disney.", "Mickey."]),
    ("Aujourd'hui, Disney vaut plus de cent milliards de dollars.", "Aujourd'hui, Disney vaut plus de cent milliards de dollars.",
     "Disney aujourd'hui", ("count", "VALEUR DE DISNEY", 0, 100000000000, " $+"), ["cent", "milliards"]),
    ("La leçon : quand on te prend tout, il te reste tes idées.", "La leçon : quand on te prend tout, il te reste tes idées.",
     "La leçon", ("none",), ["leçon", "tout,", "idées."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
