"""AAPE isolation d'un batiment industriel : valeurs avant/apres.

Cas : atelier de 12 000 m3 en climat froid (Te = -5 degC), consigne 19 degC,
renouvellement d'air 0,5 vol/h. On compare trois etats de l'enveloppe.
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import VolumeBatiment

V = 12000.0          # m3
TE = -5.0            # degC
TCONS = 19.0         # degC
RENOUV = 0.5 * V     # m3/h (0,5 vol/h)
APPORTS = 8000.0     # W (process, eclairage, occupants)
HEURES = 2000.0      # h/an de chauffage effectif
PRIX = 90.0          # EUR/MWh gaz brule

# UA de l'enveloppe selon son etat (W/K)
ETATS = [
    ("Etat initial (toiture et murs non isoles)", 2400.0, 0.0),
    ("Apres isolation toiture seule", 1500.0, 60.0),
    ("Apres isolation toiture + murs", 900.0, 165.0),
]

ref = None
print("%-44s %8s %9s %9s %10s %9s" %
      ("etat", "UA", "besoin", "MWh/an", "economie", "retour"))
for nom, ua, cout in ETATS:
    v = VolumeBatiment(volume_m3=V, t_ext_C=TE, ua_enveloppe_W_K=ua,
                       debit_renouv_m3h=RENOUV, t_consigne_C=TCONS,
                       apports_internes_W=APPORTS)
    v.initialiser()
    besoin = v.besoin_chauffage()
    mwh = besoin * HEURES / 1e6
    if ref is None:
        ref = (besoin, mwh, cout)
        gain = 0.0
        retour = 0.0
    else:
        gain = (ref[1] - mwh) * PRIX * 1000.0 / 1000.0
        gain = (ref[1] - mwh) * PRIX
        retour = cout * 1000.0 / gain if gain > 0 else float("inf")
    print("%-44s %8.0f %9.0f %9.1f %10.0f %9.1f"
          % (nom, ua, besoin, mwh, gain, retour / 12.0 if retour else 0.0))

print("\ndetail du premier etat :")
v = VolumeBatiment(volume_m3=V, t_ext_C=TE, ua_enveloppe_W_K=2400.0,
                   debit_renouv_m3h=RENOUV, t_consigne_C=TCONS,
                   apports_internes_W=APPORTS)
v.initialiser()
v.besoin_chauffage()
print("  enveloppe      : %7.0f W" % v.pertes_enveloppe_W)
print("  renouvellement : %7.0f W" % v.pertes_renouv_W)
print("  apports        : %7.0f W" % -APPORTS)
print("  besoin         : %7.0f W" % v.besoin_chauffage_W)
print("  part enveloppe : %.0f %%" % (100 * v.pertes_enveloppe_W / v.besoin_chauffage_W))
