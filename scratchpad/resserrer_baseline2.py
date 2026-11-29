"""Resserre la baseline de parité : retire l'écart `mvr.py: fluid`, comblé.

Le test `test_baseline_does_not_drift_from_reality` échoue tant qu'une entrée
de baseline correspond à un écart qui n'existe plus : c'est sa raison d'être.
Le nœud MVR expose maintenant le fluide dans ses ports (``Inlet.fluid`` lu sur
le port fluide reçu), l'écart « paramètre fluide absent » est donc comblé.

Édition TEXTE (les quatre lignes du bloc), pour ne pas réécrire le fichier
entier avec une autre indentation.
"""
import io
import json

CHEMIN = "test/PyqtSimulator/parity_baseline.json"
lignes = io.open(CHEMIN, encoding="utf-8").read().splitlines(keepends=True)

debut = [k for k, l in enumerate(lignes) if l.strip() == '"mvr.py": [']
assert len(debut) == 1, debut
i = debut[0]
assert lignes[i + 1].strip() == '"fluid"', lignes[i + 1]
assert lignes[i + 2].strip() == "],", lignes[i + 2]
print("bloc retiré :", repr("".join(lignes[i:i + 3])))

del lignes[i:i + 3]
texte = "".join(lignes)
json.loads(texte)                       # le fichier reste du JSON valide
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(texte)
print("mvr.py retiré de param_gaps ; JSON valide")
