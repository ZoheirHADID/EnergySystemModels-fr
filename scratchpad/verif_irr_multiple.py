"""Verifie l'exemple a deux TRI et le message de refus."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Facture import ProjectEconomics as PE
from Facture.ProjectEconomics import ProjectEconomicsError

flux = [-100.0, 230.0, -132.0]
for taux in (0.10, 0.20):
    print("VAN a %.0f %%" % (taux * 100), "=", round(PE.npv(flux, taux), 10))

try:
    PE.irr(flux)
    print("PAS DE REFUS (probleme)")
except ProjectEconomicsError as err:
    print("refus :", err)
