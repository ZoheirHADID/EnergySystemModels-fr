"""Controle de coherence : conservation de l'energie et ordres de grandeur."""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI as T
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source


def cas(nb_tubes=40, d_ext=0.012, passes=2, F_chaud=1.2, F_froid=1.5,
        E_h=1.7, E_f=2.6, fouling=0.0):
    with contextlib.redirect_stdout(io.StringIO()):
        ch = Source.Object()
        ch.fluid, ch.Ti_degC, ch.Pi_bar, ch.F = "water", 80.0, 3.0, F_chaud
        ch.calculate()
        fr = Source.Object()
        fr.fluid, fr.Ti_degC, fr.Pi_bar, fr.F = "water", 20.0, 3.0, F_froid
        fr.calculate()
    e = EchangeurCalandreDesignHEX(nb_tubes=nb_tubes, d_ext=d_ext, passes=passes,
                                   E_h=E_h, E_f=E_f, fouling_resistance=fouling)
    e.Tube_Inlet.P = None
    e.Shell_Inlet.P = None
    with contextlib.redirect_stdout(io.StringIO()):
        Fluid_connect(e.Tube_Inlet, ch.Outlet)
        Fluid_connect(e.Shell_Inlet, fr.Outlet)
        e.calculate()
    return e


e = cas()
# bilan : la puissance cote chaud doit egaler celle cote froid
q_chaud = e.Tube_Inlet.F * (e.Tube_Inlet.h - e.Tube_Outlet.h)
q_froid = e.Shell_Inlet.F * (e.Shell_Outlet.h - e.Shell_Inlet.h)
print("Q modele      = %.3f kW" % (e.Qth / 1000))
print("bilan cote chaud = %.3f kW" % (q_chaud / 1000))
print("bilan cote froid = %.3f kW" % (q_froid / 1000))
print("ecart relatif = %.2e" % (abs(q_chaud - q_froid) / e.Qth))

# temperatures de sortie relues par CoolProp sur P et h
for nom, port in (("tubes", e.Tube_Outlet), ("calandre", e.Shell_Outlet)):
    t = T("T", "P", port.P, "H", port.h, "water") - 273.15
    print("%s : P = %.4f bar  T = %.2f C" % (nom, port.P / 1e5, t))

# sensibilite : effets attendus
print()
print("plus de tubes      :", round(cas(nb_tubes=60).Qth / 1000, 1), "kW")
print("tubes de 16 mm     :", round(cas(d_ext=0.016).Qth / 1000, 1), "kW")
print("sans intensif.     :", round(cas(E_h=1.0).Qth / 1000, 1), "kW")
print("encrassement 0,0002:", round(cas(fouling=2e-4).Qth / 1000, 1), "kW")
e1, e2 = cas(E_f=1.0), cas(E_f=2.6)
print("dP tubes E_f 1 / 2,6 :", round(e1.dP_tubes, 0), "/", round(e2.dP_tubes, 0), "Pa")
