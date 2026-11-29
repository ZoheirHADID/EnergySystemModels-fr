"""Le cas du client : CTA 20 000 m3/h, filtres G4+M6 contre A+.

On verifie si la loi P = Q dP / eta retrouve les 15 000 kWh et 8 625 kWh
annonces, et ce que cela implique pour les pertes de charge.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower

QV = 20000 / 3600.0      # 20 000 m3/h en m3/s
PRISES = {"standard": 15000.0, "A+": 8625.0}

print("CTA 20 000 m3/h, 8 760 h/an")
print("%-10s %10s %10s %8s" % ("cas", "E annoncée", "P moyenne", "SFP"))
for nom, energie in PRISES.items():
    p_kw = energie / 8760.0
    print("%-10s %8.0f kWh %8.2f kW %8.0f W/(m3/s)"
          % (nom, energie, p_kw, p_kw * 1000 / QV))

# Ce que ces puissances supposent comme perte de charge totale, a eta = 0,6
print()
print("perte de charge TOTALE que cela suppose (eta_ventilateur = 0,60) :")
for nom, energie in PRISES.items():
    p = energie / 8760.0 * 1000.0
    dp = p * 0.60 / QV
    print("  %-10s %.0f Pa" % (nom, dp))

# L'ecart de perte de charge entre les deux filtrations
e_st, e_a = PRISES["standard"], PRISES["A+"]
p_st = e_st / 8760.0 * 1000.0
p_a = e_a / 8760.0 * 1000.0
dp_st = p_st * 0.60 / QV
dp_a = p_a * 0.60 / QV
print()
print("ecart de perte de charge entre les deux jeux : %.0f Pa" % (dp_st - dp_a))
print("ecart de puissance                        : %.2f kW" % ((p_st - p_a) / 1000))
print("economie annuelle a 0,175 EUR/kWh         : %.0f EUR/an"
      % ((e_st - e_a) * 0.175))
