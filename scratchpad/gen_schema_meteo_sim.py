"""Genere les deux schemas : chaine MeteoCiel et photo vs film."""
import io

W, H = 960, 340
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")


def entete(p, titre, sous, w=W, h=H):
    add = p.append
    add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
        'viewBox="0 0 %d %d" role="img" aria-label="%s">' % (w, h, w, h, titre))
    add('<title>%s</title>' % titre)
    add('<defs>')
    for nom, c in (("ma", GRIS), ("mb", BLEU), ("mv", VERT), ("mo", ORANGE)):
        add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="5" markerHeight="5" orient="auto">'
            '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
    add('</defs>')
    add('<rect width="%d" height="%d" fill="#ffffff"/>' % (w, h))


def texte(add, x, y, s, taille=11, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
        'font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


# ============================== 1. MeteoCiel
p = []
add = p.append
entete(p, "MeteoCiel : du site public aux degres-jours",
       "Chaine MeteoCiel : scraping horaire puis DJU COSTIC")

ETAPES = [
    ("meteociel.fr", "pages publiques", GRIS),
    ("dayScraping", "une journee, horaire", BLEU),
    ("histoScraping", "boucle jour par jour", VERT),
    ("DJU_costic", "base 18 / 23 degC", ORANGE),
]
for i, (nom, sous, coul) in enumerate(ETAPES):
    x = 40 + i * 232
    add('<rect x="%d" y="80" width="190" height="66" rx="8" fill="#f7f9fb" '
        'stroke="%s" stroke-width="1.8"/>' % (x, coul))
    texte(add, x + 95, 106, nom, 11, coul, gras=True, mono=True)
    texte(add, x + 95, 126, sous, 9, GRIS)
    if i:
        add('<line x1="%d" y1="113" x2="%d" y2="113" stroke="%s" '
            'stroke-width="2" marker-end="url(#ma)"/>'
            % (x - 40, x - 4, GRIS))

# les quatre sorties
add('<rect x="40" y="186" width="880" height="60" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(add, 480, 206, "histoScraping renvoie QUATRE tableaux, pas un", 10,
      ENCRE, gras=True)
for i, lib in enumerate(("df_histo", "df_day", "df_month", "df_year")):
    texte(add, 160 + i * 213, 232, lib, 10, VERT, mono=True, gras=True)

add('<rect x="40" y="272" width="880" height="44" rx="6" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.4"/>' % VERT)
texte(add, 480, 300, "horaire -> jour -> mois -> annee : chaque niveau est deja "
      "agrege", 10, VERT, gras=True)
add('</svg>')
io.open("docs/source/images/schema_meteociel.svg", "w", encoding="utf-8",
        newline="").write("\n".join(p) + "\n")
print("ecrit : docs/source/images/schema_meteociel.svg")

# ============================== 2. photo vs film
p = []
add = p.append
entete(p, "Regime permanent contre simulation temporelle",
       "Simulation temporelle : photo ou film")

# --- a gauche : la photo
add('<rect x="40" y="40" width="420" height="250" rx="10" fill="#ffffff" '
    'stroke="%s" stroke-width="1.6"/>' % BLEU)
texte(add, 250, 66, "Simuler", 13, BLEU, gras=True)
texte(add, 250, 86, "une photo : regime permanent", 9, GRIS)
# un reseau fige
for i in range(3):
    x = 110 + i * 95
    add('<circle cx="%d" cy="150" r="16" fill="#e8f1f8" stroke="%s" '
        'stroke-width="1.8"/>' % (x, BLEU))
    if i:
        add('<line x1="%d" y1="150" x2="%d" y2="150" stroke="%s" '
            'stroke-width="1.8"/>' % (x - 111, x - 32, BLEU))
texte(add, 250, 210, "les debits se stabilisent", 9, GRIS)
texte(add, 250, 228, "le niveau ne bouge pas", 9, GRIS)
texte(add, 250, 262, "rien n'a de memoire", 10, BLEU, gras=True)

# --- a droite : le film
add('<rect x="500" y="40" width="420" height="250" rx="10" fill="#ffffff" '
    'stroke="%s" stroke-width="1.6"/>' % ORANGE)
texte(add, 710, 66, "Simulation temporelle", 13, ORANGE, gras=True)
texte(add, 710, 86, "un film : pas de temps apres pas de temps", 9, GRIS)
# une courbe qui monte puis se stabilise
pts = []
for k in range(23):
    xx = 540 + k * 16
    yy = 210 - 70 * (1 - 2.718 ** (-k / 6.0))
    pts.append("%.1f,%.1f" % (xx, yy))
add('<polyline points="%s" fill="none" stroke="%s" stroke-width="2"/>'
    % (" ".join(pts), ORANGE))
for k in (2, 8, 14, 20):
    cx = 540 + k * 16
    cy = 210 - 70 * (1 - 2.718 ** (-k / 6.0))
    add('<circle cx="%d" cy="%.1f" r="3.5" fill="#ffffff" stroke="%s" '
        'stroke-width="1.6"/>' % (cx, cy, ORANGE))
texte(add, 710, 232, "a chaque pas : le reseau est resolu,", 9, GRIS)
texte(add, 710, 248, "puis les regulations agissent", 9, GRIS)
texte(add, 710, 274, "bache, PID : ce qui a une memoire", 10, ORANGE, gras=True)

add('<rect x="40" y="306" width="880" height="26" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(add, 480, 324, "le ballon stratifie n'utilise NI l'un NI l'autre : il a "
      "sa propre horloge, dans le noeud", 9, ENCRE)
add('</svg>')
io.open("docs/source/images/schema_simulation_temporelle.svg", "w",
        encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit : docs/source/images/schema_simulation_temporelle.svg")
