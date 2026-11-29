"""Le modele calandre marche-t-il pour chauffer de l'eau avec de la vapeur qui condense ?

Cas vises : vapeur saturee cote calandre, eau froide cote tubes.
On regarde ce que le modele repond, et ou il ment.
"""
import contextlib
import io
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.FluidPort.FluidPort import ThermoPropsSI as T
from ThermodynamicCycles.HEX import EchangeurCalandreDesignHEX
from ThermodynamicCycles.Source import Source

# --- vapeur saturee a 3 bar absolus (Tsat = 133,5 degC) cote calandre ---
P_SAT = 3.0e5
T_SAT = T("T", "P", P_SAT, "Q", 1, "water")
print("vapeur saturee a 3 bar : T = %.2f degC, h = %.0f kJ/kg" % (
    T_SAT - 273.15, T("H", "P", P_SAT, "Q", 1, "water") / 1000))

with contextlib.redirect_stdout(io.StringIO()):
    vapeur = Source.Object()
    # A la saturation EXACTE, CoolProp refuse (« within 1e-4 % of given p ») :
    # l'etat est ambigu entre liquide et vapeur. On prend une vapeur legerement
    # surchauffee de 2 K, ce qui est de toute facon le cas reel en sortie de
    # chaudiere (la vapeur arrive toujours un peu surchauffee).
    vapeur.fluid, vapeur.Ti_degC = "water", T_SAT - 273.15 + 2.0
    vapeur.Pi_bar, vapeur.F = 3.0, 0.05
    vapeur.calculate()
    eau = Source.Object()
    eau.fluid, eau.Ti_degC, eau.Pi_bar, eau.F = "water", 20.0, 3.0, 1.0
    eau.calculate()

e = EchangeurCalandreDesignHEX(nb_tubes=40)
e.Tube_Inlet.P = None
e.Shell_Inlet.P = None
with contextlib.redirect_stdout(io.StringIO()):
    Fluid_connect(e.Tube_Inlet, eau.Outlet)        # eau froide dans les tubes
    Fluid_connect(e.Shell_Inlet, vapeur.Outlet)    # vapeur dans la calandre
    e.calculate()

print("--- ce que le modele repond ---")
print("Q = %.1f kW  |  U = %.0f W/m2.K" % (e.Qth / 1e3, e.U_global))
print("T eau sortie  = %.2f degC" % (e.T_tube_out_K - 273.15))
print("T vapeur sortie = %.2f degC" % (e.T_shell_out_K - 273.15))
print("cote chaud :", e.fluide_chaud)
print("h calandre = %.0f  h tubes = %.0f" % (e.h_calendre, e.h_tubes_intensifie))

# --- VERIFICATION : la vapeur est-elle encore de la vapeur en sortie ? ---
print()
print("--- verification d'etat a la sortie calandre ---")
o = e.Shell_Outlet
print("P sortie = %.3f bar | h = %.0f kJ/kg" % (o.P / 1e5, o.h / 1000))
try:
    q = T("Q", "P", o.P, "H", o.h, "water")
    print("titre x = %.3f  (0 = liquide sature, 1 = vapeur saturee)" % q)
    print("=> la vapeur a-t-elle condense ?", "OUI" if q < 1 else "NON")
except Exception as exc:
    print("titre indisponible :", type(exc).__name__, exc)
    phase = T("PhaseSI", "P", o.P, "H", o.h, "water") if hasattr(T, "__call__") else "?"
    print("phase :", phase)

# --- ce qu'il faudrait pour condenser : chaleur latente ---
print()
h_v = T("H", "P", P_SAT, "Q", 1, "water")
h_l = T("H", "P", P_SAT, "Q", 0, "water")
L = (h_v - h_l) / 1000
print("chaleur latente a 3 bar = %.0f kJ/kg" % L)
print("debit vapeur necessaire pour Q = %.1f kW : %.4f kg/s" % (
    e.Qth / 1e3, e.Qth / 1000 / L))
print("debit que le modele a utilise : %.3f kg/s" % e.Shell_Inlet.F)
