"""Diagnostic de largeur : ce qui peut brider la page d'accueil.

Liste les directives qui imposent une largeur (figure/image avec :width:,
tableaux) et l'état de la feuille « pleine largeur ».
"""
import io
import re
from pathlib import Path

source = Path("docs/source/index.rst")
texte = io.open(source, encoding="utf-8").read()
print("index.rst : figure/image :width: ->",
      re.findall(r":width:\s*(\S+)", texte)[:10])
print("index.rst : directives image/figure ->", len(re.findall(r"\.\.\s+(figure|image)::", texte)))
print("index.rst : list-table ->", len(re.findall(r"\.\.\s+list-table::", texte)))

page = Path("docs/_build/html/index.html")
html = io.open(page, encoding="utf-8").read()
print("feuille liee :", "esm_pleine_largeur.css" in html)
print("images inline avec width :", re.findall(r'<img[^>]*width="(\d+)"', html)[:10])
