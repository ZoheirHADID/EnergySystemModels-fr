import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source

with contextlib.redirect_stdout(io.StringIO()):
    froid = Source.Object()
    froid.fluid, froid.Ti_degC, froid.Pi_bar, froid.F = "water", 20.0, 3.0, 1.5
    froid.calculate()

ech = EchangeurCalandreDesignHEX()
ech.Shell_Inlet.P = None
with contextlib.redirect_stdout(io.StringIO()):
    Fluid_connect(ech.Shell_Inlet, froid.Outlet)

s = ech.Shell_Inlet
print("F =", s.F, " cp =", s.cp, " mu =", s.mu, " lamda =", s.lamda, " rho =", s.rho)
ech.geometrie()
print("S_calendre =", ech.S_calendre, " d_eq =", ech.d_eq)
ech.v_calendre = s.F / (s.rho * ech.S_calendre)
ech.Re_calendre = s.rho * ech.v_calendre * ech.d_eq / s.mu
print("v =", ech.v_calendre, " Re =", ech.Re_calendre)
j = 0.36 * ech.Re_calendre ** -0.55
Pr = s.cp * s.mu / s.lamda
print("j_H =", j, " Pr =", Pr, " Pr^(1/3) =", Pr ** (1 / 3))
print("h =", j * (s.lamda / ech.d_eq) * Pr ** (1 / 3))
print("type lamda :", type(s.lamda), " type mu :", type(s.mu))
