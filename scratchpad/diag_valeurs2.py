"""Valeurs de la scene, lues sur les modeles des noeuds."""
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

propre = lambda s: str(s).encode("ascii", "replace").decode("ascii")
ATTRS = ("besoin_chauffage_W", "T_zone_C", "Q_heating_kW", "T_supply_degC",
         "F_supply_kg_s", "Q_recovery_kW", "delta_P", "Qth_kW")
for n in w.scene.nodes:
    m = node_model(n)
    op = getattr(n, "op_code", None)
    titre = propre(getattr(n, "title", "?"))[:24]
    invalide = getattr(n, "isInvalid", lambda: False)()
    if m is None:
        print("op %-4s %-24s modele=None invalide=%s" % (op, titre, invalide))
        continue
    interets = {a: getattr(m, a) for a in ATTRS if hasattr(m, a)}
    print("op %-4s %-24s invalide=%-5s %s" % (op, titre, invalide, interets))
