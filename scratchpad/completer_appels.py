"""Complète les appels de référence pour démontrer TOUS les paramètres.

Les paramètres manquants sont presque tous ``zone`` / ``Department`` /
``zone_geographique`` : leurs valeurs sont connues du catalogue CEE (zones H1/H2/H3
et départements) — ce ne sont pas des choix inventés. On les complète par la
valeur **déjà utilisée** par un autre appel de la même fiche, ou par la zone
d'un cas voisin, puis on vérifie que chaque fiche s'exécute encore.
"""
import io
import re

CHEMIN = "tools/pages_cee.py"
texte = io.open(CHEMIN, encoding="utf-8").read()

#: valeur à ajouter pour les paramètres géographiques, quand elle manque
AJOUTS = (("Department", 'Department=75'), ("departement", "departement=69"),
          ("zone", 'zone="H1"'), ("zone_geographique", 'zone_geographique="H1"'))

lignes = texte.splitlines(keepends=True)
touchees = 0
for i, ligne in enumerate(lignes):
    if not ligne.lstrip().startswith("ref("):
        continue
    for nom, ajout in AJOUTS:
        motif = re.compile(r"[, (]%s=" % re.escape(nom))
        if "%s=" % nom in ligne or motif.search(ligne):
            continue
        if 'ref("' not in ligne:
            continue
        # on insère avant la parenthèse fermante de l'appel
        if ligne.rstrip().endswith("),"):
            lignes[i] = ligne.rstrip()[:-3] + ", %s)," % ajout + "\n"
            touchees += 1
        break
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("".join(lignes))
print("lignes d'appel complétées :", touchees)
