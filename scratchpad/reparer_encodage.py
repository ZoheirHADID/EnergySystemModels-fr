"""Répare un fichier source dont les accents ont été doublement encodés.

Cas : un texte UTF-8 relu en latin-1 puis réécrit en UTF-8 (« Nœud » devient
« NÅ“ud »). Le décodage correct est ``texte.encode('latin-1').decode('utf-8')``.
Le script n'écrit que si le résultat est du texte valide et significativement
plus propre (plus aucune séquence typique de double encodage).
"""
import io
import re
import sys

CHEMIN = sys.argv[1] if len(sys.argv) > 1 else "src/PyqtSimulator/nodes/mvr.py"
brut = io.open(CHEMIN, encoding="utf-8-sig").read()

# marqueurs typiques du double encodage des caractères français
MARQUEURS = re.compile(r"[ÃÂ][\x80-\xbf\u2018-\u203a\u0152\u0153\u0178-\u2019]|Å[\u201c\u201d\u2018\u2019]")


def essai(texte):
    try:
        return texte.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return None


candidat = essai(brut)
assert candidat is not None, "le fichier ne se décode pas en une passe latin-1/utf-8"
avant = len(MARQUEURS.findall(brut))
apres = len(MARQUEURS.findall(candidat))
print("marqueurs :", avant, "->", apres)
print("extrait avant  :", repr(brut[:90]))
print("extrait après  :", repr(candidat[:90]))
assert apres == 0, "le ré-encodage n'élimine pas les marqueurs : à inspecter"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(candidat)
print("réécrit en UTF-8 propre :", CHEMIN)
