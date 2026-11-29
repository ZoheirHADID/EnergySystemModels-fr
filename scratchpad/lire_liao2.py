"""Liao & Zhao 2000 : extraire la correlation de Popt."""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for page in d:
    t = page.get_text()
    i = t.find("Popt")
    if i > 0:
        print("=== page", page.number + 1, "===")
        print(t[max(0, i - 800):i + 1200].encode("ascii", "replace").decode())
        print()
