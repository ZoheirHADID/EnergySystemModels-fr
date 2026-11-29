"""Cles reelles des noeuds utilises par la scene."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication([])
from PyqtSimulator import calc_conf as c

for op in (170, 10, 933, 920, 921, 690, 995):
    cls = c.CALC_NODES.get(op)
    if cls is None:
        print(op, "ABSENT")
        continue
    champs = [s[0] for s in getattr(cls, "FIELDS", [])]
    choix = [s[0] for s in getattr(cls, "CHOICES", [])]
    print("op %-4s %-28s" % (op, cls.__name__))
    print("     FIELDS :", champs)
    print("     CHOICES:", choix)
