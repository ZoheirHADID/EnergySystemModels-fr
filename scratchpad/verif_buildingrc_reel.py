"""Verifie les imports et les valeurs reelles de Building.BuildingRC."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Building.BuildingRC import BuildingRC, ParoiMassive, Sol, Object, ZoneThermique

print("Building.BuildingRC      : OK")
print("ZoneThermique is BuildingRC :", ZoneThermique is BuildingRC)

import AHU.Building.BuildingRC as ancien
print("alias AHU.Building        : OK,", ancien.BuildingRC is BuildingRC)

# --- besoin de chauffage, zone sans inertie (comportement VolumeBatiment) ---
z = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
               debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)
besoin = z.besoin_chauffage()
print("\n besoin UA seul :", round(besoin, 3), "W (attendu", 45 * 25, ")")

# --- avec paroi massive : l'inertie change le besoin et l'etat ---
paroi = ParoiMassive(surface_m2=200, epaisseur_m=0.2, conductivite_W_mK=1.7,
                     masse_volumique_kg_m3=2300, capacite_J_kgK=880,
                     h_int_W_m2K=7.7, h_ext_W_m2K=25.0)
z2 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=0,
                debit_renouv_m3h=0, t_consigne_C=20, paroi=paroi)
z2.initialiser(20.0, 20.0)
print(" besoin avec paroi :", round(z2.besoin_chauffage(), 3), "W")
print(" R_int paroi :", round(paroi.resistance_int_K_W, 8), "K/W")
print(" C_paroi     :", round(paroi.capacite_J_K, 1), "J/K")

# --- API historique Object : la sortie de la doc tient-elle toujours ? ---
local = Object()
local.T_ext = -2.0
local.debit_soufflage = 500
local.T_int = 18.0
for _ in range(60):
    local.calculate(dt=60)
print("\n Object ->", local.T_int, local.Q_total, local.E_mur)
