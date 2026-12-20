"""Fiche filtres A+ : deux jeux de filtres dans une CTA de 20 000 m3/h.

La perte de charge d'un media suit dP = dP_nom * (Qv/Qv_nom)^n, ou Qv_nom
correspond a SA surface frontale. Pour un panier de N cellules, le debit
specifique vaut Qv_tot / (N x 0,592^2) : c'est lui qui entre dans la loi.
Le modele Filter prend la section de GAINE, on lui donne donc la section de
media -- c'est exactement le debit specifique du panier.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower
from ThermodynamicCycles.Aeraulic.Filter import Object as Filtre

QV_H = 20000.0
QV = QV_H / 3600.0
HEURES = 8760.0
PRIX = 0.175
RESEAU_HORS_FILTRES = 600.0
COTE = 0.592


def dp_filtre(dp_nom, qv_nom, surface_m2, n=2.0):
    """dP du media quand il traite QV_H reparti sur `surface_m2`.

    ⚠️ Le modele ``Filter`` applique ``dP = dP_nom (Qv/Qv_nom)^n`` au debit qui
    ENTRE, sans le diviser par la section : la surface ne sert qu'a calculer la
    vitesse ``u`` publiee. On lui donne donc le debit SPECIFIQUE du panier
    (Qv_tot / N_cellules) et on garde la section a 1 m2, pour retrouver
    exactement la loi du media.
    """
    q_spec = QV_H / surface_m2          # m3/h traites par cellule
    f = Filtre()
    f.delta_P_nominal, f.qv_nominal_m3_h, f.exponent = dp_nom, qv_nom, n
    f.shape = 'rectangular'
    f.a, f.b = 1.0, 1.0
    f.rho_override = 1.2
    f.Inlet.F = q_spec / 3600.0 * 1.2
    f.Inlet.P = 101325.0
    f.Inlet.h = 300.0 * 1005.0
    f.Inlet.fluid = 'air'
    f.calculate()
    return f.delta_P


def bilan(nom, cellules, filtres, n=2.0):
    surface = cellules * COTE ** 2
    q_spec = QV_H / surface
    dp_f = {lib: dp_filtre(dn, qn, surface, n) for lib, dn, qn in filtres}
    dp_total = sum(dp_f.values()) + RESEAU_HORS_FILTRES
    v = FanPower()
    v.qv_m3_s, v.delta_P_total, v.eta_fan = QV, dp_total, 0.60
    p = v.puissance_electrique()
    e = v.energy_kWh(HEURES)
    print("%-8s %d cell. (%.2f m2) %.0f m3/(m2.h) %.2f m/s | %s | tot %5.0f Pa "
          "-> %5.2f kW -> %6.0f kWh/an -> %6.0f EUR/an"
          % (nom, cellules, surface, q_spec, q_spec / 3600,
             " ".join("%s %5.0f Pa" % (k, v2) for k, v2 in dp_f.items()),
             dp_total, p / 1000, e, e * PRIX))
    return e


for n_law in (2.0, 1.0):
    print("\n=== loi en n = %.0f ===" % n_law)
    for cellules in (6, 9):
        ref = bilan("standard", cellules,
                    [("G4", 100.0, QV_H), ("M6", 150.0, QV_H)], n_law)
        ap = bilan("A+", cellules,
                   [("M6 A+", 52.0, 2100.0), ("F7 A+", 85.0, 3400.0)], n_law)
        print("         ecart : %+.0f kWh/an = %+.0f EUR/an" % (ap - ref, (ap - ref) * PRIX))

