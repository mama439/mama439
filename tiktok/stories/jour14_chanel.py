# Coco Chanel (true story, widely documented)
THEME = {"accent": (240, 236, 228), "accent2": (215, 180, 110), "bg": (6, 6, 6), "glow": (45, 40, 32),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("woman", "coco · couturière")
SECOND = None
SCRIPT = [
    ("À 12 ans, elle perd sa mère. Son père la laisse dans un orphelinat.", "À douze ans, elle perd sa mère. Son père la laisse dans un orphelinat.",
     "L'orphelinat", ("none",), ["12", "orphelinat."]),
    ("Les religieuses lui apprennent à coudre.", "Les religieuses lui apprennent à coudre.",
     "La couture", ("card", "ORPHELINAT · FRANCE", ["Elle apprend", "à coudre."], "chez les religieuses"), ["coudre."]),
    ("Plus tard, elle chante dans des cafés. On la surnomme Coco.", "Plus tard, elle chante dans des cafés. On la surnomme Coco.",
     "Coco", ("none",), ["chante", "Coco."]),
    ("En 1910, elle ouvre une petite boutique de chapeaux à Paris.", "En mille neuf cent dix, elle ouvre une petite boutique de chapeaux, à Paris.",
     "Paris", ("card", "1910 · PARIS", ["Une boutique", "de chapeaux."], "rue Cambon"), ["1910,", "chapeaux"]),
    ("À l'époque, les femmes étouffent dans des corsets.", "À l'époque, les femmes étouffent dans des corsets.",
     "Les corsets", ("none",), ["étouffent", "corsets."]),
    ("Elle crée des vêtements simples, confortables et élégants.", "Elle crée des vêtements simples, confortables, et élégants.",
     "Le style", ("none",), ["simples,", "élégants."]),
    ("En 1921, elle lance un parfum : le N°5.", "En mille neuf cent vingt et un, elle lance un parfum : le numéro cinq.",
     "N°5", ("card", "1921 · N°5", ["Un parfum", "devenu légendaire."], "Chanel N°5"), ["1921,", "N°5."]),
    ("Elle s'appelle Coco Chanel. Aujourd'hui, Chanel est un empire du luxe.", "Elle s'appelle Coco Chanel. Aujourd'hui, Chanel est un empire du luxe.",
     "Chanel", ("card", "AUJOURD'HUI", ["Chanel,", "un empire du luxe."], "plus de 100 ans après"), ["Chanel.", "empire"]),
    ("La leçon : fais simple, mais fais-le mieux que tout le monde.", "La leçon : fais simple, mais fais-le mieux que tout le monde.",
     "La leçon", ("none",), ["leçon", "simple,", "mieux"]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6, 7], [8, 9]]
STAGE = {"second": [], "pile": [], "burst": [7], "center_main": True}
DINGS = [0, 6, 7]
