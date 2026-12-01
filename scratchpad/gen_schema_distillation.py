"""Genere schema_distillation.svg : le deethaniseur et sa methode de calcul."""
import io

W, H = 980, 540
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
    'viewBox="0 0 %d %d" role="img" aria-label="Deethaniseur : charge, '
    'condenseur, 28 plateaux, rebouilleur, et les deux produits">'
    % (W, H, W, H))
add('<title>Dééthaniseur : la colonne, ses deux produits et sa méthode</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- la colonne
cx, cy, cw, ch = 330, 80, 120, 250
add('<rect x="%d" y="%d" width="%d" height="%d" rx="26" fill="#f7f9fb" '
    'stroke="%s" stroke-width="2.6"/>' % (cx, cy, cw, ch, ENCRE))
# les plateaux
for i in range(7):
    y = cy + 24 + i * 30
    add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1.2" '
        'stroke-dasharray="4 3"/>' % (cx + 8, y, cx + cw - 8, y, GRIS))
texte(cx + cw / 2, cy + ch + 20, "28 plateaux", 11, ENCRE, gras=True)
texte(cx + cw / 2, cy + ch + 36, "16 constituants (C1 a C12, CO2, N2)", 8, GRIS)

# --- condenseur (en haut)
add('<rect x="%d" y="30" width="120" height="46" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % (cx, BLEU))
texte(cx + 60, 58, "condenseur", 11, BLEU, gras=True)
# vapeur de tete
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % (cx + cw - 20, cy - 4, cx + cw - 20, 80, BLEU))
# produit de tete
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % (cx + 30, 30, cx + 30, 20, BLEU))
texte(cx + 30, 14, "tete", 10, BLEU, gras=True)

# --- rebouilleur (en bas)
add('<rect x="%d" y="%d" width="120" height="46" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="2"/>' % (cx, cy + ch + 60, ORANGE))
texte(cx + 60, cy + ch + 88, "rebouilleur", 11, ORANGE, gras=True)
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fo)"/>' % (cx + 40, cy + ch + 4, cx + 40, cy + ch + 58,
                                 ORANGE))
# produit de fond
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fo)"/>' % (cx + cw + 4, cy + ch + 84, cx + cw + 46,
                              cy + ch + 84, ORANGE))
texte(cx + cw + 54, cy + ch + 80, "fond", 10, ORANGE, ancre="start", gras=True)

# --- la charge
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fv)"/>' % (cx - 90, cy + 130, cx - 4, cy + 130, VERT))
texte(cx - 100, cy + 126, "charge", 10, VERT, ancre="end", gras=True)
texte(cx - 100, cy + 142, "gaz a traiter", 9, GRIS, ancre="end")
add('<circle cx="%d" cy="%d" r="4" fill="%s"/>' % (cx, cy + 130, VERT))

# --- la methode, a droite
add('<rect x="560" y="50" width="390" height="300" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(755, 72, "comment c'est calcule", 11, GRIS, gras=True)

etapes = [
    ("1. Peng-Robinson", "Tc, Pc, omega via thermo", BLEU),
    ("2. MESH par plateau", "Thomas modifie (Boston-Sullivan)", VERT),
    ("3. convergence sur theta", "Thiele-Geddes, Newton-Raphson", ORANGE),
    ("4. temperatures par K_b", "puis bilan d'energie bidirectionnel", ROUGE),
]
for i, (titre, sous, coul) in enumerate(etapes):
    y = 88 + i * 52
    add('<rect x="574" y="%d" width="362" height="42" rx="6" fill="#f7f9fb" '
        'stroke="%s" stroke-width="1.2"/>' % (y, coul))
    texte(588, y + 18, titre, 10, coul, ancre="start", gras=True)
    texte(588, y + 34, sous, 8, GRIS, ancre="start", mono=True)
    if i:
        add('<line x1="755" y1="%d" x2="755" y2="%d" stroke="%s" '
            'stroke-width="1.6" marker-end="url(#fa)"/>'
            % (y - 8, y - 1, GRIS))

texte(755, 316, "deux alimentations diphasiques :", 9, GRIS)
texte(755, 332, "froide ~-18 degC et chaude ~115 degC,", 9, GRIS)
texte(755, 346, "chacune flashee puis repartie sur deux etages", 8, GRIS)

# --- bande
add('<rect x="120" y="432" width="740" height="34" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(490, 454, "16 constituants : chaque plateau resout 16 bilans couples, "
      "pas un seul", 10, ENCRE, gras=True)

add('</svg>')

CHEMIN = r"docs/source/images/schema_distillation.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
