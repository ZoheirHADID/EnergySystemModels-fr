"""Verification des increments de la fiche isolation, et des hypotheses."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.volume import VolumeBatiment

V, TE, TCONS, HEURES, PRIX = 12000.0, -5.0, 19.0, 2000.0, 90.0
APPORTS, RENOUV = 8000.0, 0.5 * 12000.0


def besoin(ua):
    v = VolumeBatiment(volume_m3=V, t_ext_C=TE, ua_enveloppe_W_K=ua,
                       debit_renouv_m3h=RENOUV, t_consigne_C=TCONS,
                       apports_internes_W=APPORTS)
    v.initialiser()
    return v.besoin_chauffage()


b0 = besoin(2400.0)
b1 = besoin(1500.0)
b2 = besoin(900.0)
m = lambda b: b * HEURES / 1e6

print("besoins  : %.0f / %.0f / %.0f W" % (b0, b1, b2))
print("energies : %.1f / %.1f / %.1f MWh/an" % (m(b0), m(b1), m(b2)))
print("\ngain toiture seule : %.1f MWh/an -> %.0f EUR/an a %.0f EUR/MWh"
      % (m(b0) - m(b1), (m(b0) - m(b1)) * PRIX, PRIX))
print("gain toiture+murs  : %.1f MWh/an -> %.0f EUR/an"
      % (m(b0) - m(b2), (m(b0) - m(b2)) * PRIX))
print("\nreduction du besoin :")
print("  toiture seule    : %.0f %%" % (100 * (1 - b1 / b0)))
print("  toiture + murs   : %.0f %%" % (100 * (1 - b2 / b0)))

# temps de retour avec des couts d'investissement
for nom, cout_k, gain_kwh in (
        ("toiture seule", 60.0, m(b0) - m(b1)),
        ("toiture + murs", 165.0, m(b0) - m(b2))):
    gain_eur = gain_kwh * PRIX
    mois = cout_k * 1000.0 / gain_eur * 12.0 if gain_eur > 0 else 0
    print("\n%s : %.0f kEUR / %.0f EUR/an -> %.1f mois" %
          (nom, cout_k, gain_eur, mois))
