"""Liao & Zhao : le texte est-il extractible ?"""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
for page in d:
    t = page.get_text()
    print("page %2d : %5d caracteres, %d image(s)"
          % (page.number + 1, len(t), len(page.get_images())))
