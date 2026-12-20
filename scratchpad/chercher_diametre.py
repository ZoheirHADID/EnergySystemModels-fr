"""Quel diametre reproduit EXACTEMENT les trois dP publies dans le livre ?

Le livre publie DN100 : 234 748 Pa, DN125 : 76 468 Pa, DN150 : 30 823 Pa
a 90 m3/h sur 250 m d'acier du commerce (K = 0,046 mm).
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Hydraulic.StraightPipe import Object as Pipe

CIBLES = {"DN100": 234748.0, "DN125": 76468.0, "DN150": 30823.0}


def dp(dn_mm, q_m3h=90.0, k_mm=0.046):
    p = Pipe()
    p.d_hyd = dn_mm * 1e-3
    p.L = 250.0
    p.K = k_mm * 1e-3
    p.Inlet.fluid = 'water'
    p.Inlet.P = 4e5
    p.Inlet.h = 7.0 * 4180.0 + 29000.0
    p.Inlet.F = q_m3h / 3.6
    p.calculate()
    return p.delta_P, p.V


# diametres interieurs reels usuels (mm) par DN nominal
CANDIDATS = {
    "DN100": [100.0, 102.3, 105.0, 107.1, 110.0],
    "DN125": [125.0, 128.2, 131.7, 135.0, 139.7],
    "DN150": [150.0, 154.1, 159.3, 160.0, 168.3],
}
for dn, liste in CANDIDATS.items():
    print("\n", dn, "(cible %.0f Pa)" % CIBLES[dn])
    for d in liste:
        valeur, v = dp(d)
        print("   d_int %5.1f mm -> %8.0f Pa  V %.2f m/s  (%+.1f %%)"
              % (d, valeur, v, (valeur / CIBLES[dn] - 1) * 100))
