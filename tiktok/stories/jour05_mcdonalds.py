# Ray Kroc and McDonald's (true story, widely documented)
THEME = {"accent": (255, 199, 44), "accent2": (255, 120, 90), "bg": (12, 8, 4), "glow": (70, 45, 8),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "ray · 52 ans")
SECOND = None
SCRIPT = [
    ("En 1954, un vendeur de 52 ans vend des machines à milkshakes.", "En mille neuf cent cinquante-quatre, un vendeur de cinquante-deux ans vend des machines à milkshakes.",
     "Le vendeur", ("none",), ["1954,", "52", "milkshakes."]),
    ("Un petit restaurant de Californie lui en commande huit d'un coup.", "Un petit restaurant de Californie lui en commande huit, d'un coup.",
     "La commande", ("card", "1954 · CALIFORNIE", ["8 machines", "commandées d'un coup."], "San Bernardino"), ["huit", "coup."]),
    ("Intrigué, il y va. Il découvre un service ultra rapide.", "Intrigué, il y va. Il découvre un service ultra rapide.",
     "La découverte", ("none",), ["Intrigué,", "rapide."]),
    ("C'est le restaurant des frères McDonald.", "C'est le restaurant des frères McDonald.",
     "Les frères", ("card", "McDONALD'S", ["Burgers servis", "en quelques secondes."], "les frères McDonald"), ["McDonald."]),
    ("Il s'appelle Ray Kroc. Il leur propose d'ouvrir des restaurants partout.", "Il s'appelle Ray Kroc. Il leur propose d'ouvrir des restaurants partout.",
     "Ray Kroc", ("none",), ["Ray", "Kroc.", "partout."]),
    ("En 1961, il leur rachète tout pour 2,7 millions de dollars.", "En mille neuf cent soixante et un, il leur rachète tout, pour deux virgule sept millions de dollars.",
     "Le rachat", ("count", "PRIX DU RACHAT · 1961", 0, 2700000, " $"), ["1961,", "2,7", "millions"]),
    ("Aujourd'hui, McDonald's compte des dizaines de milliers de restaurants.", "Aujourd'hui, McDonald's compte des dizaines de milliers de restaurants.",
     "Aujourd'hui", ("card", "AUJOURD'HUI", ["Des dizaines de milliers", "de restaurants."], "dans plus de 100 pays"), ["dizaines", "milliers"]),
    ("La leçon : repère ce que les autres ne voient pas.", "La leçon : repère ce que les autres, ne voient pas.",
     "La leçon", ("none",), ["leçon", "repère", "voient"]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [5], "burst": [6], "center_main": True}
DINGS = [0, 5, 6]
