"""Martin 1996 : page 4, l'equation (18) du facteur de frottement."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
t = d[3].get_text()
i = t.find("cos")
print(t[max(0, i - 1200):i + 700].encode("ascii", "replace").decode())
