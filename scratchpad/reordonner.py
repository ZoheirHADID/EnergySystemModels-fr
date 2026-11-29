"""Place le tableau de synthèse en tête du corps des pages secteur.

Dans PAGES_SECTEURS, les tuples sont (sous_titre, avant, code, apres). Les
sections qui ne portent pas de code (positionnement, paramètres) passent
APRÈS le dernier exemple porteur de code : le tableau de synthèse, inséré
juste après ces exemples, se retrouve ainsi en tête de page.

La première section est le titre de tête (``code`` absent mais repéré) : elle
reste en place, c'est ``page()`` qui la sort du corps.
"""

import io

CHEMIN = "tools/pages_cee.py"
s = io.open(CHEMIN, encoding="utf-8").read()

d = s.index("PAGES_SECTEURS = {")
f = s.index("\n}\n", d) + 3
bloc = s[d:f]

import ast  # noqa: E402  (le bloc est du Python valide isolé)
arbre = ast.parse("S = " + bloc[bloc.index("{"):])
pages = arbre.body[0].value
assert isinstance(pages, ast.Dict)

# Réécriture ligne à ligne : on ne touche pas au texte des sections.
lignes = bloc.splitlines(keepends=True)
print("sections gestées :", len(pages.keys), "| lignes :", len(lignes))
