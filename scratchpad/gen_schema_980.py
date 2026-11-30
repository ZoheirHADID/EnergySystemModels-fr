"""Genere schema_noeud_series.svg : comment le noeud 980 avance dans le temps."""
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
    'viewBox="0 0 %d %d" role="img" aria-label="Noeud Series chronologiques : '
    'un pas par evaluation, publie par signaux">' % (W, H, W, H))
add('<title>Nœud Séries chronologiques : un pas par évaluation, publié par '
    'signaux</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ---- colonne de gauche : le fichier et la table
add('<rect x="28" y="26" width="230" height="120" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(143, 48, "fichier xlsx / csv", 11, GRIS, gras=True)
texte(143, 72, "TimeSeriesTable", 12, BLEU, mono=True, gras=True)
texte(143, 96, "colonnes qualifiees", 11, ENCRE)
texte(143, 116, "trous -> fill", 11, ENCRE)
texte(143, 136, "pas -> freq", 11, ENCRE)

# ---- fleche vers le noeud
add('<line x1="262" y1="86" x2="308" y2="86" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % BLEU)

# ---- boite du noeud
add('<rect x="312" y="26" width="250" height="150" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2.2"/>' % BLEU)
texte(437, 50, "Noeud 980", 14, BLEU, gras=True)
texte(437, 74, "a chaque evaluation :", 11, ENCRE)
texte(437, 98, "lit le pas courant", 11, ENCRE)
texte(437, 118, "dans la table", 11, ENCRE)
texte(437, 144, "avance d'un cran", 11, VERT, gras=True)
texte(437, 164, "publie ses signaux", 11, ORANGE, gras=True)

# ---- les signaux publies
add('<line x1="567" y1="86" x2="612" y2="86" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fo)"/>' % ORANGE)
texte(588, 76, "signaux", 10, ORANGE, mono=True, ancre="start")

add('<rect x="616" y="22" width="256" height="160" rx="8" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.6"/>' % ORANGE)
texte(744, 44, "ce que le noeud publie", 11, ORANGE, gras=True)
for i, (nom, lib) in enumerate((
        ("t_s", "Instant (s)"),
        ("dt_s", "Pas de temps (s)"),
        ("index", "Indice du pas"),
        ("n_steps", "Nombre de pas"))):
    y = 70 + i * 26
    texte(628, y, nom, 10, ORANGE, ancre="start", mono=True, gras=True)
    texte(706, y, lib, 9, ENCRE, ancre="start")

# ---- la frise du temps
texte(450, 214, "la scene avance, le noeud suit", 11, GRIS)
add('<line x1="90" y1="250" x2="812" y2="250" stroke="%s" stroke-width="2"/>'
    % GRIS)
for i in range(8):
    x = 110 + i * 100
    add('<line x1="%s" y1="242" x2="%s" y2="258" stroke="%s" stroke-width="1.6"/>'
        % (x, x, GRIS))
    texte(x, 276, "pas %d" % i, 9, GRIS, mono=True)
# le pas courant, mis en avant
add('<circle cx="510" cy="250" r="7" fill="%s"/>' % VERT)
texte(510, 230, "courant", 10, VERT, gras=True)
add('<rect x="410" y="300" width="200" height="46" rx="6" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.2"/>' % VERT)
texte(510, 320, "t_s = index x dt_s", 11, VERT, mono=True, gras=True)
texte(510, 338, "publie pas apres pas", 9, GRIS)

# ---- contexte reel : ce qui lie le pas a la scene
add('<rect x="646" y="292" width="228" height="58" rx="6" fill="#ffffff" '
    'stroke="%s" stroke-width="1.2"/>' % ROUGE)
texte(760, 314, "dt_s et n_steps", 10, ROUGE, mono=True, gras=True)
texte(760, 334, "situent le pas dans la serie", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_noeud_series.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")
