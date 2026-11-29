"""Affiche les balises <link> et <style> de la page produite (diagnostic)."""
import io
import re

html = io.open("docs/_build/html/011-cee/index.html", encoding="utf-8").read()
for balise in re.findall(r"<link[^>]*>", html)[:12]:
    print(balise[:160])
print("--- scripts/styles inline :", html.count("<style"), "| css/ :", html.count('css/'))
