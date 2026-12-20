"""Remplace les appels page(...) sectoriels par les données PAGES_SECTEURS.

Script à usage unique : lit tools/pages_cee.py, découpe le bloc des cinq pages
sectorielles et le réécrit sous forme d'un dictionnaire PAGES_SECTEURS
(en-têtes et sections), laissé à côté de SECTEURS.
"""

import io
import re

CHEMIN = "tools/pages_cee.py"
src = io.open(CHEMIN, encoding="utf-8").read()

debut = src.index('    page_secteur("agriculture", "Agriculture")')
fin = src.index('if __name__ == "__main__":')
bloc = src[debut:fin]
io.open("scratchpad/bloc_secteurs_ancien.py", "w", encoding="utf-8").write(bloc)

# Chaque page(...) : page("nom", """entête""", [ ... ], (("Secteur",), ref))
motif = re.compile(
    r'    page\("(?P<nom>[a-z_]+)", """\n(?P<entete>.*?)""",\s*\[(?P<section>.*?)\n    \], \(\((?P<sec>[^)]*)\), ref\)\)\n',
    re.S)
pages = list(motif.finditer(bloc))
print("pages trouvées :", [m.group("nom") for m in pages])
assert len(pages) == 5, len(pages)

morceaux = []
for m in pages:
    sec = re.search(r'"([^"]+)"', m.group("sec")).group(1)
    tete = '    "%s": ("%s", [\n%s\n    ]),\n' % (
        m.group("nom"), sec, m.group("section").strip("\n"))
    morceaux.append(tete)

# 1) PAGES_SECTEURS juste après SECTEURS
fin_dict = src.index("\n}\n", src.index("SECTEURS = {")) + 3
nouveau = (src[:fin_dict]
           + "\n\n#: En-tête et sections de chaque page secteur (le tableau de synthèse\n"
             "#: est ajouté par ``page_secteur``).\nPAGES_SECTEURS = {\n"
           + "".join(morceaux) + "}\n"
           + src[fin_dict:])
# 2) retrait des cinq appels page(...) devenus inutiles
n = len(nouveau)
d2 = nouveau.index('    page_secteur("agriculture", "Agriculture")')
f2 = nouveau.index('if __name__ == "__main__":', d2)
nouveau = nouveau[:d2] + '    page_secteur("agriculture", "Agriculture")\n' \
    '    page_secteur("reseaux_transport", "Transport")\n\n\n' + nouveau[f2:]
io.open(CHEMIN, "w", encoding="utf-8").write(nouveau)
print("réécrit :", n, "->", len(nouveau))
