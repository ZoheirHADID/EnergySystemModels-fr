"""Genere schema_raccords.svg : les trois raccords, sans perte de charge."""
import io

W, H = 960, 330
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
    'viewBox="0 0 %d %d" role="img" aria-label="Trois raccords : Mixer deux '
    'entrees une sortie, Splitter une entree deux sorties, Separator_Simple '
    'separation liquide vapeur">' % (W, H, W, H))
add('<title>Les trois raccords de ThermodynamicCycles.Fittings</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ================= Mixer
texte(160, 30, "Mixer", 13, BLEU, gras=True, mono=True)
texte(160, 50, "2 entrees, 1 sortie", 9, GRIS)
add('<line x1="52" y1="96" x2="118" y2="118" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fb)"/>' % BLEU)
add('<line x1="52" y1="148" x2="118" y2="126" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fb)"/>' % BLEU)
texte(44, 92, "F_a", 9, BLEU, ancre="end", mono=True)
texte(44, 156, "F_b", 9, BLEU, ancre="end", mono=True)
add('<rect x="120" y="106" width="76" height="34" rx="6" fill="#e8f1f8" '
    'stroke="%s" stroke-width="1.8"/>' % BLEU)
texte(158, 128, "F_a + F_b", 9, BLEU, gras=True)
add('<line x1="196" y1="123" x2="262" y2="123" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fb)"/>' % BLEU)
texte(268, 127, "F_c", 10, BLEU, ancre="start", mono=True)

# ================= Splitter
texte(480, 30, "Splitter", 13, VERT, gras=True, mono=True)
texte(480, 50, "1 entree, 2 sorties", 9, GRIS)
add('<line x1="372" y1="123" x2="438" y2="123" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fv)"/>' % VERT)
texte(366, 119, "F_a", 9, VERT, ancre="end", mono=True)
add('<rect x="440" y="106" width="76" height="34" rx="6" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.8"/>' % VERT)
texte(478, 128, "ratio r", 9, VERT, gras=True)
add('<line x1="516" y1="116" x2="582" y2="96" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fv)"/>' % VERT)
add('<line x1="516" y1="130" x2="582" y2="150" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fv)"/>' % VERT)
texte(590, 86, "r . F", 9, VERT, ancre="start", mono=True)
texte(590, 158, "(1-r) . F", 9, VERT, ancre="start", mono=True)

# ================= Separator_Simple
texte(800, 30, "Separator_Simple", 13, ORANGE, gras=True, mono=True)
texte(800, 50, "separation statique", 9, GRIS)
add('<line x1="692" y1="123" x2="758" y2="123" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fo)"/>' % ORANGE)
texte(686, 119, "titre x", 9, ORANGE, ancre="end", mono=True)
add('<rect x="760" y="106" width="76" height="34" rx="6" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.8"/>' % ORANGE)
texte(798, 128, "separe", 9, ORANGE, gras=True)
add('<line x1="836" y1="116" x2="902" y2="96" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fo)"/>' % ORANGE)
add('<line x1="836" y1="130" x2="902" y2="150" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fo)"/>' % ORANGE)
texte(910, 82, "vapeur", 9, ORANGE, ancre="start")
texte(910, 156, "liquide", 9, ORANGE, ancre="start")

# ================= la regle commune
add('<rect x="110" y="196" width="740" height="44" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.6"/>' % ROUGE)
texte(480, 216, "p_a = p_b = p_c — aucune perte de charge", 12, ROUGE,
      gras=True)
texte(480, 232, "ni coefficient xi, ni loi delta P : que du bilan de masse "
      "et d'energie", 9, GRIS)

add('<rect x="110" y="256" width="740" height="44" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(480, 276, "a ne pas confondre avec les singularites hydrauliques", 10,
      ENCRE, gras=True)
texte(480, 292, "coudes, tes, retrecissements : ceux-la ont un xi et une perte "
      "de charge", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_raccords.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
