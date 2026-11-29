"""Pointe chaque nœud électrique PV sur son propre pictogramme."""
import io

REMPL = {"pv_generateur.py": "iso_pv_generateur.svg",
         "pv_onduleur.py": "iso_pv_onduleur.svg",
         "pv_stockage.py": "iso_pv_stockage.svg",
         "pv_noeud.py": "iso_pv_noeud.svg",
         "pv_utilisation.py": "iso_pv_utilisation.svg",
         "pv_reseau.py": "iso_pv_reseau.svg"}
ANCIEN = 'icon = "icons/pv_production.svg"'

for fichier, icone in REMPL.items():
    chemin = "src/PyqtSimulator/nodes/" + fichier
    texte = io.open(chemin, encoding="utf-8").read()
    assert ANCIEN in texte, fichier
    io.open(chemin, "w", encoding="utf-8").write(
        texte.replace(ANCIEN, 'icon = "icons/%s"' % icone))
    print(fichier, "->", icone)
