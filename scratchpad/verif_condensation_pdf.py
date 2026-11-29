"""Verifie les deux scenes chaudiere et le paragraphe de gain dans le PDF."""
import fitz

doc = fitz.open(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\main.pdf")
for i in range(doc.page_count):
    texte = doc[i].get_text()
    if "Situation initiale" in texte and "22" in texte and "180" in texte:
        print("page", i + 1, "-> scene 180 (situation initiale)")
    if "Le gain, en trois nombres" in texte:
        j = texte.find("Le gain, en trois nombres")
        print("page", i + 1, "-> gain :", texte[j:j + 260].replace("\n", " "))
    if "condition d'admissibilit" in texte:
        print("page", i + 1, "-> condition d'admissibilite presente")
