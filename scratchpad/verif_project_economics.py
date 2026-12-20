"""Rejoue les valeurs publiees de Facture.ProjectEconomics (Towler & Sinnott)."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Facture import ProjectEconomics as PE

# Ex. 9.4 de Towler & Sinnott (3e ed. 2022, p.320) : flux nets des annees 0 a
# 10 (M$), amortissement MACRS. VAN a 12 % = 146,40 ; DCFROR = 44,35 %.
FLUX = [-100.0, 50.0, 43.70, 46.22, 43.53, 41.92, 41.92, 40.71, 39.50,
        39.50, 39.50]
print("VAN 12 %    :", round(PE.npv(FLUX, 0.12), 2), "  (publie 146.40)")
tri = PE.irr(FLUX)
print("TRI         :", round(tri * 100, 2), "%  (publie 44.35)")
print("VAN a TRI   :", round(PE.npv(FLUX, tri), 8), "  (attendu 0)")

# Ex. 9.3 : retour simple 2,62 ans
print("retour      :", round(PE.simple_payback(1_250_000, 476_500), 2),
      "ans  (publie 2.62)")

# Ex. 9.6 : ACCR(12 %, 5 ans) = 0,277
print("ACCR 12/5   :", round(PE.annual_capital_charge_ratio(0.12, 5), 3),
      "  (publie 0.277)")
