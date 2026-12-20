"""Pourquoi la reproductibilite est-elle cassee depuis le recalage ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building import meteo as M

a = M.TemperatureExterieure(-8, 12, 15, 36, graine=42)
b = M.TemperatureExterieure(-8, 12, 15, 36, graine=42)
print("series egales :", a.t_horaire_C == b.t_horaire_C)
diff = [(i, x, y) for i, (x, y) in enumerate(zip(a.t_horaire_C, b.t_horaire_C))
        if x != y]
print("nb heures differentes :", len(diff))
print("premieres :", diff[:3])
print("recalages : a=%r  b=%r" % (getattr(a, "_recalage", None),
                                  getattr(b, "_recalage", None)))
