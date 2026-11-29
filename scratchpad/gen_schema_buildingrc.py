"""Genere schema_buildingrc_rc.svg : BuildingRC en deux vues.

(a) VUE PHYSIQUE -- la zone telle que la represente le noeud 995 « Volume de
    batiment » : paroi massive, enveloppe legere (vitrage), sol, air interieur,
    et les PORTS FLUIDES (entree 0 = air neuf souffle par la CTA, sortie 0 =
    air extrait a la temperature de zone), les infiltrations, les signaux.
(b) RESEAU R-C -- le schema electrique equivalent, exactement les equations
    de ``Building.BuildingRC.BuildingRC`` :

    C_air dT/dt   = Q_chauffage + Q_apports
                    + (T_ext - T)/R_env + (T_ext - T)/R_renouv
                    + (T_sol - T)/R_sol + (T_p - T)/R_int
                    + m_souff c_p (T_souff - T)          <- ports fluides
    C_paroi dT_p/dt = (T - T_p)/R_int + (T_ext - T_p)/R_ext

Rendu de controle : Chrome headless (voir la fin du fichier).
"""
import io

W, H = 1000, 950
ENCRE = "#1f2933"
CHAUD = "#c0392b"
FROID = "#2670a8"
GRIS = "#7b8794"
VERT = "#2f7d4f"
BRUN = "#8a6d3b"
AIR = "#1f8fbf"        # ports fluides d'air
SIGNAL = "#6b4fa0"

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


def ligne(x1, y1, x2, y2, couleur=ENCRE, ep=1.8, tirets=None, fleche=None):
    add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s%s/>'
        % (x1, y1, x2, y2, couleur, ep,
           ' stroke-dasharray="%s"' % tirets if tirets else "",
           ' marker-end="url(#m_%s)"' % fleche if fleche else ""))


def fil(points, couleur=ENCRE, ep=1.8):
    add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" '
        'stroke-linejoin="round"/>'
        % (" ".join("%s,%s" % pt for pt in points), couleur, ep))


def noeud(x, y, couleur):
    add('<circle cx="%s" cy="%s" r="5.5" fill="%s" stroke="#ffffff" '
        'stroke-width="1.5"/>' % (x, y, couleur))


def resistance(x1, x2, y, nom, formule, couleur, largeur=70):
    cx = (x1 + x2) / 2.0
    fil([(x1, y), (cx - largeur / 2, y)], couleur)
    fil([(cx + largeur / 2, y), (x2, y)], couleur)
    add('<rect x="%s" y="%s" width="%s" height="18" fill="#ffffff" '
        'stroke="%s" stroke-width="2"/>' % (cx - largeur / 2, y - 9, largeur,
                                            couleur))
    texte(cx, y - 15, nom, 13, couleur, gras=True, mono=True)
    texte(cx, y + 25, formule, 10.5, GRIS, mono=True)


def masse(x, y):
    for i, demi in enumerate((12, 8, 4)):
        ligne(x - demi, y + 4 * i, x + demi, y + 4 * i, ENCRE, 1.8)


def capacite(x, y, nom, formule, couleur, cote="droite"):
    """Condensateur sous le noeud (x, y), relie a la reference."""
    fil([(x, y), (x, y + 30)], couleur)
    ligne(x - 16, y + 30, x + 16, y + 30, couleur, 2.8)
    ligne(x - 16, y + 38, x + 16, y + 38, couleur, 2.8)
    fil([(x, y + 38), (x, y + 60)], couleur)
    masse(x, y + 60)
    dx, ancre = (22, "start") if cote == "droite" else (-22, "end")
    texte(x + dx, y + 34, nom, 13, couleur, ancre=ancre, gras=True, mono=True)
    texte(x + dx, y + 50, formule, 10.5, GRIS, ancre=ancre, mono=True)


def source_t(x, y, nom, couleur, legende=None):
    """Temperature imposee : cercle « T », relie a la reference."""
    add('<circle cx="%s" cy="%s" r="16" fill="#ffffff" stroke="%s" '
        'stroke-width="2"/>' % (x, y, couleur))
    texte(x, y + 5, "T", 13, couleur, gras=True, mono=True)
    fil([(x, y + 16), (x, y + 30)], couleur)
    masse(x, y + 30)
    if nom:
        texte(x, y - 22, nom, 13, couleur, gras=True, mono=True)
    if legende:
        texte(x, y + 58, legende, 10, GRIS)


def source_q(x, y, nom, legende, couleur):
    """Flux impose dirige vers la gauche (vers le noeud d'air)."""
    add('<circle cx="%s" cy="%s" r="16" fill="#ffffff" stroke="%s" '
        'stroke-width="2"/>' % (x, y, couleur))
    ligne(x + 8, y, x - 7, y, couleur, 2.2, fleche="chaud")
    fil([(x, y + 16), (x, y + 30)], couleur)
    masse(x, y + 30)
    texte(x + 24, y - 3, nom, 12.5, couleur, ancre="start", gras=True, mono=True)
    texte(x + 24, y + 13, legende, 10, GRIS, ancre="start")


def port_fluide(x, y, sens, couleur=AIR):
    """Port fluide : carre plein, triangle dans le sens du flux."""
    add('<rect x="%s" y="%s" width="16" height="16" rx="2" fill="%s"/>'
        % (x - 8, y - 8, couleur))
    if sens == "droite":
        add('<path d="M %s %s L %s %s L %s %s z" fill="#ffffff"/>'
            % (x - 3, y - 5, x + 5, y, x - 3, y + 5))
    else:
        add('<path d="M %s %s L %s %s L %s %s z" fill="#ffffff"/>'
            % (x + 3, y - 5, x - 5, y, x + 3, y + 5))


# =========================================================================== #
add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="BuildingRC : vue physique et '
    'reseau R-C">' % (W, H, W, H))
add('<title>BuildingRC : (a) la zone et ses ports fluides d\'air neuf et '
    'd\'air extrait ; (b) le réseau R-C équivalent</title>')
add('<defs>')
for nom, c in (("chaud", CHAUD), ("air", AIR), ("signal", SIGNAL),
               ("vert", VERT)):
    add('<marker id="m_%s" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('<pattern id="hachure" width="8" height="8" patternUnits="userSpaceOnUse" '
    'patternTransform="rotate(45)"><rect width="8" height="8" fill="#e6dccb"/>'
    '<line x1="0" y1="0" x2="0" y2="8" stroke="#b9a07a" stroke-width="2"/>'
    '</pattern>')
add('<pattern id="terre" width="10" height="10" patternUnits="userSpaceOnUse" '
    'patternTransform="rotate(-45)"><rect width="10" height="10" fill="#efe6d8"/>'
    '<line x1="0" y1="0" x2="0" y2="10" stroke="#c9b48f" stroke-width="1.5"/>'
    '</pattern>')
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# =========================================================================== #
# (a) VUE PHYSIQUE
# =========================================================================== #
texte(30, 30, "(a) La zone et ses échanges — nœud 995 « Volume de bâtiment »",
      15, ENCRE, ancre="start", gras=True)
texte(30, 62, "Extérieur  T_ext", 13, FROID, ancre="start", gras=True, mono=True)

BX1, BX2, BY1, BY2 = 180, 600, 100, 360
# paroi massive (gauche)
add('<rect x="%s" y="%s" width="36" height="%s" fill="url(#hachure)" '
    'stroke="%s" stroke-width="1.5"/>' % (BX1, BY1, BY2 - BY1, BRUN))
texte(BX1 + 18, BY1 - 10, "paroi massive", 10.5, BRUN, gras=True)
texte(BX1 + 18, BY1 - 24, "T_p, C_paroi", 10.5, BRUN, mono=True)
# toiture et facade droite legeres, vitrage
add('<rect x="%s" y="%s" width="%s" height="12" fill="#dfe9e2" stroke="%s" '
    'stroke-width="1.5"/>' % (BX1 + 36, BY1, BX2 - BX1 - 36, VERT))
add('<rect x="%s" y="%s" width="12" height="%s" fill="#dfe9e2" stroke="%s" '
    'stroke-width="1.5"/>' % (BX2 - 12, BY1, BY2 - BY1, VERT))
add('<rect x="%s" y="%s" width="12" height="56" fill="#cfe6f5" stroke="%s" '
    'stroke-width="1.5"/>' % (BX2 - 12, BY1 + 30, FROID))
texte((BX1 + BX2) / 2 + 20, BY1 - 10, "enveloppe légère (UA) : toiture, "
      "vitrages, menuiseries", 10.5, VERT, gras=True)
# dalle et sol
add('<rect x="%s" y="%s" width="%s" height="12" fill="#cfcfcf" stroke="%s" '
    'stroke-width="1.5"/>' % (BX1, BY2, BX2 - BX1, ENCRE))
add('<rect x="%s" y="%s" width="%s" height="26" fill="url(#terre)"/>'
    % (BX1 - 30, BY2 + 12, BX2 - BX1 + 60))
texte(BX1 - 36, BY2 + 30, "sol  T_sol", 12, FROID, ancre="end", gras=True,
      mono=True)
# air interieur
add('<rect x="%s" y="%s" width="%s" height="%s" fill="#fdf1ef"/>'
    % (BX1 + 36, BY1 + 12, BX2 - BX1 - 48, BY2 - BY1 - 12))
texte(400, 165, "air intérieur parfaitement mélangé", 13, CHAUD, gras=True)
texte(400, 186, "T,  C_air = ρ c_p V", 13, CHAUD, mono=True)

# emetteur + apports
add('<rect x="250" y="300" width="56" height="34" rx="3" fill="#ffffff" '
    'stroke="%s" stroke-width="1.8"/>' % CHAUD)
for i in range(5):
    ligne(258 + 10 * i, 304, 258 + 10 * i, 330, CHAUD, 1.6)
ligne(278, 296, 278, 262, CHAUD, 2, fleche="chaud")
texte(316, 278, "Q_chauffage", 11, CHAUD, ancre="start", gras=True, mono=True)
texte(316, 292, "terminal : nœud de chauffage", 9.5, GRIS, ancre="start")
ligne(470, 334, 470, 296, CHAUD, 2, fleche="chaud")
texte(482, 318, "Q_apports", 11, CHAUD, ancre="start", gras=True, mono=True)
texte(482, 332, "occupants, éclairage", 9.5, GRIS, ancre="start")

# infiltrations a travers la paroi gauche
for dy in (0, 18):
    add('<path d="M %s %s q 12 -8 24 0 t 24 0 t 24 0" fill="none" stroke="%s" '
        'stroke-width="2" marker-end="url(#m_vert)"/>'
        % (BX1 - 46, BY1 + 150 + dy, VERT))
texte(BX1 - 54, BY1 + 120, "infiltrations", 10.5, VERT, ancre="end", gras=True)
texte(BX1 - 54, BY1 + 136, "V̇_renouv à T_ext", 10, GRIS, ancre="end", mono=True)
texte(BX1 - 54, BY1 + 200, "part non couverte", 9.5, GRIS, ancre="end")
texte(BX1 - 54, BY1 + 213, "par l'air neuf du port", 9.5, GRIS, ancre="end")

# gaines et ports fluides (droite)
X0, XP = BX2 - 4, BX2 + 140
Y_IN, Y_OUT = 220, 300
fil([(XP, Y_IN), (X0, Y_IN)], AIR, 8)
ligne(XP - 70, Y_IN, X0 + 18, Y_IN, "#ffffff", 2.2, fleche="air")
port_fluide(XP, Y_IN, "gauche")
texte(XP + 16, Y_IN - 6, "port entrée 0 — air neuf", 12, AIR, ancre="start",
      gras=True)
texte(XP + 16, Y_IN + 10, "fourni par la scène (ex. une CTA)", 10.5, GRIS, ancre="start")
texte(XP + 16, Y_IN + 25, "T_souff, ṁ_souff, w", 10.5, GRIS, ancre="start",
      mono=True)
fil([(X0, Y_OUT), (XP, Y_OUT)], AIR, 8)
ligne(X0 + 70, Y_OUT, XP - 18, Y_OUT, "#ffffff", 2.2, fleche="air")
port_fluide(XP, Y_OUT, "droite")
texte(XP + 16, Y_OUT - 6, "port sortie 0 — air extrait", 12, AIR,
      ancre="start", gras=True)
texte(XP + 16, Y_OUT + 10, "repris à la température de zone", 10.5, GRIS,
      ancre="start")
texte(XP + 16, Y_OUT + 25, "T_extrait = T, même ṁ, même w", 10.5, GRIS,
      ancre="start", mono=True)

texte(BX2 + 140 + 16, Y_OUT + 52, "la CTA (air neuf, récupération sur", 10, GRIS,
      ancre="start", italique=True)
texte(BX2 + 140 + 16, Y_OUT + 66, "l'air extrait) est un autre nœud de la scène",
      10, GRIS, ancre="start", italique=True)

# signaux
ligne(760, 108, BX2 - 20, 130, SIGNAL, 1.8, "6 4", "signal")
texte(970, 64, "signaux reçus", 12, SIGNAL, ancre="end", gras=True)
texte(970, 80, "t_ext_C, t_ext_horaire_C (nœud 996)", 10.5, SIGNAL,
      ancre="end", mono=True)
texte(970, 96, "puissance_chauffage_W (nœud de chauffage)", 10.5, SIGNAL, ancre="end",
      mono=True)
ligne(BX2 - 20, 150, 905, 160, SIGNAL, 1.8, "6 4", "signal")
texte(970, 150, "signaux émis", 12, SIGNAL, ancre="end", gras=True)
texte(970, 178, "besoin_chauffage_W, t_zone_C,", 10.5, SIGNAL, ancre="end",
      mono=True)
texte(970, 194, "besoin_annuel_chauffage_kWh…", 10.5, SIGNAL, ancre="end",
      mono=True)

# =========================================================================== #
# (b) RESEAU R-C
# =========================================================================== #
Y0 = 420
ligne(30, Y0 - 6, W - 30, Y0 - 6, "#d5dbe1", 1)
texte(30, Y0 + 24, "(b) Le réseau R-C équivalent (température ↔ tension, "
      "flux ↔ courant)", 15, ENCRE, ancre="start", gras=True)

XE, XPm, XT = 100, 330, 560          # barres T_ext, noeud T_p, barre T
Y_ENV, Y_REN, Y_M = Y0 + 100, Y0 + 175, Y0 + 280

# barre T_ext + source
ligne(XE, Y_ENV, XE, Y_M + 30, FROID, 5)
texte(XE - 14, Y_ENV + 5, "T_ext", 14, FROID, ancre="end", gras=True, mono=True)
source_t(XE, Y_M + 66, "", FROID, "extérieur")

# barre T + C_air
ligne(XT, Y_ENV - 46, XT, Y_M + 40, CHAUD, 5)
texte(XT, Y_ENV - 56, "T (air)", 14, CHAUD, gras=True, mono=True)
capacite(XT, Y_M + 40, "C_air", "ρ_air c_p V", CHAUD)

# branches T_ext -> T
resistance(XE, XT, Y_ENV, "R_env", "1 / UA   (ou chaîne ThermalNetwork)", VERT, 76)
resistance(XE, XT, Y_REN, "R_renouv", "1 / (ṁ_ext c_p) : infiltrations", VERT, 76)
texte((XE + XT) / 2, Y_REN + 40, "ṁ_ext : part du renouvellement NON fournie "
      "par le port d'entrée", 9.5, GRIS, italique=True)
add('<rect x="%s" y="%s" width="%s" height="%s" rx="8" fill="none" stroke="%s" '
    'stroke-width="1.2" stroke-dasharray="5 4"/>'
    % (XE + 22, Y_M - 50, XT - XE - 44, 168, BRUN))
resistance(XE, XPm, Y_M, "R_ext", "1/(h_ext A) + e/(2λA)", BRUN, 70)
resistance(XPm, XT, Y_M, "R_int", "e/(2λA) + 1/(h_int A)", BRUN, 70)
noeud(XPm, Y_M, BRUN)
texte(XPm, Y_M - 30, "T_p", 14, BRUN, gras=True, mono=True)
capacite(XPm, Y_M, "C_paroi", "ρ c_p A e", BRUN, cote="gauche")
texte(XE + 32, Y_M + 108, "paroi massive (2R1C) — facultative", 10.5, BRUN,
      ancre="start", gras=True)
for y in (Y_ENV, Y_REN, Y_M):
    noeud(XE, y, FROID)
    noeud(XT, y, CHAUD)

# a droite de T : sol
XS = 880
Y_SOL = Y_ENV - 30
resistance(XT, XS - 16, Y_SOL, "R_sol", "1 / (h_sol A_sol)", FROID, 70)
source_t(XS, Y_SOL, "T_sol", FROID)
noeud(XT, Y_SOL, CHAUD)

# ports fluides : DANS le circuit
#   port entree 0 --impose--> T_souff --R_souff (advection)--> T
#   T ----------------------------------------------------> port sortie 0
XPORT, XTS = 950, 800
Y_IN, Y_OUT = Y0 + 150, Y0 + 215
# entree : le port impose la temperature du noeud T_souff
port_fluide(XPORT, Y_IN, "gauche")
texte(XPORT, Y_IN - 18, "entrée 0", 11.5, AIR, gras=True)
texte(XPORT, Y_IN + 26, "air neuf", 10, AIR)
ligne(XPORT - 10, Y_IN, XTS + 8, Y_IN, AIR, 2.6, fleche="air")
noeud(XTS, Y_IN, AIR)
texte(XTS, Y_IN - 16, "T_souff", 13.5, AIR, gras=True, mono=True)
texte(XTS + 4, Y_IN + 22, "imposée", 9.5, GRIS, ancre="middle")
texte(XTS + 4, Y_IN + 34, "par le port", 9.5, GRIS, ancre="middle")
resistance(XT, XTS, Y_IN, "R_souff", "1 / (ṁ_souff c_p)", AIR, 76)
# sens unique de l'advection : fleche au-dessus de la resistance
ligne((XT + XTS) / 2 + 40, Y_IN - 30, (XT + XTS) / 2 - 40, Y_IN - 30, AIR, 1.6,
      fleche="air")
noeud(XT, Y_IN, CHAUD)
# sortie : l'air extrait quitte la zone a la temperature T
noeud(XT, Y_OUT, CHAUD)
ligne(XT, Y_OUT, XPORT - 12, Y_OUT, AIR, 2.6, fleche="air")
port_fluide(XPORT, Y_OUT, "droite")
texte(XPORT, Y_OUT - 18, "sortie 0", 11.5, AIR, gras=True)
texte(XPORT, Y_OUT + 26, "air extrait", 10, AIR)
texte((XT + XPORT) / 2, Y_OUT - 9, "T_extrait = T,  même ṁ_souff, même w",
      10.5, AIR, mono=True)
texte((XT + XPORT) / 2, Y_OUT + 18, "chaleur emportée : ṁ_souff c_p T",
      10, GRIS)

# sources de flux
for y, nom, leg in ((Y_M - 10, "Q_apports", "occupants, éclairage"),
                    (Y_M + 40, "Q_chauffage", "terminal (signal) : résistance, radiateur")):
    noeud(XT, y, CHAUD)
    fil([(XT, y), (XT + 130, y)], CHAUD)
    source_q(XT + 146, y, nom, leg, CHAUD)

# equations
Y_L = H - 96
add('<rect x="30" y="%s" width="%s" height="80" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1"/>' % (Y_L, W - 60, GRIS))
texte(46, Y_L + 24, "C_air dT/dt = Q_chauffage + Q_apports + (T_ext−T)/R_env "
      "+ (T_ext−T)/R_renouv + (T_sol−T)/R_sol + (T_p−T)/R_int + ṁ_souff c_p "
      "(T_souff−T)", 10.8, ENCRE, ancre="start", mono=True)
texte(46, Y_L + 44, "C_paroi dT_p/dt = (T−T_p)/R_int + (T_ext−T_p)/R_ext",
      10.8, BRUN, ancre="start", mono=True)
texte(46, Y_L + 66, "ṁ_ext = ρ(T_ext)(V̇_renouv − min(V̇_souff, V̇_renouv))/3600 :"
      " l'air neuf des ports remplace les infiltrations. Seul le nœud d'air "
      "est obligatoire.", 10.5, GRIS, ancre="start")

add('</svg>')

CHEMIN = r"docs/source/images/schema_buildingrc_rc.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")

# Rendu de controle :
#   chrome --headless --window-size=1000,1010 --screenshot=apercu.png <svg>
