"""Le modele PLR rend-il un comportement de groupe froid reel ?

Courbe d'essai : celle d'un groupe a vis a condensation par air, telle qu'on la
mesure en essai AHRI. Ce sont des VALEURS D'EXEMPLE pour eprouver le modele,
pas une reference : le module ne fournit volontairement aucun coefficient.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.ChillerPerf.part_load import (
    CourbePLR, GroupeFroidChargePartielle)

# EER relatif mesure (exemple)
courbe = CourbePLR([(0.25, 0.72), (0.50, 0.88), (0.75, 0.98), (1.00, 1.00)],
                   plr_coupure=0.20)
gf = GroupeFroidChargePartielle(eer_nominal=5.350, courbe=courbe,
                                puissance_aux_fixe_kW=2.0,
                                puissance_aux_variable_kW=3.0)
CAP = 150.0

print("%6s %8s %9s %9s %9s %8s" %
      ("PLR", "Q froid", "W comp", "W aux", "W total", "EER"))
for plr in (1.00, 0.75, 0.50, 0.30, 0.25, 0.15, 0.00):
    r = gf.calculer(plr * CAP, CAP)
    print("%6.2f %8.1f %9.2f %9.2f %9.2f %8.3f"
          % (r['plr'], r['q_froid_kW'], r['w_comp_kW'], r['w_aux_kW'],
             r['w_total_kW'], r['eer_reel']))

print("\nEER effectif (froid / electricite TOTALE), qui est ce qui compte :")
for plr in (1.00, 0.50, 0.25):
    r = gf.calculer(plr * CAP, CAP)
    print("  PLR %.2f -> EER global %.3f" % (plr, r['q_froid_kW'] / r['w_total_kW']))
