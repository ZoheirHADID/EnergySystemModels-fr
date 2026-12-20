"""Genere schema_turpe.svg et schema_audit_facture.svg."""
import io
from gen_commun import ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE, entete, texte, ecrire

W, H = 960, 360

# ========================= 1. TURPE
p = []
add = p.append
entete(p, "Les huit composantes du TURPE, dont trois que le code ne calcule pas",
       W, H)
texte(add, 480, 40, "TURPE = CG + CC + CS + CMDPS + CACS + CR + CER + CI",
      14, ENCRE, gras=True, mono=True)

COMPOS = [
    ("CG", "gestion", "fixe", True, BLEU),
    ("CC", "comptage", "fixe", True, BLEU),
    ("CS", "soutirage", "variable", True, VERT),
    ("CMDPS", "depassements", "penalite", True, VERT),
    ("CACS", "secours", "fixe", True, VERT),
    ("CR", "regroupement", "non calcule", False, GRIS),
    ("CER", "energie reactive", "non calcule", False, GRIS),
    ("CI", "injections", "non calcule", False, GRIS),
]
for i, (sigle, nom, nature, calcule, coul) in enumerate(COMPOS):
    col = i % 4
    lig = i // 4
    x = 40 + col * 226
    y = 80 + lig * 92
    add('<rect x="%d" y="%d" width="210" height="76" rx="8" fill="%s" '
        'stroke="%s" stroke-width="1.6"%s/>'
        % (x, y, "#ffffff" if calcule else "#fbeaea", coul,
           "" if calcule else ' stroke-dasharray="5 4"'))
    texte(add, x + 105, y + 26, sigle, 14, coul, gras=True, mono=True)
    texte(add, x + 105, y + 46, nom, 9, GRIS)
    texte(add, x + 105, y + 64, nature, 9, coul if calcule else ROUGE,
          gras=not calcule)

add('<rect x="40" y="278" width="880" height="52" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.6"/>' % ROUGE)
texte(add, 480, 300, "CR, CER et CI sont FIXES A ZERO dans TurpeCalculator",
      11, ROUGE, gras=True)
texte(add, 480, 320, "une facture qui en porte ne sera pas reproduite : le "
      "verifier avant de conclure a une erreur", 9, GRIS)
add('</svg>')
ecrire(p, "docs/source/images/schema_turpe.svg")

# ========================= 2. audit de facture
p = []
add = p.append
entete(p, "Structure d'une facture d'energie : trois blocs puis deux totaux",
       W, H)

BLOCS = [
    ("1. FOURNITURE", "kWh x prix par poste", BLEU, "molecule"),
    ("2. ACHEMINEMENT", "fixe + variable", VERT, "reseau"),
    ("3. TAXES", "CTA, TICFE / TICGN, TVA", ORANGE, "contributions"),
]
for i, (nom, formule, coul, sous) in enumerate(BLOCS):
    y = 46 + i * 78
    add('<rect x="40" y="%d" width="560" height="64" rx="8" fill="#ffffff" '
        'stroke="%s" stroke-width="1.8"/>' % (y, coul))
    texte(add, 70, y + 26, nom, 12, coul, gras=True, ancre="start", mono=True)
    texte(add, 70, y + 48, formule, 9, GRIS, ancre="start")
    texte(add, 534, y + 38, sous, 9, coul, ancre="start")

add('<rect x="40" y="284" width="560" height="60" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.6"/>' % ENCRE)
texte(add, 320, 306, "TOTAL HTVA = fourniture + acheminement + taxes", 11,
      ENCRE, gras=True, mono=True)
texte(add, 320, 330, "TOTAL TTC = HTVA + TVA", 11, ENCRE, gras=True,
      mono=True)

add('<rect x="660" y="46" width="260" height="298" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(add, 790, 70, "chaque bloc sort en DataFrame", 9, GRIS, gras=True)
LIGNES = [("df_fourniture_detail", "kWh x prix par poste", BLEU),
          ("df_acheminement", "CG, CC, CS, CMDPS, CACS", VERT),
          ("df_taxes", "CTA, TICFE, TVA", ORANGE),
          ("df_totaux", "HT, TTC, EUR/MWh", ENCRE),
          ("df", "recapitulatif", GRIS)]
for i, (nom, contenu, coul) in enumerate(LIGNES):
    y = 100 + i * 48
    texte(add, 676, y, nom, 9, coul, ancre="start", mono=True, gras=True)
    texte(add, 676, y + 16, contenu, 8, GRIS, ancre="start")
add('</svg>')
ecrire(p, "docs/source/images/schema_audit_facture.svg")
