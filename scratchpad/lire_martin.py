"""Lire la correlation de Martin (1996) pour les plaques a chevrons."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\martin1996.pdf"
d = fitz.open(CHEMIN)
print("pages :", d.page_count)
print(d[0].get_text()[:400].encode("ascii", "replace").decode())
for page in d:
    t = page.get_text()
    if "Corr" in t or "correlation" in t.lower():
        print("\n=== page", page.number + 1, "===")
        i = t.lower().find("correlation")
        print(t[max(0, i - 200):i + 900].encode("ascii", "replace").decode())
        break
