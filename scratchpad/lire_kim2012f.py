"""Kim & Mudawar 2012 : section proposant la nouvelle correlation."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf"
d = fitz.open(CHEMIN)
for p in range(6, 12):
    t = d[p].get_text()
    for motif in ("new correlation", "proposed", "universal", "C ¼"):
        i = t.find(motif)
        if i > 0:
            print("=== page %d (%r) ===" % (p + 1, motif))
            print(t[i:i + 1400].encode("ascii", "replace").decode())
            print()
            break
