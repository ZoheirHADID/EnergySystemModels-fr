"""Liao & Zhao : lire la correlation finale (eq. 13 et suivantes)."""
import fitz

d = fitz.open(r"A:\OneDrive\Bibliographie\Articles scientifiques\liao2000.pdf")
t = d[7].get_text()
i = t.find("rapidly for lower outlet temperatures")
print(t[i:i + 1800].encode("ascii", "replace").decode())
