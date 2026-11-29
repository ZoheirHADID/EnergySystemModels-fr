"""Vérification à la main du socle électrique (cas calculables de tête)."""
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "src")

from PV.Electrique import (GenerateurPV, NoeudElectrique, Onduleur, Reseau,
                           StockageBatterie, Utilisation, courant_serie)

# 1) courant série : U0 = 110 V, R = 0,5 ohm, S = 3 kW -> I = 3000/110 = 27,27 A
print("I(S/U)  ", round(courant_serie(3.0, 110.0, 0.0), 4))
# équation : U0 I - R I² = S  avec R = 0,5
i = courant_serie(3.0, 110.0, 0.5)
print("I(rés.) ", round(i, 4), "vérif", round(110 * i - 0.5 * i * i, 6))

# 2) générateur 11 modules x 1 chaîne, U0 module 33 V (Voc/3 pour l'exemple)
g = GenerateurPV(nb_modules_par_chaine=11, nb_chaines=1, u0_module_V=10.0)
print("U0 gen  ", g.u0_gen_V, "| S =", g.calculate(2.2), "| I =", round(g.I_A, 4),
      "| U =", round(g.U_V, 4))
g.s_dispo_kVA = 1.0
print("limite  ", g.calculate(5.0), g.limite)

# 3) onduleur 96 %
o = Onduleur(rendement=0.96)
o.calculate(10.0, 400.0)
print("AC      ", o.S_sortie_kVA, "| pertes", round(o.pertes_kW, 4))

# 4) stockage 10 kWh, rendement aller-retour 0,81 (0,9 par sens)
b = StockageBatterie(capacite_kWh=10.0, soc=0.5, soc_min=0.1, soc_max=0.9,
                     puissance_charge_kW=5.0, rendement_aller_retour=0.81)
print("charge  ", b.calculate(+5.0, dt_h=1.0), "| énergie",
      round(b.energie_kWh, 4), "| soc", round(b.soc, 4))
print("décharge", b.calculate(-5.0, dt_h=1.0), "| énergie",
      round(b.energie_kWh, 4), "| saturé", b.sature)
# décharge jusqu'au plancher : 4,5 kWh utiles -> 5 kWh demandés
print("plancher", b.calculate(-5.0, dt_h=2.0), "| soc", round(b.soc, 4),
      "| saturé", b.sature)

# 5) utilisation et réseau
u = Utilisation(puissance_kW=8.0, facteur_puissance=0.8)
print("usage   ", u.calculate(), "kVA")
r = Reseau()
print("réseau +", r.calculate(+2.0), "| injection", r.injection_kVA,
      "| soutirage", r.soutirage_kVA)
print("réseau -", r.calculate(-3.0), "| injection", r.injection_kVA,
      "| soutirage", r.soutirage_kVA)

# 6) nœud : 10 kVA entrant, 8 + 2 sortant -> déséquilibre nul
n = NoeudElectrique()
n.brancher("onduleur", 10.0)
n.brancher("charges", 8.0, aval=True)
n.brancher("réseau", 2.0, aval=True)
print("nœud    ", n.calculate(), "| déséquilibre", n.desequilibre_kVA)
