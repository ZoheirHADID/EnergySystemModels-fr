"""Verifie la presence de la fiche A+ dans le PDF compile."""
import fitz

doc = fitz.open(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\main.pdf")
print("pages :", doc.page_count)
for i in range(doc.page_count):
    texte = doc[i].get_text()
    if "vitesse frontale" in texte or "filtres-Aplus" in texte:
        lignes = [l for l in texte.splitlines()
                  if "frontale" in l or "Écart" in l or "cellules" in l]
        print("page", i + 1, "->", lignes[:4])
