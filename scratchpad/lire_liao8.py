"""Liao & Zhao : la page 9 porte-t-elle l'equation (13) en texte ?"""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for p in (8, 9):
    t = d[p].get_text()
    print("========== page", p + 1, "==========")
    print(t[:1200].encode("ascii", "replace").decode())
    print()
