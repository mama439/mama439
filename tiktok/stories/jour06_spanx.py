# Sara Blakely, founder of Spanx (true story, widely documented; Forbes 2012)
THEME = {"accent": (255, 105, 160), "accent2": (255, 180, 205), "bg": (12, 6, 10), "glow": (70, 20, 45),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("woman", "sara · vendeuse")
SECOND = None
SCRIPT = [
    ("Pendant 7 ans, elle vend des fax en porte-à-porte.", "Pendant sept ans, elle vend des fax, en porte-à-porte.",
     "La vendeuse", ("none",), ["7", "porte-à-porte."]),
    ("On lui claque la porte au nez… tous les jours.", "On lui claque la porte au nez... tous les jours.",
     "Les refus", ("none",), ["claque", "jours."]),
    ("Un soir, elle coupe les pieds de ses collants pour une soirée.", "Un soir, elle coupe les pieds de ses collants, pour une soirée.",
     "L'idée", ("card", "1998 · L'IDÉE", ["Des collants", "sans les pieds."], "une idée de soirée"), ["coupe", "collants"]),
    ("Elle s'appelle Sara Blakely. Elle a 5 000 dollars d'économies.", "Elle s'appelle Sara Blakely. Elle a cinq mille dollars d'économies.",
     "5 000 $", ("count", "TOUTES SES ÉCONOMIES", 0, 5000, " $"), ["Sara", "5 000", "dollars"]),
    ("Elle mise tout pour créer sa marque : Spanx.", "Elle mise tout, pour créer sa marque : Spanx.",
     "Spanx", ("card", "SPANX", ["Sa propre marque", "de sous-vêtements."], "lancée en 2000"), ["tout", "Spanx."]),
    ("Puis Oprah Winfrey en parle à la télé. Les ventes explosent.", "Puis Oprah Winfrey en parle à la télé. Les ventes explosent.",
     "Oprah", ("card", "2000 · TÉLÉ", ["Oprah adore", "le produit."], "les ventes explosent"), ["Oprah", "explosent."]),
    ("En 2012, Forbes la classe plus jeune milliardaire self-made du monde.", "En deux mille douze, Forbes la classe plus jeune milliardaire self-made du monde.",
     "Milliardaire", ("count", "FORTUNE SELON FORBES", 0, 1000000000, " $"), ["2012,", "milliardaire"]),
    ("La leçon : un non n'est pas une fin. C'est un entraînement.", "La leçon : un non, n'est pas une fin. C'est un entraînement.",
     "La leçon", ("none",), ["leçon", "non", "entraînement."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [3], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
