"""Martin 1996 : la correlation de Nusselt (eq. 13), page 5 environ."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
for p in (2, 3, 4, 5):
    t = d[p].get_text()
    i = t.find("(13)")
    if i > 0:
        print("=== page %d ===" % (p + 1))
        print(t[max(0, i - 1100):i + 400].encode("ascii", "replace").decode())
        print()
