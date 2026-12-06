# Dietrich Mateschitz and Red Bull (true story, widely documented)
THEME = {"accent": (230, 45, 60), "accent2": (255, 205, 70), "bg": (6, 8, 18), "glow": (20, 30, 75),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("pizza", "dietrich · cadre")
SECOND = None
SCRIPT = [
    ("Au début des années 80, un cadre autrichien voyage en Asie pour son travail.", "Au début des années quatre-vingt, un cadre autrichien voyage en Asie, pour son travail.",
     "Le voyage", ("none",), ["autrichien", "Asie"]),
    ("Épuisé par le décalage horaire, il goûte une boisson locale en Thaïlande.", "Épuisé par le décalage horaire, il goûte une boisson locale en Thaïlande.",
     "Thaïlande", ("card", "THAÏLANDE", ["Krating Daeng :", "le « taureau rouge »."], "une boisson énergisante locale"), ["Épuisé", "Thaïlande."]),
    ("Plus de fatigue. Et une idée.", "Plus de fatigue. Et une idée.",
     "L'idée", ("none",), ["fatigue.", "idée."]),
    ("Il s'associe avec le créateur de la boisson. Chacun met 500 000 dollars.", "Il s'associe avec le créateur de la boisson. Chacun met cinq cent mille dollars.",
     "L'association", ("count", "MISE DE DÉPART", 0, 1000000, " $"), ["s'associe", "500 000"]),
    ("Les études de marché sont catastrophiques. Les gens détestent le goût.", "Les études de marché sont catastrophiques. Les gens détestent le goût.",
     "L'étude", ("card", "ÉTUDE DE MARCHÉ", ["Goût : mauvais.", "Verdict : échec."], "tout le monde y croit… sauf lui"), ["catastrophiques.", "détestent"]),
    ("Il lance quand même. En 1987, en Autriche.", "Il lance quand même. En mille neuf cent quatre-vingt-sept, en Autriche.",
     "Le lancement", ("none",), ["quand", "même.", "1987,"]),
    ("Il s'appelle Dietrich Mateschitz. Sa boisson : Red Bull.", "Il s'appelle Dietrich Mateschitz. Sa boisson : Red Bull.",
     "Red Bull", ("card", "RED BULL", ["Lancée en 1987", "en Autriche."], "« donne des ailes »"), ["Dietrich", "Red", "Bull."]),
    ("Aujourd'hui, il se vend des milliards de canettes de Red Bull chaque année.", "Aujourd'hui, il se vend des milliards de canettes de Red Bull, chaque année.",
     "Aujourd'hui", ("count", "CANETTES PAR AN", 0, 10000000000, " +"), ["milliards", "canettes"]),
    ("La leçon : crois en ton idée, même quand les chiffres disent non.", "La leçon : crois en ton idée, même quand les chiffres disent non.",
     "La leçon", ("none",), ["leçon", "crois", "non."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [3], "burst": [7], "center_main": True}
DINGS = [0, 3, 7]
