# Part 3: Satoshi Nakamoto (true story, public facts)
THEME = {"accent": (180, 120, 255), "accent2": (215, 185, 255), "bg": (12, 6, 20), "glow": (40, 20, 70)}
MAIN = ("satoshi", "satoshi · inconnu")
SECOND = ("laszlo", "la communauté")
SCRIPT = [
    ("En 2008, une personne inconnue invente le Bitcoin.", "En deux mille huit, une personne inconnue invente le Bitcoin.",
     "Le créateur mystère", ("card", "LIVRE BLANC · 31 OCTOBRE 2008", ["Bitcoin : un système de", "paiement électronique", "pair à pair."], "— Satoshi Nakamoto"), ["2008,", "inconnue", "Bitcoin."]),
    ("Son nom : Satoshi Nakamoto. Personne ne sait qui c'est.", "Son nom : Satoshi Nakamoto. Personne ne sait qui c'est.",
     "Satoshi Nakamoto", ("none",), ["Satoshi", "Nakamoto.", "Personne"]),
    ("Il aurait miné environ un million de bitcoins.", "Il aurait miné environ un million de bitcoins.",
     "1 000 000 ₿", ("count", "BITCOINS DE SATOSHI (ESTIMATION)", 0, 1000000, " ₿"), ["million", "bitcoins."]),
    ("Il n'en a jamais dépensé un seul.", "Il n'en a jamais dépensé un seul.",
     "0 dépensé", ("count", "BITCOINS DÉPENSÉS", 0, 0, " ₿"), ["jamais", "seul."]),
    ("En 2011, il disparaît avec un dernier message :", "En deux mille onze, il disparaît, avec un dernier message.",
     "Le dernier message", ("card", "E-MAIL · AVRIL 2011", ["Je suis passé à", "autre chose."], "— Satoshi"), ["2011,", "disparaît"]),
    ("« Je suis passé à autre chose. »", "Je suis passé, à autre chose.",
     "Le dernier message", ("card", "E-MAIL · AVRIL 2011", ["Je suis passé à", "autre chose."], "— Satoshi"), ["autre", "chose."]),
    ("Aujourd'hui, ce trésor vaut des dizaines de milliards de dollars.", "Aujourd'hui, ce trésor vaut des dizaines de milliards de dollars.",
     "Un trésor endormi", ("count", "VALEUR AUJOURD'HUI", 0, 50000000000, " $+"), ["dizaines", "milliards"]),
    ("Et il dort toujours. Personne n'y a touché.", "Et il dort toujours. Personne n'y a touché.",
     "Un trésor endormi", ("key", "PORTEFEUILLE JAMAIS TOUCHÉ"), ["dort", "toujours."]),
    ("La leçon : les plus grands ne parlent pas. Ils construisent.", "La leçon : les plus grands ne parlent pas. Ils construisent.",
     "La leçon", ("none",), ["leçon", "construisent."]),
    ("Abonne-toi pour la partie 4.", "Abonne-toi, pour la partie quatre.", "Partie 4 ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [2, 3], "burst": [6], "center_main": True}
DINGS = [0, 2, 6]
