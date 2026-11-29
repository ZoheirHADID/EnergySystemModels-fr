"""Un groupe froid reel a-t-il une variabilite de COP avec le taux de charge ?

Le modele `ThermodynamicCycles.Chiller` construit un cycle thermodynamique :
tevap, tcond, debit de frigorigene F, eta_is. Il n'a AUCUNE notion de taux de
charge. On mesure ce qui se passe quand on baisse le debit : c'est ainsi qu'un
utilisateur exprimerait "50 % de charge".
"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Chiller import Object as Chiller

print("Hypothese : reduire le debit de frigorigene = reduire la charge\n")
print("%8s %10s %10s %8s %10s" % ("F/Fnom", "Q_evap kW", "W_comp kW", "EER", "Q cond kW"))

ref = None
for frac in (1.0, 0.75, 0.5, 0.25):
    ch = Chiller(fluid='R134a',
                 evap_params={'Ti_degC': 5.0, 'surchauff': 2.0,
                              'F': 1.0 * frac},
                 comp_params={'Tcond_degC': 40.0, 'eta_is': 0.8},
                 cond_params={'subcooling': 2.0})
    ch.calculate_cycle()
    q = ch.EVAP.Q_evap / 1000.0
    w = ch.COMP.Q_comp / 1000.0
    qc = ch.Q_condTot / 1000.0
    eer = ch.EER
    if ref is None:
        ref = (q, w, eer)
    print("%8.2f %10.2f %10.2f %8.3f %10.2f" % (frac, q, w, eer, qc))

print("\nEER a 100 %% : %.3f ; a 50 %% : %.3f" % (ref[2], eer))
print("=> l'EER est CONSTANT : le modele ne connait pas le taux de charge,")
print("   il ne fait que reduire la taille du cycle.")

