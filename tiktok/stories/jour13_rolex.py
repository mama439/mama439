# Hans Wilsdorf and Rolex (true story, widely documented)
THEME = {"accent": (205, 175, 95), "accent2": (40, 180, 110), "bg": (4, 10, 7), "glow": (12, 50, 30),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "hans · horloger")
SECOND = None
SCRIPT = [
    ("À 12 ans, il devient orphelin.", "À douze ans, il devient orphelin.",
     "Orphelin", ("none",), ["12", "orphelin."]),
    ("Il apprend les langues, puis le commerce des montres en Suisse.", "Il apprend les langues, puis le commerce des montres, en Suisse.",
     "La Suisse", ("card", "SUISSE", ["Il apprend le", "commerce des montres."], "son premier emploi"), ["langues,", "montres"]),
    ("Il s'appelle Hans Wilsdorf. À 24 ans, il crée son entreprise à Londres.", "Il s'appelle Hans Wilsdorf. À vingt-quatre ans, il crée son entreprise à Londres.",
     "Londres", ("card", "1905 · LONDRES", ["Sa propre", "entreprise de montres."], "à 24 ans"), ["Hans", "24", "Londres."]),
    ("À l'époque, presque tout le monde porte une montre de poche.", "À l'époque, presque tout le monde porte une montre de poche.",
     "L'époque", ("none",), ["poche."]),
    ("Lui parie sur la montre-bracelet.", "Lui, parie sur la montre-bracelet.",
     "Le pari", ("none",), ["parie", "montre-bracelet."]),
    ("Il lui faut un nom court, facile à dire dans toutes les langues : Rolex.", "Il lui faut un nom court, facile à dire dans toutes les langues : Rolex.",
     "Rolex", ("card", "1908 · ROLEX", ["Un nom court,", "facile partout."], "déposé par Hans Wilsdorf"), ["court,", "Rolex."]),
    ("En 1927, une nageuse traverse la Manche avec une Rolex étanche au poignet.", "En mille neuf cent vingt-sept, une nageuse traverse la Manche, avec une Rolex étanche au poignet.",
     "La Manche", ("card", "1927 · LA MANCHE", ["Une nageuse,", "une Rolex Oyster."], "la montre résiste à l'eau"), ["1927,", "Manche", "étanche"]),
    ("Aujourd'hui, Rolex est la marque de montres de luxe la plus célèbre du monde.", "Aujourd'hui, Rolex est la marque de montres de luxe, la plus célèbre du monde.",
     "Aujourd'hui", ("none",), ["luxe", "célèbre"]),
    ("La leçon : parie sur l'avenir, pas sur les habitudes.", "La leçon : parie sur l'avenir, pas sur les habitudes.",
     "La leçon", ("none",), ["leçon", "avenir,", "habitudes."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3, 4], [5, 6], [7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 5, 7]
