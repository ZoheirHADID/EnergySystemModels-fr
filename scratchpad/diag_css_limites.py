"""Relève, dans le CSS du thème, toutes les limites de largeur qui peuvent agir.

Le thème sphinx_rtd_theme contient plusieurs règles : largeur maximale du
contenu, largeur du menu latéral, marges du conteneur, largeur des blocs de
code et des images. On les liste avec leur valeur, pour ne corriger que ce qui
existe réellement.
"""
import io
import re
from pathlib import Path

css = io.open(Path("docs/_build/html/_static/css/theme.css"),
              encoding="utf-8").read()
motifs = {
    "wy-nav-content": r"\.wy-nav-content\{[^}]*\}",
    "wy-nav-side": r"\.wy-nav-side\{[^}]*\}",
    "wy-nav-content-wrap": r"\.wy-nav-content-wrap\{[^}]*\}",
    "rst-content max-width": r"[^{}]*max-width:(?!100%)[^;}]+[;}]",
    "code/table width": r"\.rst-content [^{}]*\{[^}]*width:[^;}]+[;}]",
}
for nom, motif in motifs.items():
    trouves = re.findall(motif, css)
    print("==", nom, len(trouves))
    for t in trouves[:4]:
        print("   ", t[:160])
