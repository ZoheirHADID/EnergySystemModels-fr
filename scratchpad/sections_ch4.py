"""Localise les sections du chapitre 4 (points d'insertion de la distillation)."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\04-production-utilites.tex"
lignes = io.open(CHEMIN, encoding="utf-8", errors="replace").read().splitlines()
for i, ligne in enumerate(lignes, 1):
    if ligne.startswith("\\chapter") or ligne.startswith("\\section"):
        print("%5d %s" % (i, ligne[:95]))
print("total lignes :", len(lignes))
