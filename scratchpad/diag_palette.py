"""Le noeud calandre est-il visible dans la PALETTE et instanciable par l'IHM ?"""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication
app = QApplication([])

from PyqtSimulator import calc_conf

cls = calc_conf.get_class_from_opcode(505)
print("1. titre palette :", cls.op_title)
print("2. icone :", cls.icon)
print("3. nombre total de noeuds enregistres :", len(calc_conf.CALC_NODES))
print("4. opcode 505 ->", calc_conf.CALC_NODES[505].__name__)

# La palette liste les noeuds par famille : on verifie qu'il est atteignable
try:
    from PyqtSimulator.calc_drag_listbox import QDMDragListbox
    print("5. calc_drag_listbox importable : oui")
except Exception as e:
    print("5. calc_drag_listbox :", type(e).__name__, e)
