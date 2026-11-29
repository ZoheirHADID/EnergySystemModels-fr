"""Que vaut l'ouverture de la vanne apres le lien de signal ?"""
import os
import sys
import tempfile

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication(sys.argv)
os.chdir(tempfile.gettempdir())

from PyqtSimulator.calc_sub_window import CalculatorSubWindow
from PyqtSimulator.nodes.signal_bus import node_model

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")
w = CalculatorSubWindow()
w.fileLoad(CHEMIN)
print("liens de signal :")
for l in w.scene.signal_links if hasattr(w.scene, "signal_links") else []:
    print("  ", l)

w.recalcAll(allow_nodal=False)

for n in w.scene.nodes:
    op = getattr(n, "op_code", None)
    if op not in (933, 910):
        continue
    m = node_model(n)
    titre = str(getattr(n, "title", "?")).encode("ascii", "replace").decode()[:20]
    print("\nop %s %s invalide=%s" % (op, titre, getattr(n, "isInvalid", lambda: False)()))
    if m is None:
        print("   modele None")
        continue
    for attr in ("ouverture", "opening", "delta_P", "output", "sp", "pv", "kp", "u", "y"):
        if hasattr(m, attr):
            print("   %-12s = %r" % (attr, getattr(m, attr)))
