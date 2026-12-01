"""Genere schema_outils_diagrammes.svg : les outils autour des cycles."""
import io

W, H = 980, 430
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")
p = []
add = p.append


def texte(x, y, s, taille=11, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
        'font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="Outils d analyse : ils '
    'entourent les cycles, ils ne calculent pas un bilan">' % (W, H, W, H))
add('<title>Outils d\'analyse et diagrammes : autour des cycles</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- au centre : les cycles (ce ne sont pas eux les outils)
add('<rect x="380" y="150" width="220" height="110" rx="10" fill="#f7f9fb" '
    'stroke="%s" stroke-width="2.4"/>' % ENCRE)
texte(490, 178, "les cycles", 13, ENCRE, gras=True)
texte(490, 202, "Chiller, moteurs,", 10, GRIS)
texte(490, 218, "absorption, colonnes", 10, GRIS)
texte(490, 244, "ils font les bilans", 9, GRIS)

# --- les quatre familles autour
CASES = [
    (30, 30, "Carnot, Curzon-Ahlborn", "positionne le COP mesure", "COP / EER", BLEU),
    (700, 30, "diagramme T-S", "trace le cycle du fluide", "T-s", VERT),
    (30, 290, "Merkel, Oldham", "couples d'absorption", "h-w", ORANGE),
    (700, 290, "FlowsheetSolver", "assemble et resout", "sequentiel-modulaire", ROUGE),
]
for x, y, nom, sous, sigle, coul in CASES:
    add('<rect x="%d" y="%d" width="250" height="94" rx="8" fill="#ffffff" '
        'stroke="%s" stroke-width="1.6"/>' % (x, y, coul))
    texte(x + 125, y + 26, nom, 11, coul, gras=True)
    texte(x + 125, y + 46, sous, 9, GRIS)
    texte(x + 125, y + 72, sigle, 10, coul, mono=True, gras=True)

# --- liaisons vers le centre
add('<line x1="275" y1="100" x2="395" y2="160" stroke="%s" stroke-width="1.8" '
    'marker-end="url(#fb)"/>' % BLEU)
add('<line x1="705" y1="100" x2="585" y2="160" stroke="%s" stroke-width="1.8" '
    'marker-end="url(#fv)"/>' % VERT)
add('<line x1="275" y1="320" x2="395" y2="252" stroke="%s" stroke-width="1.8" '
    'marker-end="url(#fo)"/>' % ORANGE)
add('<line x1="705" y1="320" x2="585" y2="252" stroke="%s" stroke-width="1.8" '
    'marker-end="url(#fr)"/>' % ROUGE)

# --- bande : ce qu'ils ne font PAS
add('<rect x="300" y="392" width="380" height="30" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % ROUGE)
texte(490, 412, "aucun bilan : ils lisent les cycles", 10, ROUGE, gras=True)

add('</svg>')

CHEMIN = r"docs/source/images/schema_outils_diagrammes.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
