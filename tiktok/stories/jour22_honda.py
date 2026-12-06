# Soichiro Honda (true story, widely documented)
THEME = {"accent": (230, 35, 45), "accent2": (230, 230, 238), "bg": (12, 5, 6), "glow": (65, 12, 16),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "soichiro · mécanicien")
SECOND = None
SCRIPT = [
    ("Il fabrique des pièces de moteur. Son premier gros client, Toyota, les refuse.", "Il fabrique des pièces de moteur. Son premier gros client, Toyota, les refuse.",
     "Le refus", ("none",), ["moteur.", "refuse."]),
    ("Pas assez bonnes. Alors il retourne à l'école pour apprendre.", "Pas assez bonnes. Alors il retourne à l'école, pour apprendre.",
     "L'école", ("none",), ["école", "apprendre."]),
    ("Pendant la guerre, son usine est bombardée.", "Pendant la guerre, son usine est bombardée.",
     "La guerre", ("card", "GUERRE · JAPON", ["Son usine", "bombardée."], "tout est à refaire"), ["guerre,", "bombardée."]),
    ("Puis un tremblement de terre détruit ce qu'il en reste.", "Puis un tremblement de terre, détruit ce qu'il en reste.",
     "Le séisme", ("card", "1945 · SÉISME", ["Ce qu'il reste", "s'effondre."], "il repart de zéro"), ["tremblement", "reste."]),
    ("Après la guerre, plus d'essence, plus de voitures. Il fixe de petits moteurs sur des vélos.", "Après la guerre, plus d'essence, plus de voitures. Il fixe de petits moteurs sur des vélos.",
     "Les vélos", ("none",), ["essence,", "moteurs", "vélos."]),
    ("Tout le monde en veut.", "Tout le monde en veut.",
     "Le succès", ("none",), ["veut."]),
    ("Il s'appelle Soichiro Honda. En 1948, il crée Honda.", "Il s'appelle Soichiro Honda. En mille neuf cent quarante-huit, il crée Honda.",
     "Honda", ("card", "1948 · HONDA", ["Sa propre", "entreprise."], "Japon"), ["Soichiro", "1948,", "Honda."]),
    ("Quelques années plus tard, Honda devient le premier fabricant de motos au monde.", "Quelques années plus tard, Honda devient le premier fabricant de motos au monde.",
     "N°1", ("card", "LE N°1", ["Premier fabricant", "de motos au monde."], "en quelques années"), ["premier", "motos"]),
    ("La leçon : même quand tout s'écroule, tu peux reconstruire.", "La leçon : même quand tout s'écroule, tu peux reconstruire.",
     "La leçon", ("none",), ["leçon", "écroule,", "reconstruire."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 3, 7]
