"""Genere schema_buildingrc_rc.svg : le modele RC de BuildingRC.

Reprend le schema de la presentation « Modele RC Batiment simplifie »
(T_ext - R_mur_e - T_mur - R_mur_i - T_int - R_sol - T_sol, C_mur et C_air,
R_air vers T_soufflage, CTA double flux + batterie chaude sous la zone) et lui
AJOUTE ce que le modele porte en plus :

* l'apport interne de chauffage par RADIATEURS (ou resistance electrique),
  source de flux Q_rad sur T_int, fourni par le noeud 997 ;
* les apports internes Q_apports ;
* les PORTS FLUIDES : R_air est la branche du port d'entree 0 (air neuf a
  T_soufflage), la reprise d'air a T_int est le port de sortie 0 ;
* en pointilles, les branches facultatives : enveloppe legere R_env = 1/UA et
  infiltrations R_renouv.

La CTA (double flux, batterie chaude BC alimentee en eau chaude EC) est
dessinee en gris : elle appartient a la SCENE, pas au modele.

Equations (Building.BuildingRC.BuildingRC) :

    C_mur dT_mur/dt = (T_ext - T_mur)/R_mur_e - (T_mur - T_int)/R_mur_i
    C_air dT_int/dt = (T_mur - T_int)/R_mur_i + (T_sol - T_int)/R_sol
                      + (T_soufflage - T_int)/R_air + (T_eau - T_int)/R_rad
                      + Q_apports
                      [+ (T_ext - T_int)/R_env + (T_ext - T_int)/R_renouv]

Rendu de controle : chrome --headless --window-size=1100,900 --screenshot
"""
import io

W, H = 1300, 900
ENCRE = "#1f2933"
ROUGE = "#d62828"        # noeuds de temperature (comme la presentation)
BLEU = "#1d4ed8"         # capacites (comme la presentation)
PRUNE = "#5b2333"        # resistances (comme la presentation)
GRIS = "#6b7280"
GRIS_CL = "#9ca3af"
VERT = "#2f7d4f"
AIR = "#1f8fbf"
CHAUD = "#c2410c"
FROID = "#2670a8"
SIGNAL = "#6b4fa0"

p = []
add = p.append
SANS = 'font-family="Segoe UI, Arial, Helvetica, sans-serif"'
MONO = 'font-family="Consolas, Courier New, monospace"'


def texte(x, y, s, taille=13, couleur=ENCRE, ancre="middle", gras=False,
          mono=False, italique=False):
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" %s font-size="%s"%s%s>'
        '%s</text>' % (x, y, couleur, ancre, MONO if mono else SANS, taille,
                       ' font-weight="600"' if gras else "",
                       ' font-style="italic"' if italique else "", s))


def ligne(x1, y1, x2, y2, couleur=ENCRE, ep=1.6, tirets=None, fleche=None):
    add('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s%s/>'
        % (x1, y1, x2, y2, couleur, ep,
           ' stroke-dasharray="%s"' % tirets if tirets else "",
           ' marker-end="url(#m_%s)"' % fleche if fleche else ""))


def fil(points, couleur=ENCRE, ep=1.6, tirets=None):
    add('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>'
        % (" ".join("%s,%s" % pt for pt in points), couleur, ep,
           ' stroke-dasharray="%s"' % tirets if tirets else ""))


def zigzag_h(x1, x2, y, couleur=ENCRE, tirets=None):
    """Resistance (zigzag) horizontale entre x1 et x2, fils compris."""
    longueur = x2 - x1
    a, b = x1 + 0.12 * longueur, x2 - 0.12 * longueur
    n = 8
    pts = [(x1, y), (a, y)]
    for i in range(n):
        x = a + (b - a) * (i + 0.5) / n
        pts.append((x, y - 9 if i % 2 == 0 else y + 9))
    pts += [(b, y), (x2, y)]
    fil(pts, couleur, 1.6, tirets)


def zigzag_v(x, y1, y2, couleur=ENCRE):
    longueur = y2 - y1
    a, b = y1 + 0.15 * longueur, y2 - 0.15 * longueur
    n = 8
    pts = [(x, y1), (x, a)]
    for i in range(n):
        y = a + (b - a) * (i + 0.5) / n
        pts.append((x - 9 if i % 2 == 0 else x + 9, y))
    pts += [(x, b), (x, y2)]
    fil(pts, couleur)


def point(x, y, couleur=ROUGE, r=7):
    add('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, couleur))


def reference_haut(x, y):
    """Reference (masse) au sommet d'une capacite, tournee vers le haut."""
    for i, demi in enumerate((12, 8, 4)):
        ligne(x - demi, y - 4 * i, x + demi, y - 4 * i, ENCRE, 1.6)


def reference_bas(x, y):
    for i, demi in enumerate((12, 8, 4)):
        ligne(x - demi, y + 4 * i, x + demi, y + 4 * i, ENCRE, 1.6)


def capacite_haut(x, y_noeud, nom, formule):
    """Capacite au-dessus du noeud, reliee a la reference (comme la presentation)."""
    ligne(x, y_noeud, x, y_noeud - 56, ENCRE)
    ligne(x - 22, y_noeud - 56, x + 22, y_noeud - 56, ENCRE, 2.4)
    ligne(x - 22, y_noeud - 66, x + 22, y_noeud - 66, ENCRE, 2.4)
    ligne(x, y_noeud - 66, x, y_noeud - 104, ENCRE)
    reference_haut(x, y_noeud - 104)
    texte(x - 30, y_noeud - 70, nom, 19, BLEU, ancre="end")
    texte(x - 30, y_noeud - 52, formule, 10.5, GRIS, ancre="end", mono=True)


def source_flux(x, y, couleur):
    """Source de flux (cercle, fleche vers le noeud d'air), reliee a la reference."""
    add('<circle cx="%s" cy="%s" r="17" fill="#ffffff" stroke="%s" '
        'stroke-width="2"/>' % (x, y, couleur))
    ligne(x, y + 9, x, y - 8, couleur, 2.2, fleche="chaud")
    ligne(x, y + 17, x, y + 34, couleur)
    reference_bas(x, y + 34)


def boite(x, y, w, h, lignes_txt):
    add('<rect x="%s" y="%s" width="%s" height="%s" fill="#f3f4f6" stroke="%s" '
        'stroke-width="1.4"/>' % (x, y, w, h, GRIS))
    n = len(lignes_txt)
    for i, t in enumerate(lignes_txt):
        texte(x + w / 2, y + h / 2 + 5 + 18 * (i - (n - 1) / 2.0), t, 14)


def port_fluide(x, y):
    add('<rect x="%s" y="%s" width="16" height="16" rx="2" fill="%s"/>'
        % (x - 8, y - 8, AIR))


# =========================================================================== #
add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="Modele RC de BuildingRC" xml:space="preserve">'
    % (W, H, W, H))
add('<title>Modèle RC de BuildingRC : mur (R_mur_e, C_mur, R_mur_i), air '
    '(C_air), sol (R_sol), air soufflé (R_air, ports fluides), radiateurs et '
    'apports internes</title>')
add('<defs>')
for nom, c in (("chaud", CHAUD), ("air", AIR), ("gris", GRIS),
               ("signal", SIGNAL), ("rouge", ROUGE), ("froid", FROID)):
    add('<marker id="m_%s" viewBox="0 0 10 10" refX="8" refY="5" '
        'markerWidth="6" markerHeight="6" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# ------------------------------------------------------------ ligne principale
Y = 190
XE, XM, XI, XS = 110, 340, 600, 860
point(XE, Y)
texte(XE, Y + 34, "T_ext", 20, ROUGE)
texte(XE, Y + 70, "imposée", 10.5, GRIS)
zigzag_h(XE, XM, Y, PRUNE)
texte((XE + XM) / 2, Y + 34, "R_mur_e", 18, PRUNE)
texte((XE + XM) / 2, Y + 52, "1/(h_ext A_mur) + e_mur/(2λ A_mur)", 10, GRIS,
      mono=True)
point(XM, Y)
texte(XM + 4, Y + 34, "T_mur", 20, ROUGE)
capacite_haut(XM, Y, "C_mur", "ρ c_p V_mur")
zigzag_h(XM, XI - 70, Y, PRUNE)
texte((XM + XI - 70) / 2, Y + 34, "R_mur_i", 18, PRUNE)
texte((XM + XI - 70) / 2 + 6, Y + 52, "e_mur/(2λ A_mur) + 1/(h_int A_mur)", 10,
      GRIS, mono=True)
fil([(XI - 70, Y), (XI, Y)], PRUNE)
# noeud d'air : cercle du volume d'air (comme la presentation)
add('<circle cx="%s" cy="%s" r="40" fill="none" stroke="%s" stroke-width="1.4"/>'
    % (XI, Y, GRIS))
point(XI, Y)
texte(XI + 48, Y + 50, "T_int", 20, ROUGE, ancre="start")
capacite_haut(XI, Y, "C_air", "ρ c_p V_air")
X_PL = XI + 140                  # noeud de surface du plancher
zigzag_h(XI + 40, X_PL, Y, PRUNE)
texte((XI + 40 + X_PL) / 2, Y - 38, "R_sol,s", 16, PRUNE)
texte((XI + 40 + X_PL) / 2, Y - 22, "1/(h_sol A_sol)", 10, GRIS, mono=True)
point(X_PL, Y, PRUNE, 4.5)
texte(X_PL, Y + 22, "plancher", 9.5, GRIS)
zigzag_h(X_PL, XS, Y, PRUNE)
texte((X_PL + XS) / 2, Y - 38, "R_dalle", 16, PRUNE)
texte((X_PL + XS) / 2, Y - 22, "e_sol/(λ_sol A_sol)", 10, GRIS, mono=True)
texte((X_PL + XS) / 2, Y + 22, "facultative", 9.5, GRIS, italique=True)
add('<path d="M %s %s q 0 -10 10 -10 h %s q 10 0 10 -10 q 0 10 10 10 h %s '
    'q 10 0 10 10" fill="none" stroke="%s" stroke-width="1.2"/>'
    % (XI + 40, Y - 56, (XS - XI - 40) / 2 - 20, (XS - XI - 40) / 2 - 20,
       GRIS))
texte((XI + 40 + XS) / 2, Y - 80, "R_sol = R_sol,s + R_dalle", 12, PRUNE,
      gras=True)
point(XS, Y)
texte(XS + 16, Y + 6, "T_sol", 20, ROUGE, ancre="start")
texte(XS + 16, Y + 24, "imposée : C_sol = ∞", 10.5, GRIS, ancre="start")

# ------------------------- fenetres (pleine) et renouvellement (pointilles)
X_J = XI - 90           # jonction sur le fil a T_int (entre R_mur_i et T_int)
# R_fenetre : toujours presente (absente seulement si A_fenetre = 0)
Y_F = Y + 95
fil([(XE, Y), (XE, Y_F), (XE + 40, Y_F)], PRUNE)
zigzag_h(XE + 40, X_J - 90, Y_F, PRUNE)
fil([(X_J - 90, Y_F), (X_J, Y_F), (X_J, Y)], PRUNE)
texte((XE + X_J - 50) / 2, Y_F - 16, "R_fenetre", 16, PRUNE)
texte((XE + X_J - 50) / 2, Y_F + 26, "1/(U_fenetre A_fenetre) : surface "
      "vitrée — C_fenetre = 0 (sans masse)", 10.5, GRIS, mono=True)
point(X_J, Y, PRUNE, 4)
# R_renouv : air exterieur entrant hors du port (facultatif, 0 par defaut)
Y_R = Y + 158
fil([(XE, Y_F), (XE, Y_R), (XE + 40, Y_R)], VERT, 1.4, "5 4")
zigzag_h(XE + 40, X_J - 90, Y_R, VERT, "5 4")
fil([(X_J - 90, Y_R), (X_J, Y_R), (X_J, Y_F)], VERT, 1.4, "5 4")
texte((XE + X_J - 50) / 2, Y_R - 16, "R_renouv", 14, VERT, gras=True)
texte((XE + X_J - 50) / 2, Y_R + 26, "1/(ṁ_ext c_p) : air entrant hors port",
      10.5, VERT, mono=True)
texte(XE + 12, Y + 206, "facultatif, 0 par défaut", 10.5, VERT,
      ancre="start", italique=True)

# --------------------------- R_air : sous T_int, branche du port d'entree
Y_SOUF = Y + 262
zigzag_v(XI, Y + 40, Y_SOUF - 20, PRUNE)
texte(XI + 18, Y + 186, "R_air = 1/(ṁ c_p)", 17, PRUNE, ancre="start")
texte(XI + 18, Y + 204, "une branche pour l'entrée ET la sortie", 10.5, GRIS, ancre="start")
texte(XI + 18, Y + 218, "de l'air (advection, sens unique)", 10.5, GRIS, ancre="start")
port_fluide(XI, Y_SOUF - 12)
texte(XI + 16, Y_SOUF - 8, "port entrée 0", 11.5, AIR, ancre="start", gras=True)
point(XI, Y_SOUF + 4)
texte(XI + 16, Y_SOUF + 18, "T_soufflage", 18, ROUGE, ancre="start")

# reprise d'air a T_int : port de sortie 0, vers la double flux
X_EXT = XI - 32
YC = Y + 300                 # haut du cadre CTA
X_DF1, X_DF2 = XI - 290, XI - 150
fil([(X_EXT, Y + 26), (X_EXT, YC - 18), (X_DF1 + 70, YC - 18)], AIR, 1.8)
ligne(X_DF1 + 70, YC - 18, X_DF1 + 70, YC + 38, AIR, 1.8, fleche="air")
port_fluide(X_EXT, Y + 222)
texte(X_EXT - 14, Y + 218, "port sortie 0", 11.5, AIR, ancre="end", gras=True)
texte(X_EXT - 14, Y + 234, "air extrait : T_int, ṁ_neuf − ṁ_infiltration", 10.5, AIR, ancre="end")
texte(X_EXT - 14, Y + 250, "(infiltration : fuites hors extraction, 0 par défaut)", 9.5, GRIS, ancre="end")

# ------------- radiateurs : T_eau --R_rad--> T_int ; apports : source de flux
Y_BUS = Y + 64
X_RAD, X_APP = XI + 190, XI + 560
fil([(XI + 28, Y + 28), (XI + 28, Y_BUS + 10), (X_APP, Y_BUS + 10)], CHAUD)
point(X_RAD, Y_BUS + 10, CHAUD, 3.5)
point(X_APP, Y_BUS + 10, CHAUD, 3.5)
# radiateur : resistance (non lineaire) entre l'eau et l'air
Y_EAU = Y_BUS + 150
zigzag_v(X_RAD, Y_BUS + 10, Y_EAU - 6, CHAUD)
point(X_RAD, Y_EAU)
texte(X_RAD, Y_EAU + 28, "T_eau", 18, ROUGE)
texte(X_RAD, Y_EAU + 44, "(EC, imposée)", 10, GRIS)
texte(X_RAD + 18, Y_BUS + 60, "R_rad = ΔT_ln / Q_rad", 15, CHAUD, ancre="start",
      gras=True)
texte(X_RAD + 18, Y_BUS + 76, "Q_rad = Q_nom (ΔT_ln/ΔT_ln,nom)^n", 10, GRIS,
      ancre="start", mono=True)
texte(X_RAD + 18, Y_BUS + 90, "non linéaire (n ≈ 1,3) : résolue par le", 10,
      GRIS, ancre="start")
texte(X_RAD + 18, Y_BUS + 104, "nœud 997, Q_rad transmis par signal", 10,
      SIGNAL, ancre="start")
texte(X_RAD + 18, Y_BUS + 118, "C_rad (eau + acier) négligée", 10, GRIS,
      ancre="start", italique=True)
# radiateur dessine et circuit d'eau chaude
RX, RY = X_RAD + 60, Y_EAU - 6
add('<rect x="%s" y="%s" width="84" height="40" rx="4" fill="#ffffff" '
    'stroke="%s" stroke-width="1.8"/>' % (RX, RY, CHAUD))
for k in range(6):
    ligne(RX + 10 + 13 * k, RY + 6, RX + 10 + 13 * k, RY + 34, CHAUD, 2.4)
ligne(RX + 136, RY + 10, RX + 87, RY + 10, ROUGE, 2, fleche="rouge")
texte(RX + 140, RY + 14, "EC départ", 11, ROUGE, ancre="start")
ligne(RX + 87, RY + 30, RX + 136, RY + 30, FROID, 2, fleche="froid")
texte(RX + 140, RY + 34, "EC retour", 11, FROID, ancre="start")
texte(RX + 42, RY + 64, "radiateurs (ou résistance électrique :", 10, GRIS)
texte(RX + 42, RY + 78, "source de flux Q = P_élec ≤ P_nom)", 10, GRIS)
# apports internes : source de flux sur la surface des sources (T_app),
# reliee a l'air par R_apports = 1/(h_c A_app)
Y_APP = Y_BUS + 130
zigzag_v(X_APP, Y_BUS + 10, Y_APP - 6, CHAUD)
point(X_APP, Y_APP, ROUGE, 5)
texte(X_APP - 12, Y_APP + 5, "T_app", 15, ROUGE, ancre="end")
texte(X_APP + 18, Y_BUS + 50, "R_apports", 15, CHAUD, ancre="start", gras=True)
texte(X_APP + 18, Y_BUS + 66, "= 1/(h_c A_app)", 10, GRIS, ancre="start",
      mono=True)
fil([(X_APP, Y_APP), (X_APP, Y_APP + 14)], CHAUD)
source_flux(X_APP, Y_APP + 31, CHAUD)
texte(X_APP + 24, Y_APP + 26, "Q_apports", 15, CHAUD, ancre="start", gras=True)
texte(X_APP + 24, Y_APP + 42, "occupants, éclairage,", 10, GRIS, ancre="start")
texte(X_APP + 24, Y_APP + 56, "équipements", 10, GRIS, ancre="start")
texte(X_APP - 140, Y_APP + 96, "flux imposé : R_apports ne fixe que T_app,", 9.5,
      GRIS, ancre="start", italique=True)
texte(X_APP - 140, Y_APP + 109, "pas le bilan de la zone", 9.5, GRIS,
      ancre="start", italique=True)

# -------------------------------------------- CTA : dans la scene, hors modele
add('<rect x="%s" y="%s" width="%s" height="190" rx="10" fill="#fafafa" '
    'stroke="%s" stroke-width="1.2" stroke-dasharray="6 4"/>'
    % (X_DF1 - 160, YC + 14, XI + 120 - (X_DF1 - 160), GRIS_CL))
texte(X_DF1 - 146, YC + 34, "CTA : dans la scène PyqtSimulator, hors du "
      "modèle BuildingRC", 11.5, GRIS, ancre="start", italique=True)
boite(X_DF1, YC + 40, X_DF2 - X_DF1, 80, ["Double", "flux"])
boite(XI - 55, YC + 40, 110, 80, ["BC"])
ligne(X_DF2, YC + 80, XI - 55, YC + 80, GRIS)
ligne(X_DF1 - 2, YC + 62, X_DF1 - 110, YC + 60, GRIS, 1.6, fleche="gris")
texte(X_DF1 - 112, YC + 48, "air vicié", 13, ENCRE, ancre="start")
ligne(X_DF1 - 110, YC + 102, X_DF1 - 4, YC + 100, GRIS, 1.6, fleche="gris")
texte(X_DF1 - 112, YC + 126, "T_amb, ṁ", 13, ENCRE, ancre="start")
ligne(XI - 15, YC + 160, XI - 15, YC + 122, ROUGE, 1.6, fleche="rouge")
ligne(XI + 15, YC + 122, XI + 15, YC + 160, FROID, 1.6, fleche="froid")
texte(XI, YC + 180, "EC (batterie chaude)", 12, ROUGE)
# BC -> port d'entree (T_soufflage, m)
ligne(XI, YC + 38, XI, Y_SOUF + 12, AIR, 1.8, fleche="air")
texte(XI + 10, YC + 6, "T_soufflage, ṁ", 11.5, AIR, ancre="start", mono=True)

# ------------------------------------------------------- equations et legende
Y_L = H - 176
add('<rect x="30" y="%s" width="%s" height="162" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1"/>' % (Y_L, W - 60, GRIS_CL))
lignes = [
    ("C_mur dT_mur/dt = (T_ext − T_mur)/R_mur_e − (T_mur − T_int)/R_mur_i",
     ENCRE),
    ("C_air dT_int/dt = (T_mur − T_int)/R_mur_i + (T_ext − T_int)/R_fenetre + "
     "(T_sol − T_int)/R_sol + (T_soufflage − T_int)/R_air + (T_eau − T_int)/R_rad + Q_apports", ENCRE),
    ("                  + (T_ext − T_int)/R_renouv      (facultatif, 0 par défaut)"
     "   ·   air neuf = air extrait + air d'infiltration", VERT),
    ("R_mur_e = 1/(h_ext A_mur) + e_mur/(2 λ_mur A_mur)  ·  R_mur_i = e_mur/(2 λ_mur A_mur) "
     "+ 1/(h_int A_mur)  ·  R_fenetre = 1/(U_fenetre A_fenetre)", GRIS),
    ("R_sol = R_sol,s + R_dalle = 1/(h_sol A_sol) + e_sol/(λ_sol A_sol)  ·  R_air = 1/(ṁ c_p)  ·  "
     "R_rad = ΔT_ln/Q_rad  ·  R_apports = 1/(h_c A_app)", GRIS),
    ("C_mur = ρ_mur c_p,mur A_mur e_mur  ·  C_air = ρ_air c_p,air V_air  ·  C_sol = ∞  ·  "
     "C_fenetre = 0  ·  C_rad négligée", BLEU),
]
for i, (s, c) in enumerate(lignes):
    texte(46, Y_L + 24 + 24 * i, s, 11.3, c, ancre="start", mono=True)

add('</svg>')

CHEMIN = r"docs/source/images/schema_buildingrc_rc.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")
