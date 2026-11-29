"""Leve le todo n11 : version du code et commandes de reproduction."""
import io

B = chr(92)
CHEMIN = r"A:\OneDrive\_Github_\Formation---Solveur-MINLP\article\Article-2026-layout\article.tex"
tex = io.open(CHEMIN, encoding="utf-8", errors="replace", newline="").read()

OUVRE = B + "todo{"
i = tex.find(OUVRE, tex.find("version du code"))
print("position :", i)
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

REDIGE = (
    "La campagne se rejoue par \\texttt{python scripts/yang\\_campaign.py} suivi du cas "
    "et de son budget~: \\texttt{ex1 --seeds 10 --stages 8 --pop 14 --gen 15 "
    "--unit-penalty 80} pour la campagne Ex1, \\texttt{ex2 --seeds 3 --stages 6 --pop 16 "
    "--gen 12} pour Ex2, l'option \\texttt{--out} nommant le JSON produit. Le balayage "
    "d'implantation se rejoue en deux temps, \\texttt{python scripts/layout\\_sweep.py run "
    "--workers 12} puis \\texttt{aggregate} : il ecrit dans "
    "\\texttt{validation/results/layout\\_sweep/} la configuration, un JSON par point et "
    "par graine, et le resume Markdown. La grille est celle de la section~"
    "\\ref{sec:resultats}~: $\\lambda\\in\\{0\\,;\\,0{,}25\\,;\\,0{,}5\\,;\\,1\\,;\\,2\\}$ "
    "$\\times$ prix $\\in\\{100\\,;\\,200\\,;\\,400\\}$~\\si{\\USD\\per\\metre}, plus "
    "l'exposant de diametre $0{,}9$ et les deperditions $0{,}5$ et "
    "\\SI{3}{\\watt\\per\\metre\\per\\kelvin}. Les resultats publies ici proviennent des "
    "commits \\texttt{ca3ed7f} (balayage) a \\texttt{b1f261a} (present manuscrit)~: le "
    "couple dessine la plage exacte dans laquelle chaque chiffre a ete produit."
)

tex = tex[:i] + REDIGE + tex[j:]
io.open(CHEMIN, "w", encoding="utf-8", newline="").write(tex)
print("todo n11 leve. Marqueurs restants :", tex.count(OUVRE))
