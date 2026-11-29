"""Verifie temperature_equilibre et simuler_annee sur la nouvelle librairie."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Building.BuildingRC import BuildingRC

# --- temperature_equilibre : question inverse de besoin_chauffage -----------
zone = BuildingRC(volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45,
                  debit_renouv_m3h=0, t_consigne_C=20, apports_internes_W=0)
besoin = zone.besoin_chauffage()
print("besoin a 20 degC :", besoin, "W")

# a mi-puissance, la zone doit se stabiliser plus bas
t_eq = zone.temperature_equilibre(q_chauffage_W=besoin / 2.0)
print("T equilibre a puissance moitie :", round(t_eq, 3), "degC")
# controle : a cette temperature, le besoin doit valoir la puissance fournie
print("verif : besoin(T_eq) =", round(BuildingRC(
    volume_m3=300, t_ext_C=-5, ua_enveloppe_W_K=45, debit_renouv_m3h=0,
    t_consigne_C=t_eq, apports_internes_W=0).besoin_chauffage(), 3),
      "W (attendu", besoin / 2.0, ")")

# --- simuler_annee : 8760 h synthetiques ------------------------------------
import math

serie = [10.0 + 10.0 * math.sin(2 * math.pi * (h / 8760.0 - 0.25))
         for h in range(8760)]
zone2 = BuildingRC(volume_m3=300, ua_enveloppe_W_K=45, debit_renouv_m3h=0,
                   t_consigne_C=20, t_ext_C=serie[0])
besoin_annuel = zone2.simuler_annee(t_ext_horaire_C=serie)
print("\nbesoin annuel  :", round(besoin_annuel, 1), "kWh")
print("puissance max  :", round(zone2.puissance_max_chauffage_W, 1), "W")
print("T zone min/max :", round(zone2.t_zone_min_C, 2),
      "/", round(zone2.t_zone_max_C, 2), "degC")
print("heures sous consigne :", round(zone2.heures_sous_consigne_h, 2))
print("longueur serie T zone :", len(zone2.t_zone_horaire_C))
