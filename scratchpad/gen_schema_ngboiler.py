"""Genere schema_ng_boiler_efficiency.svg : le bilan de pertes (methode indirecte)."""
import io

W, H = 900, 400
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
    'viewBox="0 0 %d %d" role="img" aria-label="Rendement de chaudiere gaz : '
    'la methode indirecte, 100 pour cent moins les pertes">' % (W, H, W, H))
add('<title>Rendement de chaudière gaz : méthode indirecte</title>')
add('<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" '
    'markerWidth="7" markerHeight="7" orient="auto">'
    '<path d="M 0 0 L 10 5 L 0 10 z" fill="#1f2933"/></marker></defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- entree : 100 % d'energie du combustible
add('<rect x="24" y="52" width="150" height="86" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="2"/>' % ORANGE)
texte(99, 76, "combustible", 12, ORANGE, gras=True)
texte(99, 104, "100 %", 17, ENCRE, mono=True, gras=True)
texte(99, 126, "sur PCI", 9, GRIS)

add('<line x1="178" y1="95" x2="214" y2="95" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fa)"/>' % ENCRE)

# --- les pertes, en cascade
texte(450, 40, "les pertes, soustraites une à une", 11, GRIS)
pertes = [("fumées (PCI)", "1 516 kW", 0.079, ROUGE),
          ("radiation", "98 kW", 0.004, ORANGE),
          ("CO", "0 kW", 0.0, GRIS)]

y = 62
for nom, val, frac, coul in pertes:
    add('<rect x="222" y="%d" width="300" height="42" rx="5" fill="#ffffff" '
        'stroke="%s" stroke-width="1.2"/>' % (y, coul))
    texte(240, y + 26, nom, 11, ENCRE, ancre="start")
    texte(500, y + 26, val, 11, coul, ancre="end", mono=True, gras=True)
    y += 50

# --- sortie : le rendement
add('<line x1="530" y1="160" x2="572" y2="160" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fa)"/>' % ENCRE)
add('<rect x="578" y="96" width="298" height="150" rx="8" fill="#f2f8f4" '
    'stroke="%s" stroke-width="2.2"/>' % VERT)
texte(727, 122, "rendement PCI", 13, VERT, gras=True)
texte(727, 158, "92,09 %", 24, VERT, mono=True, gras=True)
texte(727, 186, "PCS : 82,43 %", 11, GRIS, mono=True)
texte(727, 208, "excès d'air 18,0 %", 10, GRIS, mono=True)
texte(727, 230, "pertes fumées 1 516 kW", 10, GRIS, mono=True)

# --- la sensibilite a l'exces d'air
add('<rect x="120" y="286" width="660" height="86" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1"/>' % GRIS)
texte(450, 308, "l'excès d'air coûte du rendement", 11, ENCRE, gras=True)
for i, (o2, eta) in enumerate((("1,5 %", "92,70 %"), ("2,5 %", "92,42 %"),
                               ("3,5 %", "92,09 %"))):
    x = 300 + i * 150
    texte(x, 334, "O2 " + o2, 10, GRIS, mono=True)
    texte(x, 356, eta, 12, VERT, mono=True, gras=True)

add('</svg>')

CHEMIN = r"docs/source/images/schema_ng_boiler_efficiency.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
