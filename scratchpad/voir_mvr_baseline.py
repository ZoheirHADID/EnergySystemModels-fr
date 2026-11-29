"""Affiche les lignes de baseline autour de mvr.py (pour éditer au bon endroit)."""
import io

t = io.open("test/PyqtSimulator/parity_baseline.json", encoding="utf-8").read().splitlines()
for k, ligne in enumerate(t):
    if ligne.strip() == '"mvr.py": [':
        for j in range(k, min(k + 6, len(t))):
            print(j + 1, repr(t[j]))
        break
