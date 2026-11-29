"""Lire la correlation Kim & Mudawar 2012 dans le PDF fourni."""
import fitz

CHEMIN = (r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf")
d = fitz.open(CHEMIN)
for page in d:
    t = page.get_text()
    # la correlation est presentee comme un rapport de pertes de charge
    for motif in ("Mudawar and Awad", "dp dp", "(18)", "(19)", "(20)"):
        i = t.find(motif)
        if i > 0:
            print("--- page", page.number + 1, "/", motif, "---")
            print(t[max(0, i - 300):i + 500])
            print()
            break
