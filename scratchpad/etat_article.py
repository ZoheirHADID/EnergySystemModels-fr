"""Etat de l'article : sections, pages, erreurs, renvois."""
import io
import re

RACINE = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout"
B = chr(92)

log = None
for enc in ("utf-16", "utf-8"):
    try:
        log = io.open(RACINE + r"\article.log", encoding=enc, errors="strict").read()
        if "Output written" in log or "This is" in log:
            break
    except UnicodeError:
        log = None
if log is None:
    log = io.open(RACINE + r"\article.log", encoding="utf-8", errors="replace").read()

m = re.search(r"Output written on \S+ \((\d+) pages", log)
print("pages      :", m.group(1) if m else "?")
print("erreurs    :", len(re.findall(r"^! ", log, re.M)))
print("non resolus:", len([l for l in log.splitlines() if "undefined" in l and "Reference" in l]))

tex = io.open(RACINE + r"\article.tex", encoding="utf-8", errors="replace").read()
print("\nsections :")
cur = 0
for ligne in tex.splitlines():
    s = ligne.strip()
    for mot in ("section", "subsection", "subsubsection"):
        if s.startswith(B + mot + "{"):
            niveau = {"section": 0, "subsection": 1, "subsubsection": 2}[mot]
            titre = s[len(B + mot) + 1:s.find("}")]
            print("  " + "  " * niveau + titre[:75])
            break
