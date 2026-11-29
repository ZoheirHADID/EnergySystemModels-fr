"""Le nouveau noeud Volume s'enregistre-t-il et calcule-t-il ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication([])

import PyqtSimulator.calc_conf as cf
from PyqtSimulator.nodes import building_volume  # noqa: F401  (enregistre)

print("opcode 995 :", cf.OP_NODE_BUILDING_VOLUME)
n = cf.CALC_NODES.get(995)
print("classe enregistree :", n.__name__ if n else "ABSENTE")
print("titre :", n.op_title if n else "-")
print("champs :", len(n.FIELDS) if n else 0)
print("signaux :", list(n.SIGNAL_OUTPUT_KEYS) if n else [])
