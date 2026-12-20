"""Trouve la classe TimeSeriesTable et la classe metier du noeud 981."""
import ast
import io
import os

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels\src"

for dossier, _, fichiers in os.walk(RACINE):
    if "__pycache__" in dossier:
        continue
    for nom in fichiers:
        if not nom.endswith(".py"):
            continue
        chemin = os.path.join(dossier, nom)
        try:
            arbre = ast.parse(io.open(chemin, encoding="utf-8").read())
        except Exception:
            continue
        for n in arbre.body:
            if isinstance(n, ast.ClassDef) and n.name in (
                    "TimeSeriesTable", "TimeSeries", "CompositeWall", "Object"):
                if n.name == "Object":
                    continue
                rel = os.path.relpath(chemin, RACINE)
                print("%-45s %s" % (rel, n.name))
