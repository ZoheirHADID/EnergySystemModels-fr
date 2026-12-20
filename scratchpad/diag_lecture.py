"""Le renvoi existe-t-il, tel que figures_non_citees.py le cherche ?"""
import io
from pathlib import Path

B = chr(92)
RACINE = Path(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters")
texte = io.open(RACINE / "02-approvisionnement.tex", encoding="utf-8", errors="replace").read()
cible = B + "ref{" + "fig:scene-appoint-electrique" + "}"
print("occurrences :", texte.count(cible))
i = texte.find("fig:scene-appoint-electrique")
print("1re position du label/cible :", i)
print("ref avant ? :", B + "ref{" in texte)
print("nb backslash-ref dans le fichier :", texte.count(B + "ref{"))
j = texte.rfind(B + "ref{", 0, len(texte))
print("dernier :", repr(texte[j:j + 45]))

