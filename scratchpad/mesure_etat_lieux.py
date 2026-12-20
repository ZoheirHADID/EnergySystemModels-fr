"""État des lieux honnête : que peut-on publier pour « valeurs possibles » ?

Pour chaque paramètre des 214 fiches, on mesure ce que l'on sait :
A. des valeurs citées par le code (liste fermée),
B. au moins une contrainte chiffrée citée dans la docstring de la fiche,
C. seulement la valeur de test publiée par l'exemple (aucune liste).
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

import pages_cee as P  # noqa: E402
import valeurs_cee as V  # noqa: E402
from CEE import CEE, validite  # noqa: E402

fiches = validite.catalogue()["fiches"]
compte = {"A_liste": 0, "B_contrainte": 0, "C_exemple_seul": 0}
par_secteur = {s: dict(compte) for s in P.SECTEURS}
exemples_C = []
for secteur, lignes in P.SECTEURS.items():
    for code, param, appel, _ in lignes:
        doc = P._fiche(code).__doc__ or ""
        valeurs = V.valeurs_du_parametre(doc, param)
        if valeurs:
            compte["A_liste"] += 1
            par_secteur[secteur]["A_liste"] += 1
        elif V.contraintes_citees(doc):
            compte["B_contrainte"] += 1
            par_secteur[secteur]["B_contrainte"] += 1
        else:
            compte["C_exemple_seul"] += 1
            par_secteur[secteur]["C_exemple_seul"] += 1
            if len(exemples_C) < 12:
                exemples_C.append((code, param))
print("par fiche (paramètre traité) :", compte)
for s, c in par_secteur.items():
    print("  %-18s %s" % (s, c))
print("sans rien de cité :", exemples_C)
