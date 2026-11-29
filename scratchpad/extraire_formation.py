"""Extrait tout le texte du PDF de formation dans un fichier UTF-8."""
import io

import fitz

CHEMIN = r"C:\Users\zohei\Downloads\Formation - Traitement d'air.pdf"
SORTIE = r"A:\OneDrive\_Github_\EnergySystemModels-fr\scratchpad\formation_air.txt"

doc = fitz.open(CHEMIN)
morceaux = []
for i in range(doc.page_count):
    morceaux.append("\n===== page %d =====\n%s" % (i + 1, doc[i].get_text().strip()))
io.open(SORTIE, "w", encoding="utf-8").write("\n".join(morceaux))
print("pages :", doc.page_count, "-> fichier ecrit")
