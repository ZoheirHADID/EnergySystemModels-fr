"""Genere schema_timeseries_table.svg : le sas d'entree TimeSeriesTable."""
import io

W, H = 900, 430
ENCRE, BLEU, VERT, ORANGE, GRIS, ROUGE = ("#1f2933", "#2670a8", "#2f7d4f",
                                          "#b46a00", "#7b8794", "#c0392b")
p = []
add = p.append


def texte(x, y, s, taille=13, couleur=ENCRE, ancre="middle", gras=False,
          mono=False):
    fam = ('Consolas, Courier New, monospace' if mono
           else 'Segoe UI, Arial, Helvetica, sans-serif')
    add('<text x="%s" y="%s" fill="%s" text-anchor="%s" '
        'font-family="%s" font-size="%s"%s>%s</text>'
        % (x, y, couleur, ancre, fam, taille,
           ' font-weight="600"' if gras else "", s))


add('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
    'viewBox="0 0 %d %d" role="img" aria-label="TimeSeriesTable : du fichier '
    'brut aux series qualifiees">' % (W, H, W, H))
add('<title>TimeSeriesTable : du fichier brut aux séries qualifiées</title>')
add('<defs>')
for nom, c in (("fa", ENCRE), ("fb", BLEU), ("fv", VERT), ("fo", ORANGE)):
    add('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (nom, c))
add('</defs>')
add('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

# --- 1. source : fichier ou DataFrame
add('<rect x="30" y="30" width="215" height="150" rx="8" fill="#f7f9fb" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(137, 52, "fichier ou DataFrame", 11, GRIS)
add('<rect x="55" y="66" width="165" height="94" fill="#ffffff" '
    'stroke="%s" stroke-width="1"/>' % GRIS)
texte(72, 86, "horodatage", 10, ENCRE, ancre="start", mono=True)
texte(170, 86, "charge_kW", 10, ENCRE, ancre="start", mono=True)
texte(72, 108, "01-01 00:00", 10, GRIS, ancre="start", mono=True)
texte(170, 108, "100.0", 10, GRIS, ancre="start", mono=True)
texte(72, 128, "01-01 01:00", 10, GRIS, ancre="start", mono=True)
texte(170, 128, "121.0", 10, GRIS, ancre="start", mono=True)
texte(72, 148, "01-01 02:00", 10, ROUGE, ancre="start", mono=True)
texte(170, 148, "(vide)", 10, ROUGE, ancre="start", mono=True)

# --- fleche
add('<line x1="248" y1="105" x2="300" y2="105" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % BLEU)
texte(274, 94, "from_file", 10, BLEU, mono=True)
texte(274, 128, "from_dataframe", 10, BLEU, mono=True)

# --- 2. le sas : TimeSeriesTable
add('<rect x="305" y="30" width="245" height="150" rx="8" fill="#e8f1f8" '
    'stroke="%s" stroke-width="2"/>' % BLEU)
texte(427, 54, "TimeSeriesTable", 14, BLEU, mono=True, gras=True)
texte(427, 76, "detecte la colonne de temps", 11, ENCRE)
texte(427, 94, "qualifie chaque colonne", 11, ENCRE)
texte(427, 112, "compte les trous", 11, ENCRE)
texte(427, 134, "propose un remplissage", 11, ENCRE)
texte(427, 158, "sans jamais decider seul", 10, GRIS)

# --- 3. sortie : describe()
add('<line x1="553" y1="105" x2="605" y2="105" stroke="%s" stroke-width="2.4" '
    'marker-end="url(#fb)"/>' % BLEU)
texte(579, 96, "describe()", 10, BLEU, mono=True, ancre="start")

add('<rect x="610" y="24" width="262" height="164" rx="8" fill="#ffffff" '
    'stroke="%s" stroke-width="1.4"/>' % GRIS)
texte(741, 44, "ce que la table dit", 11, GRIS, gras=True)
texte(622, 68, "serie", 10, ENCRE, ancre="start", mono=True, gras=True)
texte(706, 68, "manq.", 10, ENCRE, ancre="start", mono=True, gras=True)
texte(762, 68, "meth.", 10, ENCRE, ancre="start", mono=True, gras=True)
texte(622, 92, "charge_kW", 10, BLEU, ancre="start", mono=True)
texte(706, 92, "1", 10, ROUGE, ancre="start", mono=True)
texte(762, 92, "mean", 10, BLEU, ancre="start", mono=True)
texte(622, 112, "prix_EUR_MWh", 10, VERT, ancre="start", mono=True)
texte(706, 112, "0", 10, ENCRE, ancre="start", mono=True)
texte(762, 112, "sum", 10, VERT, ancre="start", mono=True)
texte(622, 140, "« mwh » dans le nom", 9, VERT, ancre="start")
texte(622, 154, "=> grandeur cumulee", 9, VERT, ancre="start")
texte(622, 174, "=> somme, pas moyenne", 9, VERT, ancre="start")

# --- 4. les deux chemins de traitement
add('<line x1="427" y1="182" x2="427" y2="222" stroke="%s" stroke-width="2.2" '
    'marker-end="url(#fv)"/>' % VERT)
texte(427, 206, "fill(how)", 11, VERT, mono=True)

add('<rect x="150" y="228" width="250" height="96" rx="6" fill="#f2f8f4" '
    'stroke="%s" stroke-width="1.2"/>' % VERT)
texte(275, 248, "interpolate", 12, VERT, mono=True, gras=True)
texte(275, 270, "120 ... 150", 10, GRIS, mono=True)
texte(275, 290, "-> 135", 11, VERT, mono=True, gras=True)
texte(275, 310, "respecte la pointe", 9, GRIS)

add('<rect x="455" y="228" width="250" height="96" rx="6" fill="#fdf4e8" '
    'stroke="%s" stroke-width="1.2"/>' % ORANGE)
texte(580, 248, "zero", 12, ORANGE, mono=True, gras=True)
texte(580, 270, "120 ... 150", 10, GRIS, mono=True)
texte(580, 290, "-> 0", 11, ORANGE, mono=True, gras=True)
texte(580, 310, "deforme la moyenne", 9, GRIS)

# --- 5. refus
add('<rect x="130" y="342" width="640" height="62" rx="6" fill="#fbeaea" '
    'stroke="%s" stroke-width="1.4"/>' % ROUGE)
texte(450, 364, "how inconnu -> TimeSeriesError, avec la liste des choix", 11,
      ROUGE, gras=True)
texte(450, 387, "« mean » n'existe pas : "
      "none | ffill | bfill | interpolate | zero", 10, ENCRE, mono=True)

add('</svg>')

CHEMIN = r"docs/source/images/schema_timeseries_table.svg"
io.open(CHEMIN, "w", encoding="utf-8", newline="").write("\n".join(p) + "\n")
print("ecrit :", CHEMIN, "--", len(p), "lignes")
