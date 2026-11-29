"""Verifie que le tableau des rendements est bien dans le PDF compile."""
import fitz

doc = fitz.open(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\main.pdf")
pages = []
for i in range(doc.page_count):
    texte = doc[i].get_text()
    if "aubes inclin" in texte or "Rendements totaux" in texte:
        pages.append(i + 1)
        print("page", i + 1, ":", [l for l in texte.splitlines()
                                   if "aubes" in l or "Rendements" in l][:3])
print("pages trouvees :", pages)
