# Instagram — Kevin Systrom & Mike Krieger (true story, widely documented)
THEME = {"accent": (230, 50, 115), "accent2": (250, 175, 65), "bg": (12, 5, 10), "glow": (65, 18, 45),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "kevin · développeur")
SECOND = None
SCRIPT = [
    ("En 2010, deux jeunes créent une appli trop compliquée. Presque personne ne l'utilise.", "En deux mille dix, deux jeunes créent une appli trop compliquée. Presque personne ne l'utilise.",
     "L'échec", ("none",), ["2010,", "compliquée.", "personne"]),
    ("Alors ils enlèvent presque tout. Ils gardent une seule chose : les photos.", "Alors ils enlèvent presque tout. Ils gardent une seule chose : les photos.",
     "Le pivot", ("card", "LE PIVOT", ["On enlève tout.", "On garde les photos."], "et les filtres"), ["enlèvent", "photos."]),
    ("Le premier jour, 25 000 personnes s'inscrivent.", "Le premier jour, vingt-cinq mille personnes s'inscrivent.",
     "Jour 1", ("count", "INSCRITS LE PREMIER JOUR", 0, 25000, ""), ["premier", "25 000"]),
    ("Deux mois plus tard : un million d'utilisateurs.", "Deux mois plus tard : un million d'utilisateurs.",
     "2 mois", ("count", "UTILISATEURS", 25000, 1000000, ""), ["mois", "million"]),
    ("L'appli s'appelle Instagram.", "L'appli s'appelle Instagram.",
     "Instagram", ("card", "INSTAGRAM", ["Une appli", "de photos."], "lancée en octobre 2010"), ["Instagram."]),
    ("En 2012, Facebook la rachète pour un milliard de dollars.", "En deux mille douze, Facebook la rachète pour un milliard de dollars.",
     "Le rachat", ("count", "PRIX DU RACHAT · 2012", 0, 1000000000, " $"), ["2012,", "milliard"]),
    ("Et l'entreprise n'a que 13 employés.", "Et l'entreprise n'a que treize employés.",
     "13 employés", ("card", "2012", ["1 milliard $", "13 employés."], "Kevin Systrom & Mike Krieger"), ["13", "employés."]),
    ("La leçon : simplifie. Puis simplifie encore.", "La leçon : simplifie. Puis simplifie encore.",
     "La leçon", ("none",), ["leçon", "simplifie.", "encore."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5, 6], [7, 8]]
STAGE = {"second": [], "pile": [2], "burst": [5], "center_main": True}
DINGS = [0, 3, 5]
