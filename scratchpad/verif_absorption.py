"""Verifie les exemples des sections absorbees dans buildingrc."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from Building.BuildingRC import BuildingRC

v = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
               debit_renouv_m3h=150.0, t_consigne_C=20.0,
               apports_internes_W=500.0)
v.initialiser()
print("sans CTA      :", round(v.besoin_chauffage(), 1), "(doc 2004.0)")

v = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
               debit_renouv_m3h=150.0, t_consigne_C=20.0,
               apports_internes_W=500.0)
v.initialiser()
print("CTA 18 degC   :", round(v.besoin_chauffage(t_soufflage_C=18.0,
                                                 debit_soufflage_m3h=150.0), 1),
      "(doc 726.6)")

v = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
               debit_renouv_m3h=150.0, t_consigne_C=20.0,
               apports_internes_W=500.0)
v.initialiser()
print("CTA 20 degC   :", round(v.besoin_chauffage(t_soufflage_C=20.0,
                                                 debit_soufflage_m3h=150.0), 1),
      "(doc 625.0)")

v2 = BuildingRC(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                debit_renouv_m3h=150.0, t_consigne_C=20.0,
                apports_internes_W=500.0)
v2.initialiser(10.0)
for _ in range(3):
    print("pas de temps  :", round(float(v2.pas_de_temps(600.0, 2004.0)), 2))
