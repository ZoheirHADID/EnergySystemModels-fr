"""Liao & Zhao : trouver la page qui porte la correlation de Popt."""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for page in d:
    t = page.get_text()
    for mot in ("Popt", "P opt"):
        n = t.count(mot)
        if n:
            print("page %d : %d occurrence(s) de %r" % (page.number + 1, n, mot))
            i = t.find(mot)
            print(t[max(0, i - 500):i + 700].encode("ascii", "replace").decode())
            print()
