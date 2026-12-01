"""Genere schema_flowsheet_primitives.svg : les quatre primitives de flowsheet."""
import io

W, H = 980, 440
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
    'viewBox="0 0 %d %d" role="img" aria-label="Quatre primitives de '
    'flowsheet : melangeur, bouteille flash, flash multiconstituants, stockage '
    'melange">' % (W, H, W, H))
add('<title>Quatre primitives de flowsheet du paquet ThermodynamicCycles</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# les quatre vignettes
VIGN = [
    ("Mixer", "N flux, un seul", BLEU),
    ("FlashTank", "detente, L + V satures", VERT),
    ("MulticomponentFlash", "Rachford-Rice", ORANGE),
    ("MixedStorage", "monocouche, exponentiel", ROUGE),
]
for i, (nom, sous, coul) in enumerate(VIGN):
    x = 30 + i * 240
    add('<rect x="%d" y="30" width="215" height="180" rx="8" fill="#f7f9fb" '
        'stroke="%s" stroke-width="1.6"/>' % (x, GRIS))
    taille = 10 if len(nom) > 14 else 12
    texte(x + 107, 52, nom, taille, coul, gras=True, mono=True)
    texte(x + 107, 70, sous, 9, GRIS)

# --- 1. melangeur : N entrees -> 1 sortie
x = 30
for j, dy in enumerate((96, 118, 140)):
    add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.8" '
        'marker-end="url(#fb)"/>' % (x + 18, 96 + dy - 96 + j * 22,
                                     x + 62, 118, BLEU))
add('<rect x="%d" y="106" width="46" height="26" rx="4" fill="#e8f1f8" '
    'stroke="%s" stroke-width="1.4"/>' % (x + 66, BLEU))
texte(x + 89, 123, "Mix", 8, BLEU, mono=True)
add('<line x1="%d" y1="118" x2="%d" y2="118" stroke="%s" stroke-width="2" '
    'marker-end="url(#fb)"/>' % (x + 114, x + 175, BLEU))
texte(x + 145, 108, "1 sortie", 8, GRIS)

# --- 2. flash : une entree, deux sorties
x = 270
add('<line x1="%d" y1="118" x2="%d" y2="118" stroke="%s" stroke-width="2" '
    'marker-end="url(#fv)"/>' % (x + 18, x + 66, VERT))
add('<rect x="%d" y="100" width="50" height="38" rx="4" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.4"/>' % (x + 70, VERT))
texte(x + 95, 123, "flash", 8, VERT, mono=True)
add('<line x1="%d" y1="106" x2="%d" y2="84" stroke="%s" stroke-width="2" '
    'marker-end="url(#fv)"/>' % (x + 122, x + 168, VERT))
texte(x + 172, 82, "vapeur", 8, VERT, ancre="start")
add('<line x1="%d" y1="132" x2="%d" y2="154" stroke="%s" stroke-width="2" '
    'marker-end="url(#fv)"/>' % (x + 122, x + 168, VERT))
texte(x + 172, 160, "liquide", 8, VERT, ancre="start")

# --- 3. flash multiconstituants : composition
x = 510
add('<rect x="%d" y="96" width="60" height="46" rx="4" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.4"/>' % (x + 60, ORANGE))
texte(x + 90, 118, "z_i", 10, ORANGE, mono=True, gras=True)
texte(x + 90, 134, "Rachford-Rice", 7, GRIS, mono=True)
add('<line x1="%d" y1="118" x2="%d" y2="118" stroke="%s" stroke-width="2" '
    'marker-end="url(#fo)"/>' % (x + 14, x + 58, ORANGE))
texte(x + 90, 162, "y_i / x_i", 9, ORANGE, mono=True)

# --- 4. stockage : reponse exponentielle
x = 750
add('<rect x="%d" y="96" width="54" height="52" rx="4" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % (x + 56, ROUGE))
texte(x + 83, 126, "C", 11, ROUGE, mono=True, gras=True)
# courbe exponentielle
pts = []
for k in range(21):
    xx = x + 20 + k * 8
    yy = 178 - 40 * (1 - 2.718 ** (-k / 5.0))
    pts.append("%.1f,%.1f" % (xx, yy))
add('<polyline points="%s" fill="none" stroke="%s" stroke-width="1.8"/>'
    % (" ".join(pts), ROUGE))
texte(x + 108, 182, "e^(-t/tau)", 8, ROUGE, mono=True)

# --- bande du bas
add('<rect x="60" y="248" width="860" height="66" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(490, 272, "toutes echangeant par FluidPort : fluid, F (kg/s), "
      "P (Pa), h (J/kg)", 11, ENCRE, gras=True)
texte(490, 292, "aucune ne refait la thermodynamique : FlashTank et "
      "MulticomponentFlash s'appuient sur l'EOS, Tank sur une constante de temps", 9, GRIS)

# --- ce qui les distingue
add('<rect x="60" y="330" width="860" height="76" rx="6" fill="#ffffff" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(490, 354, "a choisir selon la question", 10, GRIS, gras=True)
for i, (lib, coul) in enumerate((("melanger", BLEU), ("separer L / V", VERT),
                                 ("equilibre d'un melange", ORANGE),
                                 ("stocker dans le temps", ROUGE))):
    texte(160 + i * 215, 382, lib, 9, coul)

add('</svg>')

CHEMIN = r"docs/source/images/schema_flowsheet_primitives.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
