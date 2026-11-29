"""Le noeud Meteo : construction, editeur, et icone."""
import os
import sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc
from NodeEditor.nodeeditor.node_scene import Scene

cls = cc.CALC_NODES[180]
print("classe :", cls.__name__)
print("onDoubleClicked surcharge :",
      cls.onDoubleClicked is not cc.CalcNode.onDoubleClicked
      if hasattr(cc, "CalcNode") else "n/a")
print("edit_meteo_source present :", hasattr(cls, "edit_meteo_source"))
print("icone declaree :", cls.icon)

scene = Scene()
n = cls(scene)
print("noeud construit :", n.op_title)
print("sorties :", len(n.outputs or []))
print("lat widget :", n.content.lat_edit.text())
print("debit widget :", n.content.V_flow_edit.text())
