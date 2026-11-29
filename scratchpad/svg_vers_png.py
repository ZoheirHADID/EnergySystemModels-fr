"""Rend un SVG du guide en PNG, pour le relire à l'œil avant publication."""
import os
import sys

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
from PyQt5.QtCore import QSize, Qt  # noqa: E402
from PyQt5.QtGui import QColor, QImage, QPainter  # noqa: E402
from PyQt5.QtSvg import QSvgRenderer  # noqa: E402
from PyQt5.QtWidgets import QApplication  # noqa: E402

app = QApplication.instance() or QApplication([])

source, cible = sys.argv[1], sys.argv[2]
rendu = QSvgRenderer(source)
taille = rendu.defaultSize()
echelle = 1.0
image = QImage(QSize(int(taille.width() * echelle), int(taille.height() * echelle)),
               QImage.Format_ARGB32)
image.fill(QColor("#ffffff"))
peintre = QPainter(image)
rendu.render(peintre)
peintre.end()
assert image.save(cible), "échec de l'écriture PNG"
print(cible, image.width(), "x", image.height())
