# Phil Knight, co-founder of Nike (true story, widely documented incl. his memoir "Shoe Dog")
THEME = {"accent": (255, 115, 35), "accent2": (255, 180, 120), "bg": (8, 8, 10), "glow": (60, 30, 10),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "phil · coureur")
SECOND = None
SCRIPT = [
    ("En 1964, un jeune coureur vend des chaussures… depuis le coffre de sa voiture.",
     "En mille neuf cent soixante-quatre, un jeune coureur vend des chaussures, depuis le coffre de sa voiture.",
     "Le coffre", ("none",), ["1964,", "coffre"]),
    ("Avec son ancien entraîneur, ils mettent 500 dollars chacun.", "Avec son ancien entraîneur, ils mettent cinq cents dollars chacun.",
     "Le départ", ("count", "MISE DE DÉPART", 0, 1000, " $"), ["500", "chacun."]),
    ("Il s'appelle Phil Knight. Il importe des chaussures du Japon.", "Il s'appelle Phil Knight. Il importe des chaussures du Japon.",
     "Phil Knight", ("card", "1964 · OREGON", ["Chaussures importées", "du Japon."], "vendues sur les pistes d'athlé"), ["Phil", "Knight.", "Japon."]),
    ("En 1971, il lance sa propre marque.", "En mille neuf cent soixante et onze, il lance sa propre marque.",
     "Sa marque", ("none",), ["1971,", "marque."]),
    ("Pour le logo, il paie une étudiante… 35 dollars.", "Pour le logo, il paie une étudiante... trente-cinq dollars.",
     "35 $", ("count", "PRIX DU LOGO", 0, 35, " $"), ["logo,", "35", "dollars."]),
    ("Ce logo, c'est la virgule de Nike.", "Ce logo, c'est la virgule de Nike.",
     "Le logo", ("card", "1971 · LE SWOOSH", ["Le logo le plus", "connu du sport."], "dessiné par une étudiante"), ["virgule", "Nike."]),
    ("Aujourd'hui, Nike vaut des dizaines de milliards de dollars.", "Aujourd'hui, Nike vaut des dizaines de milliards de dollars.",
     "Nike aujourd'hui", ("count", "VALEUR DE NIKE", 0, 50000000000, " $+"), ["dizaines", "milliards"]),
    ("Et l'étudiante ? Il lui a offert des actions Nike pour la remercier.", "Et l'étudiante ? Il lui a offert des actions Nike, pour la remercier.",
     "Merci", ("card", "1983 · CADEAU", ["Des actions Nike", "pour la créatrice du logo."], "histoire vraie"), ["actions", "remercier."]),
    ("La leçon : commence petit, mais commence.", "La leçon : commence petit. Mais commence.",
     "La leçon", ("none",), ["leçon", "petit,", "commence."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [1], "burst": [6], "center_main": True}
DINGS = [0, 4, 6]
