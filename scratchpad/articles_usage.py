"""Pour chaque article recent, ou est-il utilise dans le code ?

Objectif : voir si l'article a servi a implementer une correlation, ou s'il
n'est cite que dans le registre (aucune fonction ne le consomme).
"""
import os
import re
import sys

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels"
sys.path.insert(0, RACINE + r"\src")

from ThermodynamicCycles.References import registry as r

RECENTS = [
    "gungor_winterton_1986", "kandlikar_1990", "shah_1979", "shah_2009",
    "cavallini_2006", "dobson_chato_1998", "cooper_1984", "rouhani_axelsson_1970",
    "muller_steinhagen_heck_1986", "chisholm_1967", "kim_mudawar_2012",
    "kim_mudawar_2013", "martin_1996", "yan_lin_1999", "amalfi_2016",
    "wang_1999_louver", "wang_2000_plain", "jin_2013", "winandy_2002",
    "lemort_2009", "kim_pettersen_bullard_2004", "liao_2000",
]

SRC = RACINE + r"\src"
# index fichier -> contenu
fichiers = {}
for dossier, _, noms in os.walk(SRC):
    for f in noms:
        if f.endswith(".py"):
            p = os.path.join(dossier, f)
            try:
                fichiers[p] = open(p, encoding="utf-8", errors="replace").read()
            except OSError:
                pass

for cle in RECENTS:
    ou = []
    for p, texte in fichiers.items():
        if ("'" + cle + "'") in texte or ('"' + cle + '"') in texte:
            ou.append(os.path.relpath(p, SRC))
    # on ecarte le registre lui-meme
    ou = [x for x in ou if not x.endswith("registry.py")]
    print("%-28s %s" % (cle, ", ".join(ou) if ou else "--- AUCUN USAGE"))
