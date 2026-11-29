"""Déplace le bloc des tableaux de synthèse AVANT le parcours des sections :
la variable ``morceaux`` doit exister avant d'y être ajouté."""

import io

CHEMIN = "tools/pages_cee.py"
s = io.open(CHEMIN, encoding="utf-8").read()

# 1) retirer le bloc « if synthese: » (synthèse) de sa place actuelle
d = s.index("    if synthese:\n        secteurs, exemples, details = synthese")
f = s.index('    (DOSSIER / (nom + ".rst")).write_text', d)
bloc = s[d:f]
s = s[:d] + s[f:]

# 2) le réinsérer juste avant le parcours des sections
cible = s.index("    for sous_titre, avant, code, apres in sections:")
s = s[:cible] + bloc + s[cible:]

io.open(CHEMIN, "w", encoding="utf-8").write(s)
print("bloc déplacé :", len(bloc), "caractères")
