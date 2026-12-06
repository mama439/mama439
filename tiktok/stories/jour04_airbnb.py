# Airbnb — Brian Chesky & Joe Gebbia (true story, widely documented)
THEME = {"accent": (255, 90, 95), "accent2": (255, 160, 165), "bg": (12, 6, 8), "glow": (70, 20, 28),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "brian · designer")
SECOND = None
SCRIPT = [
    ("En 2007, deux colocataires ne peuvent plus payer leur loyer.", "En deux mille sept, deux colocataires ne peuvent plus payer leur loyer.",
     "Le loyer", ("none",), ["2007,", "loyer."]),
    ("Alors ils gonflent trois matelas dans leur salon… et les louent.", "Alors ils gonflent trois matelas dans leur salon... et les louent.",
     "L'idée", ("card", "2007 · SAN FRANCISCO", ["3 matelas gonflables", "+ petit-déjeuner."], "Air Bed & Breakfast"), ["matelas", "louent."]),
    ("Leurs premiers clients paient 80 dollars la nuit.", "Leurs premiers clients paient quatre-vingts dollars la nuit.",
     "80 $", ("count", "PRIX PAR NUIT", 0, 80, " $"), ["80", "dollars"]),
    ("Ils s'appellent Brian et Joe. Les investisseurs se moquent d'eux.", "Ils s'appellent Brian et Joe. Les investisseurs se moquent d'eux.",
     "Brian & Joe", ("none",), ["Brian", "Joe.", "moquent"]),
    ("Pour survivre, ils vendent… des boîtes de céréales.", "Pour survivre, ils vendent... des boîtes de céréales.",
     "Les céréales", ("card", "2008 · CÉRÉALES", ["Obama O's", "et Cap'n McCain's"], "40 $ la boîte"), ["survivre,", "céréales."]),
    ("Ils gagnent environ 30 000 dollars. Assez pour continuer.", "Ils gagnent environ trente mille dollars. Assez pour continuer.",
     "30 000 $", ("count", "GAGNÉS AVEC LES CÉRÉALES", 0, 30000, " $"), ["30 000", "continuer."]),
    ("Leur idée s'appelle Airbnb.", "Leur idée s'appelle Airbnb.",
     "Airbnb", ("card", "AIRBNB", ["Des millions de", "logements dans le monde."], "née de 3 matelas"), ["Airbnb."]),
    ("Aujourd'hui, l'entreprise vaut des dizaines de milliards de dollars.", "Aujourd'hui, l'entreprise vaut des dizaines de milliards de dollars.",
     "Airbnb aujourd'hui", ("count", "VALEUR D'AIRBNB", 0, 50000000000, " $+"), ["dizaines", "milliards"]),
    ("La leçon : ta galère d'aujourd'hui peut devenir ton idée à un milliard.", "La leçon : ta galère d'aujourd'hui, peut devenir ton idée à un milliard.",
     "La leçon", ("none",), ["leçon", "galère", "milliard."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [5], "burst": [7], "center_main": True}
DINGS = [0, 2, 7]
