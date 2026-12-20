"""Les valeurs admises d'un paramètre CEE sont-elles dans la docstring ?

Mesure : pour quelques fiches, on affiche la docstring et la signature, et on
regarde si le nom du paramètre y est suivi de valeurs citées. Sert à décider
si le tableau de synthèse peut être construit par introspection seule.
"""
import inspect
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "../EnergySystemModels/src")

import CEE.CEE as M  # noqa: E402

for nom in ("IND_UT_102", "BAT_EN_101", "BAR_EN_101", "TRA_EQ_103", "AGRI_UT_101"):
    f = getattr(M, nom)
    doc = (f.__doc__ or "").strip()
    print("=" * 70)
    print(nom, inspect.signature(f))
    print(doc[:700])
