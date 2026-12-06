# Jack Ma and Alibaba (true story, widely documented; the KFC anecdote is told by Jack Ma himself)
THEME = {"accent": (255, 115, 20), "accent2": (255, 190, 120), "bg": (12, 7, 3), "glow": (70, 35, 8),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "jack · prof d'anglais")
SECOND = None
SCRIPT = [
    ("Il rate deux fois l'examen d'entrée à l'université.", "Il rate deux fois, l'examen d'entrée à l'université.",
     "L'examen", ("none",), ["rate", "deux", "université."]),
    ("Puis il est refusé à des dizaines d'emplois.", "Puis il est refusé, à des dizaines d'emplois.",
     "Les refus", ("none",), ["refusé", "dizaines"]),
    ("Selon lui, même KFC le refuse : 24 candidats, 23 embauchés. Pas lui.", "Selon lui, même KFC le refuse : vingt-quatre candidats, vingt-trois embauchés. Pas lui.",
     "KFC", ("card", "KFC · CHINE", ["24 candidats,", "23 embauchés."], "selon Jack Ma"), ["KFC", "Pas", "lui."]),
    ("Il devient professeur d'anglais, pour un tout petit salaire.", "Il devient professeur d'anglais, pour un tout petit salaire.",
     "Le prof", ("none",), ["professeur", "salaire."]),
    ("En 1999, il réunit 17 amis dans son appartement.", "En mille neuf cent quatre-vingt-dix-neuf, il réunit dix-sept amis, dans son appartement.",
     "L'appartement", ("card", "1999 · HANGZHOU", ["18 personnes", "dans un appartement."], "le début de tout"), ["1999,", "17", "appartement."]),
    ("Ils créent un site pour aider les petites entreprises à vendre en ligne.", "Ils créent un site, pour aider les petites entreprises à vendre en ligne.",
     "Le site", ("none",), ["site", "vendre"]),
    ("Il s'appelle Jack Ma. Son site : Alibaba.", "Il s'appelle Jack Ma. Son site : Alibaba.",
     "Alibaba", ("card", "ALIBABA", ["Le géant chinois", "du commerce en ligne."], "né dans un salon"), ["Jack", "Ma.", "Alibaba."]),
    ("En 2014, Alibaba lève 25 milliards en bourse. Un record à l'époque.", "En deux mille quatorze, Alibaba lève vingt-cinq milliards en bourse. Un record, à l'époque.",
     "La bourse", ("count", "LEVÉS EN BOURSE · 2014", 0, 25000000000, " $"), ["2014,", "25", "record"]),
    ("La leçon : un refus n'est qu'un détour.", "La leçon : un refus, n'est qu'un détour.",
     "La leçon", ("none",), ["leçon", "refus", "détour."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 2, 7]
