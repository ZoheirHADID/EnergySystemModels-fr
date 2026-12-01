"""Genere schema_combustion_moteurs.svg : les six modules de combustion."""
import io

W, H = 980, 430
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
    'viewBox="0 0 %d %d" role="img" aria-label="Six modules de combustion, '
    'du plus reel au plus simple">' % (W, H, W, H))
add('<title>Combustion et moteurs : six modules, six niveaux de fidelite</title>')
add('<defs>')
add('<marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" '
    'markerWidth="5" markerHeight="5" orient="auto">'
    '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % GRIS)
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- axe de fidelite
add('<line x1="70" y1="66" x2="910" y2="66" stroke="%s" stroke-width="1.6" '
    'marker-end="url(#fa)"/>' % GRIS)
texte(74, 52, "chimie reelle", 9, GRIS, ancre="start", gras=True)
texte(906, 52, "thermodynamique seule", 9, GRIS, ancre="end", gras=True)

# --- les six modules, du plus fin au plus grossier
MOD = [
    ("Combustor_cantera", "Cantera, gri30.yaml", "PCI / PCS, phi, T adiabatique", BLEU),
    ("OxyCombustion", "stoechiometrie + recyclage", "captage du CO2", VERT),
    ("ReciprocatingEngine", "air-standard", "Otto / Diesel", ORANGE),
    ("GasTurbine", "Brayton complet", "compresseur + chambre + turbine", ROUGE),
    ("GasTurbine.Combustor", "chambre seule", "apport du PCI, sans chimie", GRIS),
    ("Gaz_Boiler", "ebauche", "refuse de calculer", GRIS),
]
for i, (nom, methode, sortie, coul) in enumerate(MOD):
    col = i % 3
    lig = i // 3
    x = 40 + col * 310
    y = 90 + lig * 118
    est_refus = "Boiler" in nom
    bord = GRIS if est_refus else coul
    fond = "#fbeaea" if est_refus else "#ffffff"
    add('<rect x="%d" y="%d" width="280" height="96" rx="8" fill="%s" '
        'stroke="%s" stroke-width="1.6"%s/>'
        % (x, y, fond, bord, ' stroke-dasharray="5 4"' if est_refus else ""))
    taille_nom = 9 if len(nom) > 17 else 11
    texte(x + 140, y + 24, nom, taille_nom, bord, gras=True, mono=True)
    texte(x + 140, y + 46, methode, 9, GRIS)
    texte(x + 140, y + 74, sortie, 9, bord if est_refus else ENCRE,
          gras=est_refus)

# --- le refus explicite
texte(820, 334, "NotImplementedError", 9, ROUGE, mono=True, gras=True)

# --- bande : le patron commun
add('<rect x="40" y="366" width="900" height="44" rx="6" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.2"/>' % GRIS)
texte(490, 386, "meme patron pour tous : Object(), ports, calculate(), "
      "puis lecture de .df", 10, ENCRE, gras=True)
texte(490, 402, "la difference entre deux modules n'est pas le code, c'est ce "
      "qu'ils supposent du reel", 9, GRIS)

add('</svg>')

CHEMIN = r"docs/source/images/schema_combustion_moteurs.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN)