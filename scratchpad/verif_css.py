"""Vérifie que la feuille « pleine largeur » est bien liée dans le HTML produit."""
import io
import re
from pathlib import Path

page = Path("docs/_build/html/011-cee/index.html")
css = Path("docs/_build/html/_static/esm_pleine_largeur.css")
html = io.open(page, encoding="utf-8").read()
liens = re.findall(r'<link[^>]+href="([^"]+\.css)"', html)
print("feuilles liées :", [l for l in liens if "esm" in l or "theme" in l])
print("copiée dans _static :", css.exists(), css.stat().st_size if css.exists() else 0, "octets")
print("contenu :", io.open(css, encoding="utf-8").read().count("max-width: none"))
