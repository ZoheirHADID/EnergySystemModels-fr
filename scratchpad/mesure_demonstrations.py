"""Combien de valeurs DÉMONTRÉES par fiche ? (valeurs de test du code publié)

Pour chaque fiche : les valeurs passées par l'appel de référence (démontrées par
le banc) et, pour un paramètre non démontré, la valeur de repli de la même fiche
(relevée dans le code de la fiche, ou « non citée »).
"""
import collections
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

import pages_cee as P  # noqa: E402
import valeurs_cee as V  # noqa: E402

stats = collections.Counter()
for secteur, lignes in P.SECTEURS.items():
    par_fiche = collections.Counter()
    for code, param, appel, _ in lignes:
        n = len(P.signature(code))
        par_fiche[n] += 1
        stats["parametres_total"] += n
        stats["parametres_listes"] += len(V.valeurs_du_parametre(
            P._fiche(code).__doc__ or "", param))
    print("%-18s %s" % (secteur, dict(sorted(par_fiche.items()))))
print(stats)
