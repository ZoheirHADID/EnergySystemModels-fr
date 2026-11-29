"""Rend un SVG en PNG pour contrôle visuel (aucun moteur SVG en ligne de commande ici).

    python scratchpad/rendu_svg.py docs/source/images/schema_echangeurs_familles.svg
"""
import sys
from pathlib import Path

from PyQt5.QtCore import QSize, Qt
from PyQt5.QtGui import QImage, QPainter
from PyQt5.QtSvg import QSvgRenderer
from PyQt5.QtWidgets import QApplication

app = QApplication([])
for chemin in sys.argv[1:]:
    p = Path(chemin)
    r = QSvgRenderer(str(p))
    taille = r.defaultSize()
    if not taille.isValid():
        taille = QSize(980, 560)
    img = QImage(taille, QImage.Format_ARGB32)
    img.fill(Qt.white)
    pe = QPainter(img)
    r.render(pe)
    pe.end()
    sortie = p.with_suffix(".png")
    img.save(str(sortie))
    print("rendu :", sortie, taille.width(), "x", taille.height())
