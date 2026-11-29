"""Quel diametre interieur donne les 76 468 Pa du livre a 90 m3/h sur 250 m ?

Le livre publie DN100 : 234 748 Pa, DN125 : 76 468 Pa, DN150 : 30 823 Pa.
On cherche le diametre qui reproduit ces trois valeurs avec K = 0,046 mm.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Hydraulic.StraightPipe import Object as Pipe


def dp(dn_mm, q_m3h=90.0):
    p = Pipe()
    p.d_hyd = dn_mm * 1e-3          # m
    p.L = 250.0                     # m
    p.K = 0.046e-3                  # m
    p.Inlet.fluid = 'water'
    p.Inlet.P = 4e5
    p.Inlet.h = 7.0 * 4180.0 + 29000.0      # eau a ~7 degC
    p.Inlet.F = q_m3h / 3.6
    p.calculate()
    return p.delta_P, p.V


print("%-10s %12s %10s   %s" % ("DN exterieur", "dP (Pa)", "V (m/s)", "cible du livre"))
cibles = {"DN100": 234748.0, "DN125": 76468.0, "DN150": 30823.0}
for nom, ext in (("DN100", 114.3), ("DN125", 139.7), ("DN150", 168.3)):
    valeur, v = dp(ext)
    print("%-10s %12.0f %10.2f   %.0f (%+.0f %%)"
          % (nom + " ext", valeur, v, cibles[nom],
             (valeur / cibles[nom] - 1) * 100))
# diametre interieur reel (Sch40)
for nom, intern in (("DN100 Sch40", 102.3), ("DN125 Sch40", 128.2),
                    ("DN150 Sch40", 154.1)):
    valeur, v = dp(intern)
    cible = cibles[nom[:5]]
    print("%-10s %12.0f %10.2f   %.0f (%+.0f %%)"
          % (nom, valeur, v, cible, (valeur / cible - 1) * 100))
