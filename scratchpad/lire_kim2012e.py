"""Kim & Mudawar 2012 : la forme exacte de la correlation annulaire."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf"
d = fitz.open(CHEMIN)
t = d[5].get_text()
i = t.find("annular")
print(t[:2600].encode("ascii", "replace").decode())
