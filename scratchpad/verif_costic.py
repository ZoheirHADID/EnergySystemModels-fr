"""La methode COSTIC de DJU_costic rend-elle des DJU symetriques ?

Le commentaire du module signale une asymetrie en journee miroir. On la mesure.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from MeteoCiel.DJU_costic import DJU_costic

print("journee miroir autour de 13 degC (chauffage) :")
print("  Tmin=10 Tmax=16 ->", DJU_costic(10, 16, base_chauffage=13))
print("journee miroir autour de 23 degC (froid) :")
print("  Tmin=20 Tmax=26 ->", DJU_costic(20, 26, base_refroidissement=23))

print("\njournee entierement sous la base de chauffage (Tmax <= 18) :")
print("  Tmin=0 Tmax=10 ->", DJU_costic(0, 10))
print("  attendu : 18 - 5 = 13")

print("\njournee entierement au-dessus de la base de froid (Tmin >= 23) :")
print("  Tmin=25 Tmax=35 ->", DJU_costic(25, 35))
print("  attendu : 30 - 23 = 7")
