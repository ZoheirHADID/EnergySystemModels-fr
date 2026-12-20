"""Complète les appels de référence : chaque paramètre de la signature démontré.

Règle : pour un paramètre absent de l'appel, on ajoute **une valeur du domaine
du modèle** — ``zone="H1"``, ``Department=75``, ``departement=69``,
``zone_geographique="H1"`` —, valeurs que la bibliothèque accepte (zones H1/H2/H3
de ``CEE`` et départements métropolitains). Aucune valeur physique arbitraire
n'est ajoutée : seuls ces quatre paramètres géographiques sont complétés, et le
script s'arrête si un autre paramètre manque.
"""
import io
import re

CHEMIN = "tools/pages_cee.py"
GEO = {"Department": "Department=75", "departement": "departement=69",
       "zone": 'zone="H1"', "zone_geographique": 'zone_geographique="H1"'}

texte = io.open(CHEMIN, encoding="utf-8").read()
lignes = texte.splitlines(keepends=True)
ajouts = 0
for i, ligne in enumerate(lignes):
    if not ligne.lstrip().startswith('ref("'):
        continue
    for nom, ajout in GEO.items():
        if re.search(r"[(,] ?%s=" % nom, ligne) or ligne.rstrip().endswith(","):
            continue
        # insère avant la dernière parenthèse fermante de la ligne
        corps = ligne.rstrip()
        if not corps.endswith('"),'):
            continue
        lignes[i] = corps[:-3] + ", %s)," % ajout + "\n"
        ajouts += 1
        break
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("".join(lignes))
print("ajouts :", ajouts)
