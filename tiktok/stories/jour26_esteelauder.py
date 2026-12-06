# Estée Lauder (true story, widely documented; the Galeries Lafayette perfume anecdote is a well-known legend)
THEME = {"accent": (150, 175, 230), "accent2": (225, 200, 150), "bg": (5, 6, 14), "glow": (25, 30, 70),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("woman", "estée · vendeuse")
SECOND = None
SCRIPT = [
    ("Fille d'immigrés à New York, elle grandit au-dessus de la quincaillerie de son père.", "Fille d'immigrés à New York, elle grandit au-dessus de la quincaillerie de son père.",
     "New York", ("none",), ["immigrés", "quincaillerie"]),
    ("Son oncle est chimiste. Il fabrique des crèmes pour la peau.", "Son oncle est chimiste. Il fabrique des crèmes pour la peau.",
     "L'oncle", ("card", "QUEENS · NEW YORK", ["Les crèmes", "de son oncle chimiste."], "le début de tout"), ["chimiste.", "crèmes"]),
    ("Elle les vend partout : dans les salons de coiffure, les hôtels, chez les amies.", "Elle les vend partout : dans les salons de coiffure, les hôtels, chez les amies.",
     "Partout", ("none",), ["vend", "partout"]),
    ("Son secret : offrir des échantillons gratuits. Les clientes reviennent.", "Son secret : offrir des échantillons gratuits. Les clientes reviennent.",
     "Le secret", ("card", "SON SECRET", ["Des échantillons", "gratuits."], "essayer, c'est adopter"), ["échantillons", "reviennent."]),
    ("Avec son mari, elle crée sa marque à son nom : Estée Lauder.", "Avec son mari, elle crée sa marque, à son nom : Estée Lauder.",
     "Estée Lauder", ("none",), ["marque", "Estée", "Lauder."]),
    ("Selon la légende, à Paris, elle renverse son parfum par terre dans un grand magasin… pour que tout le monde le sente.",
     "Selon la légende, à Paris, elle renverse son parfum par terre dans un grand magasin... pour que tout le monde le sente.",
     "Paris", ("card", "PARIS", ["Du parfum renversé", "dans le magasin."], "selon la légende"), ["légende,", "parfum", "sente."]),
    ("Aujourd'hui, son entreprise est un empire mondial de la beauté.", "Aujourd'hui, son entreprise est un empire mondial de la beauté.",
     "L'empire", ("card", "AUJOURD'HUI", ["Un empire mondial", "de la beauté."], "née de crèmes faites maison"), ["empire", "beauté."]),
    ("La leçon : fais goûter ton produit. La qualité se vend toute seule.", "La leçon : fais goûter ton produit. La qualité se vend toute seule.",
     "La leçon", ("none",), ["leçon", "produit.", "seule."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
