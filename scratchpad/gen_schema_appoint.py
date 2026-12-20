"""Genere schema_appoint_spot.svg."""
from gen_commun import (ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE, entete, texte,
                        ecrire)

W, H = 960, 340
p = []
add = p.append
entete(p, "Appoint electrique : arbitrer heure par heure entre gaz et "
          "electricite", W, H)

add('<rect x="40" y="46" width="330" height="86" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.8"/>' % ORANGE)
texte(add, 205, 70, "cout marginal du GAZ", 11, ORANGE, gras=True)
texte(add, 205, 92, "(molecule + ATRD var. + accise)", 9, GRIS)
texte(add, 205, 116, "/ rendement PCS", 10, ORANGE, mono=True, gras=True)

add('<rect x="590" y="46" width="330" height="86" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="1.8"/>' % BLEU)
texte(add, 755, 70, "cout marginal ELEC", 11, BLEU, gras=True)
texte(add, 755, 92, "(spot France + TURPE var. + accise)", 9, GRIS)
texte(add, 755, 116, "heure par heure", 10, BLEU, mono=True, gras=True)

add('<circle cx="480" cy="89" r="30" fill="#ffffff" stroke="%s" '
    'stroke-width="2"/>' % ENCRE)
texte(add, 480, 86, "min", 12, ENCRE, gras=True)
texte(add, 480, 102, "des deux", 8, GRIS)
add('<line x1="372" y1="89" x2="448" y2="89" stroke="%s" stroke-width="2" '
    'marker-end="url(#mo)"/>' % ORANGE)
add('<line x1="588" y1="89" x2="512" y2="89" stroke="%s" stroke-width="2" '
    'marker-end="url(#mb)"/>' % BLEU)

QUESTS = [("a quelles heures ?", "prix spot d'equilibre", BLEU),
          ("combien ca rapporte ?", "reserves RTE comprises", VERT),
          ("quelle puissance ?", "la part fixe se paie", ROUGE)]
for i, (q, prec, coul) in enumerate(QUESTS):
    x = 40 + i * 300
    add('<rect x="%d" y="164" width="280" height="76" rx="8" fill="#ffffff" '
        'stroke="%s" stroke-width="1.6"/>' % (x, coul))
    texte(add, x + 140, 188, q, 10, coul, gras=True)
    texte(add, x + 140, 208, prec, 9, GRIS)
    if i == 2:
        texte(add, x + 140, 228, "ne pas surdimensionner", 8, ROUGE, gras=True)

add('<rect x="40" y="264" width="880" height="52" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.6"/>' % ROUGE)
texte(add, 480, 286, "France uniquement : TURPE, accise francaise, spot France, "
      "reserves RTE", 11, ROUGE, gras=True)
texte(add, 480, 304, "tout autre country est refuse par la classe", 9, GRIS)
add('</svg>')
ecrire(p, "docs/source/images/schema_appoint_spot.svg")
