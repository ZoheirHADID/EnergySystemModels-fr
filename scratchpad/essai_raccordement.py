"""Essai du raccordement condensation/calandre sur la geometrie CIAT CORELIS."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.HEX.CondensationCalandre import CondensationCalandreDesign
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import EchangeurCalandreDesignHEX

# geometrie de catalogue : calandre DN200, tubes en U, 2 passes
geo = EchangeurCalandreDesignHEX()
geo.nb_tubes = 40
geo.L_tube = 0.8
geo.d_ext = 0.016
geo.epaisseur_tube = 0.001
geo.materiau = 'acier inoxydable 316L'
geo.geometrie()
print("geometrie : S_calendre = %.4f m2, d_eq = %.1f mm, A = %.2f m2"
      % (geo.S_calendre, geo.d_eq * 1e3, geo.A_echange))

# R-134a qui condense a 40 degC dans la calandre
d = CondensationCalandreDesign(geo=geo, fluide='R134a',
                               P_cond=None, debit_massique=0.35)
from CoolProp.CoolProp import PropsSI
d.P_cond = float(PropsSI('P', 'T', 273.15 + 40, 'Q', 0, 'R134a'))
print("P_cond = %.0f kPa" % (d.P_cond / 1e3))

# cote tubes : il faut un fluide caloporteur pour h_tubes
import contextlib
import io as _io

from ThermodynamicCycles.Connect import Fluid_connect
from ThermodynamicCycles.Source import Source


def _source(ti, f):
    s = Source.Object()
    s.fluid, s.Ti_degC, s.Pi_bar, s.F = 'water', ti, 3.0, f
    with contextlib.redirect_stdout(_io.StringIO()):
        s.calculate()
    return s


geo.Tube_Inlet.P = None
geo.Shell_Inlet.P = None
geo.Tube_Inlet.F = 1.2
geo.Shell_Inlet.F = 0.35
from CoolProp.CoolProp import PropsSI as _P
for port, T in ((geo.Tube_Inlet, 293.15), (geo.Shell_Inlet, 313.15)):
    port.fluid = 'water'
    port.h = float(_P('H', 'T', T, 'P', 3e5, 'water'))
    port.P = 3e5

# Le cote calandre est en CONDENSATION : on ne lui demande pas h par Kern.
# On calcule seulement le cote tubes, puis on remplace explicitement h_calendre.
d_int = geo.d_ext - 2.0 * geo.epaisseur_tube
_ = geo.Tube_Inlet
geo.v_tubes = _.F / (_.rho * geo.S_passage_tubes)
geo.Re_tubes = _.rho * geo.v_tubes * d_int / _.mu
Pr = _.cp * _.mu / _.lamda
from ThermodynamicCycles.HEX.ShellAndTubeDesignHEX import _gnielinski
geo.h_tubes = _gnielinski(geo.Re_tubes, Pr) * _.lamda / d_int
geo.h_tubes_intensifie = geo.h_tubes * geo.E_h
print("h tubes (Gnielinski, eau) = %.0f W/m2K" % geo.h_tubes_intensifie)
d.calculer()
print("\n--- condensation ---")
print("flux massique faisceau : %.1f kg/(m2 s)" % d.flux_massique)
print("titre moyen            : %.2f" % d.titre_moyen)
print("regime                 : %s" % d.regime)
print("h condensation         : %.0f W/m2K" % d.h_condensation)
print("U global               : %.0f W/m2K" % d.U_global)
print("UA                     : %.0f W/K" % d.UA)
print("puissance latente      : %.1f kW" % (d.puissance / 1e3))
print("\navertissements :")
for a in d.avertissements:
    print("   -", a)
print("\ncitations :")
for c in d.citations:
    print("   -", str(c)[:120])

