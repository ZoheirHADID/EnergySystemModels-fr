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
B = chr(92)
labels = {}
for nom, texte in textes.items():
    for m in re.finditer(r"\\label\{(fig:[^}]+)\}", texte):
        labels.setdefault(m.group(1), nom)

jamais = []
for label, nom in sorted(labels.items()):
    # toute mention de \ref ou \autoref, dans TOUT le livre (texte simple)
    if (B + "ref{" + label + "}") not in tout and (B + "autoref{" + label + "}") not in tout:
        jamais.append((nom, label))

print("%d figures labellisees, %d jamais citees\n" % (len(labels), len(jamais)))
for nom, label in jamais:
    texte = textes[nom]
    i = texte.find(B + "label{" + label + "}")
    # nature de la figure : scene PyqtSimulator, ou schema/illustration ?
    nature = "SCENE PyqtSimulator" if "scenes/" in texte[max(0, i - 900):i] else "schema/illustration"
    print("  %-30s %-38s %s" % (nom[:30], label[:38], nature))
