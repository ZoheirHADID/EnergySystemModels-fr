"""Extrait le texte d'un PDF page par page (PyMuPDF, deja utilise dans le repo)."""
import sys

import fitz

CHEMIN = r"C:\Users\zohei\Downloads\Formation - Traitement d'air.pdf"
doc = fitz.open(CHEMIN)
print("pages :", doc.page_count)
debut = int(sys.argv[1]) if len(sys.argv) > 1 else 0
fin = min(debut + (int(sys.argv[2]) if len(sys.argv) > 2 else 12), doc.page_count)
for i in range(debut, fin):
    texte = doc[i].get_text().strip()
    print("\n===== page %d =====" % (i + 1))
    print(texte[:1800])
