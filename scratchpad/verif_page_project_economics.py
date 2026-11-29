"""Rejoue TOUS les exemples publies dans project_economics.rst."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Facture import ProjectEconomics as PE
from Facture.ProjectEconomics import ProjectEconomicsError

ecarts = []


def attendu(nom, obtenu, reference):
    ok = abs(obtenu - reference) < 5e-3
    print(("  OK     " if ok else "  ECART  ") + nom + " = " + str(obtenu))
    if not ok:
        ecarts.append((nom, obtenu, reference))


print("-- convention annee 0")
attendu("npv([-100], 0.5)", PE.npv([-100.0], 0.5), -100.0)

print("-- exemple 9.4")
FLUX = [-100.0, 50.0, 43.70, 46.22, 43.53, 41.92, 41.92, 40.71, 39.50,
        39.50, 39.50]
attendu("VAN 12 %", PE.npv(FLUX, 0.12), 146.40)
attendu("TRI %", PE.irr(FLUX) * 100, 44.35)

print("-- retour et ACCR")
attendu("payback", PE.simple_payback(1_250_000, 476_500), 2.62)
attendu("ACCR", PE.annual_capital_charge_ratio(0.12, 5), 0.277)

print("-- deux TRI")
for taux in (0.10, 0.20):
    attendu("VAN a %.0f %%" % (taux * 100), PE.npv([-100.0, 230.0, -132.0], taux), 0.0)
try:
    PE.irr([-100.0, 230.0, -132.0])
    print("  ECART  irr aurait du lever")
    ecarts.append(("irr multiple", 0, 1))
except ProjectEconomicsError:
    print("  OK     irr leve ProjectEconomicsError")

print("\n== SYNTHESE ==")
print("  %d ecart(s)" % len(ecarts) if ecarts else
      "  Tous les exemples de la page rendent ce qui est ecrit.")
sys.exit(1 if ecarts else 0)
