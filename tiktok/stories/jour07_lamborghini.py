# Ferruccio Lamborghini vs Enzo Ferrari (true story; Ferrari's reply is the famous anecdote told by Lamborghini)
THEME = {"accent": (215, 175, 60), "accent2": (245, 215, 120), "bg": (8, 8, 6), "glow": (55, 45, 12),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "ferruccio · industriel")
SECOND = None
SCRIPT = [
    ("Dans les années 1950, un homme fait fortune… en fabriquant des tracteurs.", "Dans les années cinquante, un homme fait fortune... en fabriquant des tracteurs.",
     "Les tracteurs", ("none",), ["fortune…", "tracteurs."]),
    ("Il roule en Ferrari. Mais sa Ferrari tombe souvent en panne.", "Il roule en Ferrari. Mais sa Ferrari tombe souvent en panne.",
     "La panne", ("none",), ["Ferrari.", "panne."]),
    ("Il va voir Enzo Ferrari en personne pour se plaindre.", "Il va voir Enzo Ferrari en personne, pour se plaindre.",
     "Maranello", ("card", "MARANELLO · ITALIE", ["Rendez-vous avec", "Enzo Ferrari."], "le patron de Ferrari"), ["Enzo", "plaindre."]),
    ("Selon la légende, Ferrari lui répond : occupe-toi de tes tracteurs.", "Selon la légende, Ferrari lui répond : occupe-toi de tes tracteurs.",
     "La réponse", ("card", "LA RÉPONSE", ["« Occupe-toi de", "tes tracteurs. »"], "selon la légende"), ["légende,", "tracteurs."]),
    ("Vexé, il décide de construire sa propre voiture de sport.", "Vexé, il décide de construire sa propre voiture de sport.",
     "Vexé", ("none",), ["Vexé,", "propre"]),
    ("Il s'appelle Ferruccio Lamborghini. En 1963, il crée sa marque.", "Il s'appelle Ferruccio Lamborghini. En mille neuf cent soixante-trois, il crée sa marque.",
     "Lamborghini", ("card", "1963 · LAMBORGHINI", ["Une nouvelle marque", "de voitures de sport."], "près de Bologne, Italie"), ["Lamborghini.", "1963,"]),
    ("Quelques années plus tard, sa Miura devient une légende.", "Quelques années plus tard, sa Miura devient une légende.",
     "La Miura", ("card", "1966 · MIURA", ["Une des voitures", "les plus mythiques."], "le taureau était lancé"), ["Miura", "légende."]),
    ("La leçon : quand on te sous-estime, réponds par des résultats.", "La leçon : quand on te sous-estime, réponds par des résultats.",
     "La leçon", ("none",), ["leçon", "sous-estime,", "résultats."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
