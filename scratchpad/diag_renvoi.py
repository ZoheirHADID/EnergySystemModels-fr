"""Pourquoi fig:scene-appoint-electrique est-elle vue comme non citee ?"""
import io
import re

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\02-approvisionnement.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()

B = chr(92)  # backslash
cible = "fig:scene-appoint-electrique"
motif = B + "ref{" + cible + "}"
print("occurrences de backslash-ref :", texte.count(motif))
i = texte.find(motif)
print("precede par :", repr(texte[i - 12:i]) if i > 0 else "aucune")
j = texte.find("monstration (figure")
print("contexte    :", repr(texte[j:j + 60]))
i = texte.find("demonstration (figure")
print("contexte    :", repr(texte[i:i + 60]))

