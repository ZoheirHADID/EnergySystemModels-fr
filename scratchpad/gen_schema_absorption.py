"""Genere schema_absorption.svg : le cycle a quatre organes, pilote par la chaleur."""
import io

W, H = 1040, 470
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")
p = []
add = p.append


def texte(x, y, s, taille=12, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
        'font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="Froid a absorption : quatre '
    'organes, la chaleur au generateur remplace le compresseur">'
    % (W, H, W, H))
add('<title>Froid à absorption : quatre organes, la chaleur au générateur '
    'remplace le compresseur</title>')
add('<defs>')
for nom, c in (("fr", ROUGE), ("ff", BLEU), ("fv", VERT), ("fo", ORANGE),
               ("fa", ENCRE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- les quatre organes
def organe(x, y, nom, sous, coul, fill):
    add('<rect x="%d" y="%d" width="150" height="76" rx="8" fill="%s" '
        'stroke="%s" stroke-width="2"/>' % (x, y, fill, coul))
    texte(x + 75, y + 30, nom, 12, coul, gras=True)
    texte(x + 75, y + 52, sous, 9, GRIS)
    return x + 75, y + 38


# generateur (haut gauche)
gx, gy = 190, 70
organe(gx, gy, "generateur", "chaleur motrice", ROUGE, "#fbe4e4")
# condenseur (haut droite)
cx, cy = 640, 70
organe(cx, cy, "condenseur", "rejette a l'air", ORANGE, "#fdf4e8")
# evaporateur (bas gauche)
ex, ey = 190, 300
organe(ex, ey, "evaporateur", "produit le froid", BLEU, "#e8f1f8")
# absorbeur (bas droite)
ax, ay = 640, 300
organe(ax, ay, "absorbeur", "reabsorbe la vapeur", VERT, "#f2f8f4")

# --- la vapeur de refrigerant : evaporateur -> absorbeur
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#ff)"/>' % (ex + 150, ey + 38, ax - 4, ay + 38, BLEU))
texte(505, ey + 26, "vapeur de refrigerant", 10, BLEU, gras=True)
texte(505, ey + 44, "absorbe, pas comprime", 9, GRIS)

# --- solution riche : absorbeur -> generateur (montee)
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fv)"/>' % (ax, ay, gx + 150, gy + 38, VERT))
texte(505, 190, "solution RICHE", 10, VERT, gras=True)
texte(505, 208, "porte w_refrig", 9, GRIS)

# --- solution pauvre : generateur -> absorbeur (descente)
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fv)"/>' % (gx + 150, gy + 60, ax, ay + 60, VERT))
texte(505, 250, "solution PAUVRE", 10, VERT, gras=True)
texte(505, 268, "absorbant conserve", 9, GRIS)

# --- vapeur : generateur -> condenseur
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fr)"/>' % (gx + 150, gy + 20, cx - 4, cy + 20, ROUGE))
texte(505, 40, "vapeur", 10, ROUGE, gras=True)

# --- liquide : condenseur -> detente -> evaporateur
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fo)"/>' % (cx + 75, cy + 76, cx + 75, ay - 4, ORANGE))
texte(cx + 84, 240, "liquide", 10, ORANGE, ancre="start")
texte(cx + 84, 258, "+ detente", 9, GRIS, ancre="start")
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fo)"/>' % (cx + 75, ay - 4, ex + 150, ey + 60, ORANGE))

# --- les entrees / sorties externes
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" '
    'marker-end="url(#fr)"/>' % (gx - 90, gy + 38, gx - 4, gy + 38, ROUGE))
texte(gx - 100, gy + 34, "Q_gen", 10, ROUGE, ancre="end", mono=True, gras=True)
texte(gx - 100, gy + 50, "chaleur gratuite", 8, GRIS, ancre="end")

add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" '
    'marker-end="url(#fo)"/>' % (cx + 150, cy + 38, cx + 200, cy + 38, ORANGE))
texte(cx + 206, cy + 34, "Q_rejet", 10, ORANGE, ancre="start", mono=True,
      gras=True)
texte(cx + 206, cy + 50, "condenseur + absorbeur", 8, GRIS, ancre="start")

add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" '
    'marker-end="url(#ff)"/>' % (ex - 90, ey + 38, ex - 4, ey + 38, BLEU))
texte(ex - 100, ey + 34, "Q_froid", 10, BLEU, ancre="end", mono=True, gras=True)
texte(ex - 100, ey + 50, "la production utile", 8, GRIS, ancre="end")

# --- bande : le COP
add('<rect x="290" y="402" width="460" height="46" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(520, 421, "COP = Q_froid / Q_gen  ~  0,7 en simple effet LiBr", 10,
      ENCRE, mono=True, gras=True)
texte(520, 439, "la chaleur motrice reste recuperable au condenseur", 8, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_absorption.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
