"""Rejoue le listing StraightPipe tel que publie dans le guide 004-hydraulic."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Source import Source
from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.Hydraulic.StraightPipe import Object as StraightPipe


def troncon(debit_m3h, dn_mm, longueur=250.0):
    src = Source.Object()
    src.fluid, src.Ti_degC, src.Pi_bar = "water", 7.0, 4.0
    src.F_m3h = debit_m3h
    src.calculate()

    pipe = StraightPipe()
    pipe.Inlet.callback = pipe.Outlet.callback = None
    Fluid_connect(pipe.Inlet, src.Outlet)
    pipe.Inlet.callback = pipe.Outlet.callback = None
    pipe.Outlet.P = None
    pipe.d_hyd = dn_mm / 1000.0
    pipe.L = longueur
    pipe.material = "commercial_steel"
    pipe.alpha = 0.0
    pipe.calculate()
    return pipe


print("-- attendu (guide et handbook) : 234748 / 76468 / 30823 Pa")
for dn in (100, 125, 150):
    p = troncon(90.0, dn)
    print("   DN%-4d V=%4.2f m/s  dP=%6.0f Pa  dP/L=%4.0f Pa/m"
          % (dn, p.V, p.delta_P, p.delta_P / p.L))

