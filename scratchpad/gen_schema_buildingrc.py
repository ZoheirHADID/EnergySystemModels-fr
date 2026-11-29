"""Genere schema_buildingrc_rc.svg : le schema electrique equivalent de BuildingRC.

Refait le 2026-11-29 pour suivre EXACTEMENT les equations du modele
(``Building.BuildingRC.BuildingRC``) :

    C_air dT/dt   = Q_inj + Q_appoint + Q_apports
                    + (T_ext - T)/R_env + (T_ext - T)/R_renouv
                    + (T_souff - T)/R_souff + (T_sol - T)/R_sol
                    + (T_p - T)/R_int
    C_paroi dT_p/dt = (T - T_p)/R_int + (T_ext - T_p)/R_ext

Les temperatures imposees (T_ext, T_sol, T_souff) sont des SOURCES DE
TEMPERATURE ; les apports et le chauffage des SOURCES DE FLUX ; les deux
capacites sont reliees a la reference. Le schema precedent reliait R_int ET
R_ext au noeud d'air, laissait R_sol en l'air et ne montrait ni le soufflage
ni l'appoint comme elements du circuit.

Palette de schema_mur_composite.svg (encre #1f2933, chaud #c0392b, froid
#2670a8, gris #7b8794).
"""
import io

W, H = 980, 610
ENCRE = "#1f2933"
CHAUD = "#c0392b"
FROID = "#2670a8"
GRIS = "#7b8794"
VERT = "#2f7d4f"
ORANGE = "#b46a00"
BRUN = "#8a6d3b"

p = []
add = p.append
SANS = 'font-family="Segoe UI, Arial, Helvetica, sans-serif"'
MONO = 'font-family="Consolas, Courier New, monospace"'


def texte(x, y, s, taille=12, couleur=ENCRE, ancre="middle", gras=False,
          mono=False, italique=False):
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" %s font-size="%s"%s%s>'
        '%s</text>' % (x, y, couleur, ancre, MONO if mono else SANS, taille,
                       ' font-weight="600"' if gras else "",
                       ' font-style="italic"' if italique else "", s))


def fil(points, couleur=ENCRE, ep=1.8):
    add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" '
        'stroke-linejoin="round"/>'
        % (" ".join("%s,%s" % pt for pt in points), couleur, ep))


def point(x, y, couleur=ENCRE):
    add('<circle cx="%s" cy="%s" r="4" fill="%s"/>' % (x, y, couleur))


def resistance(x1, x2, y, nom, formule, couleur=ENCRE, largeur=64):
    """Resistance horizontale entre x1 et x2 (symbole CEI : rectangle)."""
    cx = (x1 + x2) / 2.0
    fil([(x1, y), (cx - largeur / 2, y)], couleur)
    fil([(cx + largeur / 2, y), (x2, y)], couleur)
    add('<rect x="%s" y="%s" width="%s" height="18" fill="#ffffff" '
        'stroke="%s" stroke-width="2"/>' % (cx - largeur / 2, y - 9, largeur,
                                            couleur))
    texte(cx, y - 15, nom, 13, couleur, gras=True, mono=True)
    texte(cx, y + 26, formule, 10.5, GRIS, mono=True)


def masse(x, y):
    """Symbole de reference (terre) dont le sommet est en (x, y)."""
    for i, demi in enumerate((12, 8, 4)):
        add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" '
            'stroke-width="1.8"/>' % (x - demi, y + 4 * i, x + demi, y + 4 * i,
                                      ENCRE))


def capacite(x, y_haut, nom, formule, couleur, gauche=False):
    """Condensateur vertical sous un noeud, relie a la reference."""
    fil([(x, y_haut), (x, y_haut + 26)], couleur)
    for dy in (26, 34):
        add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" '
            'stroke-width="2.6"/>' % (x - 16, y_haut + dy, x + 16, y_haut + dy,
                                      couleur))
    fil([(x, y_haut + 34), (x, y_haut + 58)], couleur)
    masse(x, y_haut + 58)
    dx, ancre = (-24, "end") if gauche else (24, "start")
    dy = 22 if gauche else 0      # sous les formules des resistances voisines
    texte(x + dx, y_haut + 28 + dy, nom, 13, couleur, ancre=ancre, gras=True,
          mono=True)
    texte(x + dx, y_haut + 44 + dy, formule, 10.5, GRIS, ancre=ancre,
          mono=True)


def source_temperature(x, y, nom, legende, couleur):
    """Temperature imposee : cercle relie a la reference (fil au-dessus)."""
    add('<circle cx="%s" cy="%s" r="17" fill="#ffffff" stroke="%s" '
        'stroke-width="2"/>' % (x, y, couleur))
    texte(x, y + 5, "T", 14, couleur, gras=True, mono=True)
    fil([(x, y + 17), (x, y + 32)], couleur)
    masse(x, y + 32)
    texte(x, y - 24, nom, 13, couleur, gras=True, mono=True)
    if legende:
        texte(x, y + 62, legende, 10, GRIS)


def source_flux(x, y, nom, legende, couleur):
    """Flux impose vers la gauche (vers le noeud d'air), relie a la reference."""
    add('<circle cx="%s" cy="%s" r="17" fill="#ffffff" stroke="%s" '
        'stroke-width="2"/>' % (x, y, couleur))
    add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2.2" '
        'marker-end="url(#fl_%s)"/>' % (x + 9, y, x - 8, y, couleur,
                                         couleur[1:]))
    fil([(x, y + 17), (x, y + 32)], couleur)
    masse(x, y + 32)
    texte(x + 26, y - 4, nom, 12.5, couleur, ancre="start", gras=True,
          mono=True)
    texte(x + 26, y + 12, legende, 10, GRIS, ancre="start")


# ------------------------------------------------------------------- en-tete
add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" '
    'aria-label="Schema electrique equivalent de BuildingRC">' % (W, H, W, H))
add('<title>Schéma RC de BuildingRC : nœud d\'air C_air, paroi massive '
    'C_paroi entre R_int et R_ext, enveloppe légère, renouvellement, sol, '
    'soufflage de CTA, apports et chauffage</title>')
add('<defs>')
for c in (CHAUD, ORANGE):
    add('<marker id="fl_%s" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="5" markerHeight="5" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (c[1:], c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ----------------------------------------------------- barres de temperature
X_EXT, X_AIR = 110, 600
Y_HAUT, Y_BAS = 70, 330
# T_ext : barre a gauche
add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="5" '
    'stroke-linecap="round"/>' % (X_EXT, Y_HAUT, X_EXT, Y_BAS - 40, FROID))
texte(X_EXT - 14, Y_HAUT + 4, "T_ext", 14, FROID, ancre="end", gras=True,
      mono=True)
fil([(X_EXT, Y_BAS - 40), (X_EXT, Y_BAS + 10)], FROID)
source_temperature(X_EXT, Y_BAS + 27, "", "température extérieure", FROID)

# T : barre du noeud d'air
add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="5" '
    'stroke-linecap="round"/>' % (X_AIR, Y_HAUT - 20, X_AIR, Y_BAS, CHAUD))
texte(X_AIR, Y_HAUT - 32, "T  (nœud d'air)", 14, CHAUD, gras=True, mono=True)
capacite(X_AIR, Y_BAS, "C_air", "ρ_air c_p V", CHAUD)

# ------------------------------------------- branches T_ext <-> T (gauche)
# renouvellement d'air
y = Y_HAUT
point(X_EXT, y, FROID)
resistance(X_EXT, X_AIR, y, "R_renouv", "1 / (ṁ_ext c_p)", VERT, 80)
point(X_AIR, y, CHAUD)
texte((X_EXT + X_AIR) / 2, y + 42, "renouvellement d'air entrant à T_ext "
      "(part non couverte par la CTA)", 10, VERT, italique=True)

# enveloppe legere
y = Y_HAUT + 90
point(X_EXT, y, FROID)
resistance(X_EXT, X_AIR, y, "R_env", "1 / UA  (ou chaîne ThermalNetwork)",
           VERT, 80)
point(X_AIR, y, CHAUD)
texte((X_EXT + X_AIR) / 2, y + 42, "enveloppe légère sans masse : vitrages, "
      "menuiseries, ponts thermiques", 10, VERT, italique=True)

# paroi massive : T_ext -- R_ext -- T_p -- R_int -- T
y = Y_HAUT + 200
X_P = 355
point(X_EXT, y, FROID)
resistance(X_EXT, X_P, y, "R_ext", "1/(h_ext A) + e/(2λA)", BRUN, 70)
resistance(X_P, X_AIR, y, "R_int", "e/(2λA) + 1/(h_int A)", BRUN, 70)
point(X_P, y, BRUN)
point(X_AIR, y, CHAUD)
texte(X_P, y - 34, "T_p", 14, BRUN, gras=True, mono=True)
capacite(X_P, y, "C_paroi", "ρ c_p A e", BRUN, gauche=True)
add('<rect x="%s" y="%s" width="%s" height="%s" rx="8" fill="none" '
    'stroke="%s" stroke-width="1.2" stroke-dasharray="5 4"/>'
    % (X_EXT + 20, y - 46, X_AIR - X_EXT - 40, 150, BRUN))
texte(X_EXT + 30, y + 96, "ParoiMassive — facultative (2R1C du mur)", 10.5,
      BRUN, ancre="start", gras=True)

# --------------------------------------------- branches a droite du noeud T
X_SRC = 860
# soufflage de CTA
y = Y_HAUT
point(X_AIR, y, CHAUD)
resistance(X_AIR, X_SRC - 17, y, "R_souff", "1 / (ṁ_souff c_p)", ORANGE, 80)
add('<circle cx="%s" cy="%s" r="17" fill="#ffffff" stroke="%s" '
    'stroke-width="2"/>' % (X_SRC, y, ORANGE))
texte(X_SRC, y + 5, "T", 14, ORANGE, gras=True, mono=True)
fil([(X_SRC, y + 17), (X_SRC, y + 30)], ORANGE)
masse(X_SRC, y + 30)
texte(X_SRC, y - 24, "T_souff", 13, ORANGE, gras=True, mono=True)
texte(X_SRC + 24, y + 4, "CTA", 10, GRIS, ancre="start")

# sol
y = Y_HAUT + 85
point(X_AIR, y, CHAUD)
resistance(X_AIR, X_SRC - 17, y, "R_sol", "1 / (h_sol A_sol)", FROID, 80)
add('<circle cx="%s" cy="%s" r="17" fill="#ffffff" stroke="%s" '
    'stroke-width="2"/>' % (X_SRC, y, FROID))
texte(X_SRC, y + 5, "T", 14, FROID, gras=True, mono=True)
fil([(X_SRC, y + 17), (X_SRC, y + 30)], FROID)
masse(X_SRC, y + 30)
texte(X_SRC, y - 24, "T_sol", 13, FROID, gras=True, mono=True)
texte(X_SRC + 24, y + 4, "Sol", 10, GRIS, ancre="start")

# sources de flux : apports internes, chauffage
y = Y_HAUT + 160
point(X_AIR, y, CHAUD)
fil([(X_AIR, y), (X_AIR + 100, y)], CHAUD)
source_flux(X_AIR + 117, y, "Q_apports", "occupants, éclairage", CHAUD)
y2 = Y_HAUT + 235
fil([(X_AIR, y2), (X_AIR + 100, y2)], CHAUD)
point(X_AIR, y2, CHAUD)
source_flux(X_AIR + 117, y2, "Q_chauffage",
            "appoint reçu par signal + Q_inj", CHAUD)

# ------------------------------------------------------------------ legende
Y_L = 460
add('<rect x="30" y="%s" width="920" height="136" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1"/>' % (Y_L, GRIS))
lignes = [
    ("C_air dT/dt = Q_chauffage + Q_apports + (T_ext−T)/R_env + (T_ext−T)/R_renouv"
     " + (T_souff−T)/R_souff + (T_sol−T)/R_sol + (T_p−T)/R_int", ENCRE),
    ("C_paroi dT_p/dt = (T−T_p)/R_int + (T_ext−T_p)/R_ext", BRUN),
]
for i, (s, c) in enumerate(lignes):
    texte(48, Y_L + 26 + 20 * i, s, 11.5, c, ancre="start", mono=True)
texte(48, Y_L + 80, "Toujours présent : le nœud d'air (C_air). Facultatifs : "
      "paroi massive, sol, enveloppe légère, renouvellement, CTA, apports, "
      "chauffage.", 11, ENCRE, ancre="start")
texte(48, Y_L + 100, "ṁ_ext = ρ(T_ext) (V̇_renouv − min(V̇_souff, V̇_renouv))"
      " / 3600 : l'air neuf de la CTA remplace le renouvellement, sans "
      "double compte.", 10.5, GRIS, ancre="start", mono=True)
texte(48, Y_L + 120, "Régime établi : C_air et C_paroi n'accumulent plus — "
      "la paroi se réduit à R_int + R_ext entre T et T_ext.", 10.5, GRIS,
      ancre="start")

add('</svg>')

CHEMIN = r"docs/source/images/schema_buildingrc_rc.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")
