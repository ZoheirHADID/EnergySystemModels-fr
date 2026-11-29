"""Pourquoi la vanne donne-t-elle un delta_P absurde (3,4 GPa) ?"""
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
w.recalcAll(allow_nodal=False)

for n in w.scene.nodes:
    if getattr(n, "op_code", None) in (933, 910, 10, 500):
        m = node_model(n)
        titre = str(getattr(n, "title", "?")).encode("ascii", "replace").decode()[:24]
        if m is None:
            print("%-24s modele None" % titre)
            continue
        d = {k: getattr(m, k) for k in ("F", "P", "T_degC", "delta_P", "kv", "Kv")
             if hasattr(m, k)}
        print("%-24s %s" % (titre, d))
        # la vanne : quelles entrees ?
        if hasattr(n, "inputs"):
            for i, s in enumerate(n.inputs or []):
                print("     in[%d] edges=%s" % (i, len(getattr(s, "edges", []) or [])))
