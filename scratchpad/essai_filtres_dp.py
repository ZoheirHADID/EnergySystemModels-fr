"""Ou se situe la part du filtre dans les 800 Pa d'une CTA reelle ?"""
import math
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.Filter import Object as Filtre

QV_H = 20000.0
CELLULES = 6
COTE = 0.592                       # m
S_BRUTE = CELLULES * COTE ** 2     # m2 de media
Q_SPEC = QV_H / S_BRUTE            # m3/(m2.h)

print("6 cellules 592x592 -> %.2f m2 de media, %.0f m3/(m2.h)" % (S_BRUTE, Q_SPEC))
print("(ASHRAE 2024 ch.29 : filtres a poches 0,25 a 2,5 m/s de vitesse frontale")
print(" soit 900 a 9 000 m3/(m2.h) ; un media plisse A+ tient 3 400 m3/(m2.h))")
print()

# Filtres : loi dP = dP_nom (Qv/Qv_nom)^n, n = 2 (media grossier) ou 1 (fibreux)
for nom, dp_nom, qv_nom, n in (
        ("G4  (M5, poches)", 100.0, QV_H, 2.0),
        ("M6  (F7, poches)", 150.0, QV_H, 2.0),
        ("M6 classe A+     ", 52.0, 2100.0, 2.0),
        ("F7 classe A+     ", 85.0, 3400.0, 2.0)):
    f = Filtre()
    f.delta_P_nominal = dp_nom
    f.qv_nominal_m3_h = qv_nom
    f.exponent = n
    f.shape = 'rectangular'
    f.a, f.b = 1.20, 0.60          # section de gaine
    f.rho_override = 1.2
    f.Inlet.F = QV_H / 3600.0 * 1.2
    f.Inlet.P = 101325.0
    f.Inlet.h = 300.0 * 1005.0
    f.Inlet.fluid = 'air'
    f.calculate()
    print("%s : dP = %6.0f Pa  (nominal %.0f Pa a %.0f m3/h)"
          % (nom, f.delta_P, dp_nom, qv_nom))
