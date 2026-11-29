"""La scene « Volume de batiment » se calcule-t-elle avec les bonnes valeurs ?"""
import io
import json
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt5.QtWidgets import QApplication

app = QApplication([])

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")

d = json.load(io.open(CHEMIN, encoding="utf-8"))
print("noeuds :", len(d["nodes"]), "| aretes :", len(d["edges"]))

for n in d["nodes"]:
    op = n.get("op_code")
    titre = str(n.get("title", "")).encode("ascii", "replace").decode("ascii")
    contenu = n.get("content", {})
    if op in (995, 690, 933):
        cles = {k: v for k, v in contenu.items()
                if k in ("vol", "text", "ua", "qrenouv", "tcons", "tsouff",
                         "qsouff", "efficiency", "heating", "cooling",
                         "target_t", "kvs", "ouverture")}
        print("  op %-4s %-30s %s" % (op, titre, cles))
    else:
        print("  op %-4s %s" % (op, titre))
