"""Martin 1996 : l'equation (18) complete (facteur de frottement + Nusselt)."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
t = d[4].get_text()
print(t[:2500].encode("ascii", "replace").decode())
