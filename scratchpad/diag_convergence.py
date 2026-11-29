"""Les deux cas E_h=1/E_f=1 et E_h=1,7/E_f=2,6 convergent-ils au meme point ?"""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source


def cas(**reg):
    with contextlib.redirect_stdout(io.StringIO()):
        ch = Source.Object()
        ch.fluid, ch.Ti_degC, ch.Pi_bar, ch.F = "water", 80.0, 3.0, 1.2
        ch.calculate()
        fr = Source.Object()
        fr.fluid, fr.Ti_degC, fr.Pi_bar, fr.F = "water", 20.0, 3.0, 1.5
        fr.calculate()
    e = EchangeurCalandreDesignHEX(**reg)
    e.Tube_Inlet.P = None
    e.Shell_Inlet.P = None
    with contextlib.redirect_stdout(io.StringIO()):
        Fluid_connect(e.Tube_Inlet, ch.Outlet)
        Fluid_connect(e.Shell_Inlet, fr.Outlet)
        e.calculate()
    return e


for reg in (dict(E_h=1.0, E_f=1.0), dict(E_h=1.7, E_f=2.6)):
    e = cas(**reg)
    print(reg, "-> h_tubes = %.1f  h_int = %.1f  U = %.1f  Q = %.1f kW  "
          "iter = %d  Re_t = %.0f" % (e.h_tubes, e.h_tubes_intensifie,
                                      e.U_propre, e.Qth / 1000, e.nb_iterations,
                                      e.Re_tubes))
    # les proprietes des ports ont-elles ete REEVALUEES ?
    print("   Tube_Inlet.T = %.2f C  rho = %.2f  mu = %.6f" % (
        e.Tube_Inlet.T - 273.15, e.Tube_Inlet.rho, e.Tube_Inlet.mu))
