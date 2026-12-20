"""Ports air du noeud Volume de batiment : entree air neuf, sortie air extrait."""
import os
import sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication.instance() or QApplication([])

import PyqtSimulator.calc_conf as cc
from PyqtSimulator.nodes.esm_node_helpers import CalcNode
from NodeEditor.nodeeditor.node_scene import Scene
from AHU.AirPort.AirPort import AirPort
from AHU.air_humide.air_humide import Air_T_db
from PyqtSimulator.nodes.generic_ahu_helpers import air_state

SCENE = Scene()


class SourceAir(CalcNode):
    """Source d'air minimale : publie un AirPort serialise."""
    op_code = 99901
    op_title = "Source air"

    def __init__(self, scene):
        super().__init__(scene, inputs=[], outputs=[1])
        self.value = [7.0, 0.5, 1.013, 38.0]


cls = cc.CALC_NODES[995]
volume = cls(SCENE)
print("INPUTS  :", volume.INPUTS)
print("OUTPUTS :", volume.OUTPUTS)
print("entrees de noeud :", len(volume.inputs), "| sorties :", len(volume.outputs))

# --- cas 1 : rien de cable -------------------------------------------------
volume.evalImplementation()
print("\n[sans port] extrait =", volume.value)
print("[sans port] besoin   =", volume._model.besoin_chauffage_W if volume._model else None)

# --- cas 2 : air neuf cable (0,5 kg/s a 22 degC, 7 g/kg) -------------------
src = SourceAir(SCENE)
# on force un etat d'air neuf : 0,5 kg/s, w 7 g/kg, 1,013 bar, 22 degC
port = AirPort()
port.w, port.F, port.P, port.h = 7.0, 0.5, 1.013e5, 45.0
src.value = [port.w, port.F, port.P / 1e5, port.h]
volume.inputs[0].edges = []


class FauxEdge:
    def __init__(self, node):
        self.start_socket = type("S", (), {"node": node})()


volume.inputs[0].edges = [FauxEdge(src)]
print("\n[diag] src.value =", src.value)
try:
    print("[diag] air_state(src.value) =", air_state(src.value))
except Exception as exc:
    import traceback
    traceback.print_exc()
volume.evalImplementation()

etat = volume._model
print("\n[avec port] debit CTA lu  =", 0.5 / 1.18 * 3600.0, "m3/h (annonce)")
print("[avec port] T zone        =", round(etat.t_consigne_C, 2))
print("[avec port] pertes renouv =", round(etat.pertes_renouv_W, 1), "W")
print("[avec port] besoin        =", round(etat.besoin_chauffage_W, 1), "W")
print("[avec port] extrait       =", volume.value)
print("[avec port] avertissement =", volume._avertissement_air)

if volume.value and volume.value[0]:
    a = volume.value[0]
    print("\nAirPort extrait : w=%.2f g/kg  F=%.3f kg/s  P=%.0f Pa  h=%.1f kJ/kg"
          % (a[0], a[1], a[2] * 1e5, a[3]))
    print("T extrait deduite de h :", round(Air_T_db(h=a[3], w=a[0]), 2), "degC")
