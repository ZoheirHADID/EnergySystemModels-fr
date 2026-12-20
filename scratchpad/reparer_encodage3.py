"""Fin de la réparation de mvr.py : six séquences restantes, corrigées à la main.

* ``Å“`` → ``œ`` (U+0153 mal lu en latin-1/cp1252) ;
* ``â€”`` → ``—`` (U+2014, encodé en CP1252 puis relu en UTF-8) ;
* ``Ã‰`` → ``É`` (U+00C9 doublement encodé).
"""
import io

P = "src/PyqtSimulator/nodes/mvr.py"
texte = io.open(P, encoding="utf-8").read()
REMPLACEMENTS = (("N\u00c5\u201cud", "N\u0153ud"),
                 ("\u00c5\u201cud", "\u0153ud"),
                 ("\u00e2\u20ac\u201d", "\u2014"),
                 ("\u00c3\u2030", "\u00c9"))
for avant, apres in REMPLACEMENTS:
    nombre = texte.count(avant)
    texte = texte.replace(avant, apres)
    print(repr(avant), "->", repr(apres), ":", nombre, "remplacement(s)")
io.open(P, "w", encoding="utf-8", newline="").write(texte)
print("extrait :", repr(texte[:110]))
