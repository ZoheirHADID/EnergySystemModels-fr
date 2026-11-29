"""Bilan attendu du volume tel qu'il est parametre dans la scene."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import VolumeBatiment

v = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                   debit_renouv_m3h=3600.0, t_consigne_C=20.0,
                   apports_internes_W=500.0)
v.initialiser()

sans_cta = v.besoin_chauffage()
print("1. besoin SANS air souffle      : %8.0f W" % sans_cta)
print("   enveloppe %.0f W + renouvellement %.0f W - apports %.0f W"
      % (v.pertes_enveloppe_W, v.pertes_renouv_W, 500.0))

avec_cta = v.besoin_chauffage(t_soufflage_C=18.0, debit_soufflage_m3h=3600.0)
print("\n2. besoin AVEC CTA a 18 degC    : %8.0f W" % avec_cta)
print("   capacite de l'air            : %8.0f kJ/K" % (v.capacite_J_K / 1e3))
