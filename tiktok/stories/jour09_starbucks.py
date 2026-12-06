# Howard Schultz and Starbucks (true story, widely documented incl. his book "Pour It Into Your Heart")
THEME = {"accent": (0, 180, 115), "accent2": (140, 230, 190), "bg": (4, 12, 8), "glow": (8, 55, 35),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "howard · brooklyn")
SECOND = None
SCRIPT = [
    ("Il grandit dans un logement social à Brooklyn.", "Il grandit dans un logement social, à Brooklyn.",
     "Brooklyn", ("none",), ["logement", "Brooklyn."]),
    ("À 7 ans, son père se blesse au travail… et perd tout, sans assurance.", "À sept ans, son père se blesse au travail... et perd tout, sans assurance.",
     "Le père", ("card", "BROOKLYN · ANNÉES 60", ["Un père blessé,", "sans assurance."], "un souvenir qui le marque"), ["7", "assurance."]),
    ("Il devient le premier de sa famille à aller à l'université.", "Il devient le premier de sa famille, à aller à l'université.",
     "L'université", ("card", "UNIVERSITÉ", ["Premier de sa famille", "à faire des études."], "grâce à une bourse sportive"), ["premier", "université."]),
    ("En 1982, il rejoint une petite boutique de café : Starbucks.", "Au début des années quatre-vingt, il rejoint une petite boutique de café : Starbucks.",
     "Starbucks", ("card", "1982 · SEATTLE", ["Starbucks :", "4 boutiques de café."], "il s'occupe du marketing"), ["1982,", "Starbucks."]),
    ("En Italie, il découvre les bars à expresso. Ses patrons ne veulent pas suivre.", "En Italie, il découvre les bars à expresso. Ses patrons ne veulent pas suivre.",
     "L'Italie", ("none",), ["Italie,", "expresso.", "suivre."]),
    ("Alors il part… et crée son propre café.", "Alors il part... et crée son propre café.",
     "Son café", ("none",), ["part…", "propre"]),
    ("En 1987, il rachète Starbucks pour 3,8 millions de dollars.", "En mille neuf cent quatre-vingt-sept, il rachète Starbucks, pour trois virgule huit millions de dollars.",
     "Le rachat", ("count", "PRIX DU RACHAT · 1987", 0, 3800000, " $"), ["1987,", "3,8", "millions"]),
    ("Il s'appelle Howard Schultz. Il offre une assurance santé à ses employés, même à temps partiel.",
     "Il s'appelle Howard Schultz. Il offre une assurance santé à ses employés, même à temps partiel.",
     "Ses employés", ("card", "SES EMPLOYÉS", ["Assurance santé,", "même à temps partiel."], "en pensant à son père"), ["Howard", "assurance", "partiel."]),
    ("Aujourd'hui, Starbucks compte des dizaines de milliers de cafés.", "Aujourd'hui, Starbucks compte des dizaines de milliers de cafés.",
     "Aujourd'hui", ("card", "AUJOURD'HUI", ["Des dizaines de milliers", "de cafés Starbucks."], "dans le monde entier"), ["dizaines", "milliers"]),
    ("La leçon : ton passé peut devenir ta force. Abonne-toi pour la prochaine histoire.", "La leçon : ton passé, peut devenir ta force. Abonne-toi, pour la prochaine histoire.",
     "La leçon", ("none",), ["leçon", "passé", "force.", "Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8], [9]]
STAGE = {"second": [], "pile": [6], "burst": [8], "center_main": True}
DINGS = [0, 6, 8]
