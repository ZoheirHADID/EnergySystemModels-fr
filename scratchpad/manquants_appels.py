"""Complète les appels de référence : chaque paramètre de la signature doit être
démontré par l'appel publié (sinon le tableau ne peut pas publier de valeur).

Script à usage unique : il liste les paramètres manquants par fiche, pour que
la correction soit faite à la main (valeur choisie), pas devinée par le script.
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

import pages_cee as P  # noqa: E402

for secteur, lignes in P.SECTEURS.items():
    for code, param, appel, _ in lignes:
        passes = {nom for nom, _v in P.parametres_appeles(appel)}
        manquants = [p for p in P.signature(code) if p not in passes]
        if manquants:
            print("%-14s %-24s manque %s" % (secteur, code, manquants))
