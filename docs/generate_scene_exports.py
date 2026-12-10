"""Exporte en SVG des scènes réelles de l'IHM PyqtSimulator, sans écran.

Chaque schéma d'**assemblage** du guide (cycle, réseau) vient d'une scène livrée
avec l'IHM (``PyqtSimulator/json/``), rendue par le même chemin que l'action
« Exporter la scène en SVG… » de ``calc_window.py``, moins la boîte de dialogue.

    py -3.12 docs/generate_scene_exports.py

La bibliothèque doit être importable (``PyqtSimulator`` sur le chemin Python).
Le script s'exécute depuis un répertoire temporaire : l'IHM écrit un journal
``pyqtsimulator_runtime.log`` dans le répertoire courant.
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
os.environ.setdefault("QT_QPA_FONTDIR", "C:/Windows/Fonts")

IMAGES = Path(__file__).resolve().parent / "source" / "images"

# largeur (px de scène) au-delà de laquelle le nom d'un nœud passe à la ligne
LARGEUR_NOM = 125.0

# scène (relative à PyqtSimulator/json) -> fichier produit dans images/
SCENES = {
    "2 - Froid et cryogenie/Machine frigorifique.json": "scene_machine_frigorifique.svg",
}


def nommer_les_noeuds(fenetre) -> None:
    """Écrit sous chaque symbole le titre du nœud, celui du tableau de la page
    (option « afficher le nom » du nœud dans l'IHM), et masque les notes de texte :
    noires sur fond sombre et tronquées à l'export, leur texte est dans la page.
    Agit sur la fenêtre ouverte seulement ; le fichier de la scène n'est pas touché."""
    from PyQt5.QtWidgets import QApplication

    for noeud in fenetre.scene.nodes:
        if type(noeud).__module__.endswith(".text_note"):
            noeud.grNode.setVisible(False)
            continue
        noeud.EQUIPMENT_NAME_MAX_WIDTH = LARGEUR_NOM
        # Sans `set_node_display_options` : elle élargit le nœud à la longueur du
        # nom, et les ports se décollent du symbole.
        noeud.grNode.prepareGeometryChange()
        noeud._display_name = noeud.title
        noeud._show_equipment_name = True
        noeud.grNode.update()
    QApplication.processEvents()
    fenetre.arrangeScene()
    QApplication.processEvents()


def cadre_visible(gr_scene):
    """Rectangle des seuls éléments visibles (``itemsBoundingRect`` compte aussi
    les éléments masqués), sans le trait de coupe de l'éditeur : vide, il est posé
    à l'origine et étirait la figure d'un grand blanc."""
    from PyQt5.QtCore import QRectF

    cadre = QRectF()
    for element in gr_scene.items():
        if element.isVisible() and type(element).__name__ != "QDMCutLine":
            cadre = cadre.united(element.sceneBoundingRect())
    return cadre


def exporter_fenetre(fenetre, sortie: Path, titre: str) -> None:
    """Rend en SVG la scène d'une fenêtre DÉJÀ ouverte, dans l'état où elle est
    (calculée ou non, rangée ou non) : même chemin que « Exporter la scène en
    SVG… » de l'IHM, moins la boîte de dialogue."""
    from PyQt5.QtCore import QRect, QRectF, QSize, Qt
    from PyQt5.QtGui import QPainter
    from PyQt5.QtSvg import QSvgGenerator

    nommer_les_noeuds(fenetre)
    gr_scene = fenetre.scene.grScene
    source = cadre_visible(gr_scene).adjusted(-24, -24, 24, 24)
    taille = source.size().toSize()
    largeur, hauteur = max(1, taille.width()), max(1, taille.height())

    gen = QSvgGenerator()
    gen.setFileName(str(sortie))
    gen.setSize(QSize(largeur, hauteur))
    gen.setViewBox(QRect(0, 0, largeur, hauteur))
    gen.setTitle(titre)
    gen.setDescription("Scène PyqtSimulator : " + titre)
    peintre = QPainter(gen)
    peintre.setRenderHint(QPainter.Antialiasing, True)
    gr_scene._suppress_background = True
    try:
        gr_scene.render(peintre, QRectF(0, 0, largeur, hauteur), source, Qt.KeepAspectRatio)
    finally:
        peintre.end()


def exporter(scene: Path, sortie: Path) -> None:
    """Ouvre la scène comme l'utilisateur, la range (bouton « Arranger » de
    l'IHM), clique sur « Simuler », puis l'exporte : la figure montre les
    valeurs calculées, pas une scène vide."""
    from PyqtSimulator.calc_sub_window import CalculatorSubWindow
    from ThermodynamicCycles.Connect import reset_network

    from PyQt5.QtWidgets import QApplication

    reset_network()
    fenetre = CalculatorSubWindow()
    fenetre.resize(1600, 1000)
    fenetre.show()                      # widgets des nœuds mis en page
    QApplication.processEvents()
    fenetre.fileLoad(str(scene))
    QApplication.processEvents()
    fenetre.simulate()
    QApplication.processEvents()
    fenetre.arrangeScene()
    QApplication.processEvents()
    exporter_fenetre(fenetre, sortie, scene.stem)


def main() -> None:
    from PyQt5.QtWidgets import QApplication
    import PyqtSimulator

    app = QApplication.instance() or QApplication(sys.argv)  # noqa: F841
    racine = Path(PyqtSimulator.__file__).resolve().parent / "json"
    IMAGES.mkdir(parents=True, exist_ok=True)
    os.chdir(tempfile.gettempdir())
    for relatif, nom in SCENES.items():
        sortie = IMAGES / nom
        exporter(racine / relatif, sortie)
        print(f"{nom} : {sortie.stat().st_size} octets")


if __name__ == "__main__":
    main()
