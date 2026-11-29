"""Kim & Mudawar 2012 : reperer la forme de la correlation par ses symboles."""
import fitz

CHEMIN = r"A:\OneDrive\Bibliographie\Articles scientifiques\kim2012.pdf"
d = fitz.open(CHEMIN)
tout = [p.get_text() for p in d]

for mot in ("We", "La", "homogeneous", "separated", "Bo", "Su", "C0"):
    pages = [i + 1 for i, t in enumerate(tout) if mot in t]
    print("%-12s pages %s" % (mot, pages[:10]))

# la correlation de perte de charge doit etre vers les pages 5-8
for p in (4, 5, 6):
    t = tout[p]
    i = t.find("friction")
    print("\n=== page %d (friction) ===" % (p + 1))
    print(t[max(0, i - 300):i + 700].encode("ascii", "replace").decode())
