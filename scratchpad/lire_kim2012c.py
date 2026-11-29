"""Recherche la correlation de Kim & Mudawar (2012) : les equations 18 a 20."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf"
d = fitz.open(CHEMIN)
for page in d:
    t = page.get_text()
    i = t.find("(18)")
    if i > 0:
        print("=== page", page.number + 1, "===")
        print(t[max(0, i - 700):i + 900].encode("ascii", "replace").decode())
        break
