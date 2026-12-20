"""Rejoue l'exemple AirMix de la page, pour tenir la valeur de la legende."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from AHU.FreshAir.AirMix import Object as AirMix
from AHU.FreshAir.FreshAir import Object as FreshAir

neuf = FreshAir()
neuf.T, neuf.RH, neuf.F_m3h = -5, 80, 3000
neuf.calculate()

repris = FreshAir()
repris.T, repris.RH, repris.F_m3h = 20, 45, 7000
repris.calculate()

mx = AirMix()
mx.Inlet1 = neuf.Outlet
mx.Inlet2 = repris.Outlet
mx.calculate()

print("T_mix  :", round(mx.Outlet.T, 2), "degC  (legende : 12,03)")
print("part air neuf :", round(3000 / 10000 * 100), "%")
