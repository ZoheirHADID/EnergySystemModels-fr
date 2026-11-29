"""La feuille de largeur est-elle liée sur TOUTES les pages HTML produites ?"""
import io
import re
from pathlib import Path

pages = sorted(Path("docs/_build/html").rglob("*.html"))
liees = [p for p in pages
         if "esm_pleine_largeur.css" in io.open(p, encoding="utf-8",
                                                errors="replace").read()]
sans = [p for p in pages if p not in liees]
print("pages HTML :", len(pages), "| avec la feuille :", len(liees),
      "| sans :", len(sans))
for p in sans[:8]:
    print("   sans :", p.relative_to("docs/_build/html"))
exemple = Path("docs/_build/html/011-cee/index.html")
html = io.open(exemple, encoding="utf-8").read()
print("ordre (accueil CEE) :", re.findall(r'esm_pleine_largeur\.css\?v=\w+', html))
