"""Genere schema_buildingrc_rc.svg : le schema RC de BuildingRC.

Meme palette et meme style que schema_mur_composite.svg (encre #1f2933, chaud
#c0392b, froid #2670a8, gris #7b8794). Les valeurs affichees renvoient a
l'Exemple 2 de docs/source/003-batiment/buildingrc.rst.
"""
import io

H = 620
W = 940
ENCRE = "#1f2933"
CHAUD = "#c0392b"
FROID = "#2670a8"
GRIS = "#7b8794"
VERT = "#2f7d4f"
ORANGE = "#b46a00"

p = []
add = p.append

add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="Schema RC de BuildingRC">'
    % (W, H, W, H))
add('<title>Schéma RC de BuildingRC : nœud d\'air, paroi massive, enveloppe '
    'légère, renouvellement d\'air et sol</title>')

add('<defs>')
for nom, couleur in (("f_chaud", CHAUD), ("f_froid", FROID),
                     ("f_vert", VERT), ("f_enc", ENCRE), ("f_or", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, couleur))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

TITRE = 'font-family="Segoe UI, Arial, Helvetica, sans-serif"'
MONO = 'font-family="Consolas, Courier New, monospace"'


def texte(x, y, s, taille=13, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" %s font-size="%s"%s>'
        '%s</text>' % (x, y, couleur, ancre, MONO if mono else TITRE, taille,
                       ' font-weight="600"' if gras else "", s))


def fleche(x1, y1, x2, y2, couleur, marqueur, epaisseur=2.0):
    add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s" '
        'marker-end="url(#%s)"/>'
        % (x1, y1, x2, y2, couleur, epaisseur, marqueur))


def resistance(cx, cy, nom, label, couleur=ENCRE, demi=36):
    add('<rect x="%s" y="%s" width="%s" height="22" rx="2" fill="#ffffff" '
        'stroke="%s" stroke-width="1.8"/>'
        % (cx - demi, cy - 11, demi * 2, couleur))
    texte(cx, cy + 5, nom, 12, couleur, mono=True, gras=True)
    texte(cx, cy + 30, label, 10, GRIS, mono=True)



# --------------------------------------------------------------- cadre de zone
add('<rect x="60" y="60" width="820" height="300" rx="10" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2" stroke-dasharray="6 4"/>' % GRIS)
texte(76, 84, "zone — air parfaitement mélangé", 12, GRIS, ancre="start",
      gras=True)

# ------------------------------------------------------- noeud d'air (C_air)
add('<circle cx="470" cy="200" r="54" fill="#e8f1f8" stroke="%s" '
    'stroke-width="2.4"/>' % FROID)
texte(470, 196, "C_air", 19, FROID, mono=True, gras=True)
texte(470, 218, "T", 17, FROID, mono=True, gras=True)
texte(470, 276, "nœud d'air", 12, FROID, gras=True)

# ---------------------------------------------------- paroi massive (gauche)
add('<rect x="110" y="150" width="120" height="130" rx="6" fill="#e6e0d4" '
    'stroke="%s" stroke-width="2"/>' % ENCRE)
texte(170, 140, "ParoiMassive", 12, ENCRE, gras=True)
texte(170, 178, "C_paroi", 13, ENCRE, mono=True, gras=True)
texte(170, 198, "T_p", 13, ENCRE, mono=True)
texte(170, 226, "ρ c_p A e", 11, GRIS, mono=True)
texte(170, 266, "facultatif", 10, ORANGE)

resistance(310, 172, "R_int", "e/2λA + 1/h_int A")
fleche(374, 172, 422, 186, ENCRE, "f_enc")
fleche(422, 214, 374, 250, ENCRE, "f_enc")
resistance(310, 262, "R_ext", "1/h_ext A + e/2λA")
add('<line x1="230" y1="262" x2="274" y2="262" stroke="%s" stroke-width="1.6"/>'
    % ENCRE)
fleche(274, 262, 238, 262, ENCRE, "f_enc")

add('<line x1="110" y1="240" x2="84" y2="240" stroke="%s" stroke-width="1.4" '
    'stroke-dasharray="3 3"/>' % GRIS)


# ------------------------------------------- enveloppe legere (haut droite)
resistance(700, 132, "R_env", "1 / UA", VERT)
fleche(640, 162, 690, 145, VERT, "f_vert")
add('<line x1="700" y1="110" x2="700" y2="76" stroke="%s" stroke-width="1.6" '
    'marker-end="url(#f_vert)"/>' % VERT)
texte(700, 68, "T_ext", 12, VERT, mono=True, gras=True)
texte(748, 128, "enveloppe légère", 11, VERT, ancre="start")
texte(748, 146, "(sans masse)", 10, GRIS, ancre="start")

# --------------------------------------------- renouvellement d'air (droite)
add('<line x1="526" y1="222" x2="600" y2="222" stroke="%s" stroke-width="2"/>'
    % CHAUD)
fleche(600, 222, 742, 222, CHAUD, "f_chaud", 2.4)
texte(672, 212, "Q_renouv", 12, CHAUD, mono=True, gras=True)
texte(672, 240, "ṁ cp (T − T_ext)", 10, GRIS, mono=True)

# ----------------------------------------------- apports internes (dessus)
fleche(470, 118, 470, 142, CHAUD, "f_chaud", 2.4)
texte(560, 116, "Q_apports + Q_inj", 12, CHAUD, ancre="middle", gras=True)

# ------------------------------------------------- soufflage de CTA (dessous)
fleche(470, 322, 470, 262, ORANGE, "f_or", 2.4)
texte(470, 340, "Q_souff (CTA)", 12, ORANGE, gras=True)
texte(470, 356, "facultatif", 10, GRIS)

# -------------------------------------------------------------------- sol (bas)
resistance(470, 424, "R_sol", "1 / h_sol A", FROID)
fleche(470, 444, 470, 462, FROID, "f_froid")
texte(470, 486, "sol  T_sol (imposée)", 12, FROID, mono=True, gras=True)
texte(470, 504, "facultatif", 10, ORANGE)

# --------------------------------------------------------------------- legende
add('<rect x="60" y="540" width="820" height="58" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1"/>' % GRIS)
texte(78, 562, "Un seul nœud d'air, toujours présent ; paroi massive et sol "
      "facultatifs.", 12, ENCRE, ancre="start")
texte(78, 582, "Sans paroi ni sol, le même moteur redonne VolumeBatiment "
      "(résultats au bit près).", 11, GRIS, ancre="start")

texte(84, 232, "T_ext", 11, FROID, mono=True, ancre="end", gras=True)



add('</svg>')

CHEMIN = r"docs/source/images/schema_buildingrc_rc.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")
