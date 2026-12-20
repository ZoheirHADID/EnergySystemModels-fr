"""Extrait les metadonnees reelles des noeuds 980 et 981."""
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc

for op in (980, 981):
    cls = cc.CALC_NODES.get(op)
    print("=== op %d ===" % op)
    if cls is None:
        print("   NON ENREGISTRE")
        continue
    print("   classe :", cls.__name__)
    print("   titre  :", cls.op_title)
    print("   icone  :", getattr(cls, "icon", None))
    champs = getattr(cls, "FIELDS", []) or []
    print("   champs (%d) :" % len(champs))
    for c in champs[:12]:
        ligne = "       %s = %s" % (c[0], c[1] if len(c) > 1 else "")
        print(ligne.encode("ascii", "replace").decode("ascii"))
    print("   entrees:", len(getattr(cls, "INPUTS", []) or []),
          "| sorties:", len(getattr(cls, "OUTPUTS", []) or []))
