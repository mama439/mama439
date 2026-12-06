# Ralph Lauren (true story, widely documented)
THEME = {"accent": (110, 150, 235), "accent2": (215, 190, 130), "bg": (4, 6, 14), "glow": (14, 24, 60),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "ralph · vendeur")
SECOND = None
SCRIPT = [
    ("Il grandit dans le Bronx, à New York, dans une famille modeste.", "Il grandit dans le Bronx, à New York, dans une famille modeste.",
     "Le Bronx", ("none",), ["Bronx,", "modeste."]),
    ("Enfant, il économise pour s'acheter des vêtements chics.", "Enfant, il économise, pour s'acheter des vêtements chics.",
     "Le style", ("none",), ["économise,", "chics."]),
    ("Il n'a jamais fait d'école de mode. Il commence comme vendeur de cravates.", "Il n'a jamais fait d'école de mode. Il commence comme vendeur de cravates.",
     "Les cravates", ("card", "NEW YORK", ["Vendeur", "de cravates."], "aucune école de mode"), ["jamais", "cravates."]),
    ("Il dessine ses propres cravates, plus larges, plus colorées.", "Il dessine ses propres cravates, plus larges, plus colorées.",
     "Ses cravates", ("none",), ["propres", "colorées."]),
    ("À la fin des années 60, il lance sa marque : Polo.", "À la fin des années soixante, il lance sa marque : Polo.",
     "Polo", ("card", "1967 · POLO", ["Sa propre marque", "de cravates."], "le début de l'empire"), ["Polo."]),
    ("Puis des chemises, des costumes, des parfums…", "Puis des chemises, des costumes, des parfums...",
     "L'empire", ("none",), ["chemises,", "parfums…"]),
    ("Il s'appelle Ralph Lauren. Aujourd'hui, il est milliardaire.", "Il s'appelle Ralph Lauren. Aujourd'hui, il est milliardaire.",
     "Milliardaire", ("count", "SA FORTUNE", 0, 1000000000, " $+"), ["Ralph", "Lauren.", "milliardaire."]),
    ("La leçon : tu n'as pas besoin de diplôme pour avoir du style.", "La leçon : tu n'as pas besoin de diplôme, pour avoir du style.",
     "La leçon", ("none",), ["leçon", "diplôme", "style."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 4, 6]
