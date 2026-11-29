"""Sorties reelles a publier dans la page 'volume de batiment' du guide."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

print("=== 1. bureau 300 m3, -5 degC, consigne 20, 0,5 vol/h ===")
from ThermodynamicCycles.Building.volume import VolumeBatiment

v = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                   debit_renouv_m3h=150.0, t_consigne_C=20.0,
                   apports_internes_W=500.0)
v.initialiser()
besoin = v.besoin_chauffage()
print("capacite      : %.0f J/K" % v.capacite_J_K)
print("enveloppe     : %.1f W" % v.pertes_enveloppe_W)
print("renouvellement: %.1f W" % v.pertes_renouv_W)
print("besoin        : %.1f W" % besoin)

print("\n=== 2. avec CTA soufflant a 18 degC, 150 m3/h ===")
b2 = v.besoin_chauffage(t_soufflage_C=18.0, debit_soufflage_m3h=150.0)
print("besoin        : %.1f W" % b2)

print("\n=== 3. CTA soufflant la totalite du renouvellement ===")
b3 = v.besoin_chauffage(t_soufflage_C=20.0, debit_soufflage_m3h=150.0)
print("besoin        : %.1f W (seule l'enveloppe reste)" % b3)

print("\n=== 4. montee en temperature, pas de temps ===")
v2 = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                    debit_renouv_m3h=150.0, t_consigne_C=20.0,
                    apports_internes_W=500.0)
v2.initialiser(10.0)
print("t = 10 degC, puissance 2004 W pendant 600 s :")
for k in range(3):
    t = v2.pas_de_temps(600.0, 2004.0)
    print("   apres %d min : %.2f degC" % ((k + 1) * 10, t))
