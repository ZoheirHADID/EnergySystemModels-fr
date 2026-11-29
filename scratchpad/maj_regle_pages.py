"""Met a jour la regle de pages de la boucle handbook : PLAFOND 400, ameliorer sans grossir.

Consigne de Zoheir, 2026-11-27 : la boucle ne vise plus « sous 390 », elle
travaille tant que le livre reste sous le plafond de 400 pages, chaque iteration
tenant un budget de pages net <= 0.
"""
import io
import sys

for _flux in (sys.stdout, sys.stderr):
    try:
        _flux.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

RACINE = r"A:\OneDrive\_Github_\EnergySystemModels-handbook"
FICHIERS = [
    "BOUCLE_REDACTION.md",
    "CONSIGNES_AGENTS_SCENES.md",
]

#: (ancien, nouveau) appliques dans l'ordre.
REMPLACEMENTS = [
    ("rester sous 400 pages (cible \u2264 390, PDF complet, pages romaines comprises).",
     "rester sous 400 pages (plafond 400, PDF complet, pages romaines comprises)."),
    ("tant que N > 390, choisir une section du tableau",
     "tant que N < 400 (le livre est a 381), choisir une section du tableau"),
    ("- une fois N \u2264 390 : reprendre la v\u00e9rification par le calcul seule, avec un **budget",
     "- \u00e0 partir de N \u2265 400 : la boucle s'arr\u00eate (elle ne grossit plus), avec un **budget"),
    ("Le handbook **ne peut pas d\u00e9passer 400 pages** (cible \u2264 390, PDF complet).",
     "Le handbook **ne peut pas d\u00e9passer 400 pages** (plafond 400, PDF complet) : la boucle travaille tant qu'il reste sous ce plafond."),
    ("si N > 390 on encha\u00eene les condensations",
     "si N < 400 on encha\u00eene les am\u00e9liorations"),
]

for nom in FICHIERS:
    chemin = RACINE + "\\" + nom
    texte = io.open(chemin, encoding="utf-8").read()
    avant = texte
    for ancien, nouveau in REMPLACEMENTS:
        if ancien in texte:
            texte = texte.replace(ancien, nouveau)
            print("%-28s remplace : %s" % (nom, ancien[:52]))
    if texte != avant:
        io.open(chemin, "w", encoding="utf-8", newline="").write(texte)
    else:
        print("%-28s inchange" % nom)
