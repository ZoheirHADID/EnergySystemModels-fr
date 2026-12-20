"""Cherche un texte dans les .rst de la doc, et rapporte fichier:ligne."""
import io
import os
import sys

RACINE = r"A:\OneDrive\_Github_\energysystemmodels-fr\docs\source"
motif = sys.argv[1] if len(sys.argv) > 1 else "ProjectEconomics"

trouves = 0
lignes_sortie = []
for dossier, _, fichiers in os.walk(RACINE):
    for nom in fichiers:
        if not nom.endswith(".rst"):
            continue
        chemin = os.path.join(dossier, nom)
        try:
            lignes = io.open(chemin, encoding="utf-8").read().split("\n")
        except Exception:
            continue
        for i, ligne in enumerate(lignes, 1):
            if motif in ligne:
                rel = os.path.relpath(chemin, RACINE)
                lignes_sortie.append("%s:%d: %s" % (rel, i, ligne.strip()[:100]))
                trouves += 1
for ligne in lignes_sortie:
    print(ligne.encode("ascii", "replace").decode("ascii"))
print("total :", trouves)
