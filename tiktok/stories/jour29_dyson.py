# James Dyson: 5,127 prototypes over ~5 years, rejected by manufacturers, G-Force sold in Japan, DC01 (1993), billionaire (widely documented)
THEME = {"accent": (235, 190, 40), "accent2": (130, 70, 190), "bg": (8, 6, 10), "glow": (50, 36, 10),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("james", "james · inventeur")
SECOND = None
SCRIPT = [
    ("Son aspirateur perd sa puissance dès que le sac se remplit.", "Son aspirateur perd sa puissance, dès que le sac se remplit.",
     "Le problème", ("none",), ["puissance"]),
    ("Alors il décide d'inventer un aspirateur sans sac.", "Alors il décide d'inventer un aspirateur, sans sac.",
     "L'idée", ("card", "L'IDÉE", ["Un aspirateur", "sans sac."], "1979"), ["sans", "sac."]),
    ("Prototype après prototype, ça ne marche pas.", "Prototype après prototype, ça ne marche pas.",
     "Échec", ("none",), ["marche"]),
    ("Il en fabrique 5 127. Pendant cinq ans.", "Il en fabrique cinq mille cent vingt-sept. Pendant cinq ans.",
     "5 127", ("count", "PROTOTYPES", 0, 5127, ""), ["5", "127.", "cinq"]),
    ("Puis les grandes marques refusent toutes son invention.", "Puis les grandes marques refusent toutes son invention.",
     "Refusé", ("card", "LA RÉPONSE", ["« Non merci. »", ""], "les fabricants"), ["refusent"]),
    ("Elles gagnent trop d'argent en vendant des sacs.", "Elles gagnent trop d'argent, en vendant des sacs.",
     "Les sacs", ("none",), ["sacs."]),
    ("Alors il lance sa propre marque : Dyson.", "Alors il lance sa propre marque : Dyson.",
     "Dyson", ("none",), ["Dyson."]),
    ("En deux ans, il devient l'aspirateur le plus vendu du Royaume-Uni.", "En deux ans, il devient l'aspirateur le plus vendu du Royaume-Uni.",
     "N°1", ("card", "EN 2 ANS", ["Le plus vendu", "du Royaume-Uni"], "Dyson DC01"), ["plus", "vendu"]),
    ("La leçon : chaque échec te rapproche de celui qui marche.", "La leçon : chaque échec te rapproche, de celui qui marche.",
     "La leçon", ("none",), ["leçon", "échec"]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [3, 4, 7]
