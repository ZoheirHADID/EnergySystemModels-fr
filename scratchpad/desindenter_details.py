"""Désindente le bloc DETAILS (laissé au niveau d'une fonction) pour le mettre
au niveau module, où ``page_secteur`` le lit."""

import io
import textwrap

CHEMIN = "tools/pages_cee.py"
s = io.open(CHEMIN, encoding="utf-8").read()
d = s.index("    #: Détail développé de quelques fiches")
f = s.index("    def page_secteur(nom):")
bloc = textwrap.dedent(s[d:f]).rstrip()
s = s[:d] + s[f:]
cible = s.index("#: En-tête et sections de chaque page secteur")
s = s[:cible] + bloc + "\n\n\n" + s[cible:]
io.open(CHEMIN, "w", encoding="utf-8").write(s)
print("DETAILS désindenté :", len(bloc))
