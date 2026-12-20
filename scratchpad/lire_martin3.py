"""Martin 1996 : localiser l'equation (18) elle-meme, et l'eq. (13) du Nusselt."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
for p in range(d.page_count):
    t = d[p].get_text()
    for mot in ("Nu =", "Pr 1/3", "Pr 1/", "f0", "f~", "f, ="):
        if mot in t:
            print("page %d contient %r" % (p + 1, mot))
