# Stan Lee and Marvel (true story, widely documented incl. his own accounts)
THEME = {"accent": (230, 35, 40), "accent2": (70, 130, 235), "bg": (12, 5, 6), "glow": (65, 12, 16),
         "coin": "$", "tagline": "histoire vraie"}
MAIN = ("laszlo", "stan · scénariste")
SECOND = None
SCRIPT = [
    ("À 17 ans, il devient assistant dans une petite maison de BD.", "À dix-sept ans, il devient assistant, dans une petite maison de bandes dessinées.",
     "L'assistant", ("none",), ["17", "assistant"]),
    ("Pendant 20 ans, il écrit des histoires qu'on lui impose.", "Pendant vingt ans, il écrit des histoires qu'on lui impose.",
     "20 ans", ("none",), ["20", "impose."]),
    ("Vers 39 ans, il en a marre. Il veut tout arrêter.", "Vers trente-neuf ans, il en a marre. Il veut tout arrêter.",
     "Tout arrêter", ("card", "39 ANS", ["Il veut", "tout arrêter."], "frustré"), ["39", "arrêter."]),
    ("Sa femme lui dit : écris enfin ce que toi, tu veux. Tu n'as rien à perdre.", "Sa femme lui dit : écris enfin ce que toi, tu veux. Tu n'as rien à perdre.",
     "Le conseil", ("card", "LE CONSEIL", ["« Écris ce que", "toi, tu veux. »"], "sa femme Joan"), ["femme", "perdre."]),
    ("Alors il crée des héros avec de vrais problèmes. Comme nous.", "Alors il crée des héros avec de vrais problèmes. Comme nous.",
     "Ses héros", ("none",), ["héros", "problèmes."]),
    ("Les Quatre Fantastiques. Spider-Man. Hulk. Iron Man. Les X-Men.", "Les Quatre Fantastiques. Spider-Man. Hulk. Iron Man. Les X-Men.",
     "Marvel", ("card", "MARVEL", ["Spider-Man, Hulk,", "Iron Man, X-Men…"], "en quelques années"), ["Spider-Man.", "X-Men."]),
    ("Il s'appelle Stan Lee. Des années plus tard, Disney rachète Marvel pour 4 milliards de dollars.",
     "Il s'appelle Stan Lee. Des années plus tard, Disney rachète Marvel, pour quatre milliards de dollars.",
     "4 milliards $", ("count", "RACHAT DE MARVEL PAR DISNEY", 0, 4000000000, " $"), ["Stan", "Lee.", "milliards"]),
    ("La leçon : il n'est jamais trop tard pour faire ce que tu aimes.", "La leçon : il n'est jamais trop tard, pour faire ce que tu aimes.",
     "La leçon", ("none",), ["leçon", "tard", "aimes."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.", "Demain ?", ("none",), ["Abonne-toi"]),
]
GROUPS = [[0, 1], [2, 3], [4, 5], [6], [7, 8]]
STAGE = {"second": [], "pile": [], "burst": [6], "center_main": True}
DINGS = [0, 3, 6]
