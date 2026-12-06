# Amancio Ortega and Zara (true story, widely documented)
THEME = {"accent": (235, 228, 215), "accent2": (205, 165, 120), "bg": (8, 7, 6), "glow": (45, 38, 30),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "amancio · coursier")
SECOND = None
SCRIPT = [
    ("Fils d'un cheminot espagnol, il quitte l'école à 14 ans.", "Fils d'un cheminot espagnol, il quitte l'école à quatorze ans.",
     "14 ans", ("none",), ["cheminot", "14"]),
    ("Il devient coursier pour un fabricant de chemises.", "Il devient coursier, pour un fabricant de chemises.",
     "Le coursier", ("card", "LA COROGNE · ESPAGNE", ["Coursier", "pour une chemiserie."], "son premier travail"), ["coursier", "chemises."]),
    ("Il observe tout : les tissus, les prix, les clients.", "Il observe tout : les tissus, les prix, les clients.",
     "Il observe", ("none",), ["observe", "clients."]),
    ("Avec sa femme, il fabrique des peignoirs dans leur salon.", "Avec sa femme, il fabrique des peignoirs, dans leur salon.",
     "Le salon", ("none",), ["femme,", "salon."]),
    ("En 1975, il ouvre sa première boutique.", "En mille neuf cent soixante-quinze, il ouvre sa première boutique.",
     "Zara", ("card", "1975 · ZARA", ["Première boutique", "à La Corogne."], "Espagne"), ["1975,", "boutique."]),
    ("Son idée : repérer les tendances et les mettre en magasin en quelques semaines.", "Son idée : repérer les tendances, et les mettre en magasin en quelques semaines.",
     "Son idée", ("card", "SON IDÉE", ["Les tendances", "en quelques semaines."], "la mode rapide"), ["tendances", "semaines."]),
    ("Il s'appelle Amancio Ortega. Sa marque : Zara.", "Il s'appelle Amancio Ortega. Sa marque : Zara.",
     "Amancio", ("none",), ["Amancio", "Zara."]),
    ("En 2015, il devient, brièvement, l'homme le plus riche du monde.", "En deux mille quinze, il devient, brièvement, l'homme le plus riche du monde.",
     "Le sommet", ("card", "2015 · FORBES", ["L'homme le plus riche", "du monde, brièvement."], "devant Bill Gates"), ["2015,", "riche", "monde."]),
    ("La leçon : la vitesse bat la perfection.", "La leçon : la vitesse, bat la perfection.",
     "La leçon", ("none",), ["leçon", "vitesse", "perfection."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 4, 7]
