"""Redirige les deux renvois restants vers le chapitre qui porte desormais les cas."""
import io

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"

REMPLACEMENTS = [
    ("04-production-utilites.tex",
     "(chapitre~\\ref{chap:applications})",
     "(étude de cas de ce chapitre, section~\\ref{sec:cas-chaleur-compresseurs})"),
    ("08-iso-50001.tex",
     "la priorisation des actions au chapitre~\\ref{chap:applications}",
     "la priorisation des actions au chapitre~\\ref{chap:production-utilites}"),
]

for nom, ancien, nouveau in REMPLACEMENTS:
    chemin = RACINE + "\\" + nom
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    if ancien in texte:
        io.open(chemin, "w", encoding="utf-8", newline="").write(texte.replace(ancien, nouveau, 1))
        print("%-26s renvoi corrige" % nom)
    else:
        print("%-26s renvoi INTROUVABLE : %s" % (nom, ancien[:60]))
