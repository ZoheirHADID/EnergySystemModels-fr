"""Inventaire des CLASSES publiques des modules cites par l'item 7."""
import ast
import io
import os

CIBLES = [
    (r"A:\OneDrive\_Github_\EnergySystemModels\src\Signals", "Signals"),
    (r"A:\OneDrive\_Github_\EnergySystemModels\src\HeatTransfer", "HeatTransfer"),
    (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\nodes", "nodes"),
]

for racine, etiquette in CIBLES:
    print("=== %s ===" % etiquette)
    if not os.path.isdir(racine):
        print("   (absent)")
        continue
    for nom in sorted(os.listdir(racine)):
        if not nom.endswith(".py") or nom == "__init__.py":
            continue
        chemin = os.path.join(racine, nom)
        try:
            arbre = ast.parse(io.open(chemin, encoding="utf-8").read())
        except Exception:
            continue
        classes = [n.name for n in arbre.body
                   if isinstance(n, ast.ClassDef) and not n.name.startswith("_")]
        if classes and any("Time" in c or "Composite" in c or "Wall" in c
                           for c in classes):
            print("  %-30s %s" % (nom, ", ".join(classes)))
