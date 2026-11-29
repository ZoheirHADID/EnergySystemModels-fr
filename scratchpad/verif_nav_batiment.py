"""Verifie que le chapitre Bâtiment est bien dans la navigation generee."""
import io
import re

t = io.open("docs/_build/html/index.html", encoding="utf-8").read()
bloc = re.search(r"4\. Usages.{0,2000}", t, re.S)
if bloc:
    texte = re.sub(r"<[^>]+>", " ", bloc.group(0))
    texte = re.sub(r"\s+", " ", texte)
    print(texte[:400])

print("\n--- liens vers 003-batiment ---")
for m in re.finditer(r'href="003-batiment/([a-z_]+)\.html"', t):
    print(" ", m.group(1))
