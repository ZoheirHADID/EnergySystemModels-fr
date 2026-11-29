"""Fiche « filtres classe A+ » : le calcul qui decide, et ses conditions.

Deux points mesures avec la bibliotheque :

1. Le comparatif « 6 cellules » compare deux media a des vitesses frontales
   differentes : un media plisse A+ tient 3 400 m3/(m2.h) a 85 Pa, donc
   20 000 m3/h exigent 5,9 m2 (17 cellules), pas 2,1 m2 (6 cellules).
2. A panier EGAL et correctement dimensionne pour chaque media, le gain d'un
   A+ se chiffre en perte de charge, donc en puissance de ventilateur.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower

QV_H = 20000.0
QV = QV_H / 3600.0
HEURES = 8760.0
PRIX = 0.175
RESEAU = 600.0          # Pa hors filtres : batterie, gaines, registres


def puissance(dp_filtres, heures=HEURES):
    v = FanPower()
    v.qv_m3_s, v.delta_P_total, v.eta_fan = QV, dp_filtres + RESEAU, 0.60
    p = v.puissance_electrique()
    return p, v.energy_kWh(heures)


print("CTA 20 000 m3/h, 8 760 h/an, reseau hors filtres 600 Pa, eta 0,60\n")
print("%-34s %8s %8s %10s %10s" % ("jeu", "dP neuf", "P (kW)", "kWh/an", "EUR/an"))

# Poches G4 + M6 au debit nominal (2,64 m/s, dans la plage des poches)
p_poches, e_poches = puissance(100.0 + 150.0)
print("%-34s %6.0f Pa %8.2f %10.0f %10.0f"
      % ("poches G4 + M6 (250 Pa neuf)", 250.0, p_poches / 1000, e_poches,
         e_poches * PRIX))

# Media A+ correctement dimensionne : 17 cellules -> environ 150 Pa les deux
p_a, e_a = puissance(50.0 + 100.0)
print("%-34s %6.0f Pa %8.2f %10.0f %10.0f"
      % ("media A+ (150 Pa neuf, 17 cellules)", 150.0, p_a / 1000, e_a, e_a * PRIX))

print()
print("ecart de puissance : %.2f kW" % ((p_poches - p_a) / 1000))
print("ecart annuel       : %.0f kWh = %.0f EUR/an a %.3f EUR/kWh"
      % (e_poches - e_a, (e_poches - e_a) * PRIX, PRIX))
surcout_cellules = 350.0
print("surcout d'achat    : %.0f EUR -> retour %.1f mois"
      % (surcout_cellules, surcout_cellules / ((e_poches - e_a) * PRIX) * 12))
print()
print("Malgre le surcout, 11 cellules de plus coutent aussi en caisson :")
print("  2,1 -> 5,9 m2 de media, soit environ 3 fois la surface de CTA.")
