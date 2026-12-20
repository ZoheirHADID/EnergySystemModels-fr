"""Genere schema_ng_heating_value.svg : de la composition au PCS et au PCI."""
import io

W, H = 900, 380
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
    'viewBox="0 0 %d %d" role="img" aria-label="NG_Heating_Value : la '
    'composition donne PCS, PCI, masse molaire et Wobbe">' % (W, H, W, H))
add('<title>NG_Heating_Value : de la composition aux pouvoirs calorifiques</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- entree : la composition
add('<rect x="22" y="46" width="240" height="180" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.6"/>' % GRIS)
texte(142, 68, "composition molaire", 11, GRIS, gras=True)
for i, (nom, frac) in enumerate((("CH4", "0,9489"), ("C2H6", "0,01235"),
                                 ("C3H8", "0,00935"), ("C4H10", "0,00614"),
                                 ("N2 + CO2", "0,02108"))):
    y = 92 + i * 25
    texte(40, y, nom, 11, BLEU, ancre="start", mono=True)
    texte(238, y, frac, 11, ENCRE, ancre="end", mono=True)

add('<line x1="266" y1="136" x2="316" y2="136" stroke="%s" stroke-width="2.6" '
    'marker-end="url(#fb)"/>' % BLEU)
texte(291, 124, "ISO 6976", 9, GRIS)

# --- les deux pouvoirs calorifiques
add('<rect x="322" y="46" width="278" height="88" rx="8" fill="#f2f8f4" '
    'stroke="%s" stroke-width="2"/>' % VERT)
texte(461, 70, "PCS  (HHV)", 12, VERT, gras=True)
texte(461, 100, "886,06 kJ/mol", 16, VERT, mono=True, gras=True)
texte(461, 122, "vapeur d'eau CONDENSEE", 9, GRIS)

add('<rect x="322" y="156" width="278" height="88" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % BLEU)
texte(461, 180, "PCI  (LHV)", 12, BLEU, gras=True)
texte(461, 210, "798,42 kJ/mol", 16, BLEU, mono=True, gras=True)
texte(461, 232, "vapeur d'eau a l'etat de vapeur", 9, GRIS)

# --- l'ecart, place sous les deux boitiers
add('<line x1="608" y1="96" x2="608" y2="200" stroke="%s" stroke-width="1.6" '
    'marker-end="url(#fa)"/>' % ROUGE)
texte(461, 268, "ecart PCS - PCI : 87,6 kJ/mol (vapeur d'eau non condensee)",
      10, ROUGE, gras=True)

# --- les autres sorties
add('<rect x="740" y="46" width="140" height="198" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(810, 68, "aussi publies", 9, GRIS, gras=True)
for i, (nom, val) in enumerate((("M", "17,32 g/mol"), ("Cp", "2,17 kJ/kgK"),
                                ("Z", "0,9979"))):
    texte(750, 96 + i * 28, nom, 10, ENCRE, ancre="start", mono=True)
    texte(872, 96 + i * 28, val.split()[0], 10, ENCRE, ancre="end", mono=True)
texte(750, 186, "densite", 10, ENCRE, ancre="start", mono=True)
texte(750, 206, "et Wobbe", 9, GRIS, ancre="start")
texte(750, 226, "aussi", 9, GRIS, ancre="start")

# --- bande de lecture
add('<rect x="140" y="288" width="620" height="56" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % ROUGE)
texte(450, 310, "un rendement sans son pouvoir calorifique ne veut rien dire",
      10, ROUGE, gras=True)
texte(450, 330, "10 points d'ecart entre PCS et PCI sur ce gaz", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_ng_heating_value.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
