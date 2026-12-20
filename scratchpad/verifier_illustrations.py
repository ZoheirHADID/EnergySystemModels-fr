"""Verifie que chaque classe documentee a une illustration.

Une page « documente une classe » si elle cite une classe importable de la
bibliotheque (``Xxx.Object``, ``Module.Classe``, ou ``....Classe``). Pour
chacune, on exige au moins une directive ``figure::`` ou ``image::``.

Sortie : liste des pages sans illustration, classe par classe, et un bilan.
Usage : python verifier_illustrations.py [--strict]
"""
import ast
import io
import os
import re
import sys

DOC = r"A:\OneDrive\_Github_\energysystemmodels-fr\docs\source"
SRC = r"A:\OneDrive\_Github_\EnergySystemModels\src"

# --- 1. inventaire des classes de la bibliotheque ---------------------------
CLASSES = set()
for dossier, _, fichiers in os.walk(SRC):
    if "__pycache__" in dossier or os.sep + "old" + os.sep in dossier.lower():
        continue
    for nom in fichiers:
        if not nom.endswith(".py"):
            continue
        try:
            arbre = ast.parse(io.open(os.path.join(dossier, nom),
                                      encoding="utf-8").read())
        except Exception:
            continue
        for n in arbre.body:
            if isinstance(n, ast.ClassDef) and not n.name.startswith("_"):
                CLASSES.add(n.name)
# noms qui ne sont pas des CLASSE-MODELES : ports, exceptions, outils communs.
# Les exiger illustrés n'aurait pas de sens (un port est décrit par un schéma
# de connexion, pas par une figure d'équipement).
NON_MODELES = {
    "Object", "Error", "ValueError", "Exception",
    # ports et liens
    "FluidPort", "AirPort", "HeatPort", "SignalLink", "Fluid_connect",
    "Heat_connect",
    # exceptions et avertissements (suffixes)
}
SUFFIXES_NON_MODELE = ("Error", "Warning", "Exception")

# modules qui ne désignent pas un équipement
MODULES_OUTILS = {"References", "Signals", "df_utils"}


def est_classe_modele(nom):
    """Vrai si le nom désigne un modèle d'équipement, pas un port ni une erreur."""
    if nom in NON_MODELES:
        return False
    if nom.startswith("input_"):
        return False
    if any(nom.endswith(s) for s in SUFFIXES_NON_MODELE):
        return False
    return True

# --- 2. pages .rst et leur contenu ------------------------------------------
pages = []
for dossier, _, fichiers in os.walk(DOC):
    for nom in fichiers:
        if nom.endswith(".rst"):
            pages.append(os.path.join(dossier, nom))

RESULTAT = []
for chemin in sorted(pages):
    texte = io.open(chemin, encoding="utf-8").read()
    # classes citees en ``...``
    citees = set()
    for extrait in re.findall(r"``([^`]+)``", texte):
        for morceau in re.split(r"[.\s(]", extrait):
            if morceau in CLASSES and est_classe_modele(morceau):
                citees.add(morceau)
    if not citees:
        continue
    a_figure = bool(re.search(r"^\s*\.\.\s+(figure|image)::", texte, re.M))
    RESULTAT.append((os.path.relpath(chemin, DOC), sorted(citees), a_figure))

# --- 3. bilan ---------------------------------------------------------------
sans = [r for r in RESULTAT if not r[2]]
avec = [r for r in RESULTAT if r[2]]

# Une page est une FICHE DE CLASSE si une classe occupe son titre.
def titre_documente_classe(chemin):
    lignes = io.open(chemin, encoding="utf-8").read().split("\n")
    for i in range(len(lignes) - 1):
        t, s = lignes[i].strip(), lignes[i + 1].strip()
        if t and s and set(s) <= set("=-") and len(s) >= len(t) - 2:
            for c in CLASSES:
                if len(c) > 4 and c in t:
                    return c
            return None
    return None


FICHES = []
for chemin in sorted(pages):
    c = titre_documente_classe(chemin)
    if c:
        texte = io.open(chemin, encoding="utf-8").read()
        a_fig = bool(re.search(r"^\s*\.\.\s+(figure|image)::", texte, re.M))
        FICHES.append((os.path.relpath(chemin, DOC), c, a_fig))

print("=== PAGES DOCUMENTANT UNE CLASSE, SANS ILLUSTRATION ===")
print("(pages d'index et de navigation exclues)")
print()
EXCLUS = {"index.rst", "api.rst", "nomenclature.rst", "quickstart.rst",
          "usage.rst", "noyau_calcul.rst", "ports_connexions.rst",
          "gui_tools.rst", "contributing.rst"}
SANS = []
for page, classes, a_fig in RESULTAT:
    if a_fig:
        continue
    if os.path.basename(page) in EXCLUS:
        continue
    SANS.append((page, classes))

for page, classes in SANS:
    print("  %-56s %s" % (page, ", ".join(sorted(classes)[:3])))

print()
print("bilan : %d page(s) a illustrer sur %d pages documentant une classe"
      % (len(SANS), len([r for r in RESULTAT
                         if os.path.basename(r[0]) not in EXCLUS])))
sys.exit(1 if (SANS and "--strict" in sys.argv) else 0)

sys.exit(1 if (sans and "--strict" in sys.argv) else 0)
