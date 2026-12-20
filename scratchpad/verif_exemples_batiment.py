"""Rejoue TOUS les exemples publies dans 003-batiment/ et compare aux sorties.

Un exemple de documentation qui ne rend pas ce qui est ecrit est un mensonge :
ce script existe pour que Sphinx ne soit pas le seul juge.
"""
import math
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Building.BuildingRC import BuildingRC, ParoiMassive

ecarts = []


def attendu(nom, obtenu, reference):
    ok = (obtenu == reference
          or (isinstance(reference, float) and abs(obtenu - reference) < 1e-6))
    print(("  OK     " if ok else "  ECART  ") + nom + " = " + str(obtenu))
    if not ok:
        ecarts.append((nom, obtenu, reference))


print("-- buildingrc.rst, exemple 1")
z1 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)
attendu("besoin", z1.besoin_chauffage(), 1125.0)

print("-- buildingrc.rst, exemple 2")
paroi = ParoiMassive(surface_m2=200, epaisseur_m=0.2, conductivite_W_mK=1.7,
                     masse_volumique_kg_m3=2300, capacite_J_kgK=880,
                     h_int_W_m2K=7.7, h_ext_W_m2K=25.0)
z2 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=0,
                debit_renouv_m3h=0, t_consigne_C=20, paroi=paroi)
z2.initialiser(20.0, 20.0)
attendu("besoin paroi", round(z2.besoin_chauffage(), 5), 17390.26464)
attendu("C_paroi", paroi.capacite_J_K, 80960000.0)

print("-- buildingrc.rst, exemple 3 (API Object)")
from Building.BuildingRC import Object
local = Object()
local.T_ext = -2.0
local.debit_soufflage = 500
local.T_int = 18.0
for _ in range(60):
    local.calculate(dt=60)
attendu("T_int", local.T_int, 18.18538828587805)
attendu("Q_total", local.Q_total, -162763.9071177696)
attendu("E_mur", local.E_mur, -171.27880431530977)

print("-- buildingrc.rst, temperature_equilibre")
z3 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)
besoin = z3.besoin_chauffage()
t_eq = z3.temperature_equilibre(q_chauffage_W=besoin / 2.0)
attendu("T equilibre", t_eq, 7.5)
attendu("besoin(T_eq)", BuildingRC(
    volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45, debit_renouv_m3h=0,
    t_consigne_C=t_eq, apports_internes_W=0).besoin_chauffage(), 562.5)

print("-- buildingrc.rst, simuler_annee")
serie = [10.0 + 10.0 * math.sin(2 * math.pi * (h / 8760.0 - 0.25))
         for h in range(8760)]
z4 = BuildingRC(volume_m3=300, ua_enveloppe_W_K=45, debit_renouv_m3h=0,
                t_consigne_C=20, t_ext_C=serie[0])
attendu("kWh", z4.simuler_annee(t_ext_horaire_C=serie), 3942.0)
attendu("P_max", z4.puissance_max_chauffage_W, 900.0)
attendu("T_min", z4.t_zone_min_C, 20.0)

print("-- volume_batiment.rst, premier calcul")
v = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
               debit_renouv_m3h=150.0, t_consigne_C=20.0,
               apports_internes_W=500.0)
v.initialiser()
besoin_v = v.besoin_chauffage()
attendu("capacite kJ/K", round(v.capacite_J_K / 1e3), 363)
attendu("enveloppe W", round(v.pertes_enveloppe_W, 1), 1125.0)
attendu("renouvellement W", round(v.pertes_renouv_W, 1), 1379.0)
attendu("besoin W", round(besoin_v, 1), 2004.0)

print("-- ordre des appels (piege documente)")
v2 = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                debit_renouv_m3h=150.0, t_consigne_C=20.0,
                apports_internes_W=500.0)
v2.initialiser()
attendu("pertes avant besoin", v2.pertes_enveloppe_W, 0.0)

print("-- volume_batiment.rst, regime transitoire (exemple qui etait casse)")
from Building.BuildingRC import BuildingRC as BR

v2 = BR(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
        debit_renouv_m3h=150.0, t_consigne_C=20.0, apports_internes_W=500.0)
v2.initialiser(10.0)
sortie = []
for _ in range(3):
    sortie.append(round(float(v2.pas_de_temps(600.0, 2004.0)), 2))
for i, (obtenu, reference) in enumerate(zip(sortie, [11.59, 12.92, 14.05])):
    attendu("pas %d" % (i + 1), obtenu, reference)

print("\n== SYNTHESE ==")
if ecarts:
    print("  %d ecart(s)" % len(ecarts))
    for nom, obt, ref in ecarts:
        print("   ", nom, "->", obt, "attendu", ref)
else:
    print("  Tous les exemples de la doc rendent ce qui est ecrit.")
sys.exit(1 if ecarts else 0)
