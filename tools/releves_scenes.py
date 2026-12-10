"""Relevés de scène recopiés dans les pages : sont-ils encore vrais ?

Le banc (``banc_doc.py``) exécute les blocs Python, pas les scènes de l'IHM. Les pages
de modèles citent pourtant des valeurs lues dans une scène livrée (``code-block:: text``
commençant par « État : … »). Ce script rejoue les scènes de ``PyqtSimulator/json`` et
cherche chaque nombre écrit dans les paramètres et les résultats de la scène qui en
contient le plus.

    PYTHONPATH=<bibliothèque>/src python tools/releves_scenes.py

Un nombre absent n'est pas forcément faux (nombre d'évaluations du solveur, compte de
composants) : la ligne est affichée, à relire. À l'inverse, un nombre présent ailleurs
dans la scène passe : c'est un filtre, pas une preuve. Durée : environ deux minutes.
"""

from __future__ import annotations

import contextlib
import io
import os
import re
import sys
import tempfile
import time
import warnings
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
SOURCE = Path(__file__).resolve().parent.parent / "docs" / "source"
RE_BLOC = re.compile(r"\.\. code-block:: text\n\n((?: +.*\n|\n)+)")
RE_RELEVE = re.compile(r"[EÉ]tat : |\((?:10|30|260|480|510|530|670)\) ")


def nombres(texte: str) -> list[str]:
    texte = texte.replace("−", "-").replace("\u202f", " ").replace("\xa0", " ")
    texte = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", texte)          # 1 234 -> 1234
    return re.findall(r"(?<![\w.,])-?\d+(?:[.,]\d+)?(?:e[-+]?\d+)?", texte)


def valeurs_de_scene(app, chemin: Path) -> set[float]:
    """Tous les nombres saisis ou calculés de la scène, après « Simuler »."""
    from PyqtSimulator.calc_sub_window import CalculatorSubWindow
    from ThermodynamicCycles.Connect import reset_network

    reset_network()
    fenetre = CalculatorSubWindow()
    textes = []
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        fenetre.fileLoad(str(chemin))
        fenetre.simulate()
        debut = time.time()
        while fenetre._calc_running and time.time() - debut < 60:
            app.processEvents()
        for noeud in fenetre.scene.nodes:
            textes += [str(v) for v in (getattr(noeud, "_result_values", None) or {}).values()]
            textes += [str(noeud.title), str(noeud.value)]
            textes += [str(v) for v in noeud.serialize().values()]
            df = getattr(getattr(noeud, "model", None), "df", None)
            if df is not None:
                textes.append(df.to_csv() if hasattr(df, "to_csv") else str(df))
    fenetre.close()
    fenetre.deleteLater()
    return {abs(float(x.replace(",", "."))) for x in nombres(" ; ".join(textes))}


def present(ecrit: str, valeurs: set[float]) -> bool:
    """À l'arrondi écrit près ; W/kW et fraction/% acceptés."""
    ecrit = ecrit.replace(",", ".")
    decimales = len(ecrit.split(".")[1]) if "." in ecrit and "e" not in ecrit else 0
    cible, tol = abs(float(ecrit)), 0.501 * 10 ** -decimales
    return any(abs(v * k - cible) <= tol for v in valeurs for k in (1, 1000, 0.001, 100))


def main() -> int:
    from PyQt5.QtWidgets import QApplication
    import PyqtSimulator

    warnings.filterwarnings("ignore")
    app = QApplication.instance() or QApplication(sys.argv)
    os.chdir(tempfile.gettempdir())          # l'IHM écrit un journal dans le répertoire courant
    releves = []
    for page in sorted(SOURCE.glob("0*/*.rst")):
        texte = page.read_text(encoding="utf-8")
        for m in RE_BLOC.finditer(texte):
            for bloc in re.split(r"(?=^ +--- )", m.group(1), flags=re.M):
                if RE_RELEVE.search(bloc):
                    ligne = texte[:m.start()].count("\n") + 1
                    releves.append((page.relative_to(SOURCE).as_posix(), ligne, bloc, nombres(bloc)))
    meilleure: dict[int, tuple[int, str, set[float]]] = {}
    for chemin in sorted((Path(PyqtSimulator.__file__).resolve().parent / "json").rglob("*.json")):
        try:
            valeurs = valeurs_de_scene(app, chemin)
        except Exception as e:                # une scène illisible n'arrête pas le contrôle
            print(f"scène non rejouée : {chemin.stem} ({type(e).__name__}: {e})")
            continue
        for i, (_, _, _, ecrits) in enumerate(releves):
            trouves = sum(present(x, valeurs) for x in ecrits)
            if trouves > meilleure.get(i, (-1, "", set()))[0]:
                meilleure[i] = (trouves, chemin.stem, valeurs)
    a_relire = 0
    for i, (page, ligne, bloc, ecrits) in enumerate(releves):
        trouves, scene, valeurs = meilleure[i]
        print(f"{page}:{ligne} — {scene} : {trouves}/{len(ecrits)}")
        for l in bloc.split("\n"):
            absents = [x for x in nombres(l) if not present(x, valeurs)]
            if absents and "valuations" not in l:
                a_relire += 1
                print(f"    à relire {absents} : {l.strip()}")
    print(f"{len(releves)} relevés, {a_relire} ligne(s) à relire")
    return 0


if __name__ == "__main__":
    sys.exit(main())
