# Mark Cuban (true story, widely documented; early anecdotes as told by Cuban himself)
THEME = {"accent": (0, 120, 225), "accent2": (190, 200, 215), "bg": (3, 6, 14), "glow": (8, 30, 70),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "mark · 12 ans")
SECOND = None
SCRIPT = [
    ("À 12 ans, il veut des baskets. Son père lui dit : gagne l'argent toi-même.", "À douze ans, il veut des baskets. Son père lui dit : gagne l'argent toi-même.",
     "Les baskets", ("none",), ["12", "baskets.", "toi-même."]),
    ("Alors il vend des sacs-poubelle en porte-à-porte.", "Alors il vend des sacs-poubelle, en porte-à-porte.",
     "Porte-à-porte", ("card", "PITTSBURGH", ["Des sacs-poubelle", "en porte-à-porte."], "son premier business, selon lui"), ["sacs-poubelle", "porte-à-porte."]),
    ("Plus tard, il se fait virer d'un magasin d'informatique.", "Plus tard, il se fait virer d'un magasin d'informatique.",
     "Viré", ("none",), ["virer", "informatique."]),
    ("Alors il crée sa propre entreprise… et la revend 6 millions de dollars.", "Alors il crée sa propre entreprise... et la revend six millions de dollars.",
     "6 millions $", ("count", "PREMIÈRE REVENTE", 0, 6000000, " $"), ["propre", "6", "millions"]),
    ("Puis il lance un site pour écouter la radio et le sport sur Internet.", "Puis il lance un site, pour écouter la radio et le sport sur Internet.",
     "Le site", ("none",), ["site", "Internet."]),
    ("En 1999, Yahoo le rachète pour 5,7 milliards de dollars.", "Quelques années plus tard, Yahoo le rachète, pour cinq virgule sept milliards de dollars.",
     "Yahoo", ("count", "RACHAT PAR YAHOO · 1999", 0, 5700000000, " $"), ["1999,", "5,7", "milliards"]),
    ("Il s'appelle Mark Cuban. Il s'offre même une équipe de basket NBA.", "Il s'appelle Mark Cuban. Il s'offre même une équipe de basket, en NBA.",
     "La NBA", ("card", "2000 · NBA", ["Il rachète les", "Dallas Mavericks."], "Mark Cuban"), ["Mark", "Cuban.", "NBA."]),
    ("La leçon : si on te dit non, crée ton propre oui.", "La leçon : si on te dit non, crée ton propre oui.",
     "La leçon", ("none",), ["leçon", "non,", "oui."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [3], "burst": [5], "center_main": True}
DINGS = [0, 3, 5]
