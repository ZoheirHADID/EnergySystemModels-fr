"""Inventaire du registre de references et de la bibliotheque sur disque."""
import io
import os
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from ThermodynamicCycles.References import registry as r

src = r._SOURCES
print("sources au registre :", len(src))
print("racine bibliotheque :", r.racine_bibliotheque())

# combien de chemins resolvent ?
ok = manquants = sans_chemin = 0
for cle, entree in src.items():
    chemin = getattr(entree, "path", None) or getattr(entree, "chemin", None)
    if not chemin:
        sans_chemin += 1
        continue
    if os.path.exists(chemin):
        ok += 1
    else:
        manquants += 1
        print("  MANQUANT %-34s %s" % (cle, chemin[-70:]))
print("\nresolus : %d, manquants : %d, sans chemin : %d" % (ok, manquants, sans_chemin))

# nature des cles : articles de revue ?
articles = [k for k in src if "20" in k]
print("\nexemples de cles avec une annee :", articles[:12])
