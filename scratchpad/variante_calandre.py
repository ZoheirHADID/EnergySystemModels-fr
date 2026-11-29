"""Sorties REELLES de la variante publiee dans la page du calandre."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.HEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source


def essai(nb_tubes=40, d_ext=0.012, fouling=0.0):
    chaud, froid = Source.Object(), Source.Object()
    chaud.fluid, chaud.Ti_degC, chaud.Pi_bar, chaud.F = "water", 80.0, 3.0, 1.2
    chaud.calculate()
    froid.fluid, froid.Ti_degC, froid.Pi_bar, froid.F = "water", 20.0, 3.0, 1.5
    froid.calculate()
    e = EchangeurCalandreDesignHEX(nb_tubes=nb_tubes, d_ext=d_ext,
                                   fouling_resistance=fouling)
    e.Tube_Inlet.P = None
    e.Shell_Inlet.P = None
    Fluid_connect(e.Tube_Inlet, chaud.Outlet)
    Fluid_connect(e.Shell_Inlet, froid.Outlet)
    e.calculate()
    return e


for etiquette, reglages in (
        ("40 tubes (defaut)", {}),
        ("60 tubes          ", {"nb_tubes": 60}),
        ("16 mm, 40 tubes   ", {"d_ext": 0.016}),
        ("encrasse Rf=2e-4 ", {"fouling": 2e-4})):
    e = essai(**reglages)
    print(etiquette, "A = %.2f m2  U = %4.0f  Q = %.1f kW" % (
        e.A_echange, e.U_global, e.Qth / 1e3))
