"""Liste les CLASSES publiques par module de src, pour verifier le perimetre."""
import ast
import io
import os

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels\src\Facture"

for nom in sorted(os.listdir(RACINE)):
    if not nom.endswith(".py"):
        continue
    chemin = os.path.join(RACINE, nom)
    arbre = ast.parse(io.open(chemin, encoding="utf-8").read())
    classes = [n.name for n in arbre.body
               if isinstance(n, ast.ClassDef) and not n.name.startswith("_")]
    if classes:
        print("%-28s %s" % (nom, ", ".join(classes)))
    else:
        print("%-28s (aucune classe publique)" % nom)
