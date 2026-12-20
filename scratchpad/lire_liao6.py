"""Liao & Zhao : imprimer les pages qui definissent la correlation de Popt."""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for p in (5, 6, 7, 8):
    t = d[p].get_text()
    if "orrelation" in t:
        print("========== page", p + 1, "==========")
        print(t.encode("ascii", "replace").decode())
