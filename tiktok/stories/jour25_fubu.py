# Daymond John and FUBU (true story, widely documented)
THEME = {"accent": (255, 170, 30), "accent2": (240, 240, 245), "bg": (10, 8, 4), "glow": (60, 40, 8),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "daymond · serveur")
SECOND = None
SCRIPT = [
    ("À New York, un jeune serveur veut un bonnet à la mode. Trop cher.", "À New York, un jeune serveur veut un bonnet à la mode. Trop cher.",
     "Le bonnet", ("none",), ["serveur", "cher."]),
    ("Alors avec sa mère, il apprend à les coudre lui-même.", "Alors avec sa mère, il apprend à les coudre, lui-même.",
     "La couture", ("card", "QUEENS · NEW YORK", ["Des bonnets", "cousus à la maison."], "avec sa mère"), ["mère,", "coudre"]),
    ("Il en vend 80 en une journée, dans la rue.", "Il en vend quatre-vingts en une journée, dans la rue.",
     "80 bonnets", ("count", "BONNETS VENDUS EN UN JOUR", 0, 80, ""), ["80", "rue."]),
    ("Il lance une marque avec ses amis : FUBU. « Pour nous, par nous. »", "Il lance une marque avec ses amis : FUBU. Pour nous, par nous.",
     "FUBU", ("card", "FUBU", ["For Us,", "By Us."], "« pour nous, par nous »"), ["FUBU.", "nous."]),
    ("Pour financer la marque, sa mère hypothèque sa maison.", "Pour financer la marque, sa mère hypothèque sa maison.",
     "La maison", ("count", "HYPOTHÈQUE DE LA MAISON", 0, 100000, " $"), ["mère", "maison."]),
    ("La maison devient l'usine. Le salon, l'atelier.", "La maison devient l'usine. Le salon, l'atelier.",
     "L'usine", ("none",), ["usine.", "atelier."]),
    ("Il s'appelle Daymond John. FUBU vend des milliards de dollars de vêtements.", "Il s'appelle Daymond John. FUBU vend des milliards de dollars de vêtements.",
     "Des milliards", ("card", "FUBU", ["Des milliards de $", "de ventes."], "dans le monde"), ["Daymond", "milliards"]),
    ("La leçon : commence avec ce que tu sais faire. Même un bonnet.", "La leçon : commence avec ce que tu sais faire. Même un bonnet.",
     "La leçon", ("none",), ["leçon", "commence", "bonnet."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [2], "burst": [6], "center_main": True}
DINGS = [0, 2, 6]
