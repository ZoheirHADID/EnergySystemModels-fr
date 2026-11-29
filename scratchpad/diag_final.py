"""Extrait final autour du renvoi, en codes (robuste a l'affichage)."""
import io

CHEMIN = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters\02-approvisionnement.tex"
texte = io.open(CHEMIN, encoding="utf-8", errors="replace").read()
i = texte.find("fig:scene-appoint-electrique")
extrait = texte[i - 40:i + 45]
print("codes :", [c for c in extrait if c in "\r\n\\"])
print("texte :", extrait.replace("\r", "<CR>").replace("\n", "<LF>"))
