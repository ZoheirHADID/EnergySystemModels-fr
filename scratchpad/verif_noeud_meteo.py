"""Le noeud Meteo est-il devenu editable ?"""
import os
import sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc
from NodeEditor.nodeeditor.node_scene import Scene

cls = cc.CALC_NODES[180]
print("classe          :", cls.__name__)
print("FIELDS declares :", len(getattr(cls, "FIELDS", []) or []))
print("CHOICES declares:", len(getattr(cls, "CHOICES", []) or []))
print("declaratif      :", cls._is_declarative_node_class())
print("openParametersDialog :", hasattr(cls, "openParametersDialog"))

scene = Scene()
n = cls(scene)
print("\nnoeud construit :", n.op_title)
print("inputs/outputs  :", len(n.inputs or []), "/", len(n.outputs or []))
print("lat par defaut  :", n.get_param_text("lat", "?"))
print("vflow par defaut:", n.get_param_text("vflow", "?"))
