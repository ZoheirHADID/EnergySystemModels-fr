"""Positions des sockets du PID : lecture des specs et du calcul effectif."""
import os
import sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc
from PyqtSimulator.calc_conf import OP_NODE_SIGNAL_PID
from NodeEditor.nodeeditor.node_scene import Scene

cls = cc.get_class_from_opcode(OP_NODE_SIGNAL_PID)
print("SOCKET_POS_INPUTS  :", cls.SOCKET_POS_INPUTS)
print("SOCKET_POS_OUTPUTS :", cls.SOCKET_POS_OUTPUTS)
print("INPUTS / OUTPUTS   :", cls.INPUTS, cls.OUTPUTS)

scene = Scene()
n = cls(scene)
socks_in = list(n.inputs or [])
socks_out = list(n.outputs or [])
print("nb entrees :", len(socks_in), "| nb sorties :", len(socks_out))

for i, s in enumerate(socks_in + socks_out):
    try:
        xy = s.node.getSocketPosition(s.index, s.position, 2)
        print("socket %-6s %d.%d -> (%7.1f, %7.1f)"
              % (s.position, getattr(s.node, "id", 0) % 1000, s.index, xy[0], xy[1]))
    except Exception as e:
        print("socket %s %d -> erreur %s" % (s.position, s.index, str(e)[:50]))
