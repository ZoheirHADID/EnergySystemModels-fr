"""Genere schema_fanpower.svg : de la perte de charge a l'electricite."""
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
    'viewBox="0 0 %d %d" role="img" aria-label="FanPower : du reseau au '
    'compteur, par les trois rendements">' % (W, H, W, H))
add('<title>FanPower : du réseau au compteur, par les trois rendements</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- entree : le reseau
add('<rect x="24" y="60" width="210" height="120" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % BLEU)
texte(129, 84, "le reseau", 13, BLEU, gras=True)
texte(129, 110, "Qv  20 000 m3/h", 11, ENCRE, mono=True)
texte(129, 132, "dP  850 Pa", 11, ENCRE, mono=True)
texte(129, 158, "pression TOTALE", 10, ROUGE, gras=True)

# --- la chaine des trois rendements
texte(455, 44, "trois rendements, trois pertes", 11, GRIS)
for i, (nom, lib, val) in enumerate((
        ("eta ventilateur", "0,60", 0.60),
        ("eta transmission", "1,00", 1.00),
        ("eta moteur", "1,00", 1.00))):
    x = 262 + i * 130
    add('<rect x="%d" y="62" width="112" height="76" rx="6" fill="#ffffff" '
        'stroke="%s" stroke-width="1.4"/>' % (x, GRIS))
    texte(x + 56, 84, nom.split()[1], 10, GRIS)
    texte(x + 56, 110, val, 15, VERT, mono=True, gras=True)
    if i:
        add('<line x1="%d" y1="100" x2="%d" y2="100" stroke="%s" '
            'stroke-width="2.2" marker-end="url(#fv)"/>'
            % (x - 20, x - 4, VERT))
    add('<line x1="%d" y1="140" x2="%d" y2="250" stroke="%s" stroke-width="1.6" '
        'stroke-dasharray="3 3"/>' % (x + 56, x + 56, GRIS))

# --- sortie : la puissance
add('<line x1="640" y1="120" x2="694" y2="120" stroke="%s" stroke-width="2.8" '
    'marker-end="url(#fo)"/>' % ORANGE)
add('<rect x="700" y="52" width="176" height="136" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="2"/>' % ORANGE)
texte(788, 76, "au compteur", 12, ORANGE, gras=True)
texte(788, 104, "P = 7,87 kW", 13, ENCRE, mono=True, gras=True)
texte(788, 132, "SFP = 1 417", 11, ENCRE, mono=True)
texte(788, 150, "W/(m3/s)", 9, GRIS, mono=True)
texte(788, 174, "68 944 kWh/an", 10, GRIS, mono=True)

# --- la bande de lecture
add('<rect x="150" y="292" width="600" height="52" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % ROUGE)
texte(450, 314, "dP du reseau COMPLET, pas celui du seul composant etudie",
      10, ROUGE, gras=True)
texte(450, 334, "l'erreur vaut dP_total / dP_filtre  (8x dans l'exemple)",
      9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_fanpower.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)
