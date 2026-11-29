"""Retire le chapitre 10 de la table des matieres et corrige le renvoi de la conclusion."""
import io

MAIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\main.tex"
CONCL = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\11-conclusion.tex"

texte = io.open(MAIN, encoding="utf-8", errors="replace").read()
if "chapters/09-applications" in texte:
    texte = texte.replace("\\include{chapters/09-applications}\n", "", 1)
    io.open(MAIN, "w", encoding="utf-8", newline="").write(texte)
    print("main.tex : chapitre 10 retire de la table des matieres")
else:
    print("main.tex : deja retire")

concl = io.open(CONCL, encoding="utf-8", errors="replace").read()
avant = concl
# Le chapitre 10 n'existe plus : le renvoi pointe vers les chapitres qui portent
# desormais les cas (ch.4 : production et recuperation ; ch.1 : synthese).
concl = concl.replace(
    "(Ch.~\\ref{chap:applications} et~\\ref{chap:cpe-ipmvp})",
    "(Ch.~\\ref{chap:production-utilites} pour les études de cas, "
    "et~\\ref{chap:cpe-ipmvp} pour le contrat)")
if concl != avant:
    io.open(CONCL, "w", encoding="utf-8", newline="").write(concl)
    print("conclusion : renvoi chap:applications -> chap:production-utilites")
else:
    print("conclusion : rien a corriger")
