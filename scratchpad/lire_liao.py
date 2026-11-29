"""Lire la correlation de pression de refoulement optimale de Liao & Zhao (2000)."""
import glob

import fitz

candidats = glob.glob(r"A:\OneDrive\Bibliographie\Articles scientifiques\*liao*")
print("fichiers :", candidats)
if not candidats:
    raise SystemExit("article absent du disque")

d = fitz.open(candidats[0])
print("pages :", d.page_count)
tout = "".join(p.get_text() for p in d)
print("\n--- debut ---")
print(tout[:600].encode("ascii", "replace").decode())
for mot in ("optimal", "Popt", "correlation", "correlated", "regression"):
    print("%-14s %d" % (mot, tout.lower().count(mot.lower())))
