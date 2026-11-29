"""Extrait les equations de perte de charge de Kim & Mudawar 2012."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf"
d = fitz.open(CHEMIN)
for page in d:
    t = page.get_text()
    for motif in ("ptp", "dpf", "C ¼", "lambda", "annular"):
        i = t.find(motif)
        if i > 60:
            print("=== page %d, motif %r ===" % (page.number + 1, motif))
            print(t[max(0, i - 200):i + 420].encode("ascii", "replace").decode())
            print()
            break
