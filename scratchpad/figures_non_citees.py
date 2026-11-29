"""Quelles figures du livre sont labellisees mais JAMAIS citees ?

Une figure qu'on ne cite pas est une image posee la, que le texte n'utilise
pas : le lecteur la voit, mais rien ne la relie a la demonstration. C'est le
vrai defaut a mesurer, pas le conteneur (figure vs center).
"""
import io
import re
from pathlib import Path

RACINE = Path(r"A:\OneDrive\_Github_\EnergySystemModels-handbook")

textes = {}
for f in sorted((RACINE / "chapters").glob("*.tex")):
    textes[f.name] = io.open(f, encoding="utf-8", errors="replace").read()

tout = "\n".join(textes.values())
labels = {}
for nom, texte in textes.items():
    for m in re.finditer(r"\\label\{(fig:[^}]+)\}", texte):
        labels.setdefault(m.group(1), nom)

jamais = []
for label, nom in sorted(labels.items()):
    # toute mention de \ref ou \autoref, dans TOUT le livre
    if not re.search(r"\\(?:auto)?ref\{" + re.escape(label) + r"\}", tout):
        jamais.append((nom, label))

print("%d figures labellisees, %d jamais citees\n" % (len(labels), len(jamais)))
for nom, label in jamais:
    print("  %-30s %s" % (nom[:30], label))
