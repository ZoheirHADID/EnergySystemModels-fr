"""Genere schema_reseau_thermique.svg : la paroi en reseau, valeurs publiees."""
import io

W, H = 960, 400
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
    'viewBox="0 0 %d %d" role="img" aria-label="Reseau thermique d une paroi : '
    '-10 degC dehors, 20 degC dedans, 5 resistances en serie, 91,50 W">'
    % (W, H, W, H))
add('<title>Le réseau thermique de la paroi : cinq résistances en série</title>')
add('<defs>')
add('<marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" '
    'markerWidth="5" markerHeight="5" orient="auto">'
    '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % GRIS)
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- les noeuds et leurs temperatures reelles (sortie publiee)
NOEUDS = [
    (-10.00, "air ext."),
    (-9.60, "surface ext."),
    (-8.29, "apres parpaings"),
    (18.62, "apres laine"),
    (18.86, "surface int."),
    (20.00, "air int."),
]
RES = [
    ("convection", "h = 23"),
    ("parpaings", "e = 0,20"),
    ("laine de verre", "e = 0,10"),
    ("platre", "e = 0,013"),
    ("convection", "h = 8"),
]

X0, DX, YN, YR = 90, 156, 150, 250
# --- la chaine
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" '
    'stroke-dasharray="3 4"/>' % (X0, YN, X0 + 5 * DX, YN, GRIS))
for i, (T, lib) in enumerate(NOEUDS):
    x = X0 + i * DX
    coul = BLEU if i == 0 else (ROUGE if i == len(NOEUDS) - 1 else ENCRE)
    add('<circle cx="%d" cy="%d" r="6" fill="#ffffff" stroke="%s" '
        'stroke-width="2.4"/>' % (x, YN, coul))
    texte(x, YN - 16, "%.2f" % T, 11, coul, gras=True, mono=True)
    texte(x, YN - 32, lib, 8, GRIS)

# --- les resistances
for i, (nom, para) in enumerate(RES):
    x = X0 + i * DX
    add('<rect x="%d" y="%d" width="%d" height="46" rx="6" fill="#f7f9fb" '
        'stroke="%s" stroke-width="1.5"/>' % (x + 10, YR, DX - 20, ENCRE))
    taille_nom = 9 if len(nom) > 12 else 10
    texte(x + DX / 2, YR + 20, nom, taille_nom, ENCRE, gras=True)
    texte(x + DX / 2, YR + 36, para, 9, GRIS, mono=True)
    add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.4" '
        'marker-end="url(#fa)"/>' % (x + DX / 2, YN + 8, x + DX / 2, YR - 2,
                                    GRIS))

# --- jonctions
texte(480, 40, "les inconnues sont les temperatures aux jonctions,", 10, GRIS)
texte(480, 56, "pas le flux : le flux est le meme partout en serie", 10, GRIS)

# --- bande : le resultat
add('<rect x="120" y="330" width="720" height="46" rx="6" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.8"/>' % VERT)
texte(480, 352, "Deperdition mesuree sur 10 m2 : 91,50 W", 12, VERT, gras=True)
texte(480, 368, "converged en 1 iteration — un reseau lineaire se resout d'un "
      "coup", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_reseau_thermique.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
