"""Metadonnees reelles du noeud 980 (Series chronologiques)."""
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc

cls = cc.CALC_NODES[980]
print("classe :", cls.__name__)
print("titre  :", cls.op_title)
print("icone  :", getattr(cls, "icon", None))
print("\nchamps :")
for c in getattr(cls, "FIELDS", []) or []:
    print("  ", ("%s = %s" % (c[0], c[1])).encode("ascii", "replace").decode())
print("\nchoix :")
for c in getattr(cls, "CHOICES", []) or []:
    print("  ", (str(c)).encode("ascii", "replace").decode()[:90])
print("\nresultats :")
for r in getattr(cls, "RESULTS", []) or []:
    print("  ", (str(r)).encode("ascii", "replace").decode()[:80])
print("\nsignaux :")
for k, v in (getattr(cls, "SIGNAL_LABELS", {}) or {}).items():
    print("  ", ("%s : %s" % (k, v)).encode("ascii", "replace").decode())
print("\nentrees:", getattr(cls, "INPUTS", None), "| sorties:", getattr(cls, "OUTPUTS", None))
