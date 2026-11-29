"""Mesure : la docstring d'une fiche nomme-t-elle ses paramètres et leurs valeurs ?

On compte, sur les 214 fiches, combien de paramètres de signature apparaissent
dans la docstring, et combien sont suivis de valeurs citées entre apostrophes.
C'est ce taux qui décide de la méthode d'extraction du tableau de synthèse.
"""
import inspect
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")
sys.path.insert(0, "tools")

from CEE import CEE, validite  # noqa: E402
import pages_cee as P  # noqa: E402

fiches = validite.catalogue()["fiches"]
total = nommes = avec_valeurs = 0
exemples_manquants = []
for code in sorted(validite.fiches_applicables(P.DATE)):
    if code not in CEE.FICHE_REGISTRY:
        continue
    f = P._fiche(code)
    doc = f.__doc__ or ""
    for param in P.signature(code):
        total += 1
        if param in doc:
            nommes += 1
            # valeurs citées après le paramètre, jusqu'à la fin de la phrase
            suite = doc[doc.index(param) + len(param):][:220]
            if re.search(r"['\"]\w", suite):
                avec_valeurs += 1
            elif param not in ("Data",):
                exemples_manquants.append((code, param, suite[:70].replace("\n", " ")))
print("paramètres de signature :", total)
print("nommés dans la docstring :", nommes, "(%.0f %%)" % (100 * nommes / total))
print("suivis de valeurs citées :", avec_valeurs, "(%.0f %%)" % (100 * avec_valeurs / total))
print("sans valeurs citées :", len(exemples_manquants), "dont :")
for ligne in exemples_manquants[:12]:
    print("   ", ligne)
