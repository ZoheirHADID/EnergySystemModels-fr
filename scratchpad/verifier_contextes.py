"""Verifie les cas douteux : on affiche le contexte reel de chaque motif."""
import glob
import io
import re
import sys

for _flux in (sys.stdout, sys.stderr):
    try:
        _flux.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook\chapters"
VERIFS = [
    ("changement periodique (mois/ans)", r"(G4|M5|F7|F9|HEPA).{0,80}(mois|ans)|(mois|ans).{0,40}filtre"),
    ("eviter 2x dP nominal", r"2\\?\s*x\s*\$?\\Delta|max(imum)? ~?2\s*(x|\\times)"),
    ("dimensionner au debit nominal", r"d[ée]bit nominal"),
    ("classe A 0,45 m/s", r"0,45|0\\?,45"),
    ("sas obligatoire", r"sas"),
    ("accessoires 12 % par 100 Pa", r"12\\?,?\\d*\\s*\\\\%|accessoire"),
    ("eau glacee plutot que glycol", r"glycol"),
]
for libelle, motif in VERIFS:
    print("\n### %s" % libelle)
    for chemin in glob.glob(RACINE + r"\*.tex"):
        texte = io.open(chemin, encoding="utf-8", errors="replace").read()
        for m in re.finditer(motif, texte, re.IGNORECASE):
            debut = max(0, m.start() - 90)
            extrait = texte[debut:m.end() + 110].replace("\n", " ")
            print("  %-24s ...%s..." % (chemin.split("\\")[-1], extrait))
