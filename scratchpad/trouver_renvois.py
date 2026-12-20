"""Trouve tous les renvois restants vers chap:applications et les reecrit."""
import glob
import io

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
for chemin in glob.glob(RACINE + r"\chapters\*.tex") + [RACINE + r"\main.tex"]:
    texte = io.open(chemin, encoding="utf-8", errors="replace").read()
    for i, ligne in enumerate(texte.splitlines(), 1):
        if "chap:applications" in ligne:
            print(chemin.split("\\")[-1], i, ligne.strip()[:140])
