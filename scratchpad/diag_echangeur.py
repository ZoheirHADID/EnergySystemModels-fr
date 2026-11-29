"""Pourquoi l'echangeur 470 et le retour 30 sont invalides dans la scene ?"""
import io
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
import json

from PyQt5.QtWidgets import QApplication

app = QApplication([])

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")
d = json.load(io.open(CHEMIN, encoding="utf-8"))

for n in d["nodes"]:
    if n["op_code"] in (470, 30, 933, 10):
        print("op %-4s %-24s content=%s" % (n["op_code"], n["title"][:24],
                                            n.get("content")))
print("\naretes (indices de noeuds) :")
idx = {n["id"]: (i, n["op_code"]) for i, n in enumerate(d["nodes"])}
for e in d["edges"]:
    s = idx.get(e.get("start_node") or e.get("start"))
    t = idx.get(e.get("end_node") or e.get("end"))
    print("   %s -> %s" % (s, t))
