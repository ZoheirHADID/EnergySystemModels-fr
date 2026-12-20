"""Lit les textes d'un SVG de scene et affiche ceux qui portent des chiffres."""
import re
import sys

for chemin in sys.argv[1:]:
    txt = open(chemin, encoding="utf-8", errors="replace").read()
    textes = re.findall(r"<text[^>]*>([^<]*)</text>", txt) or \
        re.findall(r">([^<>]{2,40})<", txt)
    chiffres = [t.strip() for t in textes if re.search(r"\d", t)]
    print(chemin.split("\\")[-1], "->", chiffres[:8])
