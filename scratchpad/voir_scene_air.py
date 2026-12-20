"""Inventaire d'une scene : noeuds, champs et liaisons."""
import json
import sys

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels-handbook\figures\scenes"
          r"\air-comprime-7bar.json")
d = json.load(open(CHEMIN, encoding="utf-8"))
print("cles :", list(d)[:10])
noeuds = d.get("nodes") or []
print("noeuds :", len(noeuds))
for n in noeuds:
    champs = {k: v for k, v in n.items() if k not in ("inputs", "outputs", "width", "height")}
    print(" ", {k: champs[k] for k in list(champs)[:6]})
