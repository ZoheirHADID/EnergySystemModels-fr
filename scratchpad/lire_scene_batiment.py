"""Que contient la scene 'Batiment 7 - debit variable' ?"""
import io
import json
import os

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\3 - Hydraulique\Batiment 7 - debit variable.json")
d = json.load(io.open(CHEMIN, encoding="utf-8"))
print("clefs racine :", list(d.keys()))

noeuds = d.get("nodes", [])
print("noeuds :", len(noeuds))
prop = lambda s: str(s).encode("ascii", "replace").decode("ascii")
vus = {}
for n in noeuds:
    op = n.get("op_code")
    vus[op] = vus.get(op, 0) + 1
print("\nopcodes utilises :")
for op, k in sorted(vus.items()):
    print("  op %-4s x%d" % (op, k))

