"""Pourquoi fig:scene-appoint-electrique n'est-elle pas vue comme citee ?"""
import io
from pathlib import Path

B = chr(92)
RACINE = Path(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters")
texte = io.open(RACINE / "02-approvisionnement.tex", encoding="utf-8", errors="replace").read()

cible = B + "ref{" + "fig:scene-appoint-electrique" + "}"
print("occurrences :", texte.count(cible))
i = texte.find(cible)
print("contexte    :", repr(texte[i - 40:i + 40]) if i > 0 else "aucune")
