# Harland "Colonel" Sanders, founder of KFC (true story, widely documented)
THEME = {"accent": (235, 50, 45), "accent2": (255, 150, 130), "bg": (14, 5, 5), "glow": (70, 15, 12),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "harland · plus de 60 ans")
SECOND = None
SCRIPT = [
    ("À plus de 60 ans, un homme voit son restaurant mourir.", "À plus de soixante ans, un homme voit son restaurant mourir.",
     "Tout perdu", ("none",), ["60", "mourir."]),
    ("Une nouvelle autoroute passe loin de chez lui. Plus aucun client.", "Une nouvelle autoroute passe loin de chez lui. Plus aucun client.",
     "Tout perdu", ("card", "ANNÉES 1950 · KENTUCKY", ["Nouvelle autoroute", "= plus de clients."], "Corbin, Kentucky"), ["autoroute", "client."]),
    ("Il s'appelle Harland Sanders. Il n'a presque plus rien.", "Il s'appelle Harland Sanders. Il n'a presque plus rien.",
     "Harland Sanders", ("none",), ["Harland", "Sanders.", "rien."]),
    ("Sa première pension de retraite : 105 dollars.", "Sa première pension de retraite : cent cinq dollars.",
     "105 $", ("count", "PREMIÈRE PENSION", 0, 105, " $"), ["105", "dollars."]),
    ("Alors il prend sa voiture et sa recette de poulet frit.", "Alors il prend sa voiture, et sa recette de poulet frit.",
     "La recette", ("card", "RECETTE SECRÈTE", ["11 herbes", "et épices."], "poulet frit du Kentucky"), ["voiture", "poulet"]),
    ("Il va de restaurant en restaurant pour la vendre.", "Il va de restaurant en restaurant, pour la vendre.",
     "Sur la route", ("none",), ["restaurant", "vendre."]),
    ("En 1964, il revend son entreprise pour 2 millions de dollars.", "En mille neuf cent soixante-quatre, il revend son entreprise pour deux millions de dollars.",
     "2 millions $", ("count", "PRIX DE VENTE · 1964", 0, 2000000, " $"), ["1964,", "millions"]),
    ("Son nom ? KFC. Kentucky Fried Chicken.", "Son nom ? K F C. Kentucky Fried Chicken.",
     "KFC", ("card", "AUJOURD'HUI", ["Des milliers de", "restaurants KFC."], "dans le monde entier"), ["KFC."]),
    ("La leçon : il n'est jamais trop tard pour commencer.", "La leçon : il n'est jamais trop tard, pour commencer.",
     "La leçon", ("none",), ["leçon", "jamais", "tard"]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [3], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
