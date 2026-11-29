"""Essai REEL du noeud PyqtSimulator « Echangeur a calandre (Kern) »."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication([])

from PyqtSimulator import calc_conf
from PyqtSimulator.calc_window import CalcSubWindow  # noqa: E402

print("opcode declare :", calc_conf.OP_NODE_SHELLTUBE_HEX)
cls = calc_conf.get_class_from_opcode(calc_conf.OP_NODE_SHELLTUBE_HEX)
print("classe :", cls.__name__, "| titre :", cls.op_title)
