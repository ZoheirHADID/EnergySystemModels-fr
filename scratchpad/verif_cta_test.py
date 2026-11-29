"""Verification a la main du besoin avec CTA, apres correction du double compte."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import (
    CP_AIR, VolumeBatiment, masse_volumique_air)

# Cas du test : V=300, Te=-5, UA=45, renouvellement 150 m3/h, consigne 20,
# apports 500 W ; CTA soufflant 1200 m3/h a 22 degC.
v = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                   debit_renouv_m3h=150.0, t_consigne_C=20.0,
                   apports_internes_W=500.0)

# le debit de CTA (1200) DEPASSE le renouvellement (150) : seule la part
# d'air neuf (150 m3/h) entre a 22 degC, le reste est du recyclage.
part_cta = 150.0
part_ext = 0.0
p_env = 45.0 * 25.0
p_cta = masse_volumique_air(22.0) * part_cta / 3600.0 * CP_AIR * (20.0 - 22.0)
besoin = p_env + p_cta - 500.0
print("enveloppe   : %8.1f W" % p_env)
print("air neuf    : %8.1f W (negatif = la CTA apporte)" % p_cta)
print("apports     : %8.1f W" % -500.0)
print("BESOIN      : %8.1f W" % besoin)

obtenu = v.besoin_chauffage(t_soufflage_C=22.0, debit_soufflage_m3h=1200.0)
print("modele      : %8.1f W" % obtenu)
print("avertissements :")
for a in v.avertissements:
    print("   -", a[:110])
