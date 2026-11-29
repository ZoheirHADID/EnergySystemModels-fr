"""Essai du modele calandre/tubes sur le cas de catalogue UDH 219 08C."""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source

with contextlib.redirect_stdout(io.StringIO()):
    eau = Source.Object()
    eau.fluid, eau.Ti_degC, eau.Pi_bar, eau.F = "water", 80.0, 3.0, 1.2
    eau.calculate()
    eau_froide = Source.Object()
    eau_froide.fluid, eau_froide.Ti_degC, eau_froide.Pi_bar, eau_froide.F = (
        "water", 20.0, 3.0, 1.5)
    eau_froide.calculate()

ech = EchangeurCalandreDesignHEX()
ech.Tube_Inlet.P = None
ech.Shell_Inlet.P = None
with contextlib.redirect_stdout(io.StringIO()):
    Fluid_connect(ech.Tube_Inlet, eau.Outlet)
    Fluid_connect(ech.Shell_Inlet, eau_froide.Outlet)

print("geometrie : A =", round(ech.geometrie(), 3), "m2  D_int =",
      round(ech.D_int * 1e3, 1), "mm  L_bc =", round(ech.L_bc * 1e3, 1),
      "mm  d_eq =", round(ech.d_eq * 1e3, 2), "mm")
print("S_tubes =", round(ech.S_passage_tubes * 1e4, 2), "cm2  S_cal =",
      round(ech.S_calendre * 1e4, 2), "cm2")
ech.coefficients()
print("Re_tubes =", round(ech.Re_tubes), " v =", round(ech.v_tubes, 2), "m/s")
print("Re_cal =", round(ech.Re_calendre), " v =", round(ech.v_calendre, 3), "m/s")
print("h_tubes =", round(ech.h_tubes), "-> intensifie", round(ech.h_tubes_intensifie),
      " h_cal =", round(ech.h_calendre))
print("U_propre =", round(ech.U_propre), " UA =", round(ech.UA / 1000, 3), "kW/K")
ech.calculate()
print("Q =", round(ech.Qth / 1000, 2), "kW  T_tube_out =",
      round(ech.T_tube_out_K - 273.15, 2), "C  T_shell_out =",
      round(ech.T_shell_out_K - 273.15, 2), "C")
print("dP_tubes =", round(ech.dP_tubes / 1000, 2), "kPa (sans rainures",
      round(ech.dP_tubes_sans_intensification / 1000, 2), ")  dP_cal =",
      round(ech.dP_calendre / 1000, 2), "kPa")
print("converge en", ech.nb_iterations, "iterations ; chaud cote", ech.fluide_chaud)
