"""Contrôle à la main de l'extraction des valeurs citées."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

import pages_cee as P  # noqa: E402
import valeurs_cee as V  # noqa: E402

for code in ("IND-UT-102", "AGRI-UT-101", "TRA-EQ-103", "BAT-EN-101", "BAR-TH-171"):
    doc = P._fiche(code).__doc__ or ""
    print("=" * 66)
    print(code, "|", P.signature(code))
    for param in P.signature(code):
        print("   %-28s %s" % (param, V.valeurs_du_parametre(doc, param)))
    print("   contraintes :", V.contraintes_citees(doc)[:8])
