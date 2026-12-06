# Ole Kirk Christiansen and LEGO (true story, widely documented)
THEME = {"accent": (235, 35, 45), "accent2": (255, 210, 0), "bg": (12, 5, 5), "glow": (70, 15, 15),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "ole · menuisier")
SECOND = None
SCRIPT = [
    ("Dans les années 1930, un menuisier danois perd presque tous ses clients.", "Dans les années trente, un menuisier danois perd presque tous ses clients.",
     "Le menuisier", ("none",), ["menuisier", "clients."]),
    ("C'est la crise. Plus personne n'achète de meubles.", "C'est la crise. Plus personne n'achète de meubles.",
     "La crise", ("card", "ANNÉES 1930 · DANEMARK", ["La crise", "vide son atelier."], "Billund"), ["crise.", "meubles."]),
    ("Alors il fabrique… des jouets en bois.", "Alors il fabrique... des jouets en bois.",
     "Les jouets", ("none",), ["jouets", "bois."]),
    ("Il appelle son entreprise LEGO : « leg godt », jouer bien.", "Il appelle son entreprise LEGO : leg godt, jouer bien.",
     "LEGO", ("card", "LEGO", ["« Leg godt »", "= jouer bien."], "en danois"), ["LEGO", "jouer", "bien."]),
    ("En 1942, un incendie détruit son atelier.", "En mille neuf cent quarante-deux, un incendie détruit son atelier.",
     "L'incendie", ("card", "1942 · L'INCENDIE", ["L'atelier", "part en fumée."], "tout est à refaire"), ["1942,", "incendie"]),
    ("Il reconstruit tout.", "Il reconstruit tout.",
     "Reconstruire", ("none",), ["reconstruit"]),
    ("Puis il passe au plastique : de petites briques qui s'emboîtent.", "Puis il passe au plastique : de petites briques, qui s'emboîtent.",
     "Les briques", ("none",), ["plastique", "briques"]),
    ("Il s'appelle Ole Kirk Christiansen. Aujourd'hui, LEGO est l'un des plus grands fabricants de jouets du monde.",
     "Il s'appelle Ole Kirk Christiansen. Aujourd'hui, LEGO est l'un des plus grands fabricants de jouets du monde.",
     "Aujourd'hui", ("card", "AUJOURD'HUI", ["L'un des plus grands", "fabricants de jouets."], "né d'un atelier en crise"), ["Ole", "LEGO", "monde."]),
    ("La leçon : construis brique par brique.", "La leçon : construis, brique par brique.",
     "La leçon", ("none",), ["leçon", "brique"]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5, 6], [7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 4, 7]
