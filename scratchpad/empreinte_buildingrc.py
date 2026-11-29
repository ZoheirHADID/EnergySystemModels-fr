"""Empreinte de Building.BuildingRC : compare l'etat courant a la reference.

A relancer APRES la refonte de Building.BuildingRC. Chaque ligne affiche OK ou
ECART. Un ECART n'est pas forcement un bug : c'est un changement de physique a
documenter. Voir scratchpad/ETAT_BUILDINGRC_AVANT_REFONTE.md.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

#: valeurs relevees le 2026-11-29, avant la refonte
REFERENCE = {
    "ex1_besoin_W": 1125.0,
    "ex2_besoin_W": 17390.26464023807,
    "ex2_capacite_paroi_J_K": 80960000.0,
    "ex3_T_int": 18.18538828587805,
    "ex3_Q_total": -162763.9071177696,
    "ex3_E_mur": -171.27880431530977,
}

echecs = []


def comparer(nom, valeur, reference):
    if reference is None:
        print("  %-24s %s" % (nom, valeur))
        return
    if valeur == reference:
        print("  OK     %-20s %s" % (nom, valeur))
    else:
        print("  ECART  %-20s %s   (reference %s)" % (nom, valeur, reference))
        echecs.append(nom)


# --------------------------------------------------------------------------- #
print("== 1. Imports et alias ==")
try:
    from Building.BuildingRC import (
        BuildingRC, CP_AIR, ParoiMassive, RHO_AIR, Sol, THERMOSTAT,
        ZoneThermique, masse_volumique_air)
    print("  OK     Building.BuildingRC : BuildingRC, ParoiMassive, Sol, "
          "ZoneThermique, constantes")
except Exception as exc:
    print("  ECART  import Building.BuildingRC :", exc)
    echecs.append("import")

try:
    from Building.BuildingRC import Object
    print("  OK     API historique Object")
except Exception as exc:
    print("  ECART  import Object :", exc)
    echecs.append("Object")
    Object = None

for chemin, nom in ((("AHU.Building.BuildingRC"), "AHU.Building.BuildingRC"),
                    (("ThermodynamicCycles.Building.volume"), "ThermodynamicCycles.Building.volume"),
                    (("Building.zone"), "Building.zone")):
    try:
        __import__(chemin)
        print("  OK     alias %s" % nom)
    except Exception as exc:
        print("  ECART  alias %s : %s" % (nom, str(exc)[:60]))
        echecs.append(nom)

# --------------------------------------------------------------------------- #
print("\n== 2. Champs de la dataclass ==")
CHAMPS_ATTENDUS = [
    "volume_m3", "t_ext_C", "ua_enveloppe_W_K", "debit_renouv_m3h",
    "t_consigne_C", "apports_internes_W", "reseau_enveloppe", "paroi", "sol",
    "t_consigne_froid_C", "masse_volumique_air_kg_m3",
    "masse_volumique_variable", "cp_air_J_kgK"]
import dataclasses

reels = [f.name for f in dataclasses.fields(BuildingRC)]
for champ in CHAMPS_ATTENDUS:
    if champ in reels:
        print("  OK     champ %s" % champ)
    else:
        print("  ECART  champ %s MANQUANT" % champ)
        echecs.append("champ " + champ)
nouveaux = [c for c in reels if c not in CHAMPS_ATTENDUS]
if nouveaux:
    print("  NOUVEAU :", ", ".join(nouveaux), "-- a documenter")

print("\n== 3. Defauts ==")
comparer("masse_volumique_variable", BuildingRC.__dataclass_fields__[
    "masse_volumique_variable"].default, True)
comparer("soufflage par defaut", BuildingRC.SOUFFLAGE_PAR_DEFAUT, THERMOSTAT)

# --------------------------------------------------------------------------- #
print("\n== 4. Valeurs de reference ==")
zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                  debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)
comparer("ex1_besoin_W", zone.besoin_chauffage(), REFERENCE["ex1_besoin_W"])

paroi = ParoiMassive(surface_m2=200, epaisseur_m=0.2, conductivite_W_mK=1.7,
                     masse_volumique_kg_m3=2300, capacite_J_kgK=880,
                     h_int_W_m2K=7.7, h_ext_W_m2K=25.0)
zone2 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=0,
                   debit_renouv_m3h=0, t_consigne_C=20, paroi=paroi)
zone2.initialiser(20.0, 20.0)
comparer("ex2_besoin_W", zone2.besoin_chauffage(), REFERENCE["ex2_besoin_W"])
comparer("ex2_capacite_paroi_J_K", paroi.capacite_J_K,
         REFERENCE["ex2_capacite_paroi_J_K"])

if Object is not None:
    local = Object()
    local.T_ext = -2.0
    local.debit_soufflage = 500
    local.T_int = 18.0
    for _ in range(60):
        local.calculate(dt=60)
    comparer("ex3_T_int", local.T_int, REFERENCE["ex3_T_int"])
    comparer("ex3_Q_total", local.Q_total, REFERENCE["ex3_Q_total"])
    comparer("ex3_E_mur", local.E_mur, REFERENCE["ex3_E_mur"])

print("\n== 5. ParoiMassive refuse un materiau par defaut ==")
try:
    ParoiMassive(surface_m2=200, epaisseur_m=0.2, conductivite_W_mK=1.7,
                 masse_volumique_kg_m3=2300, capacite_J_kgK=880,
                 h_int_W_m2K=0.0, h_ext_W_m2K=25.0)
    print("  ECART  aucune erreur levee sur h_int = 0")
    echecs.append("validation ParoiMassive")
except ValueError:
    print("  OK     ValueError sur h_int = 0")

print("\n== SYNTHESE ==")
if echecs:
    print("  %d ECART(S) : %s" % (len(echecs), ", ".join(echecs)))
    print("  -> relire la page buildingrc.rst avant de rien changer :")
    print("     un ecart est soit un bug, soit un changement de physique.")
else:
    print("  Aucun ecart : la documentation actuelle reste exacte.")
sys.exit(1 if echecs else 0)
