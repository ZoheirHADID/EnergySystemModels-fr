"""Genere schema_ballon_stratifie.svg : les 4 ports et la stratification."""
import io

W, H = 1000, 460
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
    'viewBox="0 0 %d %d" role="img" aria-label="Ballon stratifie : quatre '
    'ports et thermocline">' % (W, H, W, H))
add('<title>Ballon stratifié : quatre ports et thermocline</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fo", ORANGE), ("fr", ROUGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- le ballon, en coupe
bx, by, bw, bh = 400, 110, 170, 250
add('<rect x="%d" y="%d" width="%d" height="%d" rx="10" fill="#f7f9fb" '
    'stroke="%s" stroke-width="2.4"/>' % (bx, by, bw, bh, ENCRE))

# la zone chaude (haut), la thermocline, la zone froide (bas)
add('<rect x="%d" y="%d" width="%d" height="92" rx="8" fill="#fbe4e4" '
    'stroke="none"/>' % (bx + 3, by + 3, bw - 6))
add('<rect x="%d" y="%d" width="%d" height="92" rx="8" fill="#e8f1f8" '
    'stroke="none"/>' % (bx + 3, by + 155, bw - 6))
# thermocline
add('<rect x="%d" y="%d" width="%d" height="60" fill="url(#grad)" '
    'stroke="none"/>' % (bx + 3, by + 95, bw - 6))
add('<defs><linearGradient id="grad" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0%%" stop-color="#fbe4e4"/>'
    '<stop offset="100%%" stop-color="#e8f1f8"/></linearGradient></defs>')

texte(bx + bw / 2, by + 30, "chaud", 13, ROUGE, gras=True)
texte(bx + bw / 2, by + 52, "~65 degC", 11, ROUGE, mono=True)
texte(bx + bw / 2, by + 130, "thermocline", 10, GRIS, gras=True)
texte(bx + bw / 2, by + 148, "N couches", 9, GRIS, mono=True)
texte(bx + bw / 2, by + 205, "froid", 13, BLEU, gras=True)
texte(bx + bw / 2, by + 227, "~12 degC", 11, BLEU, mono=True)

# --- les quatre ports (positions exactes de la table du document)
# haut : port_hot_b est une SORTIE chaude
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fo)"/>' % (bx + 40, by - 4, bx + 40, by - 40, ORANGE))
texte(bx + 40, by - 50, "port_hot_b", 10, ORANGE, mono=True, gras=True)
texte(bx + 40, by - 66, "sortie chaude", 9, GRIS)
# bas : port_cold_a est une ENTREE froide
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % (bx + 40, by + bh + 46, bx + 40, by + bh + 6,
                                 BLEU))
texte(bx + 40, by + bh + 62, "port_cold_a", 10, BLEU, mono=True, gras=True)
texte(bx + 40, by + bh + 78, "entree froide", 9, GRIS)
# haut, droite : port_hot_a est une ENTREE chaude
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fr)"/>' % (bx + bw + 40, by + 50, bx + bw + 6, by + 50,
                                 ROUGE))
texte(bx + bw + 48, by + 40, "port_hot_a", 10, ROUGE, mono=True, gras=True,
      ancre="start")
texte(bx + bw + 48, by + 56, "entree chaude", 9, GRIS, ancre="start")
# bas, droite : port_cold_b est une SORTIE froide
add('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % (bx + bw - 6, by + bh - 50, bx + bw + 40,
                                 by + bh - 50, BLEU))
texte(bx + bw + 48, by + bh - 56, "port_cold_b", 10, BLEU, mono=True,
      gras=True, ancre="start")
texte(bx + bw + 48, by + bh - 40, "sortie froide", 9, GRIS, ancre="start")

# --- a quoi sert la stratification
add('<rect x="40" y="110" width="205" height="140" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(142, 134, "a quoi ça sert", 11, GRIS, gras=True)
texte(54, 160, "l'eau chaude reste", 9, ENCRE, ancre="start")
texte(54, 178, "en haut : on puise", 9, ENCRE, ancre="start")
texte(54, 196, "a 65 degC et non", 9, ENCRE, ancre="start")
texte(54, 214, "a la moyenne", 9, ENCRE, ancre="start")
texte(54, 238, "N eleve = plus d'energie", 8, VERT, ancre="start")

add('<rect x="640" y="110" width="230" height="140" rx="8" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.4"/>' % VERT)
texte(755, 134, "quatre ports", 11, VERT, gras=True)
texte(656, 158, "hot_a   entree", 9, ENCRE, ancre="start", mono=True)
texte(656, 176, "hot_b   sortie", 9, ENCRE, ancre="start", mono=True)
texte(656, 194, "cold_a  entree", 9, ENCRE, ancre="start", mono=True)
texte(656, 212, "cold_b  sortie", 9, ENCRE, ancre="start", mono=True)
texte(755, 238, "advection + conduction", 8, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_ballon_stratifie.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
