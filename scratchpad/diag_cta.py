"""Pourquoi le besoin AUGMENTE-t-il avec la CTA a 18 degC ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import VolumeBatiment

# Le renouvellement de 3600 m3/h correspond DEJA a l'air neuf de la CTA.
# L'apport de la CTA n'est donc pas un apport supplementaire : c'est le MEME
# debit. Le compter deux fois serait une erreur.
v = VolumeBatiment(volume_m3=300.0, t_ext_C=-5.0, ua_enveloppe_W_K=45.0,
                   debit_renouv_m3h=3600.0, t_consigne_C=20.0,
                   apports_internes_W=500.0)
b = v.besoin_chauffage()
print("renouvellement  : %.0f W" % v.pertes_renouv_W)

# Si la CTA souffle a 18 degC au lieu de -5, l'air entre plus chaud : les
# pertes par renouvellement baissent a m_dot*cp*(20-18) au lieu de (20-(-5)).
from ThermodynamicCycles.Building.volume import masse_volumique_air, CP_AIR
m = masse_volumique_air(-5.0) * 3600.0 / 3600.0
print("m_dot           : %.3f kg/s" % m)
print("pertes si air entre a 18 degC : %.0f W (au lieu de %.0f W)"
      % (m * CP_AIR * (20.0 - 18.0), m * CP_AIR * 25.0))
print("\n=> le modele doit remplacer T_ext par T_soufflage pour la part")
print("   d'air neuf, pas AJOUTER un second terme.")
