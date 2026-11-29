"""Déplace le bloc PAGES_SECTEURS après la définition de ``perso``
(il l'appelle au niveau du module)."""

import io

CHEMIN = "tools/pages_cee.py"
s = io.open(CHEMIN, encoding="utf-8").read()
d = s.index("#: En-tête et sections de chaque page secteur")
f = s.index("\n}\n", s.index("PAGES_SECTEURS = {")) + 3
bloc = s[d:f]
reste = s[:d] + s[f:]
cible = reste.index("def generer():")
reste = reste[:cible] + bloc + "\n\n" + reste[cible:]
io.open(CHEMIN, "w", encoding="utf-8").write(reste)
print("déplacé :", len(bloc), "caractères")
