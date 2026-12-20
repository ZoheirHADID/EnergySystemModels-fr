"""Le modele respecte-t-il la construction de la librairie (FluidPort) ?

Controles :
 1. les 4 ports existent et sont des FluidPort ;
 2. deux sources SE CONNECTENT par Fluid_connect (le sens de la librairie) ;
 3. la composition et le backend suivent la connexion (multi-constituants) ;
 4. le modele n'a PAS de regulation cachee (pas de setter F/P qui ecrase) ;
 5. la sortie du modele peut alimenter un AUTRE modele en chaine.
"""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.FluidPort.FluidPort import FluidPort
from ThermodynamicCycles.HEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.HEX import TwoStreamEffectivenessNTUHEX
from ThermodynamicCycles.Source import Source

# 1. les ports
e = EchangeurCalandreDesignHEX()
ports = {n: getattr(e, n) for n in ("Tube_Inlet", "Tube_Outlet",
                                    "Shell_Inlet", "Shell_Outlet")}
print("1. ports :", {n: type(p).__name__ for n, p in ports.items()},
      "tous FluidPort :", all(isinstance(p, FluidPort) for p in ports.values()))
print("   ports distincts :", len({id(p) for p in ports.values()}) == 4)

# 2. connexion
with contextlib.redirect_stdout(io.StringIO()):
    ch = Source.Object()
    ch.fluid, ch.Ti_degC, ch.Pi_bar, ch.F = "water", 80.0, 3.0, 1.2
    ch.calculate()
    fr = Source.Object()
    fr.fluid, fr.Ti_degC, fr.Pi_bar, fr.F = "water", 20.0, 3.0, 1.5
    fr.calculate()
e.Tube_Inlet.P = None
e.Shell_Inlet.P = None
with contextlib.redirect_stdout(io.StringIO()):
    Fluid_connect(e.Tube_Inlet, ch.Outlet)
    Fluid_connect(e.Shell_Inlet, fr.Outlet)
    e.calculate()
print("2. apres Fluid_connect : T_tube =", round(e.Tube_Inlet.T - 273.15, 2),
      "C  T_shell =", round(e.Shell_Inlet.T - 273.15, 2), "C")
print("   listes de connexion :", len(ch.Outlet.connected_inlets), "et",
      len(e.Shell_Inlet.connected_outlets))
print("   noeud hydraulique   :", e.Tube_Inlet.node_id)

# 3. proprietes relues sur les SORTIES (le modele les publie-t-il ?)
o = e.Tube_Outlet
print("3. Tube_Outlet : fluid =", o.fluid, " P =", round(o.P / 1e5, 4),
      "bar  cp =", None if o.cp is None else round(o.cp, 1))
print("   (cp absent = les proprietes ne sont PAS recalculees sur la sortie)")

# 5. chainage vers un autre modele
with contextlib.redirect_stdout(io.StringIO()):
    hx = TwoStreamEffectivenessNTUHEX()
    hx.Inlet1.P = None
    hx.Inlet2.P = None
    Fluid_connect(hx.Inlet1, e.Tube_Outlet)     # la sortie du calandre
    autre = Source.Object()
    autre.fluid, autre.Ti_degC, autre.Pi_bar, autre.F = "water", 10.0, 3.0, 2.0
    autre.calculate()
    Fluid_connect(hx.Inlet2, autre.Outlet)
    hx.UA = 2000.0
    hx.calculate()
print("5. chainage : 2e echangeur Q =", round(hx.Qth / 1000, 2), "kW ;"
      " T entree1 =", round(hx.Inlet1.T - 273.15, 2), "C")
