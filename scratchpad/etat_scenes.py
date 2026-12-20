"""Etat des lieux : chaque scene du livre a-t-elle une FIGURE numerotee ?

Pour chaque \\includesvg de figures/scenes, on remonte le bloc englobant et on
note :
  - le conteneur (figure / center / autre) ;
  - la presence d'un \\label (donc d'une reference possible) ;
  - si la scene est a l'interieur d'un examplebox.

Le critere n'est PAS "center vs figure" : une scene dans un center avec
\\captionof est numerotee. Ce qui manque vraiment, c'est le label et le recit.
"""
import io
import re
from pathlib import Path

CHAP = Path(r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters")

SCENE = re.compile(r"\\includesvg\[[^\]]*\]\{figures/scenes/([a-z0-9-]+)\.svg\}")


def blocs(texte):
    """Rend (debut, fin, nom) de chaque bloc \\begin{...}...\\end{...} englobant."""
    pile = []
    for m in re.finditer(r"\\(begin|end)\{([a-z]+)\}", texte):
        if m.group(1) == "begin":
            pile.append((m.group(2), m.start()))
        elif pile and pile[-1][0] == m.group(2):
            nom, debut = pile.pop()
            yield debut, m.end(), nom


total = sans_label = 0
for f in sorted(CHAP.glob("*.tex")):
    texte = io.open(f, encoding="utf-8", errors="replace").read()
    englobants = list(blocs(texte))
    for m in SCENE.finditer(texte):
        total += 1
        dedans = [b for b in englobants if b[0] <= m.start() <= b[1]]
        noms = [b[2] for b in dedans]
        conteneur = "figure" if "figure" in noms else ("center" if "center" in noms else "aucun")
        # le bloc le PLUS EXTERNE qui contient la scene : c'est la figure
        if dedans:
            debut, fin, _ = max(dedans, key=lambda b: b[1] - b[0])
            bloc = texte[debut:fin]
            if "figure" not in [b[2] for b in dedans]:
                # pas de float : on elargit la fenetre pour trouver un label
                bloc = texte[max(0, m.start() - 900):min(len(texte), m.start() + 900)]
        label = re.search(r"\\label\{(fig:[^}]+)\}", bloc)
        dans_exemple = "examplebox" in noms
        if not label:
            sans_label += 1
        if not label or conteneur != "figure":
            print("%-28s %-26s %-7s label=%-28s example=%s"
                  % (f.name[:28], m.group(1)[:26], conteneur,
                     label.group(1) if label else "MANQUANT", dans_exemple))

print("\n%d scenes au total, %d sans \\label" % (total, sans_label))
