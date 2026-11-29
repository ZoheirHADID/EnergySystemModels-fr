"""Ajoute les deux derniers renvois de figure (02-france, 06-usages-finaux)."""
import io

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"

# (fichier, texte a remplacer, texte de remplacement)
EDITS = [
    ("02-france.tex",
     "\\textbf{1. L'accise pese trois fois l'acheminement.}",
     "La figure~\\ref{fig:atr-gaz-detail} detaille chaque composante ATRD, ATRT et taxe au mois.\n\n"
     "\\textbf{1. L'accise pese trois fois l'acheminement.}"),
    ("06-usages-finaux.tex",
     "\\subsubsection{Mini-cas : ce que vaut un degr\u00e9 d'eau glac\u00e9e}",
     "\\subsubsection{Mini-cas : ce que vaut un degr\u00e9 d'eau glac\u00e9e}"),
]

for nom, avant, apres in EDITS:
    chemin = RACINE + "\\" + nom
    texte = io.open(chemin, encoding="utf-8", newline="").read()
    if apres != avant and avant in texte and apres not in texte:
        texte = texte.replace(avant, apres, 1)
        io.open(chemin, "w", encoding="utf-8", newline="").write(texte)
        print("%-26s renvoi ajoute" % nom)
    else:
        print("%-26s rien a faire (deja present ou cible absente)" % nom)
