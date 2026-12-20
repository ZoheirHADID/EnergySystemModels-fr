"""Martin 1996 : les equations (13) et (18) sur les pages 6-7."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
for p in (5, 6):
    t = d[p].get_text()
    print("========== page %d ==========" % (p + 1))
    i = t.find("Pr 1/3")
    if i < 0:
        i = t.find("Nu =")
    print(t[max(0, i - 900):i + 900].encode("ascii", "replace").decode())
    print()
