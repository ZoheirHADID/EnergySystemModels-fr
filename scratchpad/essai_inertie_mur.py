"""L'inertie du mur composite : activee sur demande, refusee si non renseignee."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from HeatTransfer.CompositeWall import Object as Mur

print("--- 1. sans inertie : comportement stationnaire inchange ---")
m = Mur(he=23, hi=8, Ti=20, Te=-10, A=10)
m.add_layer(0.20, material='Pl\u00e2tre')
m.calculate()
print("Q stationnaire = %.2f W ; capacite = %r" % (m.Q, m.capacite_thermique()))

print("\n--- 2. activer l'inertie sans donnée : refus explicite ---")
try:
    m.activer_inertie()
    print("PROBLEME : pas de refus")
except ValueError as e:
    print("refus :", str(e)[:150])

print("\n--- 3. avec capacite volumique fournie ---")
m2 = Mur(he=23, hi=8, Ti=20, Te=-10, A=10)
# platre : rho*cp ~ 1,1 MJ/(m3.K) -- valeur FOURNIE par l'appelant, pas inventee
m2.add_layer(0.02, material='Pl\u00e2tre', capacite_volumique=1.1e6)
m2.add_layer(0.20, material='Laine de verre', capacite_volumique=0.1e6)
m2.add_layer(0.005, material='Pl\u00e2tre', capacite_volumique=1.1e6)
C = m2.activer_inertie()
print("capacite = %.0f kJ/K" % (C / 1e3))
m2.calculate()
print("Q stationnaire = %.1f W" % m2.Q)

print("\n--- 4. pas de temps : la paroi monte en temperature ---")
for k in range(3):
    t = m2.pas_de_temps(3600.0, 500.0)
    print("  apres %d h : Ti = %.2f degC" % (k + 1, t))
