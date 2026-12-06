# Richard Branson and Virgin (true story, widely documented)
THEME = {"accent": (230, 25, 45), "accent2": (255, 170, 170), "bg": (12, 4, 6), "glow": (70, 10, 18),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "richard · 16 ans")
SECOND = None
SCRIPT = [
    ("À l'école, il est dyslexique et a de mauvaises notes.", "À l'école, il est dyslexique, et a de mauvaises notes.",
     "L'école", ("none",), ["dyslexique", "notes."]),
    ("À 16 ans, il quitte l'école pour lancer un magazine.", "À seize ans, il quitte l'école, pour lancer un magazine.",
     "16 ans", ("card", "1966 · 16 ANS", ["Il quitte l'école", "pour un magazine."], "Student"), ["16", "magazine."]),
    ("Puis il vend des disques par courrier, moins chers qu'en magasin.", "Puis il vend des disques par courrier, moins chers qu'en magasin.",
     "Les disques", ("none",), ["disques", "courrier,"]),
    ("Son équipe débute totalement dans les affaires. Alors il l'appelle : Virgin.", "Son équipe débute totalement dans les affaires. Alors il l'appelle : Virgin.",
     "Virgin", ("card", "VIRGIN", ["« Vierge » :", "débutants en affaires."], "le nom vient de là"), ["débute", "Virgin."]),
    ("En 1973, le premier album de son label devient un énorme succès.", "En mille neuf cent soixante-treize, le premier album de son label devient un énorme succès.",
     "Le succès", ("card", "1973 · VIRGIN RECORDS", ["Premier album,", "énorme succès."], "Tubular Bells"), ["1973,", "succès."]),
    ("Ensuite : une compagnie aérienne, des trains, des téléphones…", "Ensuite : une compagnie aérienne, des trains, des téléphones...",
     "L'empire", ("none",), ["aérienne,", "trains,"]),
    ("Il s'appelle Richard Branson. Il devient milliardaire.", "Il s'appelle Richard Branson. Il devient milliardaire.",
     "Milliardaire", ("count", "SA FORTUNE", 0, 1000000000, " $+"), ["Richard", "Branson.", "milliardaire."]),
    ("La leçon : l'école ne décide pas de ta réussite.", "La leçon : l'école, ne décide pas de ta réussite.",
     "La leçon", ("none",), ["leçon", "école", "réussite."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 4, 6]
