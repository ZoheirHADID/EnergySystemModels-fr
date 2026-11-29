"""Erreur exacte des noeuds invalides de la scene volume + CTA."""
import os
import sys
import tempfile

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication(sys.argv)
os.chdir(tempfile.gettempdir())

from PyqtSimulator.calc_sub_window import CalculatorSubWindow

CHEMIN = (r"A:\OneDrive\_Github_\EnergySystemModels\src\PyqtSimulator\json"
          r"\4 - Composants et utilites\Volume de batiment - CTA et echangeur EC.json")
w = CalculatorSubWindow()
if not w.fileLoad(CHEMIN):
    raise SystemExit("chargement impossible")

for n in w.scene.nodes:
    try:
        n.evalImplementation()
    except Exception as e:
        titre = str(getattr(n, "title", "?")).encode("ascii", "replace").decode()
        msg = str(e)[:100].encode("ascii", "replace").decode()
        print("ECHEC %-26s op %-4s : %s" % (titre, getattr(n, "op_code", "?"), msg))
