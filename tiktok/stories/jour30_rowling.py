# J.K. Rowling: single mother on benefits, 12 publisher rejections, Bloomsbury 1997, 500M+ books, Forbes billionaire (widely documented)
THEME = {"accent": (210, 170, 70), "accent2": (120, 30, 40), "bg": (8, 6, 8), "glow": (50, 34, 14),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("woman", "joanne · autrice")
SECOND = None
SCRIPT = [
    ("Elle est mère célibataire, au chômage, et vit des aides sociales.", "Elle est mère célibataire, au chômage, et vit des aides sociales.",
     "Au chômage", ("none",), ["chômage"]),
    ("Le soir, elle écrit un livre sur un jeune sorcier.", "Le soir, elle écrit un livre, sur un jeune sorcier.",
     "Le livre", ("card", "LE MANUSCRIT", ["Un jeune", "sorcier."], "Édimbourg"), ["sorcier."]),
    ("Elle l'envoie aux éditeurs. Refusé.", "Elle l'envoie aux éditeurs. Refusé.",
     "Refusé", ("none",), ["Refusé."]),
    ("12 éditeurs disent non.", "Douze éditeurs, disent non.",
     "12 refus", ("count", "REFUS D'ÉDITEURS", 0, 12, ""), ["12", "non."]),
    ("Puis un petit éditeur accepte, presque par hasard.", "Puis un petit éditeur accepte, presque par hasard.",
     "Oui", ("card", "LA RÉPONSE", ["« Oui. »", ""], "1997"), ["accepte"]),
    ("Le livre s'appelle Harry Potter.", "Le livre s'appelle : Harry Potter.",
     "Harry Potter", ("none",), ["Harry", "Potter."]),
    ("La saga se vend à plus de 500 millions d'exemplaires.", "La saga se vend à plus de cinq cents millions d'exemplaires.",
     "500 millions", ("count", "LIVRES VENDUS", 0, 500000000, ""), ["500", "millions"]),
    ("Et elle devient milliardaire, selon Forbes.", "Et elle devient milliardaire, selon Forbes.",
     "Milliardaire", ("card", "FORBES", ["Milliardaire", "grâce à un livre"], "partie de rien"), ["milliardaire,"]),
    ("La leçon : douze non ne valent pas un seul oui.", "La leçon : douze non, ne valent pas un seul oui.",
     "La leçon", ("none",), ["leçon", "oui."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [3, 4, 7]
