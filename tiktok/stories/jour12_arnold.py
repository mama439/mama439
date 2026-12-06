# Arnold Schwarzenegger: bricklaying business + real estate made him a millionaire before Hollywood (widely documented)
THEME = {"accent": (255, 95, 60), "accent2": (215, 215, 225), "bg": (8, 8, 10), "glow": (50, 30, 25),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "arnold · 21 ans")
SECOND = None
SCRIPT = [
    ("En 1968, un jeune Autrichien arrive en Amérique, avec presque rien.", "En mille neuf cent soixante-huit, un jeune Autrichien arrive en Amérique, avec presque rien.",
     "L'arrivée", ("none",), ["1968,", "Autrichien", "rien."]),
    ("Il parle à peine anglais. Mais il a un rêve : Hollywood.", "Il parle à peine anglais. Mais il a un rêve : Hollywood.",
     "Le rêve", ("none",), ["anglais.", "Hollywood."]),
    ("En attendant, il monte une entreprise de maçonnerie avec un ami.", "En attendant, il monte une entreprise de maçonnerie, avec un ami.",
     "La maçonnerie", ("card", "LOS ANGELES", ["Une entreprise", "de maçonnerie."], "avec son ami Franco"), ["maçonnerie", "ami."]),
    ("Chaque dollar gagné, il le place dans l'immobilier.", "Chaque dollar gagné, il le place dans l'immobilier.",
     "L'immobilier", ("card", "L'IMMOBILIER", ["Il achète", "des immeubles."], "au lieu de tout dépenser"), ["dollar", "immobilier."]),
    ("Avant même d'être une star, il est déjà millionnaire.", "Avant même d'être une star, il est déjà millionnaire.",
     "Millionnaire", ("count", "SA FORTUNE AVANT HOLLYWOOD", 0, 1000000, " $+"), ["star,", "millionnaire."]),
    ("Il s'appelle Arnold Schwarzenegger.", "Il s'appelle Arnold Schwarzenegger.",
     "Arnold", ("none",), ["Arnold", "Schwarzenegger."]),
    ("Ensuite : Conan, Terminator… et même gouverneur de Californie.", "Ensuite : Conan, Terminator... et même gouverneur de Californie.",
     "La suite", ("card", "LA SUITE", ["Conan, Terminator,", "gouverneur de Californie."], "tout ce qu'il visait"), ["Terminator…", "gouverneur"]),
    ("La leçon : ne compte jamais sur un seul revenu.", "La leçon : ne compte jamais, sur un seul revenu.",
     "La leçon", ("none",), ["leçon", "seul", "revenu."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [3], "burst": [4], "center_main": True}
DINGS = [0, 4, 6]
