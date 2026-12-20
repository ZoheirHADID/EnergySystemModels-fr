"""Remet la vanne reglante et le puits dans la scene, par edition du JSON.

Geometrie relevee sur la scene livree « Regulation de debit par PID » :
  - vanne 933 : in = [(0, type 2)]  out = [(0, type 1), (1, type 5)]
  - puits 30  : in = [(0, type 1)]  out = [(0, type 5)]
  - chaine eau : source(0,type1) -> vanne.in0 ; vanne.out0 -> batterie.eau ;
                 batterie.sortie_eau -> puits.in0
  - signal : PID.output -> vanne.ouverture (signal_link sans arete)
"""
import io
import json
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import sys
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

from NodeEditor.nodeeditor.node_scene import Scene
from NodeEditor.nodeeditor.node_edge import Edge

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")

d = json.load(io.open(CHEMIN, encoding="utf-8"))
propre = lambda s: str(s).encode("ascii", "replace").decode("ascii")
for n in d["nodes"]:
    print("  op %-4s %-22s in=%s out=%s" % (
        n["op_code"], propre(n.get("title", ""))[:22],
        [(s["index"], s["socket_type"]) for s in n.get("inputs", [])],
        [(s["index"], s["socket_type"]) for s in n.get("outputs", [])]))
