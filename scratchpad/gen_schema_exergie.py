"""Genere schema_exergie.svg : le bilan exergetique et sa repartition."""
import io

W, H = 960, 460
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
    'viewBox="0 0 %d %d" role="img" aria-label="Bilan exergetique : ce qui '
    'entre, ce qui est produit, ce qui est detruit">' % (W, H, W, H))
add('<title>Bilan exergétique : produit, détruit, et où agir</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fr", ROUGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ============ partie haute : le bilan d'un composant =======================
texte(30, 28, "bilan d'un composant — ControlRegion", 11, GRIS, ancre="start",
      gras=True)

# entree : le travail d'arbre
add('<rect x="30" y="52" width="200" height="80" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % BLEU)
texte(130, 78, "travail d'arbre", 11, BLEU, gras=True)
texte(130, 106, "315,8 kW", 17, BLEU, mono=True, gras=True)
texte(130, 124, "le combustible exergetique", 8, GRIS)

add('<line x1="234" y1="92" x2="278" y2="92" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fb)"/>' % BLEU)

# le composant
add('<rect x="284" y="56" width="150" height="72" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="2"/>' % ENCRE)
texte(359, 84, "compresseur", 12, ENCRE, gras=True)
texte(359, 106, "psi = 0,870", 11, VERT, mono=True, gras=True)

# produit
add('<line x1="438" y1="76" x2="500" y2="60" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fv)"/>' % VERT)
add('<rect x="506" y="34" width="200" height="64" rx="8" fill="#f2f8f4" '
    'stroke="%s" stroke-width="2"/>' % VERT)
texte(606, 58, "exergie produite", 10, VERT, gras=True)
texte(606, 84, "274,7 kW", 15, VERT, mono=True, gras=True)

# detruit
add('<line x1="438" y1="110" x2="500" y2="130" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fr)"/>' % ROUGE)
add('<rect x="506" y="106" width="200" height="64" rx="8" fill="#fbeaea" '
    'stroke="%s" stroke-width="2"/>' % ROUGE)
texte(606, 130, "irreversibilite I", 10, ROUGE, gras=True)
texte(606, 156, "41,1 kW", 15, ROUGE, mono=True, gras=True)

# le message
add('<rect x="726" y="34" width="204" height="136" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(828, 58, "la regle", 10, GRIS, gras=True)
texte(738, 84, "1 = psi + somme des", 9, ENCRE, ancre="start")
texte(738, 100, "delta_i", 9, ENCRE, ancre="start", mono=True)
texte(738, 126, "tout ce qui n'est pas", 9, GRIS, ancre="start")
texte(738, 142, "produit est detruit", 9, GRIS, ancre="start")
texte(738, 162, "(Kotas eq. 3.42)", 8, GRIS, ancre="start")

# ============ partie basse : la repartition sur une installation ===========
texte(30, 208, "repartition sur une installation — PlantExergyAnalysis",
      11, GRIS, ancre="start", gras=True)

# barre empilee : 41,1 et 24,3 sur 65,4
total = 41.1 + 24.3
x0 = 60
larg = 520
w_comp = larg * 41.1 / total
w_vanne = larg * 24.3 / total

add('<rect x="%d" y="230" width="%.1f" height="52" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % (x0, w_comp, ROUGE))
add('<rect x="%.1f" y="230" width="%.1f" height="52" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.4"/>' % (x0 + w_comp, w_vanne, ORANGE))
texte(x0 + w_comp / 2, 254, "compresseur", 10, ROUGE, gras=True)
texte(x0 + w_comp / 2, 272, "41,1 kW", 10, ROUGE, mono=True)
texte(x0 + w_comp + w_vanne / 2, 254, "vanne", 10, ORANGE, gras=True)
texte(x0 + w_comp + w_vanne / 2, 272, "24,3 kW", 10, ORANGE, mono=True)

# les parts
texte(x0 + w_comp / 2, 300, "62,9 % de la destruction", 9, ROUGE)
texte(x0 + w_comp + w_vanne / 2, 300, "37,1 %", 9, ORANGE)

# lecture — la page hierarchise par la part du TRAVAIL detruite
add('<rect x="620" y="224" width="310" height="120" rx="8" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.4"/>' % VERT)
texte(775, 248, "ou agir d'abord", 10, VERT, gras=True)
texte(634, 274, "la vanne detruit 7,7 % de", 9, ENCRE, ancre="start")
texte(634, 292, "l'electricite du compresseur,", 9, ENCRE, ancre="start")
texte(634, 310, "pour ne regler qu'une", 9, ENCRE, ancre="start")
texte(634, 326, "pression : gaspillage pur", 9, ROUGE, ancre="start", gras=True)

# ============ bande de lecture ============================================
add('<rect x="60" y="374" width="870" height="48" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(495, 396, "un bilan d'energie dit COMBIEN ; un bilan d'exergie dit ce "
      "qui VAUT encore", 11, ENCRE, gras=True)
texte(495, 414, "la meme chaleur a 300 degC et a 25 degC : meme kWh, pas le "
      "meme travail possible", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_exergie.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
