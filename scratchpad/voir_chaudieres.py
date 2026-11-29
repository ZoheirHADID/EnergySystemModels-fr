"""Compare les deux scenes chaudiere 180 et 50 degC : noeuds et champs."""
import json

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\figures\scenes"
for nom in ("chaudiere-22mw-180.json", "chaudiere-22mw-50.json"):
    d = json.load(open(RACINE + "\\" + nom, encoding="utf-8"))
    print("\n=====", nom)
    for n in d["nodes"]:
        contenu = {k: v for k, v in (n.get("content") or {}).items() if v not in ("", None)}
        print(" op %-4s %-28s %s" % (n.get("op_code"), n.get("title"), contenu))
