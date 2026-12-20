"""Genere schema_airmix.svg : la chambre de melange de deux flux d'air."""
import io

W, H = 880, 400
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")
p = []
add = p.append


def texte(x, y, s, taille=13, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" font-family="%s" '
        'font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="AirMix : air neuf et air '
    'repris se rejoignent en un air melange">' % (W, H, W, H))
add('<title>AirMix : air neuf et air repris se rejoignent en un air '
    'mélangé</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ---- entree 1 : air neuf (froid, en haut)
add('<rect x="26" y="52" width="230" height="96" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % BLEU)
texte(141, 76, "air neuf", 13, BLEU, gras=True)
texte(141, 100, "-5 degC  /  80 %", 12, ENCRE, mono=True)
texte(141, 122, "V = 3 000 m3/h", 12, ENCRE, mono=True)
texte(141, 140, "F_neuf", 10, GRIS, mono=True)

# ---- entree 2 : air repris (chaud, en bas)
add('<rect x="26" y="246" width="230" height="96" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="2"/>' % ORANGE)
texte(141, 270, "air repris", 13, ORANGE, gras=True)
texte(141, 294, "20 degC  /  45 %", 12, ENCRE, mono=True)
texte(141, 316, "V = 7 000 m3/h", 12, ENCRE, mono=True)
texte(141, 334, "F_repris", 10, GRIS, mono=True)

# ---- la chambre de melange
add('<rect x="330" y="140" width="200" height="120" rx="10" fill="#f2f8f4" '
    'stroke="%s" stroke-width="2.4"/>' % VERT)
texte(430, 172, "melange", 15, VERT, gras=True)
texte(430, 198, "F_tot = F_neuf", 11, ENCRE, mono=True)
texte(430, 216, "     + F_repris", 11, ENCRE, mono=True)
texte(430, 242, "bilans enthalpique", 10, GRIS)
texte(430, 256, "et massique", 10, GRIS)

# ---- fleches convergentes
add('<line x1="260" y1="108" x2="324" y2="168" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fb)"/>' % BLEU)
add('<line x1="260" y1="286" x2="324" y2="232" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fo)"/>' % ORANGE)

# ---- sortie : air melange
add('<line x1="534" y1="200" x2="596" y2="200" stroke="%s" stroke-width="3" '
    'marker-end="url(#fv)"/>' % VERT)
add('<rect x="602" y="146" width="252" height="110" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="2"/>' % ENCRE)
texte(728, 170, "air melange", 13, ENCRE, gras=True)
texte(728, 196, "T_mix  /  w_mix", 12, ENCRE, mono=True)
texte(728, 218, "h_mix  =  somme", 11, GRIS, mono=True)
texte(728, 240, "des enthalpies", 10, GRIS)

# ---- la regle qui compte
add('<rect x="110" y="356" width="660" height="34" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1"/>' % GRIS)
texte(440, 378, "part d'air neuf = F_neuf / F_tot", 10, ENCRE)

add('</svg>')

CHEMIN = r"docs/source/images/schema_airmix.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
