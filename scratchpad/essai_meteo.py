"""La classe TemperatureExterieure produit-elle une annee plausible ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.Building.meteo import TemperatureExterieure

# Lyon : hiver -8 / 12, ete 15 / 36. DJU chauffage ~ 2 300, froid ~ 120.
print("=== sans calage (DJU seulement calcules) ===")
lyon = TemperatureExterieure(t_min_hiver_C=-8.0, t_max_hiver_C=12.0,
                             t_min_ete_C=15.0, t_max_ete_C=36.0)
r = lyon.resume()
print("  Tmin %.1f  Tmax %.1f  Tmoy %.1f" % (r['T_min_C'], r['T_max_C'], r['T_moy_C']))
print("  DJU chauffage %.0f  froid %.0f" % (r['DJU_chauffage'], r['DJU_froid']))
print("  avertissements :", r['avertissements'])

print("\n=== avec calage sur DJU mesures (2300 / 120) ===")
lyon2 = TemperatureExterieure(t_min_hiver_C=-8.0, t_max_hiver_C=12.0,
                              t_min_ete_C=15.0, t_max_ete_C=36.0,
                              dju_chauffage=2300.0, dju_froid=120.0)
r2 = lyon2.resume()
print("  DJU chauffage %.0f  froid %.0f  (iterations %d)"
      % (r2['DJU_chauffage'], r2['DJU_froid'], r2['iterations_calage']))

print("\n=== profil d'une journee de janvier (jour 14) ===")
j = lyon2.jour(14)
print("  min %.1f a %dh, max %.1f a %dh"
      % (min(j), j.index(min(j)), max(j), j.index(max(j))))
print("  6h %.1f | 12h %.1f | 15h %.1f | 21h %.1f" % (j[6], j[12], j[15], j[21]))

print("\n=== profil d'une journee de juillet (jour 196) ===")
j = lyon2.jour(196)
print("  min %.1f a %dh, max %.1f a %dh"
      % (min(j), j.index(min(j)), max(j), j.index(max(j))))

print("\n=== reproductibilite (meme graine) ===")
a = TemperatureExterieure(-8, 12, 15, 36, graine=42)
b = TemperatureExterieure(-8, 12, 15, 36, graine=42)
c = TemperatureExterieure(-8, 12, 15, 36, graine=43)
print("  graine 42 == 42 :", a.t_horaire_C == b.t_horaire_C)
print("  graine 42 != 43 :", a.t_horaire_C != c.t_horaire_C)
