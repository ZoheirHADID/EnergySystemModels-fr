"""Erreur exacte du puits, en calculant les noeuds dans l'ordre du graphe."""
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
w.fileLoad(CHEMIN)

# ordre topologique simple : sources d'abord, puis par dependance
noeuds = list(w.scene.nodes)
faits, reste = [], list(noeuds)
for _ in range(6):
    for n in list(reste):
        amont = [e for e in w.scene.edges
                 if getattr(e, "end_socket", None) is not None
                 and e.end_socket.node is n]
        ok = True
        for e in amont:
            src = e.start_socket.node
            if src not in faits:
                ok = False
                break
        if ok:
            try:
                n.evalImplementation()
                faits.append(n)
            except Exception as ex:
                titre = str(getattr(n, "title", "?")).encode("ascii", "replace").decode()
                msg = str(ex)[:220].encode("ascii", "replace").decode()
                print("ECHEC %-26s op %-4s : %s"
                      % (titre, getattr(n, "op_code", "?"), msg))
                faits.append(n)
            reste.remove(n)
    if not reste:
        break
print("restants :", [str(getattr(n, "title", "?"))[:20] for n in reste])
