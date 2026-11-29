"""Compare Kim-Mudawar 2012 et Lockhart-Martinelli sur un cas de vapeur humide."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from CoolProp.CoolProp import PropsSI

from ThermodynamicCycles.Hydraulic.TwoPhaseFriction import (
    kim_mudawar_2012, lockhart_martinelli)

FLUIDE = 'Water'
T = 150.0
P = float(PropsSI('P', 'T', T + 273.15, 'Q', 0, FLUIDE))
d = 0.05
print("Eau saturante a %.0f degC, P = %.0f bar, d = %.0f mm\n"
      % (T, P / 1e5, d * 1e3))
print("%-8s %14s %14s %10s" % ("G", "Kim-Mudawar", "Lockhart-M", "rapport"))
for G in (100.0, 300.0, 600.0, 1000.0):
    for x in (0.1, 0.5, 0.9):
        a = kim_mudawar_2012(FLUIDE, P, G, x, d)['dp']
        b = lockhart_martinelli(FLUIDE, P, G, x, d)['dp']
        print("G=%-5.0f x=%.1f %11.0f %14.0f %9.2f" % (G, x, a, b, a / b))
    print()
