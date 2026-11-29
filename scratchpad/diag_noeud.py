"""Diagnostic : pourquoi evalOperation leve-t-il ?"""
import contextlib
import io
import sys
import traceback

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication
app = QApplication([])

from NodeEditor.nodeeditor.node_scene import Scene
from NodeEditor.nodeeditor.node_edge import Edge
from PyqtSimulator import calc_conf
sc = Scene()

n = calc_conf.get_class_from_opcode(505)(sc)
n.set_param_text("nb_tubes", "40")
n.set_param_text("d_shell", "219.1")
print("num(nb_tubes) =", n.num("nb_tubes"), "| num(d_shell) =", n.num("d_shell"))
print("choice(materiau) =", repr(n.choice("materiau", "Acier inoxydable 316L")))
print("choice(passes) =", repr(n.choice("passes", "2")))

s = calc_conf.get_class_from_opcode(calc_conf.OP_NODE_INPUT_P_h)(sc)
for k, v in (("fluid", "water"), ("f", 1.2), ("p", 3.0), ("t", 80.0)):
    s.set_param_text(k, str(v))
s.markDirty()
s.eval()
v = s.getOutputWithSocketIndex(0) if hasattr(s, 'getOutputWithSocketIndex') else s.value
print("sortie source :", v)




def source(ti, f):
    s = calc_conf.get_class_from_opcode(calc_conf.OP_NODE_INPUT_P_h)(sc)
    for k, v in (("fluid", "water"), ("f", f), ("p", 3.0), ("t", ti)):
        s.set_param_text(k, str(v))
    s.markDirty()
    s.eval()
    return s


n = calc_conf.get_class_from_opcode(505)(sc)
print("champs du noeud :", list(n.content.edits)[:6], "...")
a, b = source(80.0, 1.2), source(20.0, 1.5)
with contextlib.redirect_stdout(io.StringIO()):
    sc.addEdge(Edge(sc, a.outputs[0], n.inputs[0]))
    sc.addEdge(Edge(sc, b.outputs[0], n.inputs[1]))
print("entrees branchees :", [len(s.edges) for s in n.inputs])

# On appelle evalOperation directement pour voir l'exception reelle.
try:
    v1 = n.getInputWithSocketIndex(0)
    v2 = n.getInputWithSocketIndex(1)
    print("type entree 0 :", type(v1).__name__, "| entree 1 :", type(v2).__name__)
    n.evalOperation(v1, v2)
    print("evalOperation OK, Q =", n._model.Qth)
except Exception:
    traceback.print_exc()
