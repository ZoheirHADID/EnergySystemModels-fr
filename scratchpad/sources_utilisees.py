"""Quelles sources du registre sont REELLEMENT citees par le code ?

Une source au registre mais jamais citee est une promesse non tenue : le
registre dit d'ou vient une valeur, encore faut-il que la valeur existe.
On mesure, pour chaque source, le nombre de `cite('cle')` dans src/.
"""
import os
import re
import sys

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels"
sys.path.insert(0, RACINE + r"\src")

from ThermodynamicCycles.References import registry as r

SRC = RACINE + r"\src"
textes = []
for dossier, _, fichiers in os.walk(SRC):
    for f in fichiers:
        if f.endswith(".py"):
            p = os.path.join(dossier, f)
            try:
                textes.append(open(p, encoding="utf-8", errors="replace").read())
            except OSError:
                pass
code = "\n".join(textes)

jamais, utilisees = [], []
for cle in r._SOURCES:
    # cite('cle') ou cite("cle") ou la cle en litteral
    if (("'" + cle + "'") in code) or (('"' + cle + '"') in code):
        utilisees.append(cle)
    else:
        jamais.append(cle)

print("sources au registre : %d" % len(r._SOURCES))
print("citees dans src/    : %d" % len(utilisees))
print("jamais citees       : %d\n" % len(jamais))
for cle in jamais:
    print("   ", cle)
