"""Le modele de volume rend-il un comportement de batiment plausible ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import VolumeBatiment, CP_AIR

# Bureau 300 m3, enveloppe isolee, 0,5 vol/h de renouvellement, -5 degC dehors
v = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                   debit_renouv_m3h=150.0, t_consigne_C=20.0,
                   apports_internes_W=500.0)
v.initialiser(20.0)
print("capacite thermique : %.0f kJ/K" % (v.capacite_J_K / 1e3))
b = v.besoin_chauffage()
print("besoin sans CTA    : %.0f W (enveloppe %.0f W + renouvellement %.0f W - apports 500 W)"
      % (b, v.pertes_enveloppe_W, v.pertes_renouv_W))

# avec une CTA qui souffle 1200 m3/h a 22 degC
b2 = v.besoin_chauffage(t_soufflage_C=22.0, debit_soufflage_m3h=1200.0)
print("besoin avec CTA 22 degC, 1200 m3/h : %.0f W" % b2)

# constante de temps
import math
print("tau de la zone     : %.0f s" % (v.capacite_J_K / (v.ua_enveloppe_W_K + 150.0/3.6*1.2*CP_AIR)))

# montee en temperature depuis 10 degC, puissance du besoin
v2 = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                    debit_renouv_m3h=150.0, t_consigne_C=20.0,
                    apports_internes_W=500.0)
v2.initialiser(10.0)
print("\nmontee en temperature a puissance constante (besoin initial) :")
for k in range(7):
    t = v2.pas_de_temps(600.0, b)
    print("  apres %2d h : %.2f degC" % ((k + 1) * 10 / 60.0, t))
