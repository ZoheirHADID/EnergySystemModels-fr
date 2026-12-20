"""Ce que le code publié DÉMONTRE : les valeurs de test par paramètre.

Chaque fiche a un appel de référence exécuté par le banc (sortie publiée). Les
valeurs passées dans cet appel sont des valeurs **acceptées** (la page serait
au cran 0 sinon). On relève ces valeurs par nom de paramètre, secteur par
secteur, pour voir si un tableau « valeurs possibles » tient debout avec elles.
"""
import collections
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

import pages_cee as P  # noqa: E402

for secteur, lignes in P.SECTEURS.items():
    par_param = collections.defaultdict(list)
    for code, param, appel, _ in lignes:
        for morceau in appel.split(", "):
            if "=" in morceau:
                nom, valeur = morceau.split("=", 1)
                par_param[nom.strip()].append(valeur.strip())
    print("=" * 70)
    print(secteur, "|", len(lignes), "fiches |", len(par_param), "paramètres")
    for nom, valeurs in sorted(par_param.items(), key=lambda kv: -len(kv[1]))[:10]:
        print("   %-26s %s" % (nom, sorted(set(valeurs))[:6]))
