"""Liste les 23 marqueurs <backslash>todo{...} de l'article, par section.

On cherche le motif par indices plutot que par regex : la macro est imbriquee
(accolades internes) et l'echappement de Windows mange les backslashes.
"""
import io

CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
B = chr(92)
OUVRE = B + "todo{"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace").read()


def sections(texte):
    """Rend (position, titre) de chaque section, pour situer les todo."""
    reperes = []
    for pos in range(len(texte)):
        for mot in ("section{", "subsection{"):
            if texte.startswith(B + mot, pos):
                fin = texte.find("}", pos)
                titre = texte[pos + 1 + len(mot):fin]
                prefixe = "  " if mot.startswith("sub") else ""
                reperes.append((pos, prefixe + titre))
    return reperes


reperes = sections(tex)
pos = 0
n = 0
while True:
    i = tex.find(OUVRE, pos)
    if i < 0:
        break
    # fin de l'argument, en equilibrant les accolades
    j = i + len(OUVRE)
    profondeur = 1
    while j < len(tex) and profondeur:
        if tex[j] == "{":
            profondeur += 1
        elif tex[j] == "}":
            profondeur -= 1
        j += 1
    arg = tex[i + len(OUVRE):j - 1]
    courant = [t for p, t in reperes if p < i]
    n += 1
    print("%2d. [%s]" % (n, courant[-1][:40] if courant else "?"))
    print("    %s" % arg[:230].replace("\n", " "))
    pos = j

print("\ntotal :", n)

