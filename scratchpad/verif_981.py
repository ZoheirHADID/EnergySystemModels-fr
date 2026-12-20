"""Rejoue le controle publie du noeud 981 (paroi composite)."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from HeatTransfer import CompositeWall

# tole 1 mm + laine 20 mm lambda 0,04 + acier 5 mm, Ti 180, Te 25, A 50 m2,
# he 15, hi 20 -> controle publie : 12,57 kW, 75,4 MWh/an sur 6 000 h
mur = CompositeWall.Object(he=15, hi=20, Ti=180, Te=25, A=50)
mur.add_layer(thickness=0.001, conductivity=50.0)      # tole
mur.add_layer(thickness=0.020, conductivity=0.04)      # laine 20 mm
mur.add_layer(thickness=0.005, conductivity=50.0)      # acier
res = mur.calculate()
q = mur.Q


print("Q          :", round(q, 1), "W   (publie 12570 W)")
print("Q en kW    :", round(q / 1000, 2), "  (publie 12.57)")
print("energie/an :", round(q * 6000 / 1e6, 1), "MWh  (publie 75.4)")
