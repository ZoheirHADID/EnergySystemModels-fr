"""Diagnostic : le double encodage de mvr.py est-il homogène ou mixte ?

On lit le fichier en UTF-8 et on regarde, pour chaque ligne fautive, si elle
se décode entièrement en une passe latin-1 → utf-8. Une ligne mixte (accent
déjà correct + accent doublement encodé) demanderait davantage qu'une passe.
"""
import io
import re

P = "src/PyqtSimulator/nodes/mvr.py"
texte = io.open(P, encoding="utf-8-sig").read()
MARQUEURS = re.compile(r"Ã[\x80-\xbf\u0152\u0153\u0178\u2018-\u201a\u201c-\u201e\u2020-\u203a\u2122]|Å[\u2018-\u201d]")
lignes_fautives = [(i + 1, l) for i, l in enumerate(texte.splitlines())
                   if MARQUEURS.search(l)]
print("lignes fautives :", len(lignes_fautives))
homogenes = mixtes = 0
for numero, ligne in lignes_fautives[:12]:
    try:
        corrigee = ligne.encode("latin-1").decode("utf-8")
        etat = "homogène" if not MARQUEURS.search(corrigee) else "partiel"
        homogenes += 1 if etat == "homogène" else 0
        print(numero, etat, "|", repr(ligne.strip()[:70]))
        print("     ->", repr(corrigee.strip()[:70]))
    except (UnicodeEncodeError, UnicodeDecodeError) as erreur:
        mixtes += 1
        print(numero, "MIXTE (%s) |" % type(erreur).__name__,
              repr(ligne.strip()[:70]))
print("résumé : %d homogènes, %d mixtes (sur les 12 premières)" % (homogenes, mixtes))
