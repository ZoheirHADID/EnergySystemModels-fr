"""Valeurs FINALES (apres convergence) du cas de la page de documentation."""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.HEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source

with contextlib.redirect_stdout(io.StringIO()):
    ch = Source.Object()
    ch.fluid, ch.Ti_degC, ch.Pi_bar, ch.F = "water", 80.0, 3.0, 1.2
    ch.calculate()
    fr = Source.Object()
    fr.fluid, fr.Ti_degC, fr.Pi_bar, fr.F = "water", 20.0, 3.0, 1.5
    fr.calculate()

e = EchangeurCalandreDesignHEX()
e.Tube_Inlet.P = None
e.Shell_Inlet.P = None
with contextlib.redirect_stdout(io.StringIO()):
    Fluid_connect(e.Tube_Inlet, ch.Outlet)
    Fluid_connect(e.Shell_Inlet, fr.Outlet)
    e.calculate()

print("A =", round(e.A_echange, 3), "m2")
print("Re_tubes =", round(e.Re_tubes))
print("Re_calendre =", round(e.Re_calendre))
print("h_tubes =", round(e.h_tubes))
print("h_tubes_intensifie =", round(e.h_tubes_intensifie))
print("h_calendre =", round(e.h_calendre, 1))
print("U_propre =", round(e.U_propre))
print("U_global =", round(e.U_global))
print("Q =", round(e.Qth / 1e3, 2), "kW")
print("T_tube_out =", round(e.T_tube_out_K - 273.15, 2))
print("T_shell_out =", round(e.T_shell_out_K - 273.15, 2))
print("dP_tubes =", round(e.dP_tubes / 1e3, 2), "kPa")
print("dP_tubes_sans =", round(e.dP_tubes_sans_intensification / 1e3, 2), "kPa")
print("dP_calendre =", round(e.dP_calendre / 1e3, 2), "kPa")
