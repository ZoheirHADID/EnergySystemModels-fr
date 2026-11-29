"""Confrontation : model calandre (Kern, monophasique) contre condensation.

Le modele EchangeurCalandreDesignHEX calcule h cote calandre par la methode
de Kern, valable en monophasique. Question ouverte : que vaut-il face aux
correlations de condensation en tube (Shah 2009, Cavallini 2006), sur le cas
d'un echangeur vapeur/eau ?

On calcule les deux pour le meme point : R-134a saturant a 40 degC dans des
tubes de 8 mm, G = 300 kg/m2s, x = 0,5 -- puis on compare a ce que Kern
donnerait pour le MEME fluide, MEME vitesse massique, en monophasique.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from CoolProp.CoolProp import PropsSI

from HeatTransfer.FlowCondensation import cavallini_2006, shah_2009

FLUIDE = "R134a"
P_SAT = PropsSI("P", "T", 273.15 + 40, "Q", 0, FLUIDE)     # Pa
G = 300.0          # kg/(m2 s)
D = 0.008          # m
X = 0.5

print("Point :", FLUIDE, "saturation 40 degC, P = %.0f kPa" % (P_SAT / 1e3))
print("        G = %.0f kg/m2s, d = %.0f mm, x = %.2f\n" % (G, D * 1e3, X))

h_shah = shah_2009(FLUIDE, P_SAT, G, X, D)
print("Shah 2009     : h = %7.0f W/m2K  (regime %s)" % (h_shah["h"], h_shah["regime"]))

h_cav = cavallini_2006(FLUIDE, P_SAT, G, X, D, delta_T=4.0)
print("Cavallini 2006: h = %7.0f W/m2K" % h_cav["h"])

# Ce que donnerait Dittus-Boelter sur le liquide seul (approche de Kern) :
mu_l = PropsSI("V", "T", 273.15 + 40, "Q", 0, FLUIDE)
k_l = PropsSI("L", "T", 273.15 + 40, "Q", 0, FLUIDE)
cp_l = PropsSI("C", "T", 273.15 + 40, "Q", 0, FLUIDE)
rho_l = PropsSI("D", "T", 273.15 + 40, "Q", 0, FLUIDE)

re = G * (1 - X) * D / mu_l          # debit liquide seul
pr = cp_l * mu_l / k_l
nu = 0.023 * re ** 0.8 * pr ** 0.4
h_db = nu * k_l / D
print("\nDittus-Boelter liquide seul (approche Kern) : h = %7.0f W/m2K" % h_db)
print("   Re liquide = %.0f, Pr = %.2f" % (re, pr))
print("\nRapport condensation / monophasique : x%.1f" % (h_shah["h"] / h_db))
