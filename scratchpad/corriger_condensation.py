"""Corrige la legende de la scene 50 degC (afficheur multi, pas 5 afficheurs)
et ajoute la condition d'admissibilite de la condensation."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

# 1. legende : la scene 50 degC utilise un afficheur MULTI-SIGNAUX (op 921),
#    la 180 degC cinq afficheurs simples (op 920). Dire lequel.
ANCIEN_LEG = ("Les afficheurs portent les résultats du modèle ; les capteurs "
              "lisent le départ d'eau et la température des fumées.")
NOUVEAU_LEG = ("Un afficheur multi-signaux porte les résultats du modèle ; les "
               "capteurs lisent le départ d'eau et la température des fumées.")

# 2. condition d'admissibilite, apres le paragraphe du gain
CONDITION = (r"\textbf{La condition d'admissibilité.} Refroidir les fumées à "
             r"50~°C n'a de sens que si l'eau de retour est \textbf{plus froide "
             r"que le point de rosée} des fumées, 57,2~°C pour ce gaz : "
             r"c'est elle qui fixe la température de paroi et permet au "
             r"condensat de se former. Un réseau de chauffage à 70/90~°C ne "
             r"condense rien, et l'investissement ne se rembourse pas. La "
             r"vérification préalable est un relevé de la courbe de retour sur "
             r"l'année, pas la seule température de conception.")

for ancien, nouveau, nom in ((ANCIEN_LEG, NOUVEAU_LEG, "legende"),
                             (None, CONDITION, "condition")):
    if ancien and ancien in texte:
        texte = texte.replace(ancien, nouveau, 1)
        print(nom, ": corrige")
    elif ancien:
        print(nom, ": ANCRE INTROUVABLE")

if "La condition d'admissibilité" not in texte:
    ancre = r"\end{examplebox}"
    i = texte.find(ancre, texte.find("Le gain, en trois nombres"))
    if i > 0:
        texte = texte[:i] + CONDITION + "\n\n" + texte[i:]
        print("condition : inseree apres le paragraphe du gain")
    else:
        print("condition : ancree nulle part")
else:
    print("condition : deja presente")

io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
