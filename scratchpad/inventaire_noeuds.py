"""Inventaire des noeuds PyqtSimulator utiles au cas "batiment + CTA"."""
import sys

sys.path.insert(0, r"A:\OneDrive\_Github_\EnergySystemModels\src")

from PyQt5.QtWidgets import QApplication

app = QApplication([])
from PyqtSimulator import calc_conf

MOTS = ("volume", "zone", "batiment", "room", "paroi", "wall", "ahu", "cta",
        "coil", "batterie", "valve", "vanne", "plate", "double", "recovery",
        "recup", "series", "chrono", "time", "source", "sink", "puits",
        "aeration", "renouv", "air")

for k, v in sorted(calc_conf.CALC_NODES.items()):
    nom = v.__name__
    if any(m in nom.lower() for m in MOTS):
        print("%4d  %s" % (k, nom))
