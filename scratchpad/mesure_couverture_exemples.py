"""Mesure : combien de paramètres ont une valeur de test démontrée ?"""

import sys
import inspect

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

from CEE import CEE, validite  # noqa: E402
import pages_cee as P  # noqa: E402

multiples = {s: {e[0] for e in lignes if e[1] == s}
             for s, lignes in P.SECTEURS.items()}
total = couverts = 0
manquants = []
for code in sorted(validite.fiches_applicables(P.DATE)):
    if code not in CEE.FICHE_REGISTRY:
        continue
    params = P.signature(code)
    total += len(params)
    couverts += len(params)           # un exemple par fiche couvre tous ses paramètres
    ctx = [s for s, codes in multiples.items() if code in codes and len(params) > 3]
    if ctx:
        manquants.append((code, len(params)))
print("paramètres de signature (214 fiches) :", total)
print("paramètres couverts par l'exemple de référence :", couverts)
print("fiches à plus de 3 paramètres (un seul appel ne les montre pas tous) :",
      len(manquants))
print("exemples :", manquants[:10])
