"""Remonte les pages composants_cta_parts/ au niveau de 003-ahu_modules/.

Objectif : des URL plates (/003-ahu_modules/composants_cta_air_neuf.html) au
lieu d'un sous-dossier, et des chemins relatifs simplifies (../images au lieu
de ../../images).
"""
import os

SRAC = r"docs/source/003-ahu_modules"
DOSSIER = SRAC + r"\composants_cta_parts"

for nom in sorted(os.listdir(DOSSIER)):
    if not nom.endswith(".rst"):
        continue
    base = nom[:-4]
    nouveau = "_commun" if base == "_commun" else "composants_cta_" + base
    src = os.path.join(DOSSIER, nom)
    dst = os.path.join(SRAC, nouveau + ".rst")
    os.rename(src, dst)
    print("%-30s -> %s.rst" % (nom, nouveau))

os.rmdir(DOSSIER)
print("dossier supprime :", DOSSIER)
