"""Execute les trois exemples publies dans buildingrc.rst."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

# --- Exemple 1 ---
from Building.BuildingRC import BuildingRC

zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                  debit_renouv_m3h=0, t_consigne_C=20,
                  apports_internes_W=0)
print("Ex1 :", zone.besoin_chauffage(), "  (doc : 1125.0)")

# --- Exemple 2 ---
from Building.BuildingRC import ParoiMassive

paroi = ParoiMassive(surface_m2=200, epaisseur_m=0.2,
                     conductivite_W_mK=1.7, masse_volumique_kg_m3=2300,
                     capacite_J_kgK=880, h_int_W_m2K=7.7, h_ext_W_m2K=25.0)
zone2 = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=0,
                   debit_renouv_m3h=0, t_consigne_C=20, paroi=paroi)
zone2.initialiser(20.0, 20.0)
print("Ex2 :", zone2.besoin_chauffage(), paroi.capacite_J_K)

# --- Exemple 3 ---
from Building.BuildingRC import Object as Obj

local = Obj()
local.T_ext = -2.0
local.debit_soufflage = 500
local.T_int = 18.0
for _ in range(60):
    local.calculate(dt=60)
print("Ex3 :", local.T_int, local.Q_total, local.E_mur)

# --- anciens chemins ---
from AHU.Building.BuildingRC import Object as anc
print("alias AHU :", anc is Obj)
from Building.zone import ZoneThermique
print("alias zone :", ZoneThermique is BuildingRC)
