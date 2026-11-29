"""Leve le todo n10 (ablation SBX) de l'article, avec les chiffres des JSON.

Les deux JSON sont anterieurs au commit courant et lisibles : on remplace le
marqueur par le paragraphe redige. Le remplacement se fait sans dependre des
fins de ligne (on repere le debut et la fin du \\todo).
"""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

OUVRE = B + "todo{"
i = tex.find(OUVRE, tex.find("conserves pour"))   # le todo de l'ablation
if i < 0:
    i = tex.find(OUVRE, tex.find("conserv"))
print("position du todo :", i)
if i < 0:
    raise SystemExit("todo introuvable")

j = i + len(OUVRE)
profondeur = 1
while j < len(tex) and profondeur:
    if tex[j] == "{":
        profondeur += 1
    elif tex[j] == "}":
        profondeur -= 1
    j += 1
print("todo lu :", repr(tex[i:j])[:160])

REDIGE = """
L'ablation le justifie sur les deux premiers exemples, dix graines pour Ex1 et trois
pour Ex2 (\\texttt{yang\\_ex1\\_multiseed\\_sbx\\_ablation.json},
\\texttt{yang\\_ex2\\_table1\\_full\\_sbx.json}). Sur Ex1, les opérateurs SBX restent dans
la bande de $\\pm0{,}5$~\\% de la valeur publiée dans 9 cas sur 10, avec un meilleur TAC
de $96\\,283{,}2$ contre $96\\,041$ (\\num{+0,25}~\\%) et une médiane de
$96\\,473{,}6$~; le catégoriel fait à peine mieux, $96\\,074{,}5$ en meilleur et
$96\\,287{,}9$ en médiane, et l'écart entre les deux familles d'opérateurs n'y est pas
significatif. Sur Ex2, en revanche, aucune des trois graines SBX n'entre dans la bande,
contre trois sur trois en catégoriel~: le meilleur TAC monte à $1\\,128\\,273{,}4$
(\\num{+1,0}~\\% sur $1\\,116\\,852$) et la médiane à $1\\,132\\,460{,}4$. La supériorité
du croisement uniforme n'apparaît donc que lorsque les contraintes de compatibilité se
resserrent, c'est-à-dire dès que plusieurs courants chauds se disputent les mêmes
courants froids~; sur un cas à une seule paire admissible, les deux encodages se valent
et l'écart mesuré à Ex1 est du bruit de recherche.
"""

tex = tex[:i] + REDIGE.strip() + tex[j:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
print("todo n10 leve. Reste :", tex.count(OUVRE), "marqueurs")
