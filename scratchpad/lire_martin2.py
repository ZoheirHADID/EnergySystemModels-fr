"""Martin 1996 : extraire le modele (eq. 18) et ses constantes."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
for p in (2, 3, 4):
    t = d[p].get_text()
    for mot in ("(18)", "1/3", "0.36", "a, b, c", "Table 1"):
        i = t.find(mot)
        if i > 0:
            print("=== page %d (%r) ===" % (p + 1, mot))
            print(t[max(0, i - 600):i + 500].encode("ascii", "replace").decode())
            print()
            break
