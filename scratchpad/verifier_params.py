"""Vérifie que chaque paramètre nommé d'une ligne de synthèse existe bien
dans la signature de la fiche (liste les écarts, sans s'arrêter au premier)."""

import sys
import warnings

sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")
warnings.simplefilter("ignore")

import pages_cee as P  # noqa: E402

ecarts = 0
for secteur, lignes in P.SECTEURS.items():
    for code, param, appel, _ in lignes:
        if param not in P.signature(code):
            ecarts += 1
            print("ECART", code, param, "->", P.signature(code))
print("lignes :", sum(len(v) for v in P.SECTEURS.values()), "| écarts :", ecarts)
