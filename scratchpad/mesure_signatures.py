"""Combien de paramètres ont une liste de valeurs DANS LA SIGNATURE ?

Deux formes sont mesurées :
* la valeur par défaut est une chaîne (`zone='H1'`) : candidates possibles ;
* la valeur par défaut est None : la liste n'apparaît qu'en docstring.
"""
import inspect
import collections
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

from CEE import CEE, validite  # noqa: E402
import pages_cee as P  # noqa: E402

formes = collections.Counter()
noms = collections.Counter()
for code in sorted(validite.fiches_applicables(P.DATE)):
    if code not in CEE.FICHE_REGISTRY:
        continue
    f = P._fiche(code)
    for nom, p in inspect.signature(f).parameters.items():
        if nom.startswith("_") or nom in ("version_fiche", "version"):
            continue
        defaut = p.default
        if defaut is inspect.Parameter.empty:
            formes["obligatoire (pas de défaut)"] += 1
        elif isinstance(defaut, str):
            formes["défaut = chaîne"] += 1
        elif defaut is None:
            formes["défaut = None"] += 1
        else:
            formes[type(defaut).__name__] += 1
        noms[nom] += 1
print("formes de signature :", dict(formes))
print("paramètres distincts :", len(noms))
print("les plus fréquents :", noms.most_common(18))
