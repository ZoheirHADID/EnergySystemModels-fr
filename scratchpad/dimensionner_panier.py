"""Combien de cellules faut-il pour que le media A+ tourne a sa vitesse nominale ?

Donnee constructeur : un media M6/F7 classe A+ tient environ 3 400 m3/(m2.h)
(0,94 m/s) a sa perte de charge nominale de 85 Pa. On cherche le panier qui
tient 20 000 m3/h a cette vitesse, et on regarde ce que valent alors les deux
jeux.
"""
import math
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Aeraulic.FanPower import FanPower

QV_H = 20000.0
QV = QV_H / 3600.0
Q_NOM_A = 3400.0        # m3/(m2.h) du media A+ a 85 Pa
DP_NOM_A = 85.0
COTE = 0.592

surface_necessaire = QV_H / Q_NOM_A
cellules = surface_necessaire / COTE ** 2
print("media A+ a %.0f m3/(m2.h) : il faut %.2f m2, soit %.1f cellules 592x592"
      % (Q_NOM_A, surface_necessaire, cellules))
print("(le comparatif en annonce 6 : %.2f m2, soit %.0f m3/(m2.h))"
      % (6 * COTE ** 2, QV_H / (6 * COTE ** 2)))
print()

# Pour un media POCHE (G4/M6 ISO 16890), la plage ASHRAE est 0,25 a 2,5 m/s
# de vitesse frontale, soit 900 a 9 000 m3/(m2.h) : 2,64 m/s est dans le haut
# de la plage, ce qui est coherent avec 6 cellules.
print("media a poches a 2,64 m/s : dans la plage ASHRAE (0,25 a 2,5 m/s),")
print("un peu au-dessus -- d'ou une perte de charge superieure au nominal.")
print()
print("conclusion provisoire : comparer 6 cellules de poches et 6 cellules")
print("de media plisse A+ compare deux media a des vitesses frontales")
print("differentes ; ce n'est pas un comparatif, c'est une erreur de panier.")
